from nbgen import NB, SETUP

# =====================================================================================
nb = NB("03_calcium_handling_and_what_the_dye_does")
nb.md(r"""
# 3 · Calcium handling, and what the indicator does to it

**Why this comes early.** Every later claim rests on ΔF/F of OGB-1 at 100 µM. That dye is a Ca²⁺ buffer about
three times stronger than the cell's own. It slows and shrinks the very signal it reports. Egger & Stroh
(2009) quantified this, and the result changes how the other papers should be read.

**The single-compartment theory** (Neher & Augustine 1992; Helmchen et al. 1996 — the framework the paper
uses; general consensus). For a brief influx delivering total Ca²⁺ Δ[Ca]<sub>T</sub>, with endogenous buffer
capacity κ<sub>E</sub>, added (dye) capacity κ<sub>B</sub> and extrusion rate γ:

$$A \equiv \Delta[\mathrm{Ca}]_\text{free} = \frac{\Delta[\mathrm{Ca}]_T}{1+\kappa_E+\kappa_B},\qquad \tau = \frac{1+\kappa_E+\kappa_B}{\gamma}$$

So both 1/A and τ are **linear in κ<sub>B</sub>**, and extrapolating either line to its x-intercept gives
−(1 + κ<sub>E</sub>). Extrapolating to κ<sub>B</sub> = 0 gives the undisturbed amplitude and decay.

**What they found** (rat GCs, single somatic AP, 21 °C; values extrapolated to zero dye):

| | Spine | Dendrite |
|---|---|---|
| Resting [Ca²⁺] | 49 ± 12 nM | 51 ± 11 nM |
| κ<sub>E</sub> | 107–138 | 85–87 |
| Δ[Ca²⁺] per AP | ~250 nM | ~230 nM |
| Decay half-time | ~250 ms | ~250 ms (270 ± 80 ms measured directly with low-affinity OGB-6F) |
| Extrusion γ | 550 s⁻¹ | 360 s⁻¹ |

**[Medium]** — κ<sub>E</sub> is an upper limit and absolute [Ca²⁺] a lower limit, as the authors say (dye K<sub>d</sub> in
the cell is uncertain; mobile endogenous buffers may wash out in whole-cell). Their conclusion: GC Ca²⁺
transients are slow because **extrusion is slow**, not because buffering is high. Slow Ca²⁺ clearance is one
candidate basis for the famously slow, asynchronous GABA release from GCs.

Below we repeat their experiment on the model, where we know the true κ<sub>E</sub> and can ask how well the
method recovers it.
""")
nb.code(SETUP + r"""
Kd_dye, Kd_endo = 200.0, 1000.0            # nM
probe = "d11"                               # dendritic compartment carrying the spine in the published model
rows = []
fig, axes = plt.subplots(1, 3, figsize=(12, 3.2))
for k_, dye in enumerate([0.0, 0.01, 0.02, 0.05, 0.1, 0.2]):        # mM OGB-1
    c = gc.aghvami2019(); c.dye_total = dye
    r = c.simulate(2500, inject=[("soma", 50, 53, 1.0)], rec_dt=0.2)
    ca = r.ca[:, c.i(probe)]; ip = ca.argmax(); A = ca[ip] - 50
    seg = (r.t > r.t[ip] + 20) & (ca - 50 > 0.1 * A)                # exponential fit to the decay
    tau = -1 / np.polyfit(r.t[seg], np.log(ca[seg] - 50), 1)[0]
    kB = dye * 1e6 * Kd_dye / ((Kd_dye + 50) * (Kd_dye + ca[ip]))   # incremental binding ratio
    rows.append((dye * 1e3, kB, A, tau))
    axes[0].plot(r.t - 50, ca, color=SEQ[k_], label=f"{dye*1e3:.0f} µM")
axes[0].set_xlim(-50, 1500); axes[0].set_xlabel("time after AP (ms)"); axes[0].set_ylabel("free [Ca²⁺] (nM)")
axes[0].set_title("One AP, increasing OGB-1"); axes[0].legend(title="dye", fontsize=7.5)
dye_uM, kB, A, tau = map(np.array, zip(*rows))
for ax, y, lab in ((axes[1], tau, "decay τ (ms)"), (axes[2], 1e3 / A, "1/amplitude (µM⁻¹)")):
    fit = np.polyfit(kB[1:], y[1:], 1); x = np.linspace(-(fit[1] / fit[0]), kB.max(), 50)
    ax.plot(x, np.polyval(fit, x), color=C["ink2"], lw=1.2); ax.plot(kB[1:], y[1:], "o", color=C["blue"], label="with dye (fitted)")
    ax.plot(kB[0], y[0], "o", mfc="white", color=C["orange"], label="no dye (truth)")
    ax.axvline(0, color=C["grid"], lw=1); ax.set_xlabel("added buffer capacity κ_B"); ax.set_ylabel(lab)
    ax.set_title(f"x-intercept → κ_E ≈ {fit[1]/fit[0]-1:.0f}"); ax.legend()
plt.show()
kE_true = 120e3 * Kd_endo / (Kd_endo + 50) ** 2
print(f"true kappa_E in the model (at rest): {kE_true:.0f}")
print("dye (uM)   kappa_B   dCa (nM)   tau (ms)");  [print(f"{d:7.0f} {k:9.0f} {a:9.0f} {t:9.0f}") for d, k, a, t in rows]
print(f"dye-free model: dCa = {A[0]:.0f} nM, tau = {tau[0]:.0f} ms (t1/2 = {tau[0]*np.log(2):.0f} ms)     measured: ~230-250 nM, t1/2 ~250 ms")
""")
nb.md(r"""
**Reading it.**

* The method works on the model: both extrapolations land near the true κ<sub>E</sub>. The amplitude route is
  biased by dye saturation (κ<sub>B</sub> falls during the transient), which is why Egger & Stroh report the two
  estimates separately.
* At the standard 100 µM, the dye carries κ<sub>B</sub> ≈ 250–300, i.e. **about three-quarters of all Ca²⁺ binding in
  the compartment is the dye**. The free-Ca²⁺ transient is ~4× smaller and ~4× slower than in an unloaded cell.
* The model's dye-free decay is about twice as fast as measured (t<sub>1/2</sub> ≈ 140 vs ~250 ms). The published
  model's pump was set to reproduce the decay *with* 100 µM dye, and with our fast-buffer approximation
  that leaves the dye-free decay too fast. If you use the model without dye, halve the pump density
  (`pump=` in `gcmodel/morphology.py`). **[Low]** for any absolute dye-free number from this model.

## From [Ca²⁺] to ΔF/F, and where it stops being linear

Aghvami et al. (2019) built an empirical conversion for 100 µM OGB-1 from AP-train data (their Fig. 3)
and discarded experiments above 125 % ΔF/F. The notebooks use the same curve (`gc.dff_lookup`).
""")
nb.code(r"""
ca = np.linspace(50, 900, 200)
fig, ax = plt.subplots(figsize=(5, 3.2))
ax.plot(ca - 50, gc.dff_lookup(ca) - gc.dff_lookup(50), color=C["blue"])
ax.plot(ca - 50, (ca - 50) * (gc.dff_lookup(95) - gc.dff_lookup(50)) / 45, color=C["ink2"], lw=1.2, ls="--", label="linear extrapolation from one AP")
ax.axhline(125, color=C["grid"], lw=1); ax.text(5, 128, "125 %: rejection limit (Aghvami et al. 2019)", fontsize=8, color=C["ink2"])
ax.set_ylim(0, 230); ax.set_xlabel("Δ[Ca²⁺] free, with dye present (nM)"); ax.set_ylabel("ΔF/F (%)")
ax.set_title("OGB-1 (100 µM) read-out"); ax.legend(); plt.show()
""")
nb.md(r"""
The read-out is compressive: a doubling of Ca²⁺ gives less than a doubling of ΔF/F. Every "×1.4", "×2",
"×3" ratio quoted from the imaging papers is therefore a **lower bound** on the true Ca²⁺ ratio — relevant
when release depends on Ca²⁺ to a high power (notebook 8).

## Things to chew on

1. Extrusion in spines is faster than in dendrites (550 vs 360 s⁻¹) by about the surface-to-volume ratio.
   A release site sees *nanodomain* Ca²⁺, which is neither amplitude A nor decay τ above. Which of the
   paper's numbers constrain release at all, and on what time scale?
2. With 100 µM OGB-1 the spine's Ca²⁺ signalling is slowed fourfold, yet the cell still fires, shows
   plateaus and (in Lage-Rupprecht et al., 2020, where the *mitral* cell was recorded and the GC was not
   loaded) releases GABA. Which GC phenomena reported with dye in the cell are most likely to be
   quantitatively distorted — Ca²⁺-activated currents (notebook 7), summation (notebook 5), or plasticity?
3. Mitral-cell lateral dendrites have κ<sub>E</sub> ≈ 400 and γ four times higher than GCs, ending up with a similar
   time course. Is there a reason to want the two sides of a reciprocal synapse matched in time course
   but not in amplitude?
""")
nb.save()

# =====================================================================================
nb = NB("04_the_global_action_potential")
nb.md(r"""
# 4 · The global action potential and its Ca²⁺ signal

**Question.** When a GC fires at the soma, what do its spines see?

**Findings (Egger, Svoboda & Mainen, 2003; 21 °C, somatic current injection).**

* A single AP gives a Ca²⁺ transient everywhere in the tree, **without decrement** with distance; it rises
  from the soma and plateaus in the external plexiform layer; spine ≈ dendrite (ratio 1.08 ± 0.49, n = 152). TTX abolishes it. **[High]**
* About **half is T-type** (Ni²⁺: 50 ± 16 %; mibefradil: 49 ± 12 % remaining).
* The signal depends on the membrane potential *before* the spike: −1.2 %ΔF/F per mV in dendrites, −2.1 in
  spines; Boltzmann V<sub>0.5</sub> = −76 ± 7 mV, k ≈ 10 mV; it takes ~290 ms to set. Ni²⁺/mibefradil remove
  the voltage dependence. So resting potential tunes how much Ca²⁺ an AP delivers. **[Medium]**
* Na⁺ imaging confirms active backpropagation with similar Na⁺ entry in spines and dendrites
  (spine/dendrite 1.02 ± 0.24; Ona-Jodar et al., 2017).

**Why it matters.** This is the classical substrate of *lateral* inhibition: an AP reaches every spine and
(it was assumed) triggers release from all of them. Notebook 8 revisits that assumption.
""")
nb.code(SETUP + r"""
fig, axes = plt.subplots(1, 3, figsize=(12.5, 3.3))
for (name, cell, amp), col in zip((("published", gc.aghvami2019(), 1.0), ("extended", gc.extended_gc(gc.clustered_sites(2)), 0.6)), (C["blue"], C["orange"])):
    path = [i for i, c in enumerate(cell.comps) if c.region in ("soma", "dend") and c.branch in ("", "soma", "trunk", "b0")]
    x = [cell.comps[i].dist for i in path]
    r = cell.simulate(400, inject=[("soma", 20, 22 if name == "extended" else 23, amp)])
    axes[0].plot(x, r.V[:, path].max(0), "-", color=col, label=name)
    axes[1].plot(x, [r.dff(i).max() for i in path], "-", color=col, label=name)
    axes[1].plot([cell.comps[s.dend].dist for s in cell.spines], [r.dff(s.head).max() for s in cell.spines], "o", color=col, mfc="white")
    if name == "extended":
        for i, lab, c2 in ((0, "soma", C["ink"]), (cell.i("b0.5"), "branch, 150 µm", C["orange"]), (cell.i("b0.11"), "branch tip", C["yellow"])):
            m = r.window(18, 32); axes[2].plot(r.t[m] - 20, r.V[m, i], color=c2, label=lab)
axes[0].set_ylabel("peak Vm (mV)"); axes[0].set_title("Backpropagation"); axes[0].legend()
axes[1].set_ylabel("peak ΔF/F (%)"); axes[1].set_title("AP-evoked Ca²⁺ (open circles: spine heads)")
for ax in axes[:2]: ax.set_xlabel("distance from soma (µm)")
axes[2].set_xlabel("time (ms)"); axes[2].set_ylabel("mV"); axes[2].set_title("Extended cell: the AP along one branch"); axes[2].legend(fontsize=7.5)
plt.show()
""")
nb.md(r"""
In the published cell (uniform, very high Na<sub>v</sub> density) the AP is the same everywhere. ΔF/F is ~30 % at
the spine, as measured, and climbs with distance as the dendrite tapers (more membrane per volume); the
data rise from the soma and then plateau. In the extended cell — where branch Na<sub>v</sub> had to be confined to a short
zone to make room for dendritic spikes (notebook 6) — backpropagation is **decremental towards the tip** and
the dendritic Ca²⁺ signal is non-uniform. The spine values (~28 %) are right; the profile is not what
Egger et al. (2003) saw. Keep this in mind as a cost of that design choice.

## T-type contribution and the dependence on resting potential
""")
nb.code(r"""
cell = gc.aghvami2019(); probe = cell.i("d11"); sp = cell.spines[0]
def ap_dff(c, ihold):
    r = c.simulate(250, inject=[("soma", -800, 250, ihold), ("soma", 50, 53, 1.0)], settle=800)
    i0 = np.searchsorted(r.t, 45)
    return r.v("soma")[i0], r.dff(probe).max() - r.dff(probe)[i0], r.dff(sp.head).max() - r.dff(sp.head)[i0]
ih = np.linspace(-0.2, 0.17, 9)
ctl = np.array([ap_dff(cell, i) for i in ih]); mib = np.array([ap_dff(cell.block("mibefradil"), i) for i in ih])
fig, ax = plt.subplots(figsize=(5.4, 3.3))
ax.plot(ctl[:, 0], ctl[:, 1], "o-", color=C["blue"], label="dendrite"); ax.plot(ctl[:, 0], ctl[:, 2], "o-", color=C["orange"], label="spine")
ax.plot(mib[:, 0], mib[:, 1], "o--", color=C["blue"], mfc="white", label="dendrite, no T-type")
v = np.linspace(-105, -62, 50); B = 1 / (1 + np.exp((v + 76.1) / 9.8))
ax.plot(v, ctl[:, 1].max() * (0.5 + 0.5 * B / B.max()), color=C["ink2"], lw=1.2, ls=":", label="data shape: Boltzmann −76 mV, k 9.8\n(on a 50 % voltage-independent floor)")
ax.set_xlabel("holding potential before the AP (mV)"); ax.set_ylabel("AP-evoked ΔF/F (%)"); ax.set_ylim(0); ax.legend(fontsize=7.5)
ax.set_title("AP Ca²⁺ vs prior membrane potential (published cell)"); plt.show()
sl = np.polyfit(ctl[:, 0], ctl[:, 1], 1)[0]
i85 = np.argmin(abs(ih))
print(f"model: slope {sl:.2f} %dF/F per mV (measured: -1.20 +- 0.86 dendrite, -2.07 +- 1.71 spine)")
print(f"model: T-type block leaves {mib[i85,1]/ctl[i85,1]:.2f} of the AP signal at rest (measured: 0.49-0.50)")
""")
nb.md(r"""
**Model vs data.** Right sign, right mechanism (depolarisation inactivates T-type channels; without them the
dependence vanishes), but two quantitative misses:

| | Model (published cell) | Data (Egger et al., 2003) |
|---|---|---|
| Slope around rest | −0.26 %/mV | −1.2 (dendrite), −2.1 (spine) |
| Fraction of AP signal left without T-type | 0.25 | 0.49–0.50 |
| Where the curve bends | above −75 mV | V<sub>0.5</sub> = −76 mV |

So the model has *more* T-type share than measured, yet a *weaker* voltage dependence: its T-type
inactivation sits ~10–15 mV too depolarised, so the channels are still nearly fully available at the
−70 to −85 mV where the data already show loss. The published model was built to study summation from a
fixed −85 mV, where this does not matter. If you care about state dependence, shift T-type inactivation
negative (`cell.sh_cat`) and reduce `gcat` until the mibefradil fraction is 0.5. **[Low]** for using the
model quantitatively here; the experimental result itself is **[Medium]** (large cell-to-cell scatter: the SDs
are as big as the slopes).

Physiologically the effect is large: over the −90 to −60 mV range that GCs actually visit (up/down
states, centrifugal input, the >20 mV hyperpolarisation during optogenetic silencing cited by Bywalez et
al., 2015), the Ca²⁺ delivered to every spine by one AP changes about twofold. In the measured GABA output,
mibefradil reduced GC-evoked IPSPs in mitral cells by 48 ± 6 % (Egger et al., 2003).

## Things to chew on

1. A hyperpolarised GC delivers *more* Ca²⁺ per spike (T-type de-inactivated) but is *further* from spike
   threshold. What does that trade do to the input–output function for lateral inhibition? Is there a
   resting potential that maximises inhibition per unit excitation?
2. The modulation takes ~290 ms to set — a sniff cycle. Is that a coincidence?
3. Egger et al. (2003) found a *stronger* voltage dependence in spines than in adjacent dendrites
   (−2.1 vs −1.3 %/mV) although amplitudes were equal. In an isopotential-for-slow-signals cell (notebook 1),
   what could make the spine's T-type pool differ from the dendrite's?
4. The extended cell gives up uniform backpropagation to get dendritic spikes. Is that a real tension in
   the biology, or only in my parameter choice? What single measurement distinguishes "hot spots" from
   "uniform Na<sub>v</sub> plus something that stops forward propagation"?
""")
nb.save()

# =====================================================================================
nb = NB("05_coincidence_local_spike_meets_global_spike")
nb.md(r"""
# 5 · Coincidence: when the spine spike meets the global spike

**The puzzle (Aghvami et al., 2019).** In pyramidal-cell spines, EPSP + backpropagating AP gives *supralinear*
Ca²⁺ (the AP relieves the NMDAR Mg²⁺ block): the textbook coincidence detector. In GC spines the local
input already fires a spike in the head and already unblocks the NMDARs. A global AP arriving at the same
moment finds Na<sub>v</sub> and Ca<sub>v</sub> channels in use or inactivated, so the two should sum **sub**linearly:
back-of-envelope, 40 %/(40 % + 30 %) ≈ 0.57. Yet synaptic experiments showed linear-to-supralinear
summation (1.15 ± 0.21; Egger, 2008, re-analysed).

**Their resolution.** Timing. Summation efficiency (SE = paired peak ÷ arithmetic sum of the two alone)
depends steeply on the interval Δt. Simulation predicted a sublinear well within about ±7 ms and
supralinearity for the input leading by tens of ms; uncaging + somatic APs confirmed SE = 0.75 ± 0.16 at
0 ms (p < 0.005), 0.85 ± 0.28 at −10 ms and 1.12 ± 0.30 at +10 ms (n = 9 spines). Synaptically evoked APs
follow the EPSP by 9.8 ± 8.4 ms — on the supralinear side, resolving the puzzle. **[Medium]**: n = 9 spines,
3 trials per condition, and the authors flag the statistical weakness themselves.

They also argue this is further evidence *for* the spine spike: without Na<sub>v</sub> in the head the well disappears.

This is the experiment the published model was built for, so here the port can be checked directly against the paper.
""")
nb.code(SETUP + r"""
cell = gc.aghvami2019()
dts = np.array([-100, -60, -40, -25, -15, -12, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 40, 60, 100], float)
se, traces, syn, ap = an.summation_efficiency(cell, dts)
offset = syn.t[syn.v_head().argmax()] - ap.t[ap.v_head().argmax()]        # spine-spike peak lags the AP peak
dtp = dts - offset                                                         # interval between the two peaks (the paper's dt')

fig, axes = plt.subplots(1, 3, figsize=(13, 3.3))
ax = axes[0]
for dt, col in zip((-10, -5, 0, 10), (SEQ[1], SEQ[2], SEQ[4], C["orange"])):
    p, _ = traces[dt]; m = p.window(95, 125)
    ax.plot(p.t[m] - 100, p.v_head()[m], color=col, label=f"Δt = {dt:+.0f} ms")
ax.set_xlabel("time (ms)"); ax.set_ylabel("head Vm (mV)"); ax.set_title("Two spikes in one spine head"); ax.legend(fontsize=7.5)
ax = axes[1]
p, s = traces[0]; ax.plot(p.t - 100, p.dff_head(), color=C["blue"], label="paired, Δt = 0"); ax.plot(p.t - 100, s, color=C["ink2"], ls="--", lw=1.3, label="arithmetic sum")
p, s = traces[40]; ax.plot(p.t - 100, p.dff_head(), color=C["orange"], label="paired, Δt = +40"); ax.plot(p.t - 100, s, color=C["ink2"], ls=":", lw=1.3)
ax.set_xlim(-20, 300); ax.set_xlabel("time (ms)"); ax.set_ylabel("spine ΔF/F (%)"); ax.set_title("Ca²⁺: paired vs sum"); ax.legend(fontsize=7.5)
ax = axes[2]
ax.axhline(1, color=C["grid"], lw=1); ax.plot(dtp, se, "o-", color=C["blue"], ms=4, label="model (this port)")
ax.errorbar([-10 - offset, -offset, 10 - offset], [0.85, 0.75, 1.12], yerr=[0.28, 0.16, 0.30], fmt="s", color=C["ink"], capsize=3, label="uncaging + sAP, n = 9 (mean ± SD)")
ax.set_xlabel("interval between spike peaks Δt′ (ms)   [>0: input first]"); ax.set_ylabel("summation efficiency"); ax.set_xlim(-65, 65)
ax.set_title("SE(Δt′)"); ax.legend(fontsize=7.5)
plt.show()
print(f"peak offset {offset:.2f} ms (paper: 2.2);  min SE {se.min():.2f} at dt' = {dtp[se.argmin()]:.1f} ms (paper: 0.50 at ~-6);  max SE {se.max():.2f} at dt' = {dtp[se.argmax()]:.0f} ms (paper: 1.22 at +40-60)")
print(f"SE < 0.75 for dt' between {dtp[se < 0.75].min():.1f} and {dtp[se < 0.75].max():.1f} ms (paper: -7 to +6)")
""")
nb.md(r"""
The port reproduces the published curve, including its odd feature: the nearly step-like drop between
Δt′ = −8 and −7 ms. The left panel shows why. If the AP comes ≥ 8 ms before the input, Na<sub>v</sub> in the head
has recovered just enough for a (delayed) spine spike; one ms closer, and the spine spike fails completely.
It is a refractory-period effect in a compartment the size of a spine.

The three experimental points sit above the curve near 0 ms. The authors' explanation: in the experiment
"0 ms" refers to stimulus onsets, with unknown jitter of the real spike interval, and the curve is steep.

## Which conductance makes the well?
""")
nb.code(r"""
sub = np.array([-60, -40, -20, -12, -9, -7, -5, -3, -1, 0, 1, 3, 5, 8, 12, 20, 40, 60], float)
variants = {"control": cell, "no Nav in head": cell.block("TTX", region="head"), "no NMDAR": cell.block("APV"),
            "no T-type in head": cell.block("mibefradil", region="head"), "no HVA in head": cell.block("CTX", region="head")}
fig, ax = plt.subplots(figsize=(6.2, 3.4)); ax.axhline(1, color=C["grid"], lw=1)
for (lab, c), col in zip(variants.items(), (C["ink"], C["blue"], C["orange"], C["aqua"], C["violet"])):
    s_, _, sy, a_ = an.summation_efficiency(c, sub)
    ax.plot(sub - offset, s_, "o-", ms=3.5, color=col, lw=2.4 if lab == "control" else 1.6, label=lab)
ax.set_xlabel("Δt′ (ms)"); ax.set_ylabel("summation efficiency"); ax.set_title("In-silico pharmacology (head only)"); ax.legend(fontsize=7.5)
plt.show()
""")
nb.md(r"""
As in the paper's Fig. 5:

* No **Na<sub>v</sub> in the head** → the well all but disappears (a dip to ~0.9) and the classical NMDAR-type curve
  remains (supralinear when the input leads).
* No **NMDARs** → the well deepens and all supralinearity is gone. The supralinear side is the pyramidal-cell
  mechanism, surviving next to the spine spike.
* No **T-type** in the head → a shallower, narrower well and a larger overshoot. T-type channels are shared
  by both events and recover slowly, so they carry much of the sublinearity.
* No **HVA** in the head → almost no change in SE (both signals shrink together).

## Without the dye

OGB-1 at 100 µM carries κ<sub>B</sub> ≈ 270 against κ<sub>E</sub> ≈ 100, so it could distort summation. The paper re-ran the
model without dye (their Fig. 8) and predicts a larger dynamic range of free Ca²⁺: SE approaching 1.5 at
+40 ms and a deeper well. Three curves separate the two things the dye does — it buffers, and its
fluorescence saturates.
""")
nb.code(r"""
nodye = gc.aghvami2019(dye=False)
def se_ca(c, dts, t0=100.0, T=400.0):
    syn = c.simulate(T, glu={0: t0}); ap = c.simulate(T, inject=[("soma", t0, t0 + 3, 1.0)])
    a0, b0, step = syn.ca_head() - 50, ap.ca_head() - 50, syn.t[1] - syn.t[0]; out = []
    for dt in dts:
        tg, ta = (t0, t0 + dt) if dt >= 0 else (t0 - dt, t0)
        p = c.simulate(T, glu={0: tg}, inject=[("soma", ta, ta + 3, 1.0)])
        a = np.roll(a0, int(round((tg - t0) / step))); a[:int(round((tg - t0) / step))] = 0
        b = np.roll(b0, int(round((ta - t0) / step))); b[:int(round((ta - t0) / step))] = 0
        out.append((p.ca_head() - 50).max() / (a + b).max())
    return np.array(out), syn, ap
s_nd, syn_nd, ap_nd = se_ca(nodye, sub); s_d, _, _ = se_ca(cell, sub); s_F = an.summation_efficiency(cell, sub)[0]
fig, ax = plt.subplots(figsize=(5.8, 3.4)); ax.axhline(1, color=C["grid"], lw=1)
ax.plot(sub - offset, s_F, "o-", ms=3.5, color=C["ink"], label="ΔF/F, 100 µM OGB-1 (what is measured)")
ax.plot(sub - offset, s_d, "o-", ms=3.5, color=C["blue"], label="free Ca²⁺, 100 µM OGB-1")
ax.plot(sub - offset, s_nd, "o-", ms=3.5, color=C["orange"], label="free Ca²⁺, no dye")
ax.set_xlabel("Δt′ (ms)"); ax.set_ylabel("summation efficiency"); ax.legend(fontsize=7.5); ax.set_title("Read-out vs buffering"); plt.show()
print(f"no dye: input alone {syn_nd.ca_head().max()-50:.0f} nM, AP alone {ap_nd.ca_head().max()-50:.0f} nM")
for lab, x in (("dF/F with dye", s_F), ("free Ca with dye", s_d), ("free Ca, no dye", s_nd)): print(f"{lab:18s} SE range {x.min():.2f} - {x.max():.2f}")
""")
nb.md(r"""
**Reading it.** In this port, free-Ca²⁺ summation is nearly the same with and without dye; what compresses
the measured curve is the **fluorescence read-out** (ΔF/F is a saturating function of Ca²⁺), not the
buffering. The direction agrees with the paper (free Ca²⁺ has a wider range than ΔF/F: ~0.5–1.35 against
0.5–1.2) but the dye-free overshoot is smaller than their ~1.5.

A likely reason — untested: my port treats both buffers as instantaneously equilibrated, whereas the
original gives them finite on/off rates, so in theirs the dye competes with the slower endogenous buffer
during the few ms of a spike. **[Low]** for any dye-free number here. The safe statement is the qualitative
one: the measured SE values are a compressed version of what free Ca²⁺ does.

## Things to chew on

1. SE(Δt) is a spike-timing rule for *Ca²⁺ in a release site*, not for plasticity. Its ±7 ms well and the
   ~10 ms EPSP-to-spike latency are both about one gamma cycle. Sketch what this does in a ring of
   MTC → GC → MTC interactions oscillating at 40–80 Hz: does the well favour or oppose synchrony?
2. The well exists because the two spikes share Na<sub>v</sub> channels *in the head*. What does the curve look like
   for an input paired with a dendritic Ca²⁺ spike (T-type only) instead of an AP? The authors predict a
   shallower well. Can you get the answer from the two panels above without running it?
3. Everything here is one spine and one AP. In vivo a GC that fires has, by construction, many active
   spines. Which of them are in the well, and is there a regime where the GC's *own* AP reduces release
   from exactly the spines that drove it?
4. Is the observed SE at "0 ms" (0.75) evidence for the spine spike, as claimed? What SE would a
   passive-spine model with shared T-type and HVA channels give? (You can build it: `cell.block("TTX", region="head")` and raise `gcan`.)
""")
nb.save()
