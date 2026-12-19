# The model

Two cells, one engine. Everything is in `gcmodel/` (plain numpy + numba; no NEURON needed).

| File | What it holds |
|---|---|
| `core.py` | compartments, spines, the solver, `Cell.simulate`, pharmacology (`Cell.block`), `Result` |
| `channels.py` | channel rate functions, transcribed from the published `.mod` files |
| `morphology.py` | the two cells: `aghvami2019()` and `extended_gc()` |
| `analysis.py` | EPSP measures, event classification, spine-number scans, summation efficiency, plot style |
| `release.py` | a two-parameter read-out of GABA release |

## 1. Engine

* **Cable**: a tree of cylinders; backward-Euler voltage step solved by Hines elimination; dt = 10 µs.
* **Channels** (Hodgkin–Huxley, exponential-Euler gates; 22 °C):
  Na<sub>v</sub> (`naxn`), A-type K<sup>+</sup> (`kamt`), T-type Ca²⁺ (`cathem`, GHK), HVA Ca²⁺ (`can2hem`, GHK), leak.
* **Synapse** on each spine head: AMPA and NMDA receptors as Markov schemes (`ampa5`, `nmda5`), advanced with
  exact matrix-exponential propagators; glutamate is a 1 mM, 3 ms square pulse; NMDAR Mg²⁺ block at 1 mM;
  a fixed fraction of NMDAR current is Ca²⁺.
* **Calcium**: per compartment, influx from T, HVA and NMDAR; endogenous buffer (120 µM, K<sub>d</sub> 1 µM) and
  OGB-1 (100 µM, K<sub>d</sub> 200 nM); linear pump; longitudinal diffusion of Ca²⁺ and buffer.
  **Difference from the original:** both buffers are treated as instantaneously equilibrated (rapid-buffer
  approximation with a Newton solve); the original uses finite on/off rates.
* **ΔF/F**: the empirical [Ca²⁺] → ΔF/F curve of Aghvami et al. (2019) (`dff_lookup`).
* **TRPC-like current** (optional, extended cell only): non-selective cation conductance at the base of a
  spine, gated by Ca²⁺ in that spine's head (Hill n = 4, K = 180 nM, τ<sub>on</sub> 50 ms, τ<sub>off</sub> 200 ms). Not measured.
* A constant bias current per compartment makes the chosen resting potential an exact steady state.

## 2. Cell A — `aghvami2019()`: port of the published model

Source: Aghvami, Müller, Rupprecht & Egger (2019), J Neurosci 39:584; ModelDB 244687. Soma, a 26-compartment
unbranched dendrite, one spine (neck 2.5 × 0.3 µm, **1.7 GΩ**; head 1 × 1 µm). Parameters as in the ModelDB
code. Where the code and the paper's text differ I followed the code (e.g. dendritic leak 6·10⁻⁴ S/cm², i.e.
R<sub>m</sub> ≈ 1.7 kΩ·cm², against "5 kΩ·cm²" in the text).

**Validation against numbers reported in the paper** (I could not run NEURON here, so this is a check
against the paper, not against the original code):

| Quantity | Port | Paper |
|---|---|---|
| Spine ΔF/F, one input | 39 % | 40 % |
| Spine ΔF/F, somatic AP | 29 % | 30 % |
| Δ[Ca²⁺] per AP (with dye) | 49 nM | 45 nM |
| Spine-spike peak after AP peak | 2.05 ms | 2.2 ms |
| Minimum summation efficiency | 0.51 at Δt′ = −6 ms | 0.50 at ≈ −6 ms |
| Maximum summation efficiency | 1.19 at +38 ms | 1.22 at +40–60 ms |
| Step in SE between −8 and −7 ms | present | present |

**What this cell is not good for**: its input resistance is 126 MΩ and τ<sub>m</sub> 1.3 ms (measured: ~0.8 GΩ,
~30 ms; Egger et al., 2003), so somatic EPSP sizes and anything involving temporal or multi-spine
integration are off. Its dendrite is uniformly and highly excitable. Dye-free Ca²⁺ decays too fast
(t<sub>1/2</sub> 140 vs ~250 ms). The voltage dependence of AP-evoked Ca²⁺ is 4× too weak (notebook 4).

## 3. Cell B — `extended_gc()`: my extension

Built to look at multi-spine integration (Mueller & Egger, 2020). **This is my construction, tuned to
that dataset; none of it is published.**

* Soma, 100 µm trunk, 4 branches of 120 µm; R<sub>m</sub> 33 kΩ·cm² → R<sub>in</sub> ≈ 1.0 GΩ, τ<sub>m</sub> ≈ 20 ms.
* Na<sub>v</sub>: soma 0.15 S/cm² (threshold shifted +5 mV), trunk 0.05, branches **only in a 30 µm "hot zone"**
  (0.06), spine heads 0.5 as published. The hot zone is the weakest assumption: with uniform branch Na<sub>v</sub>
  every suprathreshold event became a global AP; with none, backpropagation failed.
* Spines: neck 3.5 GΩ; AMPA 1500 pS, NMDA 2400 pS; head K<sup>+</sup> 0.15 S/cm².
* `clustered_sites(n)` puts spines 2 per 10 µm on one branch; `distributed_sites(n)` deals them round the branches.

| Quantity | Extended cell | Data |
|---|---|---|
| R<sub>in</sub>, τ<sub>m</sub> | 1.0 GΩ, 20 ms | 0.81 ± 0.35 GΩ, 30 ± 14 ms (Egger et al., 2003) |
| Unitary EPSP at soma | 2.4 mV | 1.4 ± 1.4 mV (Mueller & Egger, 2020) |
| Spine ΔF/F, one input | 44 % | 40 ± 21 % (Egger et al., 2005) |
| …in TTX / conotoxin / APV / mibefradil | 0.67 / 0.83 / 0.56 / 0.73 | 0.63 / 0.67 / 0.35 / 0.90 (Bywalez et al., 2015) |
| Spine ΔF/F, backpropagating AP | 28 % | ~30 % |
| Spines for global AP (clustered) | 8 | 8.9 ± 1.7 |
| O/I at the D-spike (weak-soma variant) | 1.75 | 1.77 ± 0.54 |
| Release in TTX / conotoxin (ρ fitted on APV) | 0.16 / 0.08 | 0.17 / 0.08 (Lage-Rupprecht et al., 2020) |

## 4. Known failures (each is shown in a notebook, none is hidden)

| # | The data say | The model does | Notebook |
|---|---|---|---|
| 1 | APV abolishes supralinear summation | D-spike is Na<sub>v</sub>-driven and survives APV | 6 |
| 2 | A dendritic "Ca²⁺-spike" at ~5 spines, with no electrical signature | shaft Ca²⁺ rises only with the D-spike | 6 |
| 3 | D-spike and AP thresholds do not depend on spine arrangement | distributed spines never fire a D-spike | 6 |
| 4 | TTX leaves subthreshold EPSP amplitude unchanged | +20–30 % | 2, 6 |
| 5 | AP-evoked Ca²⁺ is uniform along the dendrite | decrements between hot zones | 4 |
| 6 | AP Ca²⁺ depends on resting potential at −1.2 %/mV | −0.26 %/mV (published cell) | 4 |
| 7 | An all-or-none, global, TTX-insensitive low-threshold spike | only graded T-type Ca²⁺ | 7 |
| 8 | The plateau after a synaptic AP sits at about −44 mV | ~10 mV above rest | 7 |
| 9 | (Inferred) no release without glutamate | rule gives P ≈ 0.12 for an AP alone | 8 |

Items 1, 2, 3, 7 and 8 all point to the same missing ingredient: a slow, NMDAR-dependent regenerative
process in the dendrite.

## 5. Using it

```python
import gcmodel as gc
cell = gc.extended_gc(gc.clustered_sites(12))
r = cell.simulate(300, glu={k: 20.0 for k in range(6)},           # 6 spines at t = 20 ms
                  inject=[("soma", 60, 62, 0.6)])                 # + a somatic current pulse (nA)
r.v("soma"); r.v_head(0); r.dff_head(0); r.dff("b0.5")            # traces; r.t in ms
cell.block("TTX", region="head")                                   # returns a modified copy
cell.neck_resistance(), gc.analysis.passive(cell)
```
Drugs known to `block`: TTX, CTX (HVA), Cd, mibefradil / Ni (T-type), APV, NBQX, 4AP, TRPC.
