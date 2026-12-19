"""Compartmental simulator for the granule-cell (GC) model.

A deliberately small, transparent engine (numpy + numba) so that everything the
notebooks show can be traced back to a few hundred lines of code:

* a tree of cylindrical compartments (soma, dendrite, spine necks, spine heads);
* implicit (backward-Euler) cable solve on the tree (Hines elimination) with
  exponential-Euler gate updates -- the same scheme as NEURON's default
  fixed-step method, which is what the published model was run with;
* four voltage-gated channels (see channels.py), a leak, and optional slow
  cation current (TRPC-like, see `Cell.add_trpc`);
* AMPA and NMDA receptors as the Markov schemes used in the published model,
  driven by square glutamate pulses and advanced with exact propagators;
* one well-mixed Ca2+ pool per compartment with two rapid buffers (endogenous
  + indicator dye), linear extrusion and diffusion along the tree.

Units: mV, ms, um, nA, uS, nF, mM (Ca is reported in nM by the Result helpers).
"""
from dataclasses import dataclass, field
import copy
import numpy as np
from numba import njit
from scipy.linalg import expm

from . import channels as ch

FARADAY = 96485.0
CA_FLUX = 1.0e6 / (2.0 * FARADAY)   # nA -> mM*um^3/ms   (divide by volume in um^3)

# --------------------------------------------------------------------------
# receptor kinetics (ampa5.mod / nmda5.mod of ModelDB 244687; Destexhe et al. 1998)
# --------------------------------------------------------------------------

def _ampa_Q(glu):
    """Generator of the 6-state AMPAR scheme. States: C0 C1 C2 D1 D2 O."""
    Rb, Ru1, Ru2, Rd, Rr, Ro, Rc = 13.0, 0.0059, 86.0, 0.9, 0.064, 2.7, 0.2
    rb = Rb * glu
    Q = np.zeros((6, 6))
    def add(i, j, kf, kb):
        Q[j, i] += kf; Q[i, i] -= kf
        Q[i, j] += kb; Q[j, j] -= kb
    add(0, 1, rb, Ru1)
    add(1, 2, rb, Ru2)
    add(1, 3, Rd, Rr)
    add(2, 4, Rd, Rr)
    add(2, 5, Ro, Rc)
    return Q


def _nmda_Q(glu):
    """Generator of the 5-state NMDAR scheme. States: C0 C1 C2 D O."""
    Rb, Ru, Rd, Rr, Ro, Rc = 5.0, 12.9e-3, 8.4e-3, 6.8e-3, 46.5e-3, 73.8e-3
    rb = Rb * glu
    Q = np.zeros((5, 5))
    def add(i, j, kf, kb):
        Q[j, i] += kf; Q[i, i] -= kf
        Q[i, j] += kb; Q[j, j] -= kb
    add(0, 1, rb, Ru)
    add(1, 2, rb, Ru)
    add(2, 3, Rd, Rr)
    add(2, 4, Ro, Rc)
    return Q


# --------------------------------------------------------------------------
# the integrator
# --------------------------------------------------------------------------

@njit(cache=True)
def _free_ca(total, c, bt1, kd1, bt2, kd2):
    """Free [Ca] from total [Ca] with two rapid buffers (Newton, warm start)."""
    for _ in range(6):
        f = c + bt1 * c / (c + kd1) + bt2 * c / (c + kd2) - total
        df = 1.0 + bt1 * kd1 / (c + kd1) ** 2 + bt2 * kd2 / (c + kd2) ** 2
        c_new = c - f / df
        if c_new <= 0.0:
            c_new = 0.5 * c
        if abs(c_new - c) < 1e-12:
            c = c_new
            break
        c = c_new
    return c


@njit(cache=True)
def _simulate(t_start, nsteps, dt, rec_every, parent, gax, cap, area, vol,
              gpas, epas, gna, gk, gcat, gcan, ibias, v_init, sh_na,
              dca, dbuf, gdiff, bt1, kd1, bt2, kd2, gamma, ca_rest,
              syn_comp, syn_ga, syn_gn, syn_fca, syn_times, glu_dur,
              Pa_on, Pa_off, Pn_on, Pn_off, mg,
              inj_comp, inj_on, inj_off, inj_amp,
              gtrp, trp_e, trp_kd, trp_n, trp_tau_on, trp_tau_off, trp_src, sh_cat):
    N = parent.shape[0]
    ns = syn_comp.shape[0]
    ninj = inj_comp.shape[0]
    nrec = nsteps // rec_every + 1

    V = np.full(N, v_init)
    m_na = np.empty(N); h_na = np.empty(N)
    m_k = np.empty(N); h_k = np.empty(N)
    m_t = np.empty(N); h_t = np.empty(N)
    m_n = np.empty(N); h_n = np.empty(N)
    for i in range(N):
        a, _, b, _ = ch.nax_rates(v_init, sh_na[i]); m_na[i] = a; h_na[i] = b
        a, _, b, _ = ch.kamt_rates(v_init); m_k[i] = a; h_k[i] = b
        a, _, b, _ = ch.cat_rates(v_init - sh_cat); m_t[i] = a; h_t[i] = b
        a, _, b, _ = ch.can_rates(v_init); m_n[i] = a; h_n[i] = b

    ca = np.full(N, ca_rest)
    catot = np.empty(N)
    for i in range(N):
        catot[i] = ca[i] + bt1[i] * ca[i] / (ca[i] + kd1) + bt2[i] * ca[i] / (ca[i] + kd2[i])
    w_trp = np.zeros(N)

    sa = np.zeros((ns, 6)); sn = np.zeros((ns, 5))
    for s in range(ns):
        sa[s, 0] = 1.0; sn[s, 0] = 1.0

    # recordings
    rt = np.empty(nrec)
    rV = np.empty((nrec, N)); rca = np.empty((nrec, N))
    rina = np.empty((nrec, N)); rik = np.empty((nrec, N))
    ricat = np.empty((nrec, N)); rican = np.empty((nrec, N)); ritrp = np.empty((nrec, N))
    riampa = np.empty((nrec, ns)); rinmda = np.empty((nrec, ns)); ricanmda = np.empty((nrec, ns))

    d = np.empty(N); rhs = np.empty(N)
    ina = np.zeros(N); ik = np.zeros(N); icat = np.zeros(N); ican = np.zeros(N); itrp = np.zeros(N)
    iampa = np.zeros(ns); inmda = np.zeros(ns); icanmda = np.zeros(ns)
    ica_syn = np.zeros(N)
    dtot = np.zeros(N)
    ir = 0

    for k in range(nsteps + 1):
        t = t_start + k * dt

        # ---------------- currents at the present state (for recording + Ca flux)
        for i in range(N):
            g_na = gna[i] * m_na[i] ** 3 * h_na[i]
            g_k = gk[i] * m_k[i] * h_k[i]
            ina[i] = g_na * (V[i] - ch.E_NA)
            ik[i] = g_k * (V[i] - ch.E_K)
            drive = ch.ghk(V[i], ca[i])
            icat[i] = gcat[i] * m_t[i] * m_t[i] * h_t[i] * drive
            ican[i] = gcan[i] * m_n[i] * m_n[i] * h_n[i] * (0.001 / (0.001 + ca[i])) * drive
            itrp[i] = gtrp[i] * w_trp[i] * (V[i] - trp_e)
            ica_syn[i] = 0.0
        for s in range(ns):
            c = syn_comp[s]
            B = ch.mg_block(V[c], mg)
            g_n = syn_gn[s] * sn[s, 4] * B
            iampa[s] = syn_ga[s] * sa[s, 5] * V[c]
            inmda[s] = g_n * (1.0 - syn_fca[s]) * V[c]
            icanmda[s] = g_n * syn_fca[s] * (V[c] - 100.0)
            ica_syn[c] += icanmda[s]

        if k % rec_every == 0 and ir < nrec:
            rt[ir] = t
            for i in range(N):
                rV[ir, i] = V[i]; rca[ir, i] = ca[i]
                rina[ir, i] = ina[i]; rik[ir, i] = ik[i]
                ricat[ir, i] = icat[i]; rican[ir, i] = ican[i]; ritrp[ir, i] = itrp[i]
            for s in range(ns):
                riampa[ir, s] = iampa[s]; rinmda[ir, s] = inmda[s]; ricanmda[ir, s] = icanmda[s]
            ir += 1
        if k == nsteps:
            break

        # ---------------- voltage: backward Euler on the tree
        for i in range(N):
            g_na = gna[i] * m_na[i] ** 3 * h_na[i]
            g_k = gk[i] * m_k[i] * h_k[i]
            g_tr = gtrp[i] * w_trp[i]
            d[i] = cap[i] / dt + gpas[i] + g_na + g_k + g_tr
            rhs[i] = (cap[i] / dt * V[i] + gpas[i] * epas[i] + g_na * ch.E_NA + g_k * ch.E_K
                      + g_tr * trp_e - icat[i] - ican[i] + ibias[i])
        for s in range(ns):
            c = syn_comp[s]
            B = ch.mg_block(V[c], mg)
            g_a = syn_ga[s] * sa[s, 5]
            g_n = syn_gn[s] * sn[s, 4] * B
            d[c] += g_a + g_n
            rhs[c] += g_n * syn_fca[s] * 100.0
        tm = t + dt
        for j in range(ninj):
            if tm > inj_on[j] and tm <= inj_off[j]:
                rhs[inj_comp[j]] += inj_amp[j]
        for i in range(1, N):
            d[i] += gax[i]
            d[parent[i]] += gax[i]
        for i in range(N - 1, 0, -1):
            p = parent[i]
            f = gax[i] / d[i]
            d[p] -= f * gax[i]
            rhs[p] += f * rhs[i]
        V[0] = rhs[0] / d[0]
        for i in range(1, N):
            V[i] = (rhs[i] + gax[i] * V[parent[i]]) / d[i]

        # ---------------- gates (exponential Euler at the new voltage)
        for i in range(N):
            if gna[i] > 0.0:
                a, ta, b, tb = ch.nax_rates(V[i], sh_na[i])
                m_na[i] += (1.0 - np.exp(-dt / ta)) * (a - m_na[i])
                h_na[i] += (1.0 - np.exp(-dt / tb)) * (b - h_na[i])
            if gk[i] > 0.0:
                a, ta, b, tb = ch.kamt_rates(V[i])
                m_k[i] += (1.0 - np.exp(-dt / ta)) * (a - m_k[i])
                h_k[i] += (1.0 - np.exp(-dt / tb)) * (b - h_k[i])
            if gcat[i] > 0.0:
                a, ta, b, tb = ch.cat_rates(V[i] - sh_cat)
                m_t[i] += (1.0 - np.exp(-dt / ta)) * (a - m_t[i])
                h_t[i] += (1.0 - np.exp(-dt / tb)) * (b - h_t[i])
            if gcan[i] > 0.0:
                a, ta, b, tb = ch.can_rates(V[i])
                m_n[i] += (1.0 - np.exp(-dt / ta)) * (a - m_n[i])
                h_n[i] += (1.0 - np.exp(-dt / tb)) * (b - h_n[i])

        # ---------------- receptors (exact propagators for glutamate on / off)
        for s in range(ns):
            on = False
            for q in range(syn_times.shape[1]):
                t0 = syn_times[s, q]
                if tm > t0 and tm <= t0 + glu_dur:
                    on = True
                    break
            if on:
                sa[s] = Pa_on @ sa[s]; sn[s] = Pn_on @ sn[s]
            else:
                sa[s] = Pa_off @ sa[s]; sn[s] = Pn_off @ sn[s]

        # ---------------- calcium: influx, extrusion, diffusion, rapid buffering
        for i in range(N):
            dtot[i] = (-(icat[i] + ican[i] + ica_syn[i]) * CA_FLUX / vol[i]
                       - gamma[i] * (ca[i] - ca_rest))
        for i in range(1, N):
            p = parent[i]
            bi = bt1[i] * ca[i] / (ca[i] + kd1) + bt2[i] * ca[i] / (ca[i] + kd2[i])
            bp = bt1[p] * ca[p] / (ca[p] + kd1) + bt2[p] * ca[p] / (ca[p] + kd2[p])
            flux = gdiff[i] * (dca * (ca[i] - ca[p]) + dbuf * (bi - bp))   # mM um^3 / ms, i -> p
            dtot[i] -= flux / vol[i]
            dtot[p] += flux / vol[p]
        for i in range(N):
            catot[i] += dt * dtot[i]
            ca[i] = _free_ca(catot[i], ca[i], bt1[i], kd1, bt2[i], kd2[i])

        # ---------------- slow cation (TRPC-like) conductance
        for i in range(N):
            if gtrp[i] > 0.0:
                x = ca[trp_src[i]]
                winf = x ** trp_n / (x ** trp_n + trp_kd ** trp_n)
                tau = trp_tau_on if winf > w_trp[i] else trp_tau_off
                w_trp[i] += (1.0 - np.exp(-dt / tau)) * (winf - w_trp[i])

    return rt, rV, rca, rina, rik, ricat, rican, ritrp, riampa, rinmda, ricanmda


# --------------------------------------------------------------------------
# python-side description of a cell
# --------------------------------------------------------------------------

@dataclass
class Comp:
    name: str
    region: str            # 'soma' | 'dend' | 'neck' | 'head'
    L: float               # um
    diam: float            # um
    parent: int            # index of parent compartment (-1 for root)
    attach: str = "end"    # 'end': joins the far end of the parent; 'mid': joins the parent's centre (spines)
    Ra: float = 200.0      # ohm cm
    cm: float = 1.0        # uF/cm^2
    gpas: float = 0.0      # S/cm^2
    epas: float = -85.0
    gna: float = 0.0       # S/cm^2
    gk: float = 0.0
    gcat: float = 0.0
    gcan: float = 0.0
    gtrp: float = 0.0
    sh_na: float = 5.0     # mV shift of Nav activation/inactivation (mod-file default)
    pump: float = 0.0      # mol/cm^2 (TotalPump of the published model)
    dist: float = 0.0      # path distance of the compartment centre from the soma centre (um)
    branch: str = ""       # free label
    sf: float = 1.0        # membrane-area factor for cm and leak: folds in spines that are not modelled explicitly

    @property
    def area_um2(self):
        return np.pi * self.diam * self.L

    @property
    def xsec_um2(self):
        return np.pi * (self.diam / 2) ** 2

    @property
    def vol_um3(self):
        return self.xsec_um2 * self.L

    def half_R(self):
        """Axial resistance of half the compartment, in MOhm."""
        return self.Ra * (self.L / 2 * 1e-4) / (self.xsec_um2 * 1e-8) * 1e-6


@dataclass
class Spine:
    neck: int
    head: int
    syn: int
    dend: int


@dataclass
class Cell:
    comps: list = field(default_factory=list)
    spines: list = field(default_factory=list)
    syn_comp: list = field(default_factory=list)
    syn_gampa: list = field(default_factory=list)   # pS
    syn_gnmda: list = field(default_factory=list)   # pS, total (all ions)
    syn_fca: list = field(default_factory=list)     # fraction of NMDAR conductance assigned to Ca
    # global parameters
    v_init: float = -85.0
    mg: float = 1.0
    ca_rest: float = 50e-6      # mM
    endo_total: float = 0.12    # mM  -> kappa_E ~ 100 (Egger & Stroh 2009)
    endo_kd: float = 1e-3       # mM
    dye_total: float = 0.1      # mM  OGB-1
    dye_kd: float = 200e-6      # mM
    dca: float = 0.6            # um^2/ms
    dbuf: float = 0.015         # um^2/ms
    glu_dur: float = 3.0        # ms  (1 mM square pulse)
    glu_conc: float = 1.0       # mM
    sh_cat: float = 0.0         # mV shift of T-type gating (negative = activates at more negative Vm)
    use_bias: bool = True       # constant current that makes v_init an exact rest (as in the published model)
    # TRPC-like slow cation current (off unless add_trpc is called)
    trp_e: float = 0.0
    trp_kd: float = 180e-6      # mM; half-activation by spine-head free Ca (with 100 uM OGB-1 present)
    trp_n: float = 4.0
    trp_tau_on: float = 50.0
    trp_tau_off: float = 200.0
    trp_src: dict = field(default_factory=dict)

    # ---------------------------------------------------------------- building
    def add(self, name, region, L, diam, parent=-1, attach="end", **kw):
        c = Comp(name=name, region=region, L=L, diam=diam, parent=parent, attach=attach, **kw)
        if parent >= 0:
            p = self.comps[parent]
            c.dist = p.dist + (p.L / 2 if attach == "end" else 0.0) + L / 2
        self.comps.append(c)
        return len(self.comps) - 1

    def add_spine(self, dend, neck_L=2.5, neck_d=0.3, neck_Ra=4.9e3, head_L=1.0, head_d=1.0,
                  gampa=2000.0, gnmda=400.0, fca=0.0425, head=None, name=None):
        """Attach an explicit spine (neck + head + AMPAR/NMDAR synapse) to compartment `dend`."""
        head = dict(head or {})
        k = len(self.spines)
        name = name or f"sp{k}"
        p = self.comps[dend]
        neck = self.add(f"{name}.neck", "neck", neck_L, neck_d, parent=dend, attach="mid",
                        Ra=neck_Ra, branch=p.branch)
        hd = self.add(f"{name}.head", "head", head_L, head_d, parent=neck, attach="end",
                      Ra=35.4, branch=p.branch, **head)
        self.syn_comp.append(hd); self.syn_gampa.append(gampa)
        self.syn_gnmda.append(gnmda); self.syn_fca.append(fca)
        self.spines.append(Spine(neck=neck, head=hd, syn=len(self.syn_comp) - 1, dend=dend))
        return k

    def copy(self):
        return copy.deepcopy(self)

    # ---------------------------------------------------------------- selections / pharmacology
    def idx(self, region=None, name=None, branch=None):
        out = []
        for i, c in enumerate(self.comps):
            if region is not None and c.region not in np.atleast_1d(region):
                continue
            if name is not None and c.name != name:
                continue
            if branch is not None and c.branch != branch:
                continue
            out.append(i)
        return out

    def i(self, name):
        for k, c in enumerate(self.comps):
            if c.name == name:
                return k
        raise KeyError(name)

    def scale(self, what, factor, region=None, spines=None):
        """Scale a conductance in place. `what` in gna,gk,gcat,gcan,gpas,gtrp,ampa,nmda,nmda_ca.
        Returns self so that calls can be chained on a copy:  cell.copy().scale('gna', 0)  ~ TTX."""
        if what in ("ampa", "nmda", "nmda_ca"):
            sel = range(len(self.syn_comp)) if spines is None else [self.spines[s].syn for s in spines]
            for s in sel:
                if what == "ampa":
                    self.syn_gampa[s] *= factor
                elif what == "nmda":
                    self.syn_gnmda[s] *= factor
                else:
                    self.syn_fca[s] *= factor
            return self
        for c in self.comps:
            if region is None or c.region in np.atleast_1d(region):
                setattr(c, what, getattr(c, what) * factor)
        return self

    def block(self, *drugs, region=None):
        """Convenience pharmacology on a copy.  TTX->Nav, CTX->HVA, mibefradil/Ni->T-type, APV->NMDAR,
        NBQX->AMPAR, 4AP->kamt."""
        c = self.copy()
        table = {"TTX": "gna", "CTX": "gcan", "Cd": ("gcan", "gcat"), "mibefradil": "gcat", "Ni": "gcat",
                 "APV": "nmda", "NBQX": "ampa", "4AP": "gk", "TRPC": "gtrp"}
        for dname in drugs:
            for w in np.atleast_1d(table[dname]):
                c.scale(w, 0.0, region=None if w in ("ampa", "nmda") else region)
        return c

    def add_trpc(self, gbar, region=("head",), src="self"):
        """Insert the slow TRPC-like cation conductance.  src='self' -> gated by local Ca;
        otherwise a dict {compartment: source compartment}."""
        for i, c in enumerate(self.comps):
            if c.region in np.atleast_1d(region):
                c.gtrp = gbar
        return self

    def add_trpc_at_spines(self, g_nS=1.0, spines=None):
        """Put a TRPC-like conductance of `g_nS` (peak) in the dendrite at the base of each spine,
        gated by the Ca concentration in that spine's head (the NMDAR/coincidence detector)."""
        for k in (range(len(self.spines)) if spines is None else spines):
            sp = self.spines[k]
            c = self.comps[sp.dend]
            c.gtrp += g_nS * 1e-9 / (c.area_um2 * 1e-8)
            self.trp_src[sp.dend] = sp.head
        return self

    # ---------------------------------------------------------------- derived quantities
    def coupling_R(self, i):
        """Axial resistance (MOhm) between compartment i and its parent."""
        c = self.comps[i]
        if c.parent < 0:
            return np.inf
        R = c.half_R()
        if c.attach == "end":
            R += self.comps[c.parent].half_R()
        return R

    def neck_resistance(self, k=0):
        sp = self.spines[k]
        return (self.coupling_R(sp.neck) + self.coupling_R(sp.head)) * 1e-3   # GOhm

    def _bias(self):
        """Per-compartment constant current (nA) that cancels the resting channel currents at v_init,
        exactly as the 'constant' mechanism of the published model does."""
        v = self.v_init
        out = np.zeros(len(self.comps))
        if not self.use_bias:
            return out
        mna, _, hna, _ = 0, 0, 0, 0
        mk, _, hk, _ = ch.kamt_rates(v)
        mt, _, ht, _ = ch.cat_rates(v - self.sh_cat)
        mn, _, hn, _ = ch.can_rates(v)
        drive = ch.ghk(v, self.ca_rest)
        for i, c in enumerate(self.comps):
            mna, _, hna, _ = ch.nax_rates(v, c.sh_na)
            a = c.area_um2 * 1e-8 * 1e6     # S/cm2 -> uS
            itot = (c.gna * a * mna ** 3 * hna * (v - ch.E_NA) + c.gk * a * mk * hk * (v - ch.E_K)
                    + c.gcat * a * mt * mt * ht * drive
                    + c.gcan * a * mn * mn * hn * (0.001 / (0.001 + self.ca_rest)) * drive
                    + c.gpas * a * c.sf * (v - c.epas))
            out[i] = itot
        return out

    # ---------------------------------------------------------------- run
    def simulate(self, tstop, glu=None, inject=None, dt=0.01, rec_dt=0.05, settle=20.0):
        """Run the model.

        glu     : {spine index: time or list of times (ms)} of glutamate pulses
        inject  : list of (compartment index or name, t_on, t_off, amplitude nA)
        settle  : ms simulated before t=0 (lets holding currents equilibrate; not returned)
        """
        N = len(self.comps)
        parent = np.array([max(c.parent, 0) for c in self.comps], dtype=np.int64)
        for i, c in enumerate(self.comps):
            assert c.parent < i, "compartments must be added parent-first"
        gax = np.array([0.0 if c.parent < 0 else 1.0 / self.coupling_R(i) for i, c in enumerate(self.comps)])
        area = np.array([c.area_um2 * 1e-8 for c in self.comps])          # cm^2
        a_uS = area * 1e6
        sf = np.array([c.sf for c in self.comps])
        cap = np.array([c.cm for c in self.comps]) * area * sf * 1e3       # nF
        vol = np.array([c.vol_um3 for c in self.comps])
        gpas = np.array([c.gpas for c in self.comps]) * a_uS * sf
        epas = np.array([c.epas for c in self.comps])
        gna = np.array([c.gna for c in self.comps]) * a_uS
        gk = np.array([c.gk for c in self.comps]) * a_uS
        gcat = np.array([c.gcat for c in self.comps]) * a_uS
        gcan = np.array([c.gcan for c in self.comps]) * a_uS
        gtrp = np.array([c.gtrp for c in self.comps]) * a_uS
        sh_na = np.array([c.sh_na for c in self.comps])
        # linearised pump: gamma = TotalPump * k1 * (surface/volume)
        gamma = np.array([c.pump * (4.0 / (c.diam * 1e-4)) * 1e6 for c in self.comps])   # 1/ms on free Ca
        # diffusive coupling to the parent: cross-section / distance (um)
        gdiff = np.zeros(N)
        for i, c in enumerate(self.comps):
            if c.parent < 0:
                continue
            p = self.comps[c.parent]
            r = (c.L / 2) / c.xsec_um2
            if c.attach == "end":
                r += (p.L / 2) / p.xsec_um2
            gdiff[i] = 1.0 / r
        bt1 = np.full(N, self.endo_total)
        bt2 = np.full(N, self.dye_total)
        kd2 = np.full(N, self.dye_kd)

        ns = len(self.syn_comp)
        glu = glu or {}
        maxp = max([1] + [len(np.atleast_1d(v)) for v in glu.values()])
        syn_times = np.full((max(ns, 1), maxp), np.inf)
        for k, times in glu.items():
            times = np.atleast_1d(times).astype(float)
            syn_times[self.spines[k].syn, :len(times)] = times
        Pa_on = expm(_ampa_Q(self.glu_conc) * dt); Pa_off = expm(_ampa_Q(0.0) * dt)
        Pn_on = expm(_nmda_Q(self.glu_conc) * dt); Pn_off = expm(_nmda_Q(0.0) * dt)

        inject = inject or []
        inj_comp = np.array([self.i(x[0]) if isinstance(x[0], str) else x[0] for x in inject], dtype=np.int64)
        inj_on = np.array([x[1] for x in inject], dtype=float)
        inj_off = np.array([x[2] for x in inject], dtype=float)
        inj_amp = np.array([x[3] for x in inject], dtype=float)

        trp_src = np.arange(N, dtype=np.int64)
        for a, b in self.trp_src.items():
            trp_src[a] = b

        nsteps = int(round((tstop + settle) / dt))
        rec_every = max(1, int(round(rec_dt / dt)))
        out = _simulate(-settle, nsteps, dt, rec_every, parent, gax, cap, area, vol,
                        gpas, epas, gna, gk, gcat, gcan, self._bias(), self.v_init, sh_na,
                        self.dca, self.dbuf, gdiff, bt1, self.endo_kd, bt2, kd2, gamma, self.ca_rest,
                        np.array(self.syn_comp if ns else [0], dtype=np.int64),
                        np.array(self.syn_gampa if ns else [0.0]) * 1e-6,
                        np.array(self.syn_gnmda if ns else [0.0]) * 1e-6,
                        np.array(self.syn_fca if ns else [0.0]),
                        syn_times, self.glu_dur, Pa_on, Pa_off, Pn_on, Pn_off, self.mg,
                        inj_comp, inj_on, inj_off, inj_amp,
                        gtrp, self.trp_e, self.trp_kd, self.trp_n, self.trp_tau_on, self.trp_tau_off, trp_src, self.sh_cat)
        return Result(self, *out)


# --------------------------------------------------------------------------
# results
# --------------------------------------------------------------------------

def dff_lookup(ca_nM):
    """[Ca]_free (nM) -> dF/F (%) for 100 uM OGB-1: the empirical conversion curve of
    Aghvami et al. 2019 (their Fig. 3C; function `spine_fit` in the ModelDB code)."""
    x = np.asarray(ca_nM, dtype=float)
    return 14390070.0 + (-49.1502 - 14390070.0) / (1.0 + (x / 6632796000.0) ** 0.6715641)


class Result:
    def __init__(self, cell, t, V, ca, ina, ik, icat, ican, itrp, iampa, inmda, icanmda):
        keep = t >= -1e-9
        self.cell = cell
        self.t = t[keep]
        self.V = V[keep]
        self.ca = ca[keep] * 1e6          # nM
        self.ina = ina[keep]; self.ik = ik[keep]          # nA
        self.icat = icat[keep]; self.ican = ican[keep]; self.itrp = itrp[keep]
        self.iampa = iampa[keep]; self.inmda = inmda[keep]; self.icanmda = icanmda[keep]

    def _i(self, where):
        return self.cell.i(where) if isinstance(where, str) else where

    def v(self, where="soma"):
        return self.V[:, self._i(where)]

    def v_head(self, k=0):
        return self.V[:, self.cell.spines[k].head]

    def v_dend(self, k=0):
        return self.V[:, self.cell.spines[k].dend]

    def ca_head(self, k=0):
        return self.ca[:, self.cell.spines[k].head]

    def ca_dend(self, k=0):
        return self.ca[:, self.cell.spines[k].dend]

    def dff(self, where):
        """dF/F (%) relative to rest for compartment `where` (100 uM OGB-1 conversion)."""
        c = self.ca[:, self._i(where)]
        return dff_lookup(c) - dff_lookup(self.cell.ca_rest * 1e6)

    def dff_head(self, k=0):
        return self.dff(self.cell.spines[k].head)

    def dff_dend(self, k=0):
        return self.dff(self.cell.spines[k].dend)

    def window(self, t0, t1):
        return (self.t >= t0) & (self.t <= t1)
