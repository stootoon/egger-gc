# Ona-Jodar, Gerkau, Aghvami, Rose & Egger (2017) Front Cell Neurosci 11:50

**"Two-Photon Na+ Imaging Reports Somatically Evoked Action Potentials in Rat Olfactory Bulb Mitral and Granule Cell Neurites"** (doi 10.3389/fncel.2017.00050)

Source: `txt/OnaJodar2017.txt` (read in full to the reference list; line numbers refer to that file). Data are **mean ± SD** unless indicated (l.189–191). In the txt, "Δ" is rendered as "1" (e.g. "1F/F", "1[Na+ ]i") and "±" is intact.

---

## 1. Basic premise and question

Backpropagation of APs in GC apical dendrites had only been inferred indirectly from Ca2+ imaging (Egger et al. 2003; Zelles et al. 2006), because GC dendrites are too thin for dendritic patching or voltage imaging. Here the authors use two-photon **Na+ imaging with SBFI** to report Nav opening directly, in MC axons/dendrites and in GC apical dendrites and large (putative reciprocal) spines, during **somatically evoked** single APs and 20-AP trains at 50/80 Hz. They calibrate SBFI in situ to convert ΔF/F into absolute Δ[Na+]i, analyse how the train-evoked Na+ signal varies with distance along individual GC dendrites, and use a simple NEURON model to translate the observed gradients into Nav current-density gradients. It matters for a GC model because it is the only direct constraint on Na+ channel distribution along the GC dendrite and on spine-vs-dendrite Na+ signals — though only for global (somatic) spikes, not synaptic/local ones.

**Preparation**

| Item | Value (source) |
|---|---|
| Species / age | **Rat (Wistar), juvenile, P11–P18**, either sex (l.98–100) |
| Prep | Acute **horizontal OB slices, 300 µm** (l.98) |
| Temperature | **Room temperature, 22 °C** (l.126) |
| Recording | Somatic whole-cell **current clamp**, EPC-10; pipettes 4–5 MΩ; GCs held near −70 mV, MCs near −60 mV (l.116–129) |
| Internal | 130 K-methylsulfate, 10 HEPES, 4 MgCl2, 2.5 Na2ATP, 0.4 NaGTP, 10 Na-phosphocreatine, 2 ascorbate, **1 mM SBFI**, pH 7.3 (l.118–122) → pipette [Na+] 15 mM (l.233) |
| ACSF | 125 NaCl, 26 NaHCO3, 1.25 NaH2PO4, 20 glucose, 2.5 KCl, 1 MgCl2, 2 CaCl2 (l.101–103) |
| Imaging | Femto-2D TPLSM, 800 nm, 60× NA 1.0; free line scans, ~0.5 ms temporal resolution; scan duration 3.5–5.0 s; ≥15 min dye filling; bleach-corrected; averaged + smoothed (l.109–115, l.143–176) |
| Stimulation | **Somatic current injection only**: single sAP (1000 pA step) or **20 APs at 50 Hz (400 ms) or 80 Hz (250 ms)**; current steps 5 ms long (l.149–155, l.250–254). No synaptic stimulation, no uncaging. |
| Rejection | Holding current "above −25 pA" (GCs) / "above −50 pA" (MCs) rejected (l.140–142) |
| Analysis | Decay as half-duration τ1/2, **capped at 3 s**; rise time = 20–80 % of peak (l.177–183) |
| GC sample | Somata all < 100 µm from the MCL (l.574–575) |

---

## 2. Key findings

### A. SBFI calibration (Fig. 1)

1. In-situ calibration (SBFI-AM bolus loading; gramicidin D 3 µM + monensin 10 µM + ouabain 100 µM; n = 54 cells, 5 slices, 3 animals): Michaelis–Menten fit r = 0.98, **apparent K_D = 20.2 mM**, max change **73.5 %**. Quote: "revealing an apparent K D of 20.2 mM and a maximal change in fluorescence of vmax = 73.5%" (l.228–229).
2. Linear approximation 15–50 mM (r = 0.99, P < 0.001): **−10 % ΔF/F ≙ +22.3 mM Δ[Na+]i**. Quote: "with −10% 1F/F corresponding to an increase 1[Na+ ]i of 22.3 mM" (l.237–238). Baseline assumed = pipette [Na+] = **15 mM**. Calibration done in **GC somata** (Fig. 1A legend, l.250–251).
3. Detection threshold ≈ **2 % ΔF/F ≙ 4 mM Δ[Na+]i**. Quote: "the detection threshold was ∼2% 1F/F, corresponding to 4 mM 1[Na+ ]i" (l.264–266).

### B. Mitral cells (Fig. 2) — for comparison

4. **MC axon initial segment** (mean distance from soma 34 ± 14 µm):
   - Single AP detectable in **6 of 11** MCs; responders (ΔF/F)AP = **4.7 ± 1.2 %** (~10 mM). Quote: "responding axons: mean (1F/F)AP = 4.7 ± 1.2%, corresponding to roughly 10 mM" (l.262–263).
   - 50 Hz train: **15.3 ± 8.1 %** (~34 mM), n = 25 cells; 80 Hz: **17.8 ± 8.6 %** (~40 mM), n = 24. Quote: "(1F/F)50 Hz = 15.3 ± 8.1%, corresponding to 34 mM" (l.269).
   - Ratio 80/50 at same location = **1.25 ± 0.33**, n = 22, P < 0.005 (Wilcoxon) (l.277–278).
   - Decay τ1/2: **0.61 ± 0.45 s (50 Hz), 0.60 ± 0.51 s (80 Hz)** (l.279–280).
   - More proximal axonal measurements gave smaller signals (n = 3 MCs) (l.272–274).
5. **MC lateral dendrites** (66 ± 34 µm from soma, n = 12): single AP not detectable; 50 Hz **3.2 ± 1.1 %** (~7 mM; 10 of 12 cells); 80 Hz **4.4 ± 1.7 %** (~10 mM; 9 of 10); ratio 80/50 = **1.43 ± 0.35**, n = 8, P < 0.01; τ1/2 = **0.91 ± 0.64 s (50 Hz), 0.88 ± 0.57 s (80 Hz)**. Quote: "(1F/F)50 Hz = 3.2 ± 1.1% or 7 mM 1[Na+ ]i" (l.304–305).
6. **MC proximal apical dendrite** (58 ± 44 µm, n = 8): barely detectable, ~4 mM; 50 Hz 2.0 ± 0.7 % (2 of 8 cells); 80 Hz 2.2 ± 0.5 % (4 of 7) (l.312–317).

### C. GC apical dendrite (Fig. 3)

7. **Single sAP: not resolvable** in GC apical dendrites (tested in 5 cells). Quote: "responses to single APs could not be resolved (tested in five cells)" (l.298–299). ⇒ single-AP Δ[Na+]i is below ~4 mM detection threshold (my inference from item 3; by linear division of the train signal, ~0.8 mM per AP — see §3).
8. **50 Hz train (20 APs)**: detectable in **62 of 65 locations in 37 GCs**; (ΔF/F)50Hz = **6.9 ± 3.3 % ≙ ~15 mM Δ[Na+]i**; mean distance from soma 75 ± 42 µm. Quote: "mean (1F/F)50 Hz = 6.9 ± 3.3%, corresponding to 15 mM 1[Na+ ]i" (l.301–302). (Abstract rounds to "7% (16 mM)"; Fig. 3B legend says "n = 62 locations in 36 cells" — minor inconsistency 36 vs 37.)
9. **80 Hz vs 50 Hz in GCs — no increase**: 8.0 ± 3.1 % (50 Hz) vs 7.2 ± 2.5 % (80 Hz), ratio80/50 = **0.92 ± 0.13**, n = 8 cells, n.s. Quote: "(1F/F)80 Hz = 7.2 ± 2.5%, mean ratio80/50 = 0.92 ± 0.13" (l.311–312). (Contrast with MC axon/dendrite where 80 Hz > 50 Hz.)
10. **Decay**: τ1/2_50Hz = **1.02 ± 0.59 s** (n = 54 locations); an additional n = 12 (mostly distal) locations had τ1/2 ≥ 3 s and were excluded from the mean. Quote: "mean half duration of τ1/2_50 Hz = 1.02 ± 0.59 s (n = 54 locations)" (l.334). τ1/2 increases with distance (r = 0.43, P < 0.001) (l.338–341).
11. **Rise time (20–80 %)** of the train response: **0.30 ± 0.12 s** (n = 61 locations), not correlated with distance (r = 0.24, P = 0.06). Quote: "t rise = 0.30 ± 0.12 s (n = 61 locations)" (l.342). Interpreted as: later APs in the 400 ms train do not fail to invade distal dendrite.
12. **Amplitude vs distance from MCL (pooled)**: weak positive correlation, r = 0.33, P < 0.005 (l.329–331).
13. **GC vs MC**: GC dendritic transients smaller and slower than MC axon (amplitude P < 0.0001; τ1/2 P < 0.0005), larger than MC lateral dendrite (P < 0.001) with no τ1/2 difference (l.304–308).

### D. Two GC classes by Na+ gradient (Fig. 4)

14. Among 12 GCs with ≥2 locations spanning ≥50 µm: **6 "decreasing"** and **6 "increasing"** cells; slopes **−0.07 ± 0.04 vs +0.06 ± 0.04 % ΔF/F per µm**. Quote: "(−0.07 ± 0.04% 1F/F per µm vs. 0.06 ± 0.04% 1F/F per µm)" (l.357–358).
15. Proximal signal: increasing cells (all but one) start with **< 5 % ΔF/F (11 mM)**; decreasing cells with **> 5 %** (P < 0.025) (l.359–364).
16. Slope correlates with distance of first branchpoint from MCL (r = 0.60, P < 0.025) and with proximal dendrite diameter (r = 0.89, P < 0.005) (l.377–381). First branchpoint: **20 ± 22 µm above MCL (decreasing) vs 70 ± 45 µm (increasing)**, P < 0.025. Quote: "20 ± 22 µm above the MCL, whereas the first branchpoints of GCs with positive slope were located at 70 ± 45 µm" (l.386–387).
17. No systematic step change in ΔF/F across individual branch points (l.373–377).
18. **Simulation result** (Fig. 4E): matching Δ[Na+]i required a **negative Nav current-density gradient in decreasing cells ~2× stronger than the positive gradient in increasing cells**; the increasing pattern "could involve a roughly twofold increase in current density along the dendrite" and is not explained by taper/SVR alone (l.428–437, l.597–601). Absolute current densities are shown only in the figure — **numeric values not reported in the text**.
19. Re-analysis of the older single-AP Ca2+ data set (Egger et al. 2003; n = 19 cells, only 4 with negative slopes) found no corresponding correlation of Ca2+ transient slope with branchpoint location or diameter (l.515–522).

### E. GC large spines vs adjacent dendrite (Fig. 5)

20. 16 spines, 98 ± 31 µm from soma: (ΔF/F)50Hz = **7.1 ± 2.7 % ≙ 16 mM Δ[Na+]i**. Quote: "(1F/F)50 Hz = 7.1 ± 2.7% corresponding to 16 mM 1[Na+ ]i" (l.448).
21. Spine τ1/2_50Hz = **1.10 ± 0.76 s** (n = 12 spines); 4 further spines ≥ 3 s. Quote: "mean half duration τ1/2_50 Hz = 1.10 ± 0.76 s (n = 12 spines)" (l.450–451).
22. **Spine/dendrite ratios ≈ 1**: amplitude **1.02 ± 0.24** (n = 16, P = 0.76); τ1/2 **1.29 ± 1.27** (n = 15, P = 0.50); rise time **1.09 ± 0.44** (n = 14, P = 0.91). Quote: "ratio S/D 1F/F 50 Hz = 1.02 ± 0.24, n = 16, P = 0.76" (l.457–458). No correlation of spine signals with distance from MCL.
23. Authors explicitly state these data "do not allow to draw a clear conclusion about the presence or absence of voltage-gated Nav in spine heads" because Na+ diffuses fast (l.590–599).

### Things asked for but NOT in this paper

- Ca2+ transients: **none measured** (only cited). EPSPs/uEPSPs, synaptic or uncaging stimulation: **none**.
- Pharmacology (TTX etc.): **none performed** in this study.
- Na+ signal for a single AP in GC dendrite/spine: **below detection**.
- Decay *time constants* (exponential fits): not reported — only half-durations.
- Plateau/LLD, asynchronous release, plasticity, paired-pulse: **not addressed**.
- Somatic AP amplitude/half-width, Rin, Vrest measured values: **not reported** (only holding potential ~−70 mV for GCs).

---

## 3. Model-relevant parameters

| Parameter | Value | Notes / source |
|---|---|---|
| Baseline [Na+]i (assumed) | 15 mM | = pipette [Na+]; model basal Na+ also 15 mM (l.148–149, l.233) |
| SBFI calibration | −10 % ΔF/F = +22.3 mM (linear 15–50 mM); K_D,app 20.2 mM | calibrated in GC somata with AM-loaded dye, applied to whole-cell-loaded dendrites/spines |
| GC dendritic Δ[Na+]i, 20 APs @ 50 Hz | 6.9 ± 3.3 % ≈ 15 mM | at 75 ± 42 µm from soma; ⇒ **≈ 0.77 mM per AP** if linear and no decay during train (my arithmetic; a lower bound on per-AP influx since diffusion/extrusion act during the 400 ms train) |
| GC spine Δ[Na+]i, 20 APs @ 50 Hz | 7.1 ± 2.7 % ≈ 16 mM | spine = dendrite (ratio 1.02 ± 0.24) |
| 80 Hz vs 50 Hz in GC | ratio 0.92 ± 0.13 | no extra Na+ at 80 Hz → possibly Nav inactivation / AP attenuation at 80 Hz (my inference; authors do not explain) |
| Na+ transient rise (20–80 %) | 0.30 ± 0.12 s | for a 0.4 s train; distance-independent |
| Na+ transient decay τ1/2 | dendrite 1.02 ± 0.59 s; spine 1.10 ± 0.76 s; slower distally (some ≥ 3 s) | RT; reflects diffusion + extrusion |
| Na+ gradient classes | −0.07 ± 0.04 or +0.06 ± 0.04 % ΔF/F per µm (≈ ∓0.15 mM/µm) | conversion mine using 2.23 mM per % |
| First branchpoint distance from MCL | 20 ± 22 µm (decreasing) vs 70 ± 45 µm (increasing) | proxy for deep- vs superficial-EPL-projecting GC subtype |
| Proximal apical dendrite diameter | "2.7 ± 0.2 µm (decreasing, n=6); 2.7 ± 0.4 µm (increasing, n=4)" in Methods (l.203–205), but model uses **2.0 µm (decreasing) and 2.7 µm (increasing)** (Fig. 4E legend l.405–406; l.140) | **internal inconsistency in the paper** (Methods text gives 2.7 for both; r = 0.89 correlation with diameter implies they differ) — likely typo, treat decreasing ≈ 2.0 µm |
| Distal GC dendrite diameter | 1.2 µm | from Egger & Stroh 2009 (l.201) |
| Model geometry | soma 10 µm × 10 µm + 10 dendritic compartments, linear taper 2.7→1.2 or 2.0→1.2 µm over **200 µm** | l.205–208, l.140–141 |
| Model passive | Rm = 5000 Ω·cm², Ri = 100 Ω·cm, Cm = 1 µF/cm² | units symbol (Ω) dropped in txt: "Rm = 5000 cm2 , Ri = 100 cm" (l.142–143). ⇒ τm = 5 ms — these are *assumed* model values, not measured, and look low vs GC Rin ~1 GΩ |
| Model active | gNa and fast gK "as in Zylbertal et al., 2015"; fixed gNa/gK ratio in all compartments; linear gNa gradient; radial + longitudinal Na+ diffusion as in Zylbertal et al. 2015 | l.143–174; code ModelDB **225086** |
| Model stimulus | 50 Hz train of 1000 pA injections | l.146–148 |
| Na+ diffusion coefficient | 320 µm²/s (CA1 dendrites; Mondragão et al. 2016) vs buffered Ca2+ ~15 µm²/s (Yuste et al. 2000) | cited values (l.593–597), not measured here |
| Nav density in dendrite (absolute) | **not reported in text** (Fig. 4E only); gradient ≈ 2-fold along dendrite | |
| Nav in spine head | undetermined by this method | spine/dendrite equilibrate within the temporal resolution of train responses |

---

## 4. Authors' interpretation / proposed functional role

- Na+ imaging confirms robust Nav-dependent invasion of AP *trains* throughout the GC apical dendrite and into spines, with no sign of failure of late APs (distance-independent rise time).
- Two functional GC classes: "decreasing" (early-branching, thinner proximal dendrite, larger proximal Na+ signal; putatively Mori type II/I, deep EPL, MC-interacting) and "increasing" (late-branching, thicker proximal dendrite; putatively type III, superficial EPL, TC-interacting). Proposed opposite gradients of Nav current density.
- Speculation: higher distal Nav density in "increasing" GCs supports distal dendritic spike/spikelet initiation and fast lateral output within TC–fast-gamma subnetworks; "decreasing" GCs act on slower timescales with MCs.
- Spine = dendrite for Na+ suggests similar Nav density in spine and shaft, but they caution that fast Na+ diffusion prevents a firm conclusion; they cite Bywalez et al. 2015 (TTX-sensitive uncaging-evoked spine Ca2+) as the indirect evidence for spine Nav.
- Na+ and Ca2+ profiles along the dendrite differ, plausibly because much AP-evoked Ca2+ entry is via LVA (T-type) channels and Cav density need not covary with Nav density.

---

## 5. Caveats and limitations (critical reading)

1. **Room temperature (22 °C)** and **juvenile rats (P11–18)**: Nav kinetics, AP width (hence Na+ load per spike) and pump rates differ strongly from in vivo adult conditions. Na+ entry per AP is typically considerably larger at RT (broader spikes, more Na/K overlap) — per-AP Δ[Na+] is probably an overestimate for 35 °C [General consensus; no specific citation in this paper].
2. **Single APs not resolvable**; everything rests on 20-AP trains with 5 ms, 1000 pA current steps. The stimulus is a strong, prolonged somatic drive; APs within the train were verified only at the soma. "Faithful propagation" is an assumption of the model (they say so), supported only by the distance-independent rise time, which cannot distinguish full APs from attenuated spikes that still open some Nav.
3. **Na+ signal ≠ voltage**: Δ[Na+] depends on SVR, on Nav density, AP width/amplitude, Na+ entry through non-Nav routes, and on diffusion to neighbouring compartments (soma sink, branches). The inference "gradient in Δ[Na+] ⇒ gradient in Nav current density" is model-dependent (fixed gNa/gK ratio, linear gradients, kinetics borrowed from an MC-tuft model, passive parameters assumed).
4. **Model passive parameters (Rm 5000 Ω·cm²) appear inconsistent with GC input resistances of ~1 GΩ** reported elsewhere by the same lab (e.g. Stroh et al. 2012 Table 1); not fitted to the cells.
5. **Calibration** was done in GC *somata* with AM-loaded dye in ionophore/ouabain-treated cells and then applied to 1 mM whole-cell-loaded thin dendrites and spines; baseline 15 mM is assumed, not measured. Linearisation was chosen partly because it makes the conversion baseline-independent. Systematic error in absolute mM is plausible (tens of %).
6. **Two-class result rests on n = 12 cells (6 + 6)** with ≥2 locations each (some with only 2 points); the cluster analysis used 4 parameters, one of which is the slope itself; one "increasing" cell did not cluster. Diameter data available for only 6 + 4 cells. Diameters of ~2–2.7 µm are near two-photon resolution limits with a dim UV-range dye at 800 nm. The dichotomy could be a continuum.
7. **Spine vs dendrite**: with D_Na ~ 320 µm²/s vs train duration of 400 ms and neck lengths of a few µm, equilibration is expected regardless of where Nav sit; the experiment has essentially no power to localise Nav to spine heads (the authors acknowledge this). "Large spines" were chosen as *putative* reciprocal spines by morphology.
8. τ1/2 values capped at 3 s and the slow ones excluded from means → reported mean τ1/2 is biased low, especially distally.
9. Sample bias: GC somata all < 100 µm from the MCL (superficial GCs); deep GCs not sampled.
10. Internal inconsistencies: proximal diameter for "decreasing" cells (2.7 vs 2.0 µm); 36 vs 37 GCs; the outlier cell is described as marked "in the left panel of Figure 4C" in the text but as an increasing-type cell (right panel) in the legend.
11. No pharmacological confirmation (TTX) that the SBFI signal is Nav-mediated in this study; K+-sensitivity of SBFI is said to be reduced in situ but K+ changes during trains are not controlled for.
