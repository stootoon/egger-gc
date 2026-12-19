from nbgen import NB, SETUP

# =====================================================================================
nb = NB("06_many_spines_local_to_dendritic_to_global")
nb.md(r"""
# 6 · Many spines at once: from local, to dendritic, to global

**Question (Mueller & Egger, 2020).** One input fires a spike in one spine and nowhere else (notebook 2). How
many coincident inputs does it take to get a signal that reaches *other* spines — which is what lateral
inhibition needs? Two-photon holographic uncaging on 1–12 spines of one GC at once, somatic recording,
Ca²⁺ imaging in spines and dendritic shaft. Juvenile rat, room temperature.

**What they report**

| Event | Threshold (spines; cells with all three, n = 18) | Signature | Depends on |
|---|---|---|---|
| "Ca²⁺-spike" | 5.1 ± 1.4 | dendritic-shaft ΔF/F ≥ 8 %; **no** somatic electrical sign; space constant ~60 µm (regional) | T-type (partly), NMDAR; lower threshold if spines are clustered |
| Dendritic Na⁺ spike (D-spike) | 6.5 ± 2.7 | step in somatic O/I (1.03 → 1.77), in max dV/dt and rise time; spikelets in 7/18 cells; spine Ca²⁺ ×1.75 | Na<sub>v</sub>; supralinearity also needs NMDARs |
| Global AP | 8.9 ± 1.7 | full spike, latency 42 ± 40 ms; spine Ca²⁺ ×2 | — |

**Premises worth questioning before the details**

1. *"Ca²⁺-spike" is defined by an imaging threshold* (8 % = 1.5 × noise), not by a regenerative event. There
   is no electrical signature. Whether it is a spike at all is open. **[Medium]** for the observation,
   **[Low]** for the interpretation as a spike.
2. *The D-spike threshold is operationally the onset of supralinear O/I* — so the step in O/I at that
   threshold is partly its own selection criterion (the authors say so and do not test it).
3. *Global APs were obtained in only 34 of 111 cells* with ≤ 12 spines; "9 spines" is a biased lower limit.
4. *Uncaging replaces release.* All spines are hit within the same ms and with probability 1; real inputs
   have release probability ~0.5 and jitter.
5. Only **2 repetitions** per condition.

**The model.** The published one-spine cell cannot do this: its dendrite is so excitable that anything that
depolarises it fires the whole cell. `extended_gc` (see `MODEL.md`) has a higher membrane resistance
(R<sub>in</sub> ≈ 1 GΩ as measured), Na<sub>v</sub> in the branches confined to a short "hot zone", an excitable trunk and a
soma with a higher threshold. Those choices were tuned on *this* dataset, so agreement on thresholds is not
a test; the mechanism and the mismatches are the interesting part.
""")
nb.code(SETUP + r"""
from matplotlib.colors import LinearSegmentedColormap
seq = LinearSegmentedColormap.from_list("seq", SEQ)
sites = gc.clustered_sites(12)                       # 12 spines, 2 per 10 µm, on one branch
cell = gc.extended_gc(sites)
ns = list(range(1, 11))
rows = an.scan_spines(cell, ns, T=250, dend_probe="b0.5")

fig, axes = plt.subplots(1, 3, figsize=(12.5, 3.4))
for r_ in rows:
    res = r_["res"]; axes[0].plot(res.t - 20, res.v("soma"), color=seq(r_["n"] / 10), lw=1.5)
axes[0].set_xlim(-5, 120); axes[0].set_ylim(-82, -30); axes[0].set_xlabel("time (ms)"); axes[0].set_ylabel("soma Vm (mV)")
axes[0].set_title("1 → 10 spines together (spikes clipped)")
sub = [r_ for r_ in rows if r_["event"] != "AP"]; unit = rows[0]["amp"]
axes[1].plot(ns, [unit * n for n in ns], color=C["ink2"], lw=1.2, ls="--", label="arithmetic sum")
axes[1].plot([r_["n"] for r_ in sub], [r_["amp"] for r_ in sub], "o-", color=C["blue"], label="model, subthreshold")
for r_ in rows:
    if r_["event"] == "AP": axes[1].annotate("AP", (r_["n"], unit * r_["n"]), ha="center", va="bottom", fontsize=8, color=C["ink"])
axes[1].set_xlabel("spines activated"); axes[1].set_ylabel("somatic EPSP (mV)"); axes[1].set_title("Output vs input"); axes[1].legend()
axes[2].plot(ns, [r_["spine_dff"] for r_ in rows], "o-", color=C["orange"], label="spine head")
axes[2].plot(ns, [r_["dend_dff"] for r_ in rows], "o-", color=C["blue"], label="dendritic shaft")
axes[2].axhline(8, color=C["ink2"], lw=1, ls=":"); axes[2].text(1, 10, "8 %: 'Ca²⁺-spike' criterion", fontsize=8, color=C["ink2"])
axes[2].set_xlabel("spines activated"); axes[2].set_ylabel("peak ΔF/F (%)"); axes[2].set_title("Ca²⁺"); axes[2].legend()
plt.show()
def spike_times(res, thr=0.0, where="soma"):
    v = res.v(where); return res.t[1:][(v[1:] > thr) & (v[:-1] <= thr)] - 20
print(" n  event     amp(mV)  O/I   max dV/dt  spine dF/F  shaft dF/F  somatic spikes at (ms)")
for r_ in rows:
    st = ", ".join(f"{x:.0f}" for x in spike_times(r_["res"])) if r_["event"] == "AP" else "-"
    oi = f"{r_['oi']:5.2f}" if r_["event"] != "AP" else "    -"
    print(f"{r_['n']:2d}  {r_['event']:8s} {r_['amp']:7.1f} {oi} {r_['dvdt']:9.1f} {r_['spine_dff']:10.0f} {r_['dend_dff']:10.1f}    {st}")
""")
nb.md(r"""
**Reading it.** Up to 6 spines the model sums *sub*linearly (O/I falls to 0.7: each input reduces the driving
force for the others and recruits K<sup>+</sup> current). At 7 the EPSP turns regenerative (O/I back to ~1), and at 8
the cell fires — a doublet, the second spike riding the NMDAR tail (doublets or more at threshold in 11 of
34 cells in the data). The unitary EPSP (~2.4 mV) is at the upper end of the measured 1.4 ± 1.4 mV — and in
the data the *sublinear/linear* cells are exactly those with large unitary EPSPs (2.1 vs 1.1 mV; Mueller &
Egger, 2020), which is the behaviour here.

The first spike comes 9–36 ms after the input depending on spine number (measured: 42 ± 40 ms): the soma is
brought to threshold by the slow NMDAR-driven depolarisation, not by the fast EPSP peak.

Where does the spike start?
""")
nb.code(r"""
def anatomy(c, n, ax, title):
    r = c.simulate(120, glu={k: 20.0 for k in range(n)}); m = r.window(15, 90)
    for lab, tr, col in (("spine head", r.v_head(0), C["orange"]), ("branch (hot zone)", r.v("b0.5"), C["blue"]), ("sister branch", r.v("b1.5"), C["aqua"]),
                         ("trunk", r.v("trunk5"), C["violet"]), ("soma", r.v("soma"), C["ink"])):
        ax.plot(r.t[m] - 20, tr[m], color=col, label=lab, lw=1.6)
    ax.set_title(title); ax.set_xlabel("time (ms)"); return r
n_ap = next(r_["n"] for r_ in rows if r_["event"] == "AP")
fig, axes = plt.subplots(1, 3, figsize=(13, 3.4), sharey=True)
anatomy(cell, n_ap - 1, axes[0], f"{n_ap-1} spines: EPSP"); r = anatomy(cell, n_ap, axes[1], f"{n_ap} spines: global AP")
weak = gc.extended_gc(sites, gna_soma=0.05)          # same cell, less excitable soma
rw = an.scan_spines(weak, range(5, 11), T=250, dend_probe="b0.5")
n_d = next((r_["n"] for r_ in rw if r_["event"] == "D-spike"), None)
anatomy(weak, n_d, axes[2], f"weak soma, {n_d} spines: D-spike only"); axes[0].set_ylabel("Vm (mV)"); axes[0].legend(fontsize=7.5); plt.show()
print(f"global AP: hot zone crosses -20 mV at {spike_times(r, -20, 'b0.5')[0]:.1f} ms, soma at {spike_times(r, -20)[0]:.1f} ms after the input")
print("weak-soma cell:")
for r_ in rw: print(f"  n={r_['n']:2d} {r_['event']:8s} amp {r_['amp']:5.1f} mV  O/I {r_['amp'] / (r_['n'] * unit):.2f}  max dV/dt {r_['dvdt']:.1f} V/s")
""")
nb.md(r"""
**Reading it.**

* The spine heads spike from the first input on, but the dendrite does not follow: **spine spikes do not
  merge into a dendritic spike** just because there are many of them (the authors' inference from the
  10–20 ms D-spike latency; here it falls out of the 3.5 GΩ necks).
* When enough charge has accumulated, the branch's hot zone fires first (within ~4 ms) and the soma follows
  ~5 ms later: distal initiation, consistent with the low somatic AP threshold reported (−60 mV). The
  measured D-spike latency is longer (median 10, mean 21 ± 19 ms).
* With a less excitable soma (right) the dendritic spike stays in the dendrite: a **D-spike**, seen at the
  soma as a supralinear, faster-rising EPSP (O/I ≈ 1.7–1.8; measured 1.77 ± 0.54), and it does not invade
  sister branches at full amplitude. Whether a cell shows D-spike → AP in sequence (as 18 cells did) or
  goes straight to an AP is, in the model, a matter of how the soma's threshold compares with the
  dendrite's. That is a candidate explanation for the cell-to-cell variability — **[Low]**, untested.

## How far does each event reach?
""")
nb.code(r"""
def profile(c, n, inject=None):
    r = c.simulate(200, glu={k: 20.0 for k in range(n)}, inject=inject); out = {}
    for br in ("b0", "b1"):
        ix = [i for i, k in enumerate(c.comps) if k.region in ("soma", "dend") and k.branch in ("", "soma", "trunk", br)]
        out[br] = (np.array([c.comps[i].dist for i in ix]), r.V[:, ix].max(0), np.array([r.dff(i).max() for i in ix]))
    return out
cases = [("6 spines, EPSP", profile(weak, 6), C["aqua"]), (f"{n_d} spines, D-spike (weak soma)", profile(weak, n_d), C["blue"]), (f"{n_ap} spines, global AP", profile(cell, n_ap), C["orange"])]
fig, axes = plt.subplots(2, 2, figsize=(10.5, 5.6), sharex=True)
for lab, pr, col in cases:
    for j, br in enumerate(("b0", "b1")):
        x, v, f = pr[br]; axes[0, j].plot(x, v, color=col, label=lab); axes[1, j].plot(x, f, color=col)
x0 = [cell.comps[cell.i(s)].dist for s in sites[:n_ap]]
for a in axes[:, 0]: a.axvspan(min(x0) - 5, max(x0) + 5, color=C["grid"], alpha=0.6, lw=0)
axes[0, 0].set_title("soma → stimulated branch (grey: active spines)"); axes[0, 1].set_title("soma → sister branch")
axes[0, 0].set_ylabel("peak Vm (mV)"); axes[1, 0].set_ylabel("peak shaft ΔF/F (%)"); axes[0, 0].legend(fontsize=7.5)
for a in axes[1]: a.set_xlabel("distance from soma (µm)"); a.axhline(8, color=C["ink2"], lw=1, ls=":")
plt.show()
""")
nb.md(r"""
Three reach classes, as the paper proposes: **local** (spines only), **regional** (one branch) and
**global**. In the model the regional event is the D-spike; shaft Ca²⁺ below it stays under the 8 %
criterion.

## Pharmacology and spine arrangement — where the model disagrees with the data
""")
nb.code(r"""
ns2 = [4, 6, 7, 8, 9, 10, 12]
conds = {"control": weak, "TTX": weak.block("TTX"), "APV": weak.block("APV"), "mibefradil": weak.block("mibefradil"),
         "spread over 4 branches": gc.extended_gc(gc.distributed_sites(12), gna_soma=0.05)}
fig, axes = plt.subplots(1, 2, figsize=(10.5, 3.4)); table = {}
for (lab, c), col in zip(conds.items(), (C["ink"], C["blue"], C["orange"], C["aqua"], C["violet"])):
    rr = an.scan_spines(c, ns2, T=250, dend_probe="b0.5"); table[lab] = rr
    a = np.array([q["amp"] if q["event"] != "AP" else np.nan for q in rr])
    axes[0].plot(ns2, a, "o-", ms=4, color=col, label=lab); axes[1].plot(ns2, [q["dend_dff"] for q in rr], "o-", ms=4, color=col)
axes[0].set_xlabel("spines"); axes[0].set_ylabel("somatic EPSP (mV)"); axes[0].set_title("Weak-soma cell (APs omitted)"); axes[0].legend(fontsize=7.5)
axes[1].axhline(8, color=C["ink2"], lw=1, ls=":"); axes[1].set_xlabel("spines"); axes[1].set_ylabel("shaft ΔF/F (%)"); axes[1].set_title("Dendritic Ca²⁺"); plt.show()
print(f"{'':24s}" + "".join(f"{n:>9d}" for n in ns2))
for lab, rr in table.items(): print(f"{lab:24s}" + "".join(f"{q['event']:>9s}" for q in rr))
i6, i8 = ns2.index(6), ns2.index(8); c6, c8 = table["control"][i6], table["control"][i8]
for lab in ("TTX", "APV", "mibefradil"):
    q, q8 = table[lab][i6], table[lab][i8]
    print(f"{lab:11s} 6 spines (all subthreshold): EPSP x{q['amp']/c6['amp']:.2f}, half-duration {q['half']:.0f} vs {c6['half']:.0f} ms, spine dF/F x{q['spine_dff']/c6['spine_dff']:.2f} | 8 spines: EPSP x{q8['amp']/c8['amp']:.2f}, shaft dF/F x{q8['dend_dff']/c8['dend_dff']:.2f}")
""")
nb.md(r"""
| Observation (Mueller & Egger, 2020) | Model | Verdict |
|---|---|---|
| TTX: the step in dV/dt and rise time at D-spike threshold disappears; amplitudes unchanged | TTX removes the D-spike and the AP; but subthreshold EPSPs are ~30 % *larger* (no spine spike → no K<sup>+</sup> recruitment in the head) | agrees on the spike; amplitude **mismatch** |
| **APV: supralinearity abolished**, EPSP shortened (τ<sub>1/2</sub> 90 → 37 ms at 8 spines), shaft ΔF/F to 0.14–0.25, spine ΔF/F to 0.25 | APV shortens the EPSP (half-duration 84 → 20 ms at 6 spines) and cuts spine Ca²⁺ to 0.3–0.4, but **the D-spike fires at the same spine number**, only ~15 % smaller | **mismatch**: in the model NMDARs are not needed for the D-spike; in the data they seem to be |
| Mibefradil: little electrical effect; Ca²⁺ to 0.74 | no electrical effect; Ca²⁺ reduced (more than measured) | roughly agrees |
| "Ca²⁺-spike" at ~5 spines, before any electrical change | shaft ΔF/F reaches 8 % only together with the D-spike | **mismatch** |
| Clustering lowers only the Ca²⁺-spike threshold; D-spike and AP thresholds do not depend on arrangement | spreading the spines over four branches prevents the D-spike altogether (up to 12 spines) | **mismatch** |
| Latencies: D-spike median 10 ms (mean 21 ± 19); AP 42 ± 40 ms | D-spike ~4 ms; AP 9–36 ms | AP ok; D-spike on the fast side |

The mismatches point the same way: in the real cell something *slow and NMDAR-dependent*
does more of the work than fast Na<sub>v</sub> does in my model. The D-spike latency (median 10, mean 21 ms),
the ~10 ms increase in rise time, and the loss of supralinearity in APV all fit an **NMDA-spike-like**
plateau that then triggers Na<sub>v</sub>, rather than a Na<sub>v</sub> spike helped a little by NMDARs. The independence from
spine arrangement fits a compact tree in which slow charge is shared across branches — the passive
analysis of notebook 1 says exactly that for anything slower than ~10 ms. I have left this unfixed
deliberately; it seems the most instructive place to change the model.

### What could the "Ca²⁺-spike" be? One hypothesis
The indicator is mobile. Ca²⁺-bound dye leaving active spine heads will raise shaft fluorescence without
any Ca²⁺ channel opening in the shaft. The paper argues against plain diffusion (signals several µm from the
nearest spine; mibefradil- and Cd²⁺-sensitive). The model lets us size the effect.
""")
nb.code(r"""
fig, ax = plt.subplots(figsize=(5.4, 3.3)); ns3 = [2, 4, 5, 6, 7]
for lab, dbuf, col in (("dye mobility as published (0.015 µm²/ms)", 0.015, C["blue"]), ("fast dye (0.1 µm²/ms)", 0.1, C["orange"])):
    c = weak.copy(); c.dbuf = dbuf
    ax.plot(ns3, [c.simulate(400, glu={k: 20.0 for k in range(n)}).dff("b0.5").max() for n in ns3], "o-", color=col, label=lab)
    cm = c.block("mibefradil"); ax.plot(ns3, [cm.simulate(400, glu={k: 20.0 for k in range(n)}).dff("b0.5").max() for n in ns3], "o--", mfc="white", color=col, label="   + mibefradil")
ax.axhline(8, color=C["ink2"], lw=1, ls=":"); ax.set_xlabel("spines (all subthreshold)"); ax.set_ylabel("shaft ΔF/F (%)"); ax.legend(fontsize=7.5)
ax.set_title("Shaft signal without a shaft spike"); plt.show()
""")
nb.md(r"""
With the published (slow) dye mobility the shaft stays dark; with a free-diffusion value for a small dye
(~0.1 µm²/ms; general consensus for small molecules in cytoplasm, no specific citation) the subthreshold
shaft signal approaches the 8 % criterion at 6–7 spines. So dye spill-over plus graded T-type entry *could*
account for part of a "Ca²⁺-spike" with no electrical signature, a clustering dependence (more heads feeding
one stretch of shaft), and a partial mibefradil sensitivity. It does not explain a signal 60 µm away.
**[Speculative]** — an alternative to hold against the paper's interpretation, not a result.

## Things to chew on

1. What experiment separates "regenerative Ca²⁺ spike" from "graded T-type entry + dye spill-over"? Think
   about what each predicts for the *shape* of shaft ΔF/F versus spine number, and for a low-affinity dye.
2. If the D-spike is really an NMDA-plateau that recruits Na<sub>v</sub>, what does that do to the *timing* of GC
   output relative to the sniff/gamma cycle? And what does it predict when inputs arrive spread over
   20 ms rather than within 1 ms?
3. Only ~9 coincident inputs out of ~200 spines fire the cell, in a slice at room temperature with
   uncaging. With release probability ~0.5 per MTC input, how many co-active mitral cells is that, and how
   does it square with sparse GC firing in vivo? What is missing — inhibition onto GCs, a more negative
   resting potential, spine-level failures?
4. The model needs a "hot zone" to have a dendritic spike without also losing the cell to one. Is there
   anatomical evidence for or against Na<sub>v</sub> clustering in GC dendrites? (Nunes & Kuner, 2018, knocked down
   Na<sub>v</sub>1.2 in GCs and lost recurrent inhibition; that speaks to necessity, not to distribution.)
5. A regional spike gives *branch-specific* lateral inhibition. How many independent output units does a
   GC then have — one, a few (branches), or ~200 (spines) — and how would you tell from mitral-cell data?
""")
nb.save()

# =====================================================================================
nb = NB("07_slow_signals_nmda_plateaus_and_the_missing_lts")
nb.md(r"""
# 7 · Slow signals: NMDARs, the TRPC plateau, and the low-threshold spike

Fast events have dominated so far. But GC output is famously **slow**: recurrent inhibition of mitral cells
lasts hundreds of ms and is asynchronous. Three slow processes on the GC side:

| Process | Finding | Source |
|---|---|---|
| **NMDAR current** | Carries ~half of the single-spine Ca²⁺ signal at rest potential and normal Mg²⁺ (APV leaves 0.35–0.51); needs the local depolarisation of the spine | Egger et al. 2005; Bywalez et al. 2015 |
| **Long-lasting depolarisation (LLD)** | After a *synaptically* evoked AP the cell sits at −44 mV for 222 ± 257 ms (vs 40 ± 20 ms after a current-evoked AP); Ca²⁺ ×1.37 and slower; APV cuts duration to 36 %, flufenamic acid to 63 %, intracellular BAPTA abolishes | Egger 2008 |
| …its molecular identity | Absent in TRPC1/4 double-knockout mice and in GC-specific NMDAR (NR1) knockouts; recurrent inhibition t<sub>1/2</sub> falls 280 → 70 ms | Stroh et al. 2012 |
| **Low-threshold spike (LTS)** | TTX-insensitive, all-or-none, *always global* Ca²⁺ signal with EPSP 23 → 34 mV; Ni²⁺/mibefradil-sensitive | Egger et al. 2005 |
| **Slow spine signals** | With a low-affinity dye, spine Ca²⁺ after one input decays with t<sub>1/2</sub> ≈ 450 ms (vs ~100 ms after a bAP); spine Na⁺ rises by ~10 mM | Ona Jodar et al. 2020 |

**Basic logic of the LLD** (the authors' proposal, **[Medium]**): NMDAR Ca²⁺ at active spines + the global
spike → a Ca²⁺-activated non-selective cation current (I<sub>CAN</sub>, TRPC1/4) → plateau → more NMDAR and T-type
Ca²⁺ → prolonged release. It is a positive-feedback loop gated by *coincidence of local input and global
spike*. Caveats: flufenamic acid is a dirty drug; the knockouts are constitutive (TRPC) or viral (NR1) in
mouse, the physiology is rat; the pathway from NMDAR to TRPC is not identified.

## The NMDAR in the spine: slow charge after a fast spike
""")
nb.code(SETUP + r"""
cell = gc.extended_gc(gc.clustered_sites(12)); sp = cell.spines[0]
def ca_sources(c):
    r = c.simulate(300, glu={0: 20.0})
    cur = {"NMDAR": -r.icanmda[:, sp.syn], "HVA": -r.ican[:, sp.head], "T-type": -r.icat[:, sp.head]}
    return r, {k: np.clip(v, 0, None) * 1e3 for k, v in cur.items()}
r, cur = ca_sources(cell); rT, curT = ca_sources(cell.block("TTX"))
fig, axes = plt.subplots(1, 3, figsize=(12.5, 3.2))
m = r.window(18, 60); axes[0].plot(r.t[m] - 20, r.v_head()[m], color=C["orange"], label="control"); axes[0].plot(r.t[m] - 20, rT.v_head()[m], color=C["blue"], label="TTX")
axes[0].set_ylabel("head Vm (mV)"); axes[0].set_title("Spine head"); axes[0].legend()
for (k, v), col in zip(cur.items(), (C["blue"], C["orange"], C["aqua"])):
    axes[1].plot(r.t[m] - 20, v[m], color=col, label=k); axes[2].plot(r.t - 20, np.cumsum(v) * (r.t[1] - r.t[0]), color=col, label=k)
axes[1].set_ylabel("Ca²⁺ current into head (pA)"); axes[1].set_title("Three Ca²⁺ sources"); axes[1].legend()
axes[2].set_xlim(-5, 250); axes[2].set_ylabel("cumulative Ca²⁺ charge (fC)"); axes[2].set_title("…and when their Ca²⁺ arrives")
for a in axes: a.set_xlabel("time (ms)")
plt.show()
q = {k: np.trapezoid(v, r.t) for k, v in cur.items()}; qT = {k: np.trapezoid(v, rT.t) for k, v in curT.items()}; tot = sum(q.values())
print("share of Ca charge, control: " + ", ".join(f"{k} {v/tot:.0%}" for k, v in q.items()))
print(f"NMDAR Ca charge in TTX: {qT['NMDAR']/q['NMDAR']:.2f} of control;  after the first 10 ms, NMDARs carry {np.trapezoid(cur['NMDAR'][r.t>30], r.t[r.t>30]) / sum(np.trapezoid(v[r.t>30], r.t[r.t>30]) for v in cur.values()):.0%} of the Ca entry")
""")
nb.md(r"""
The spike gives a brief, large HVA/T-type current. The NMDAR current is small at any instant but lasts
~100 ms, so it dominates the charge and is the only source after the first few ms. Two consequences:

* A *time window* opens at each activated spine, tens of ms long, during which that spine is "tagged".
  That is the substrate both for the supralinear side of the coincidence curve (notebook 5) and for the
  on-demand release idea (notebook 8).
* In the model the spine spike is **not** needed to unblock the NMDAR: the passive EPSP in a 3.5 GΩ-neck
  spine already takes the head to about −35 mV and holds it there longer, so NMDAR Ca²⁺ charge in TTX is, if
  anything, slightly larger (×1.1). TTX reduces spine Ca²⁺ by removing the HVA/T-type part. Bywalez et al.
  (2015) reached the same conclusion from occlusion experiments (TTX has no further effect after
  conotoxin).

## The plateau after a synaptic spike
The model has a TRPC-like conductance at the base of each spine, opened by Ca²⁺ in that spine's head
(Hill n = 4, K = 180 nM, τ<sub>on</sub> 50 ms, τ<sub>off</sub> 200 ms, 30 pS per spine). **None of these numbers is measured**;
they are the simplest thing that expresses "needs local NMDAR Ca²⁺ *and* the global spike".
""")
nb.code(r"""
c = gc.extended_gc(gc.clustered_sites(12)); c.add_trpc_at_spines(0.03)
G10 = {k: 20.0 for k in range(10)}
runs = [("AP by current (sAP)", c, dict(inject=[("soma", 20, 22, 0.6)]), C["ink2"]),
        ("6 spines, no spike", c, dict(glu={k: 20.0 for k in range(6)}), C["aqua"]),
        ("10 spines → synaptic AP", c, dict(glu=G10), C["orange"]),
        ("  same, APV (+ current to fire)", c.block("APV"), dict(glu=G10, inject=[("soma", 55, 57, 0.6)]), C["blue"]),
        ("  same, no TRPC", c.block("TRPC"), dict(glu=G10), C["violet"])]
fig, axes = plt.subplots(1, 2, figsize=(11.5, 3.4)); print(f"{'':34s} spikes  plateau (mV above rest)  half-duration (ms)   branch dF/F (%)   its t1/2 (ms)")
for lab, cc, kw, col in runs:
    r = cc.simulate(1500, rec_dt=0.2, **kw); a = an.after_depolarisation(r); f = r.dff("b1.5"); ip = f.argmax()
    below = np.where(f[ip:] < f[ip] / 2)[0]; th = r.t[ip + below[0]] - r.t[ip] if len(below) else np.nan
    axes[0].plot(r.t - 20, r.v("soma"), color=col, label=lab.strip(), lw=1.5); axes[1].plot(r.t - 20, f, color=col, lw=1.5)
    print(f"{lab:34s} {a['n_spikes']:4d} {a['level']:14.0f} {a['half']:22.0f} {f.max():17.0f} {th:14.0f}")
axes[0].set_ylim(-82, -20); axes[0].set_xlim(-30, 900); axes[0].set_ylabel("soma Vm (mV), spikes clipped"); axes[0].legend(fontsize=7.5); axes[0].set_title("After-depolarisation")
axes[1].set_xlim(-30, 1400); axes[1].set_ylabel("ΔF/F in an unstimulated branch (%)"); axes[1].set_title("Global Ca²⁺")
for a in axes: a.set_xlabel("time (ms)")
plt.show()
""")
nb.md(r"""
| | Model | Data (Egger 2008; Stroh et al. 2012) | |
|---|---|---|---|
| After-depolarisation half-duration, current-evoked AP | 30 ms | 40 ± 20 ms | ok |
| …synaptically evoked AP | ~600 ms | 222 ± 257 ms (28–1400) | within range |
| Subthreshold input | no plateau | LLD requires the spike | ok |
| APV | collapses to the sAP value (39 ms) | duration to 36 ± 10 % | ok (too complete) |
| No TRPC | ~110 ms | absent in TRPC1/4 DKO | ok |
| Global Ca²⁺ amplitude, synaptic AP ÷ current AP | 1.55 | 1.37 ± 0.50 | ok |
| …its decay | **not slower** | ×1.39 slower | **mismatch** |
| Plateau level | **~10 mV above rest** | −44 mV, i.e. 25–35 mV above rest | **mismatch** |

The loop reproduces the *pattern* (which events have a plateau, and what abolishes it) but not its size: the
model plateau is a low, long shoulder, the measured one sits near spike threshold. Raising the conductance
to get there makes the model fire repetitively. And with four free parameters this is a **consistency
check, not evidence**. **[Low]** What the exercise does
show: with ~1 GΩ input resistance, **30 pS per active spine** is enough. A few dozen open channels in the
whole cell shift it by ~10 mV for half a second. The real cell must sit close to the edge of a runaway
(the reported LLD duration ranges 50-fold) and must have something that holds the plateau just below
firing — a candidate role for the K<sup>+</sup> currents or for recurrent inhibition onto GCs, neither constrained here.

## The low-threshold spike: a gap in the model
""")
nb.code(r"""
ns = [4, 8, 12, 16, 20, 24, 28]; fig, axes = plt.subplots(1, 2, figsize=(10, 3.2))
for lab, kw, col in (("extended cell, TTX", {}, C["blue"]), ("5× T-type, inactivation −15 mV, TTX", dict(gcat=1.5e-3, sh_cat=-15.0), C["orange"])):
    c = gc.extended_gc(gc.distributed_sites(28), **kw).block("TTX"); amp, far = [], []
    for n in ns:
        r = c.simulate(300, glu={k: 20.0 for k in range(n)}); amp.append(r.v("soma").max() - r.v("soma")[0]); far.append(r.dff("trunk5").max())
    axes[0].plot(ns, amp, "o-", color=col, label=lab); axes[1].plot(ns, far, "o-", color=col)
axes[0].axhspan(23, 34, color=C["grid"], alpha=0.6, lw=0); axes[0].text(4, 35, "data: 23 mV without → 34 mV with LTS", fontsize=8, color=C["ink2"])
axes[0].set_ylabel("EPSP at soma (mV)"); axes[1].set_ylabel("ΔF/F in the trunk (%)"); axes[0].legend(fontsize=7.5)
for a in axes: a.set_xlabel("spines activated (spread over all branches)")
plt.show()
""")
nb.md(r"""
Egger et al. (2005) describe an **all-or-none** jump, trial to trial at fixed stimulus, to a global Ca²⁺ signal
of ~22 % ΔF/F with an EPSP of ~34 mV, in TTX-insensitive fashion. In the model the T-type Ca²⁺ signal is
**graded** with input for every parameter set I tried. I do not have a regenerative LTS. I chose to show that
rather than tune one in, because the reason is informative:

* A T-type spike needs the T conductance to beat the leak and K<sup>+</sup> conductances in the window between
  T activation (~−60 mV) and inactivation. With the published kinetics (activation fast, inactivation
  tens of ms) and a density compatible with the measured AP Ca²⁺ signal (notebook 4), the window current
  is too small against the A-type K<sup>+</sup> current, which activates in the same range.
* In the data the LTS rides on EPSPs of 23 mV — far larger than anything in the uncaging experiments —
  with NMDARs prolonging the depolarisation (APV reduces the LTS signal). So the real event may be a
  **joint NMDAR–T-type** regenerative process, again pointing at the NMDAR as the missing nonlinearity
  (as in notebook 6).

A second tension lies in the literature itself: Egger et al. (2005) say the LTS was *never* regional;
Mueller & Egger (2020) describe a *regional* T-type-dependent "Ca²⁺-spike". Glomerular stimulation recruits
inputs all over the tree; uncaging recruits one branch. They may be the same mechanism under different
input geometries — or not the same thing. **I do not have sufficient data to answer this reliably.**

## Things to chew on

1. The plateau needs both the spine's NMDAR Ca²⁺ and the global spike. So does the proposed release rule
   (notebook 8). Are these two read-outs of one coincidence detector, or two detectors with different
   time windows? What would dissociate them?
2. In vivo, GC up-states and odour responses last hundreds of ms. If a GC is already depolarised to
   −60 mV, T-type channels are inactivated (notebook 4) and NMDARs are partly unblocked. Which of the
   slow mechanisms survive, and does the "LLD" still mean anything?
3. Ona Jodar et al. (2020) find ~10 mM Na⁺ in the spine after one input and propose a local plateau. Is
   that compatible with a 30-pS-per-spine conductance? Order of magnitude: head volume ~0.5 fl.
4. Positive feedback with a 50-fold spread in duration: is the GC meant to be bistable? What would a
   bistable inhibitory interneuron buy the bulb?
5. Which single model change would produce *both* an APV-sensitive D-spike and an all-or-none LTS?
""")
nb.save()

# =====================================================================================
nb = NB("08_output_gaba_release_and_lateral_inhibition")
nb.md(r"""
# 8 · Output: GABA release, and what it means for lateral inhibition

Everything so far was about the GC's *input* side. The spine is also the output. Until 2020 no one had
measured release from a single reciprocal spine.

**Lage-Rupprecht et al. (2020).** Uncage glutamate on one GC spine; record the IPSC in the mitral cell.

| Finding | Number |
|---|---|
| Responsive mitral cells | 44 of 166 (~30 %) |
| Release probability per stimulation | 0.34 ± 0.11 (authors: an upper limit) |
| Unitary IPSC | 12 ± 8 pA at +10 mV (the caged compound itself blocks ~half the GABA<sub>A</sub> current) |
| Latency | fastest < 2 ms; one group < 10 ms, another ~30 ms; asynchronous events to ~500 ms |
| TTX | to 0.17 ± 0.34 of control |
| ω-conotoxin MVIIC (N/P/Q-type) | to 0.08 ± 0.14 |
| **APV** | to **0.22 ± 0.21** — although the spine spike and HVA channels are intact |
| EM | NMDAR subunits *inside* the GABAergic active zone; the two specialisations of a spine contiguous in 44 %, < 100 nm apart in a further 36 % |

**The inference chain** (each link is a premise a journal club will probe):

1. Release needs the spine spike and HVA channels — the spine as a *mini-neuron*. **[Medium–High]**
2. Release *also* needs NMDARs, and NMDARs sit at the release site → "presynaptic" NMDARs cooperate with
   HVA Ca²⁺. **[Medium]** — APV also shortens the local depolarisation and reduces postsynaptic Ca²⁺
   (their own controls: spine ΔF/F in APV 0.27–0.40 of control), so pre- vs postsynaptic action is argued
   from the anatomy, not isolated.
3. Therefore a spine that has not just received glutamate **cannot release**, even if a global AP invades
   it. **[Low]** — this is an extrapolation. The experiment "AP alone, measure release at an identified
   spine" has not been done (Egger & Kuner, 2021, acknowledge that only recurrent inhibition was assessed).
4. Therefore GC-mediated **lateral inhibition is "on demand"**: it only reaches mitral cells that are
   themselves active (Egger & Kuner, 2021). **[Speculative]** as stated, though it explains several awkward
   facts: no functional GC→MC pairs ever recorded; little effect of GC silencing on lateral inhibition in
   vivo (Fukunaga et al., 2014, as cited there); activity-dependent lateral inhibition (Arevian et al.,
   2008, as cited there). Against it: stimulating the GC layer does inhibit mitral cells (Egger et al., 2003).

## A minimal release rule
`gcmodel/release.py`: one Ca²⁺ sensor sees HVA Ca²⁺ and (weighted by ρ) NMDAR Ca²⁺; release probability
= 1 − exp(−k ∫ (I<sub>HVA</sub> + ρ·I<sub>NMDA,Ca</sub>)⁴ dt). The fourth power is the textbook cooperativity of release
(general consensus; no specific citation used). Two free numbers: *k* set by P = 0.34 in control, ρ set by
the APV result. TTX, conotoxin and mibefradil are then predictions.
""")
nb.code(SETUP + r"""
DATA = {"TTX": (0.17, 0.34), "CTX": (0.08, 0.14), "APV": (0.22, 0.21)}
def release_pharm(cell):
    ctl = cell.simulate(200, glu={0: 20.0}); apv = cell.block("APV").simulate(200, glu={0: 20.0})
    rho, k = release.fit_rho(ctl, apv); out = {"control": 0.34}
    for d in ("APV", "TTX", "CTX", "mibefradil"):
        out[d] = release.p_release(cell.block(d).simulate(200, glu={0: 20.0}), k, rho)
    return rho, k, out, ctl
ext = gc.extended_gc(gc.clustered_sites(2)); rho, k, P, ctl = release_pharm(ext); rho_p, k_p, Pp, _ = release_pharm(gc.aghvami2019())
fig, ax = plt.subplots(figsize=(6, 3.2)); drugs = ["TTX", "CTX", "APV", "mibefradil"]; x = np.arange(4)
ax.errorbar(x[:3] - 0.15, [DATA[d][0] for d in drugs[:3]], yerr=[DATA[d][1] for d in drugs[:3]], fmt="s", color=C["ink"], capsize=3, label="data (IPSC amplitude, mean ± SD)")
ax.plot(x, [P[d] / 0.34 for d in drugs], "o", color=C["orange"], ms=8, label="extended cell"); ax.plot(x + 0.15, [Pp[d] / 0.34 for d in drugs], "o", color=C["blue"], ms=8, label="published cell")
ax.set_xticks(x, ["TTX", "conotoxin", "APV\n(fitted)", "mibefradil"]); ax.set_ylabel("release, fraction of control"); ax.set_ylim(-0.25, 1.15); ax.axhline(0, color=C["grid"], lw=1)
ax.legend(fontsize=7.5); ax.set_title("Release pharmacology"); plt.show()
print(f"rho = {rho:.2f} (extended), {rho_p:.2f} (published).  " + "  ".join(f"{d}: {P[d]/0.34:.2f}" for d in drugs))
sp = ext.spines[0]; hva = -ctl.ican[:, sp.head] * 1e3; nm = -ctl.icanmda[:, sp.syn] * 1e3
print(f"peak Ca currents at the site: HVA {hva.max():.2f} pA, NMDAR {nm.max():.3f} pA  -> rho*NMDA/HVA at their peaks = {rho*nm.max()/hva.max():.2f}")
""")
nb.md(r"""
**Reading it.** With ρ fitted on APV alone, the rule predicts the TTX and conotoxin results within their
(large) error bars, and predicts no effect of T-type block (not tested experimentally as far as I can
find — a prediction to check). So "one steep sensor seeing both sources" is *sufficient* for the
pharmacology. **[Low]**: three data points, two fitted numbers, and the data are IPSC amplitudes while the
model gives probabilities.

Look at what ρ ≈ 2 means: a pA of NMDAR Ca²⁺ current counts about twice as much as a pA of HVA Ca²⁺ current. The
NMDAR Ca²⁺ current is tiny, so to matter at all it must be *closer* to the sensor than the HVA channels are.
That is what the immunogold result says, reached from the physiology side.

## Does a global AP release GABA from a spine that got no glutamate?
This is the crux of "on-demand" lateral inhibition. The rule gives an answer, but note that it was fitted
only to conditions *with* glutamate.
""")
nb.code(r"""
def P_of(**kw): return release.p_release(ext.simulate(250, **kw), k, rho)
ap = lambda t: [("soma", t, t + 2, 0.6)]
cases = {"input alone": dict(glu={0: 50.0}), "global AP alone": dict(inject=ap(50.0)), "3 APs at 100 Hz, alone": dict(inject=ap(50.0) + ap(60.0) + ap(70.0)),
         "input, AP 10 ms later": dict(glu={0: 50.0}, inject=ap(60.0)), "input, AP 40 ms later": dict(glu={0: 50.0}, inject=ap(90.0)), "AP, input 10 ms later": dict(glu={0: 60.0}, inject=ap(50.0))}
Pc = {lab: P_of(**kw) for lab, kw in cases.items()}
for lab, p in Pc.items(): print(f"{lab:26s} P = {p:.2f}")
dts = np.array([-60, -40, -20, -10, -5, -2, 0, 2, 5, 10, 20, 40, 60, 100], float); Pd = []
for dt in dts:
    tg, ta = (50.0, 50.0 + dt) if dt >= 0 else (50.0 - dt, 50.0); Pd.append(P_of(glu={0: tg}, inject=ap(ta)))
fig, ax = plt.subplots(figsize=(5.6, 3.2))
ax.axhline(Pc["input alone"], color=C["ink2"], lw=1.2, ls="--"); ax.text(100, Pc["input alone"] - 0.07, "input alone", fontsize=8, color=C["ink2"], ha="right")
ax.axhline(Pc["global AP alone"], color=C["ink2"], lw=1.2, ls=":"); ax.text(100, Pc["global AP alone"] - 0.07, "AP alone", fontsize=8, color=C["ink2"], ha="right")
ax.plot(dts, Pd, "o-", color=C["orange"]); ax.set_xlabel("Δt: AP after input (ms)"); ax.set_ylabel("release probability (model)"); ax.set_ylim(0, 1.02)
ax.set_title("Release when a global AP meets a tagged spine"); plt.show()
""")
nb.md(r"""
**Reading it — with care.**

* The rule says a spike invading a naive spine releases with P ≈ 0.12 — about a third of the unitary
  input's 0.34 — and a three-spike burst with 0.26: in the model the backpropagating AP opens the same HVA
  channels as the spine spike does. So the **rule as fitted does not give "no release without glutamate"**;
  it gives *less* release. To get the strong conclusion one needs a stronger requirement than a shared
  4th-power sensor — e.g. NMDAR Ca²⁺ strictly necessary (a multiplicative AND), or HVA channels too far
  from the sensor to work alone.
* The pharmacology cannot tell these apart: under TTX and conotoxin NMDARs still work and release is nearly
  gone, which shows HVA Ca²⁺ is *necessary*; under APV release is down to 0.22, not 0 — so NMDAR Ca²⁺ is
  **not strictly necessary**, and APV also weakens the spine's depolarisation. A residual 22 % with HVA
  alone, from a low-probability synapse, summed over ~200 spines per GC and many GCs, is not obviously
  negligible lateral inhibition.
* What the model does support robustly: an AP arriving **10–60 ms after** an input finds the NMDAR still
  conducting and the Mg²⁺ block relieved, and release probability rises steeply (to ~1 here; the absolute
  value is not to be trusted, the direction is). Conversely an AP 2–5 ms *before* the input makes the spine
  refractory and release falls below that of the input alone — the well of notebook 5, amplified by the
  fourth power. Activity-dependent
  *boosting* of release at tagged spines follows from the biophysics already measured. Activity-dependent
  *gating* (zero without the tag) is the stronger claim and is not yet shown. **[Medium]** vs **[Speculative]**.

## Scale: what one mitral cell gets back
Numbers assembled by Aghvami, Kubota & Egger (2022); most are literature-derived estimates.
""")
nb.code(r"""
n_syn_MC, pr_glu, pr_gaba, g_unit, n_spines_GC = 10_000, 0.5, 0.3, 200e-12, 200
p_rec = pr_glu * pr_gaba; drive = 20e-3                      # V; Vm -60, E_Cl -80 mV
print(f"reciprocal synapses on one mitral cell          ~{n_syn_MC:,}")
print(f"P(recurrent release | one mitral AP)            {pr_glu} x {pr_gaba} = {p_rec:.2f}")
print(f"spines releasing after one mitral-cell AP       ~{n_syn_MC * p_rec:,.0f}")
print(f"unitary conductance / current at -60 mV         {g_unit*1e12:.0f} pS / {g_unit*drive*1e12:.1f} pA")
print(f"summed peak conductance if synchronous          {n_syn_MC * p_rec * g_unit * 1e9:.0f} nS  (it is not: latencies spread over 2-500 ms)")
print(f"mitral cells one GC touches (1 contact each)    up to ~{n_spines_GC}")
print(f"inputs needed for a global GC spike (notebook 6) ~9 coincident, i.e. ~{9/pr_glu:.0f} co-active partner mitral cells of {n_spines_GC} (~{9/pr_glu/n_spines_GC:.0%})")
""")
nb.md(r"""
Recurrent inhibition is a population effect (~1500 small, distributed, asynchronous contacts per spike),
each contact worth a few pA. For *lateral* inhibition via a global GC spike, a GC needs on the order of
10 % of its partner mitral cells to fire within a few ms — at room temperature, in a slice, with every
caveat of notebook 6. Aghvami et al. (2022) conclude that GC-mediated lateral inhibition is unlikely to
move somatic spike timing much and that the recurrent route dominates; EPL interneurons and glomerular
circuits are the candidates for broad lateral inhibition. **[Medium]**; the authors themselves say the
numbers "should certainly not be taken as precise predictions" (synapse density from 2 mitral cells).

## Things I left out
* **Cell-type-specific knockouts in vivo** (Abraham et al., 2010): deleting GluA2 in GCs (more Ca²⁺ entry,
  more inhibition) speeds discrimination of similar odour mixtures by about 50 ms; deleting GluN1 slows it by about 60 ms. A behavioural
  read-out of exactly the Ca²⁺ sources modelled here — but the manipulation affects all GC inputs.
* **Plasticity** at the mitral→GC synapse (Chatterjee et al., 2016): NMDAR-dependent LTP/LTD with
  theta-burst input, without somatic spiking — the local signals of notebook 2 are enough.
* **Na<sub>v</sub> subtype** (Nunes & Kuner, 2018, cited throughout by the Egger lab): knocking down Na<sub>v</sub>1.2 in GCs
  reduces recurrent inhibition and impairs discrimination.
* Temperature, age and species: nearly everything here is juvenile rat at ~21 °C with 100 µM OGB-1.

## Things to chew on

1. Write down the three candidate release rules — (a) shared steep sensor (this notebook), (b) strict AND of
   NMDAR and HVA Ca²⁺, (c) HVA only, with NMDARs acting through depolarisation. Which existing result,
   if any, excludes each? What is the cheapest experiment that splits (a) from (b)?
2. If release is boosted, not gated, by the tag, lateral inhibition has a *baseline* plus an
   activity-dependent part. In a rate model that is a weight matrix W<sub>ij</sub> = w₀ + w₁·f(r<sub>j</sub>). What does the
   second term do to decorrelation or normalisation that a fixed W cannot?
3. With ~200 output sites each with its own 100 ms tag, a GC that fires computes something like
   Σ<sub>j</sub> tag<sub>j</sub> onto each mitral cell j — inhibition proportional to the *recipient's* own recent activity,
   gated by the *population's*. Is that recognisable as a known operation (divisive normalisation? a
   gradient step?) in your own models of the bulb?
4. The numbers say ~10 % of a GC's partners must be co-active within ms to fire it. Odour-evoked mitral
   activity is sparse and phase-locked to the sniff. Is the GC global spike then a rare event, and is the
   *regional* D-spike the workhorse?
5. Across the eight notebooks, the same molecule keeps turning up where the model fails: the NMDAR
   (D-spike supralinearity, LTS, plateau, release). If you could have one measurement to constrain all
   four at once, what would it be?
""")
nb.save()
