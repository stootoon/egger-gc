from nbgen import NB, SETUP

# =====================================================================================
nb = NB("00_overview_and_premises")
nb.md(r"""
# 0 · Granule cells and their reciprocal spines: premises, papers, and the model

This series works through the Egger-lab papers in your Zotero library by rebuilding their findings
in a compartmental model you can poke at. This notebook is the map: **what is being claimed, on what
evidence, and how the model relates to it.** Notebooks 1–8 each take one property.

Confidence tags used throughout: **[High]** robust / replicated, **[Medium]** single lab or conflicting,
**[Low]** inferred, modelled or speculative. Nearly all the physiology below is from **one laboratory, in
acute slices of juvenile rat (P11–21), at room temperature (21–22 °C), with 100 µM OGB-1 in the cell** —
keep that in mind for every number.

## 1. The basic premises (the things a journal club will push on)

| # | Premise | Evidence | Tag |
|---|---|---|---|
| P1 | The granule cell (GC) is an **axonless** GABAergic interneuron; its output is from the same spines that receive mitral/tufted-cell (MTC) glutamate — the *reciprocal dendrodendritic synapse*. | Classical EM and physiology, reviewed in (Egger & Urban, 2006) | [High] |
| P2 | Because input and output sit in the same spine, a spine could in principle inhibit the MTC that excited it **without the rest of the cell taking part** ("mini-neuron"; recurrent inhibition). | Local, spine-confined Ca²⁺ transients on unitary input: 40 ± 21 % ΔF/F in the spine vs 3 ± 4 % in the dendrite (Egger et al., 2005) | [High] for the Ca signal; [Medium] for release (shown only by uncaging: Lage-Rupprecht et al., 2020) |
| P3 | The spine head is **electrically isolated** by a high-resistance neck (> 1 GΩ), so a single input depolarises it enough to fire a local Na⁺ spike. | TTX cuts the uncaging-evoked spine Ca²⁺ to 0.63 ± 0.20 and slows the somatic EPSP; neck resistance and spine voltage are **inferred from a model**, never measured (Bywalez et al., 2015) | [Medium] |
| P4 | *Lateral* inhibition needs a signal that reaches **other** spines: a regional dendritic Ca²⁺ spike, a dendritic Na⁺ spike, or a global AP. These need surprisingly few coactive inputs (~5, ~7, ~9). | Holographic multi-spine uncaging (Mueller & Egger, 2020); global APs in only 34/111 cells | [Medium] |
| P5 | GABA release requires **both** the local spike (→ HVA Ca²⁺ channels) **and** NMDAR activation at the release site; so a propagating AP alone releases little, and lateral inhibition is "on demand", only between **coactive** columns. | Release reduced to 0.17 (TTX), 0.08 (conotoxin), 0.22 (APV) of control; EM of NMDARs at the active zone (Lage-Rupprecht et al., 2020). The network consequence is a **hypothesis** (Egger & Kuner, 2021) | [Medium] for the pharmacology; [Low] for the network claim |

Three things worth saying out loud before any detail:

* **Spine voltage has never been recorded in a GC.** Everything about the "spine spike" is inference from
  Ca²⁺ imaging, somatic EPSP shape, pharmacology and simulation.
* **Release was measured only with uncaging**, never with paired recordings (>100 attempts failed; Egger et al., 2003).
* The regional "Ca²⁺ spike" of Mueller & Egger (2020) is defined **optically** (dendritic ΔF/F ≥ 8 %), has no
  somatic signature, and was not shown to be all-or-none. Notebook 6 shows that the model struggles to
  produce it — which may be telling us something.

## 2. The papers and where they are used

| Paper | Core finding | Notebook |
|---|---|---|
| Egger, Svoboda & Mainen 2003 | Somatic APs invade the whole tree; ~50 % of AP Ca²⁺ is T-type and graded by prior V<sub>m</sub> | 4 |
| Egger, Svoboda & Mainen 2005 | Local spine Ca²⁺ signals (NMDAR + VDCC + stores); global low-threshold Ca²⁺ spike (LTS) | 2, 7 |
| Egger & Urban 2006 (review) | "Dynamic connectivity": four GC activation modes | 0, 8 |
| Egger 2008 | Synaptic Na⁺ spikes are followed by long-lasting depolarisations (I<sub>CAN</sub>) | 7 |
| Egger & Stroh 2009 | Endogenous buffering κ<sub>E</sub> ≈ 100, slow extrusion | 3 |
| Abraham et al. 2010 | GC GluA2 deletion ↑ inhibition and speeds discrimination; GluN1 deletion does the reverse | 8 |
| Stroh et al. 2012 | The plateau is TRPC1/4 and needs the GC's own NMDARs | 7 |
| Bywalez et al. 2015 | The spine spike: Na<sub>v</sub> → HVA Ca²⁺ channels, within one spine | 1, 2 |
| Chatterjee et al. 2016; Lukas et al. 2018 | NMDAR-dependent long-term plasticity without somatic spikes | 8 (briefly) |
| Ona-Jodar et al. 2017, 2020 | Na⁺ imaging; slow postsynaptic spine signals match asynchronous release | 7 |
| Aghvami et al. 2019 | Local spike × global AP: sublinear Ca²⁺ summation within ±7 ms | 5 |
| Mueller & Egger 2020 | Multi-spine integration: Ca²⁺ spike → D-spike → global AP | 6 |
| Lage-Rupprecht et al. 2020 | Single-spine GABA release; presynaptic NMDARs | 8 |
| Egger & Diamond 2020; Egger & Kuner 2021 (reviews) | A17 analogy; "linking coactive columns" hypothesis | 8 |
| Aghvami, Kubota & Egger 2022 | Anatomical connectivity of the reciprocal synapse | 8 |

Per-paper reading notes (premises, numbers with quotes, caveats, likely journal-club questions) are in
`../notes/`.

## 3. The model

Two cells, one engine (`gcmodel/`, ~600 lines of numpy/numba; see `../MODEL.md`).

**A. `gc.aghvami2019()` — a port of the published model.** Soma + one 260 µm dendrite + one spine, with the
channel kinetics, densities and Ca²⁺ handling of Aghvami et al. (2019; ModelDB 244687), which itself extends
Bywalez et al. (2015). I re-implemented it rather than running NEURON, with two simplifications (one
well-mixed Ca²⁺ pool per compartment; a linearised pump). It reproduces the paper's reported outputs:

| Quantity | Paper | Port |
|---|---|---|
| Spine ΔF/F, single input | 40 % | 39 % |
| Spine ΔF/F, somatic AP | 30 % | 29 % |
| Δ[Ca²⁺] per AP (with dye) | 45 nM | 49 nM |
| Spine-spike vs AP peak offset | 2.2 ms | 2.05 ms |
| Minimum summation efficiency | 0.50 at Δt′ ≈ −6 ms | 0.51 at −6 to −7 ms |
| Step-like drop of SE | between −8 and −7 ms | between −8 and −7 ms |
| Maximum SE | 1.22 at +40–60 ms | 1.19 at +40 ms |

**B. `gc.extended_gc()` — my extension, for everything multi-spine.** The published cell has
R<sub>in</sub> ≈ 126 MΩ and τ<sub>m</sub> ≈ 1.3 ms; real GCs have 0.81 ± 0.35 GΩ and 30 ± 14 ms (Egger et al., 2003).
That is harmless for one spine but not for integration. The extended cell has a realistic membrane, a
trunk and four spiny branches, and was **hand-tuned** (not fitted) against Bywalez (2015) and Mueller &
Egger (2020). What had to change, and what it still gets wrong, is itself informative and is laid out in
notebook 6. Treat cell A as *[Medium]* (validated against a published model that is itself under-constrained)
and cell B as *[Low]* (a worked hypothesis).

## 4. How to use the notebooks

Each notebook ends with **"Things to chew on"** — open questions where I think the interesting theory is,
deliberately left unsolved. The model is fast (a 300 ms run takes ~0.2 s), so the quickest way to test an
intuition is to change a number and re-run the cell.
""")
nb.code(SETUP + r"""
# The two model cells, drawn to scale along the path from the soma.
fig, axes = plt.subplots(1, 2, figsize=(10, 3.2))
for ax, (name, cell) in zip(axes, {"A. published (Aghvami 2019)": gc.aghvami2019(),
                                    "B. extended (this work)": gc.extended_gc(gc.clustered_sites(12))}.items()):
    branches = sorted({c.branch for c in cell.comps if c.region == "dend"}) or [""]
    for i, c in enumerate(cell.comps):
        y = {"": 0, "trunk": 0, "soma": 0}.get(c.branch, None)
        if y is None:
            y = (int(c.branch[1:]) - 1.5) * 1.0
        if c.region in ("soma", "dend"):
            ax.plot([c.dist - c.L / 2, c.dist + c.L / 2], [y, y], color=C["orange"] if c.gna > 0 else C["ink2"],
                    lw=1 + 2.2 * c.diam if c.region == "dend" else 9, solid_capstyle="butt")
        elif c.region == "head":
            ax.plot(cell.comps[cell.comps[c.parent].parent].dist, y + 0.28, "o", color=C["blue"], ms=4)
    ax.set_title(name); ax.set_xlabel("path distance from soma (µm)"); ax.set_yticks([])
    ax.spines["left"].set_visible(False); ax.set_ylim(-2.2, 2.2)
axes[1].plot([], [], color=C["orange"], lw=3, label="Nav present"); axes[1].plot([], [], color=C["ink2"], lw=3, label="no Nav")
axes[1].plot([], [], "o", color=C["blue"], ms=4, label="explicit spine"); axes[1].legend(loc="lower left", ncol=3)
plt.show()
for name, cell in (("published", gc.aghvami2019()), ("extended", gc.extended_gc())):
    rin, tau = an.passive(cell)
    print(f"{name:10s}: R_in = {rin:6.0f} MOhm   tau_m = {tau:5.1f} ms   compartments = {len(cell.comps)}")
print("measured  : R_in = 810 +- 350 MOhm, tau_m = 30 +- 14 ms (Egger et al. 2003)")
""")
nb.md(r"""
## Things to chew on

1. P2 and P5 pull in opposite directions. If the spine is an autonomous mini-neuron (P2), why would release
   also need a signal as slow as the NMDAR (P5)? What computation wants a *fast* trigger gated by a *slow* eligibility trace?
2. Almost every number here is from P11–21 rats at 22 °C. Which of the five premises do you expect to be
   most temperature- or age-sensitive, and which would survive?
3. The published model needs a membrane ~8× leakier than measured. Before opening notebook 6: what do you
   predict goes wrong when the leak is made realistic?
""")
nb.save()

# =====================================================================================
nb = NB("01_passive_properties_and_the_spine_as_a_compartment")
nb.md(r"""
# 1 · Passive properties, and the spine as an electrical compartment

**Question.** Before any channel opens: how compact is the cell, and how isolated is a spine head?

**Premises to have straight.**
* GCs are small (soma ~8 µm), high-resistance cells: R<sub>in</sub> 0.81 ± 0.35 GΩ, τ<sub>m</sub> 30 ± 14 ms,
  V<sub>rest</sub> −69 to −80 mV depending on the study (Egger et al., 2003; Egger, 2008; Stroh et al., 2012). **[High]**
* Reciprocal spines ("gemmules") are big and long-necked: neck 2.6 ± 1.3 µm (Egger et al., 2005), head radius
  ~0.5 µm (Egger & Stroh, 2009), often with a mitochondrion in the neck (Woolf et al., 1991, cited in Bywalez et al., 2015). **[High]**
* Neck **resistance** is not measured. Bywalez et al. (2015) infer R<sub>neck</sub> > 1 GΩ from a parameter scan;
  Aghvami et al. (2019) use 1.7 GΩ. For comparison, direct estimates in pyramidal-cell spines are mostly
  far lower, and this was (and is) contested (Bywalez et al., 2015, Introduction). **[Medium]**

The consequence of a high-R<sub>neck</sub> spine is an asymmetry that is worth deriving once by hand. For a
current *I* injected into the head, and dendritic input resistance R<sub>d</sub>:

$$V_\text{head} = I\,(R_\text{neck}+R_d), \qquad V_\text{dend} = I\,R_d \quad\Rightarrow\quad \frac{V_\text{dend}}{V_\text{head}}=\frac{R_d}{R_\text{neck}+R_d}$$

whereas a voltage imposed on the dendrite reaches the head almost unattenuated (the head membrane is a
tiny load). So the neck **amplifies local synaptic voltage** and **hides it from the dendrite**, but does not
shield the head from the dendrite. Both halves matter later: the first gives the spine spike (notebook 2),
the second lets global APs interact with it (notebook 5).
""")
nb.code(SETUP + r"""
cell = gc.extended_gc(gc.clustered_sites(1))          # one explicit spine on branch 0
passive = cell.block("TTX", "Cd", "4AP")              # no Nav, no Cav, no A-type K: purely passive
sp = passive.spines[0]

# 1) steady-state voltage profile for 1 pA into the spine head, and for 1 pA into the dendrite at its base
r_head = passive.simulate(400, inject=[(sp.head, 50, 400, 0.001)])
r_dend = passive.simulate(400, inject=[(sp.dend, 50, 400, 0.001)])
dv = lambda r, i: r.V[-1, i] - r.V[0, i]
Rhead, Rd = dv(r_head, sp.head), dv(r_dend, sp.dend)       # mV per pA == GOhm
print(f"neck resistance (geometry)       : {passive.neck_resistance(0):.2f} GOhm")
print(f"input resistance at spine head   : {Rhead:.2f} GOhm")
print(f"input resistance at dendrite     : {Rd:.2f} GOhm      (soma: {an.passive(passive)[0]/1e3:.2f} GOhm)")
print(f"head -> dendrite attenuation     : {dv(r_head, sp.dend)/Rhead:.2f}   (formula R_d/(R_neck+R_d) = {Rd/(Rd+passive.neck_resistance(0)):.2f})")
print(f"dendrite -> head attenuation     : {dv(r_dend, sp.head)/Rd:.3f}")
print(f"dendrite -> soma attenuation (DC): {dv(r_dend, 0)/Rd:.2f}")
""")
nb.md(r"""
Note the middle lines: in this high-R<sub>in</sub> cell the dendrite's own input resistance is of the same
order as the neck. **Steady-state** isolation of the head is therefore modest. What isolates the head for a
synaptic event is that the event is *fast*: the dendrite's capacitance holds it near rest for the first
millisecond or two, so the transient input impedance of the dendrite is far below its DC value. The next
cell shows this in the time domain.
""")
nb.code(r"""
# 2) a brief current into the head: head vs dendrite vs soma, on two time scales
r = passive.simulate(120, inject=[(sp.head, 10, 12, 0.02)])       # 20 pA for 2 ms
fig, axes = plt.subplots(1, 2, figsize=(10, 3.2))
for ax, (t0, t1) in zip(axes, [(9, 20), (0, 120)]):
    m = r.window(t0, t1)
    for lab, i, col in (("spine head", sp.head, C["blue"]), ("dendrite at spine base", sp.dend, C["orange"]), ("soma", 0, C["ink"])):
        ax.plot(r.t[m], r.V[m, i], color=col, label=lab)
    ax.set_xlabel("time (ms)"); ax.set_ylabel("Vm (mV)")
axes[0].set_title("20 pA, 2 ms into the head: the first 10 ms"); axes[1].set_title("…and the whole event"); axes[0].legend()
plt.show()

# 3) electrotonic compactness: steady-state and fast attenuation along the tree
names = ["soma"] + [f"trunk{i}" for i in (2, 5, 8)] + [f"b0.{i}" for i in (1, 4, 7, 10)]
dist = [passive.comps[passive.i(n)].dist for n in names]
r_dc = passive.simulate(400, inject=[("soma", 50, 400, 0.005)])
r_ac = passive.simulate(60, inject=[("soma", 10, 11, 0.3)])
fig, ax = plt.subplots(figsize=(5, 3.2))
ax.plot(dist, [dv(r_dc, passive.i(n)) / dv(r_dc, 0) for n in names], "o-", color=C["blue"], label="steady state")
ax.plot(dist, [(r_ac.v(n).max() - r_ac.v(n)[0]) / (r_ac.v("soma").max() - r_ac.v("soma")[0]) for n in names], "o-", color=C["orange"], label="1 ms pulse (peak)")
ax.set_ylim(0, 1.05); ax.set_xlabel("distance from soma (µm)"); ax.set_ylabel("voltage relative to soma")
ax.set_title("Soma → dendrite spread in the passive cell"); ax.legend(); plt.show()
""")
nb.md(r"""
**What to take away.**

* For slow signals the cell is close to isopotential ("electrotonically compact"; Egger et al., 2003;
  Mueller & Egger, 2020). **[High]** in spirit, although no one has recorded GC dendrites directly.
* For fast signals it is not: a 1 ms event loses a large fraction of its amplitude along a thin spiny branch.
  This matters in notebook 6, where a *regional* dendritic Ca²⁺ signal has to coexist with a "compact" cell.
* Spine isolation is a statement about **time scale** as much as about R<sub>neck</sub>.

## The voltage-gated channels

The model uses four channels, with kinetics taken unchanged from the published model
(`gcmodel/channels.py`). It is worth looking at where they sit relative to rest (−80 mV).
""")
nb.code(r"""
v = np.linspace(-110, 20, 261); k = ch.curves(v)
fig, axes = plt.subplots(1, 3, figsize=(11, 3.1))
ax = axes[0]
for name, lab, col, p in (("nax", "Nav", C["blue"], 3), ("kamt", "A-type K", C["orange"], 1), ("cat", "T-type Ca", C["aqua"], 2), ("can", "HVA Ca", C["violet"], 2)):
    ax.plot(v, k[name]["minf"] ** p, color=col, label=lab)
    ax.plot(v, k[name]["hinf"], color=col, ls=":", lw=1.5)
ax.plot(v, k["mg"], color=C["ink"], ls="--", lw=1.5, label="NMDAR (Mg unblock)")
ax.axvline(-80, color=C["grid"], lw=1); ax.set_xlabel("Vm (mV)"); ax.set_ylabel("steady state")
ax.set_title("Activation (solid, m^p) and inactivation (dotted)"); ax.legend(fontsize=7.5)
for ax, key, ttl in ((axes[1], "mtau", "Activation time constant"), (axes[2], "htau", "Inactivation time constant")):
    for name, col in (("nax", C["blue"]), ("kamt", C["orange"]), ("cat", C["aqua"]), ("can", C["violet"])):
        ax.semilogy(v, k[name][key], color=col)
    ax.set_xlabel("Vm (mV)"); ax.set_ylabel("ms"); ax.set_title(ttl)
plt.show()
""")
nb.md(r"""
Two things in these curves come back repeatedly:

* The "T-type" channel of the published model starts to activate only above about −55 mV. It is *low-voltage
  inactivated* (half-inactivated near −67 mV, cf. the measured V<sub>0.5</sub> = −76 ± 7 mV for AP-evoked Ca²⁺; Egger et al., 2003)
  but not very *low-voltage activated*. This limits what the model can do as a low-threshold spike (notebooks 6–7).
* HVA Ca²⁺ channels need roughly −30 mV. From a −80 mV rest that is a **50 mV** excursion: no unitary EPSP at
  the soma or dendrite gets near it. Only the isolated head does. This is the logical core of Bywalez et al. (2015).

## Things to chew on

1. With R<sub>d</sub>(DC) ≈ R<sub>neck</sub>, slow NMDAR current entering the head is *not* well isolated from the
   dendrite. What does that imply for whether NMDAR-mediated Ca²⁺ signals in neighbouring spines are independent?
2. A mitochondrion in the neck raises R<sub>neck</sub> and lowers diffusional coupling together. Bywalez et al.
   found neither EPSP size nor ΔF/F correlated with neck length. What would have to be true for neck
   *length* to be a poor proxy for neck *resistance*?
3. If you could make one direct measurement to settle P3, which would it be — and what would the null
   hypothesis (low R<sub>neck</sub>, no spine spike) predict for it?
""")
nb.save()

# =====================================================================================
nb = NB("02_the_spine_spike")
nb.md(r"""
# 2 · The spine spike

**Claim (Bywalez et al., 2015).** A single glutamatergic input depolarises the reciprocal spine head enough
to fire a Na⁺ action potential that stays in the head, opens HVA (N/P/Q-type) Ca²⁺ channels there, and so
supplies the Ca²⁺ for GABA release — without the dendrite or soma noticing anything but a slightly faster EPSP.

**The evidence, as a chain.**

| Step | Observation (two-photon uncaging at single spines, 22 °C) | Reading |
|---|---|---|
| 1 | Spine ΔF/F is cut by TTX to 0.63 ± 0.20 of control (n = 34); also at 32–34 °C (0.51 ± 0.18, n = 5) | Na<sub>v</sub> contributes to postsynaptic Ca²⁺ |
| 2 | Somatic uEPSP amplitude barely changes in TTX (0.88 ± 0.30) but its rise slows (1.24 ± 0.37) and its duration grows (1.78 ± 0.98); the slowing correlates with the ΔF/F loss (r = 0.72) | The Na<sub>v</sub> effect is local to the stimulated spine |
| 3 | ω-conotoxin MVIIC cuts ΔF/F to 0.67 ± 0.19, and occludes / is occluded by TTX | The extra Ca²⁺ enters through HVA channels, which need the Na<sub>v</sub> depolarisation |
| 4 | APV cuts ΔF/F to ~0.35, and TTX still acts in APV | NMDARs are the other main source and do **not** need the spike |
| 5 | QX-314 inside the cell reproduces the EPSP slowing | Not a network effect of TTX |
| 6 | Trial-to-trial CV of ΔF/F *rises* in TTX (×1.64) | Consistent with an all-or-none local event |

All **[Medium]**: one lab, one preparation, and the central quantity (head voltage) is unobserved.
The null hypothesis that survives longest is "Na<sub>v</sub> in the *dendrite* near the spine boosts the EPSP"; the
authors' counter-arguments are the spine-by-spine heterogeneity on the same dendrite and the lack of
distance dependence.

We now reproduce the event in the published model, then ask what it needs.
""")
nb.code(SETUP + r"""
cell = gc.aghvami2019()
t0 = 20.0
ctl = cell.simulate(300, glu={0: t0})
ttx = cell.block("TTX", region="head").simulate(300, glu={0: t0})      # Nav removed from the spine head only
sp = cell.spines[0]

fig, axes = plt.subplots(1, 4, figsize=(13, 3.1))
m = ctl.window(t0 - 2, t0 + 25)
ax = axes[0]
ax.plot(ctl.t[m] - t0, ctl.v_head()[m], color=C["blue"], label="spine head")
ax.plot(ctl.t[m] - t0, ctl.v_dend()[m], color=C["orange"], label="dendrite at base")
ax.plot(ctl.t[m] - t0, ctl.v("soma")[m], color=C["ink"], label="soma")
ax.plot(ttx.t[m] - t0, ttx.v_head()[m], color=C["blue"], ls=":", label="head, no Nav")
ax.set_title("Voltage"); ax.set_xlabel("time after glutamate (ms)"); ax.set_ylabel("mV"); ax.legend(fontsize=7.5)
ax = axes[1]
ax.plot(ctl.t[m] - t0, ctl.v("soma")[m] - ctl.v("soma")[0], color=C["ink"], label="control")
ax.plot(ttx.t[m] - t0, ttx.v("soma")[m] - ttx.v("soma")[0], color=C["ink"], ls=":", label="no Nav in head")
ax.set_title("Somatic EPSP"); ax.set_xlabel("ms"); ax.set_ylabel("mV"); ax.legend()
ax = axes[2]
for lab, arr, col in (("AMPAR", ctl.iampa[:, 0], C["orange"]), ("Nav", ctl.ina[:, sp.head], C["blue"]), ("K", ctl.ik[:, sp.head], C["green"])):
    ax.plot(ctl.t[m] - t0, arr[m] * 1e3, color=col, label=lab)
ax.set_title("Head currents (control)"); ax.set_xlabel("ms"); ax.set_ylabel("pA (inward negative)"); ax.legend()
ax = axes[3]
for lab, arr, col in (("HVA", ctl.ican[:, sp.head], C["violet"]), ("T-type", ctl.icat[:, sp.head], C["aqua"]), ("NMDAR (Ca part)", ctl.icanmda[:, 0], C["ink"])):
    ax.plot(ctl.t[m] - t0, arr[m] * 1e3, color=col, label=lab)
ax.set_title("Ca currents into the head"); ax.set_xlabel("ms"); ax.set_ylabel("pA"); ax.legend()
plt.show()
print(f"head peak {ctl.v_head().max():.0f} mV; dendrite peak {ctl.v_dend().max():.0f} mV; soma EPSP {ctl.v('soma').max()-ctl.v('soma')[0]:.1f} mV")
print(f"spine dF/F {ctl.dff_head().max():.0f} %, dendrite {ctl.dff_dend().max():.1f} %   (measured: 40 +- 21 % vs 3 +- 4 %, Egger et al. 2005)")
""")
nb.md(r"""
The sequence is AMPAR current → Na<sub>v</sub> → a ~+40 mV spike confined to the head → HVA Ca²⁺ current during
the spike, with the NMDAR Ca²⁺ current as a slow tail. The dendrite moves by a few mV. Note the time scales in
the last panel: **HVA Ca²⁺ is a ~1 ms pulse, NMDAR Ca²⁺ lasts tens of ms.** Remember that for notebook 8.

## Pharmacology in silico, against the data

Blockers are applied to the spine head only (the experiments bath-applied them, but single-spine uncaging
does not engage dendritic channels). Both model cells are shown; the extended cell was tuned with these
targets in view, the published one was not.
""")
nb.code(r"""
def pharm(cell, t0=20.0):
    out = {}
    for name, c in (("control", cell), ("TTX", cell.block("TTX", region="head")), ("conotoxin (HVA)", cell.block("CTX", region="head")),
                    ("APV", cell.block("APV")), ("mibefradil (T)", cell.block("mibefradil", region="head")),
                    ("APV + TTX", cell.block("APV").block("TTX", region="head"))):
        r = c.simulate(300, glu={0: t0}); e = an.epsp(r)
        out[name] = dict(dff=r.dff_head().max(), amp=e["amp"], rise=e["rise"], dur=e["dur"])
    return out
data = {"TTX": (0.63, 0.88, 1.24, 1.78), "conotoxin (HVA)": (0.67, 1.10, 1.08, None), "APV": (0.35, None, None, None),
        "mibefradil (T)": (0.90, None, None, None), "APV + TTX": (0.18, None, None, None)}
f = lambda x: "  –  " if x is None else f"{x:5.2f}"
for label, cell in (("published model", gc.aghvami2019()), ("extended model", gc.extended_gc(gc.clustered_sites(1)))):
    p = pharm(cell); c0 = p["control"]
    print(f"\n{label}: control dF/F {c0['dff']:.0f} %, uEPSP {c0['amp']:.1f} mV, rise {c0['rise']:.1f} ms   (measured uEPSP ~1.4-2 mV, rise ~3 ms)")
    print(f"{'':18s}|  dF/F ratio   | EPSP amplitude |  EPSP rise    | EPSP duration")
    print(f"{'':18s}| model   data  | model   data   | model   data  | model   data")
    for k_, d in data.items():
        x = p[k_]
        print(f"{k_:18s}| {x['dff']/c0['dff']:5.2f}  {f(d[0])} | {x['amp']/c0['amp']:5.2f}  {f(d[1])}  | {x['rise']/c0['rise']:5.2f}  {f(d[2])} | {x['dur']/c0['dur']:5.2f}  {f(d[3])}")
""")
nb.md(r"""
**Reading the table honestly.**

* Ca²⁺ sources: both cells get the ordering and rough sizes right (TTX and APV each remove about half;
  HVA block removes less than TTX; T-type block removes little). **[Medium]**
* EPSP shape: here the two cells fail in *complementary* ways, which is the instructive part. In the
  published cell the spike adds a lot of charge: removing it halves the EPSP (measured: 0.88) and the EPSP
  gets relatively longer (×1.7, as measured) but its rise gets *faster*, not slower. In the extended cell I
  raised the head K⁺ conductance until the spike's extra charge is cancelled, so amplitude is preserved
  and the rise slows (too much: ×2.9 vs ×1.24), but the lengthening is lost. Bywalez et al. reproduce all
  three effects at once in their own model with a delayed-rectifier K⁺ current recruited by the spike
  (their Fig. 5; parameters in a supplement I do not have). Neither cell here does. **A real gap.**
* "APV + TTX" leaves 18 % in the experiment and ~0 in the models: with no spike and no NMDARs the models
  have no remaining Ca²⁺ source in the head, whereas real spines evidently do (T-type at a lower threshold,
  stores, or incomplete block).

## What does the spike need? Neck resistance × synaptic conductance

Bywalez et al. report a lower bound of ~1 GΩ on R<sub>neck</sub> from a parameter scan. The scan is cheap to redo.
""")
nb.code(r"""
rn = np.array([0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0])          # GOhm
ga = np.array([250, 500, 1000, 2000, 4000])                          # pS
peak = np.zeros((len(ga), len(rn))); dff = np.zeros_like(peak)
for i, g in enumerate(ga):
    for j, R in enumerate(rn):
        c = gc.aghvami2019(); c.syn_gampa[0] = g
        c.comps[c.spines[0].neck].Ra = 4.9e3 * R / 1.733
        r = c.simulate(120, glu={0: 20.0}); peak[i, j] = r.v_head().max(); dff[i, j] = r.dff_head().max()
fig, axes = plt.subplots(1, 2, figsize=(10, 3.2))
for i, g in enumerate(ga):
    axes[0].plot(rn, peak[i], "o-", color=SEQ[i + 1], label=f"{g} pS")
    axes[1].plot(rn, dff[i], "o-", color=SEQ[i + 1])
axes[0].axhline(-30, color=C["grid"], lw=1); axes[0].set_ylabel("peak head Vm (mV)"); axes[0].legend(title="AMPAR conductance")
axes[1].set_ylabel("spine ΔF/F (%)")
for ax, ttl in zip(axes, ("Spike or no spike", "…and the Ca²⁺ it brings")):
    ax.set_xlabel("neck resistance (GΩ)"); ax.set_title(ttl)
plt.show()
""")
nb.md(r"""
The transition is sharp and is set, to first order, by the product **g<sub>AMPA</sub> · R<sub>neck</sub>**
(how close the head gets to the AMPAR reversal potential) — a conductance of 2 nS behind a 1 GΩ neck does
the same as 1 nS behind 2 GΩ. That is why the "> 1 GΩ" bound is conditional on the assumed synaptic
conductance, and why the authors could only bound it. **[Low]** as a number, **[Medium]** as a regime.

Notice also the right-hand panel below threshold: without a spike there is still substantial Ca²⁺ — the
NMDAR component. In this model the head is depolarised enough by the AMPAR current alone to relieve the Mg²⁺
block, exactly the experimental point 4 above ("NMDAR activation does not require active boosting").

## Things to chew on

1. If the spike is all-or-none and stereotyped, the spine reports "an input arrived", not "how big". What
   then carries graded information at this synapse — release probability on the MTC side, the NMDAR
   component, or nothing?
2. Observation 6 (CV rises in TTX) is offered as support for an all-or-none event. Work out what CV you
   expect from a binomial AMPAR/NMDAR opening process with and without a spike. Does the direction follow necessarily?
3. The model contains no stores (thapsigargin removed ~40 % of the synaptic signal in Egger et al., 2005,
   but only ~20 %, n.s., with uncaging in Bywalez et al., 2015). Which experiments above would change
   interpretation if CICR were amplifying the HVA-mediated influx?
4. The spike-triggered Ca²⁺ pulse is ~1 ms; the measured ΔF/F rises over tens of ms. What, in the model and in
   the dye, sets the measured rise time — and could imaging ever resolve the two components by kinetics alone?
""")
nb.save()
