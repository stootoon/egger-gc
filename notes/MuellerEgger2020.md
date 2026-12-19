# Mueller & Egger (2020) PLoS Biol 18(9): e3000873

**Dendritic integration in olfactory bulb granule cells upon simultaneous multispine activation: Low thresholds for nonlocal spiking activity**

Source text: `(pdftotext of the Zotero PDF) MuellerEgger2020.txt` (pdftotext; figures absent, legends present). Line numbers (`L…`) refer to that file. Quotes marked `q:"…"` are verbatim (whitespace-normalised; some span a line break in the txt). All values are mean ± SD unless stated ("In all figures, data means are presented ± standard deviation", Fig 1 legend).

Text-extraction notes: `≥`/`≤`/`~` symbols are often rendered as `�` in the txt (e.g. "ΔF/F � 8%" = ≥ 8 %; "O/I ratio � 1.2" = ≥ 1.2; "global Na+-spike � 9 inputs" = ≥ 9, "� 2 mV" and "� +10 mV" are ambiguous between ≈/≥/≤). "MO" = MΩ. √ symbols are dropped in the sampling-variance paragraph (L1041–1045).

---

## 1. Basic premise and question

It was known that GC dendrites support (i) a local Na⁺ "spine spike" on single-spine input, (ii) global low-threshold (T-type) Ca²⁺ spikes, (iii) dendritic Na⁺ spikelets (D-spikes; reported in mouse, turtle, frog), and (iv) full global Na⁺ spikes — but **not how many coincident MC/TC inputs are needed for each**, nor whether spine spikes in a cluster can "team up" to ignite the dendrite. Because Ca²⁺ entry into non-activated spines is the presumed substrate of *lateral* inhibition, the Ca²⁺-spike threshold is taken as a proxy for the onset of lateral inhibition. A previous estimate (Pressler & Strowbridge) had predicted ≥ 20 coactive inputs for 50 % AP reliability. The authors used holographic (SLM) **simultaneous** 3D two-photon glutamate uncaging at up to 12 spines (simultaneity matters because sequential uncaging would let Navs inactivate), with somatic whole-cell recording and 2D two-photon Ca²⁺ line-scan imaging in one stimulated spine ("spine 1") and nearby dendritic shaft. Result: < 10 coactive spines suffice for a hierarchy Ca²⁺-spike (~5) → D-spike (~7) → global Na⁺ spike (≥ 9, in only ~1/3 of cells).

q:"10 reciprocal spines was sufficient to generate diverse regenerative signals that included"

### Preparation

| Item | Value | Where / quote |
|---|---|---|
| Species / strain | Rat, Wistar, either sex | Methods L910 |
| Age | **Methods: postnatal day 11–21**; Table 1 row label says "Age (PND 11–18)" (inconsistent within paper) | q:"Rats (postnatal day 11–21, Wistar of either sex)"; q:"Age (PND 11–18)" |
| Preparation | Acute horizontal OB slices, 300 µm | q:"Horizontal olfactory bulb brain slices (thickness 300 μm)" |
| Temperature | Incubation 33 °C for 30 min; **recordings at room temperature (22 °C)** | q:"Recordings were performed at room temperature (22˚C)" |
| ACSF (mM) | 125 NaCl, 26 NaHCO3, 1.25 NaH2PO4, 20 glucose, 2.5 KCl, **1 MgCl2, 2 CaCl2** | L913 |
| Recording | Somatic whole-cell **current clamp**, held near rest; cells needing > 25 pA holding current rejected | q:"held near their resting potential of close to –75 mV" ; q:"required >25 pA of holding current, they were rejected" |
| Pipette | 5–7 MΩ; internal (mM): 130 K-methylsulfate, 10 HEPES, 4 MgCl2, 2.5 Na2ATP, 0.4 NaGTP, 10 Na-phosphocreatine, 2 ascorbate | L914–917 |
| Indicators | **OGB-1 100 µM** (0.1 mM), Alexa Fluor 594 40–60 µM (0.04–0.06 mM) | q:"BAPTA-1 (OGB-1, 100 μM)" |
| Caged compound | DNI-caged glutamate, **0.6 mM**, closed 12 ml circuit, ≥ 10 min wash-in | q:"DNI was used at 0.6 mM concentration" |
| Stimulation | Holographic multisite 2P uncaging in 3D (SLM Hamamatsu X10468-03) at 750 nm; spots 0.5 µm from spine heads; **pulse 1–2 ms**; max 12 spots in 70×70×70 µm³ (practically 70×70×~30 µm³, spines ≤ ~30 µm deep); power adjusted per experiment "to elicit physiological responses"; total power and number of spots kept constant (unused foci parked off-field) | q:"12 spots in a volume of 70×70×70 μm3" ; q:"The uncaging pulse duration was 1–2 milliseconds" |
| Imaging | Femto-2D-uncage (Femtonics), 835 nm for OGB-1, 20× NA 1.0 objective; line scans in one 2D plane; imaging starts 700 ms before uncaging | L930–967 |
| Cell selection | Superficial GCs close to MCL | q:"the mitral cell layer (mean depth 14 ± 12 μm, n = 63 cells)" |
| Protocol | Each spine activated singly first (single uEPSPs), then increasing numbers simultaneously until AP or max (10–12; 10 in subthreshold/pharmacology experiments, steps of 1, 2, 4, 6, 8, 10). Usually only **2 repetitions** per condition, averaged. Order of adding spines random w.r.t. position. | q:"we stimulated 1, 2, 4, 6, 8, and 10 spines before and after wash-" |
| Drugs | TTX 0.5–1 µM; D-APV 25 µM; mibefradil 10 µM; Cd²⁺ 100 µM; ≥ 10 min wash-in | L918–920 |
| Rise time / half duration definitions | Rise time = 20–80 %; half duration τ_1/2 = interval between peak and 50 % of amplitude (i.e. a *decay* half-time, not FWHM); max rate of rise = peak dV/dt; AP threshold = zero of 2nd derivative | L999–1004 |

---

## 2. Key findings

### A. Single-spine uEPSPs

1. **Single-spine somatic uEPSP amplitude: 1.4 ± 1.4 mV (n = 272 spines)** in spiking GCs (Results p3; S1A Fig). Distribution is broad/skewed (SD = mean). q:"spiking granule cell spines was 1.4 ± 1.4 mV (n = 272 spines"
2. Trial-to-trial SD of a single-spine uEPSP at the mean amplitude ≈ 0.39–0.4 mV (extrapolated from Bywalez et al. 2015 data, n = 18 spines; S1B Fig). q:"average uEPSP amplitude of 1.40 mV in the experiments in this study as 0.39 mV (n = 18"
3. Single uEPSP amplitude differs by integration class: **sublinear/linear cells 2.1 ± 0.6 mV vs supralinear cells 1.1 ± 0.6 mV, p < 0.001** (n = 10 vs 19 cells). q:"for the 19 supralinear cells (2.1 ± 0.6 mV versus 1.1 ± 0.6 mV, p < 0.001)"
4. **Single-spine uEPSP kinetics (rise time, half duration): not reported numerically in this paper** (only compound-uEPSP kinetics, and mostly as figure data). The Intro cites "median unitary EPSP amplitudes [≈?] 2 mV" from earlier work (symbol garbled). From earlier work (Bywalez 2015, cited): Nav block does not reduce single uEPSP amplitude at soma but slows it. q:"somatically recorded single uEPSPs were not reduced in amplitude by Nav blockade, but slo-"
5. Single-spine activation produces no detectable dendritic Ca²⁺ transient (cited from [15,17]). q:"local spine Na+-spikes (which do not cause detectable dendritic calcium transients"

### B. Global Na⁺ spike (somatic AP) — incidence and properties

6. **Global Na⁺ spikes elicited in 34 of 111 GCs** (≈ 1/3) with ≤ 10–12 spines; so the threshold number is a *lower limit*/biased subsample. q:"we succeeded to elicit global Na+-spikes in 34 out of 111 granule cells"; q:"The global Na+-spike threshold spine number reported here is a lower limit"
7. Stochastic at threshold: example cell 9 spines → AP in 4/7 trials; stochasticity seen in all spiking cells. q:"global Na+-spikes in 4 out of 7 trials"
8. Spikes per response at threshold: 23 cells 1 spike, 6 cells doublets, 5 cells more. q:"23 cells fired 1 spike at threshold, 6 cells fired doublets"
9. **AP latency at threshold: first spike 42 ± 40 ms; second spike 86 ± 70 ms after the first (n = 11).** q:"first spike was 42 ± 40 milliseconds (average ± SD)"; q:"of 86 ± 70 milliseconds from the first (n = 11)"
10. Comparison: cortical pyramidal cells with the same rig needed 10 ± 1 spines (n = 7 spine sets in 4 cells) despite ~10 mV more depolarised rest. q:"same holographic system (10 ± 1, n = 7 spine sets in 4 pyramidal cells"

### C. Subthreshold summation (somatic O/I relationship; Fig 1)

11. Classification criterion: compound uEPSP / arithmetic sum ("O/I ratio") ≥ 1.2 consistently beyond some spine number = supralinear; ≤ 0.8 = sublinear; in between = linear. Expected detectability of ±0.2 deviations only beyond ~5 spines. q:"factor of 1.2, we classified these sO/I patterns as supralinear"; q:"deviations from linear behavior by more than ±0.2 beyond"
12. **Of n = 29 cells with full sO/I: 19 supralinear, 9 linear, 1 persistently sublinear.** q:"an output/input (O/I) ratio of at least 1.2 in the majority of cells (n = 19 of 29)"; q:"Persistent sublinear integration (O/I ratio < 0.8) beyond a threshold was observed in only one"
13. For low spine numbers the average sO/I is **linear**. **Supralinearity onset at 6.7 ± 2.6 spines** (19 cells), then maintained until AP threshold. q:"6.7 ± 2.6 stimulated spines and always maintained beyond this threshold"
14. Aligned to AP threshold (Fig 1C): all cells — significantly supralinear at −2 spines (p = 0.006) and at 0 (p < 0.001), **mean O/I at AP threshold 1.53 ± 0.63**. Supralinear cells only (n = 19): supralinear at −2 (p < 0.001), −1 (p = 0.007), 0 (p < 0.001), **mean O/I 1.86 ± 0.52** at threshold. Linear/sublinear cells (n = 10): significantly *below* linear at −7 (p = 0.027), −6 (p = 0.008), −5 (p = 0.020), −4 (p = 0.021; mean O/I 0.79 ± 0.37). q:"p < 0.001, mean O/I ratio 1.53 ± 0.63"; q:"at threshold, p < 0.001, mean O/I ratio 1.86 ± 0.52"; q:"−4 spines (p = 0.021, mean O/I ratio 0.79 ± 0.37)"
15. **Input–output "gain" step at the D-spike threshold: mean O/I ratio rises from 1.03 ± 0.13 (below) to 1.77 ± 0.54 (at threshold)** in supralinear cells (n = 18; not statistically tested because it was the selection criterion) (Fig 3E). q:"1.77 ± 0.54, not tested, because the onset of supralinear O/I ratios was the criterion"
   - So regimes: (weakly sublinear →) linear up to ~6–7 spines, then a step to ~1.8× supralinear (D-spike + NMDAR), 2–3 spines below AP threshold. Absolute compound uEPSP amplitudes (mV) vs spine number are only in figures — **not reported in text**.

### D. Dendritic Ca²⁺ spike (Fig 2)

16. **Detection criterion**: dendritic shaft ΔF/F ≥ 8 % (1.5 × the 5 % noise level), detectable at every dendritic line scan within the dendrite section bearing stimulated spines. Shaft imaging sites on average 4.4 ± 3.3 µm from the base of the nearest stimulated spine (n = 52 cells). q:"factor 1.5 above noise level of 5% ΔF/F)"; q:"ton Ca2+ imaging in dendritic shafts that were on average 4.4 ± 3.3 μm remote from the base of"
17. **Threshold (28 GCs showing both Ca²⁺ spike and AP): Ca²⁺-spike at 5.5 ± 2.1 spines, somatic Vm at threshold −67.8 ± 7.6 mV; global Na⁺ spike at 9.0 ± 1.6 spines, somatic threshold −60.2 ± 8.8 mV** (both p < 0.001, paired t-test; Fig 2C). q:"5.5 ± 2.1 spines sufficed for Ca2+-spike"; q:"generation (at an average somatic Vm threshold of −67.8 ± 7.6 mV)"; q:"9.0 ± 1.6 spines was required to elicit a global Na+-spike (at a somatic threshold of −60.2 ± 8.8"
18. Non-spiking cells (n = 25): Ca²⁺-spike threshold 5.3 ± 2.3 spines, n.s. vs spiking cells (p = 0.82). q:"cells (n = 25 analyzed cells; 5.3 ± 2.3 spines, respectively; p = 0.82)"
19. **All** GCs in the sample showed Ca²⁺ spikes. At Ca²⁺-spike threshold the dendritic signal was *always* present (deterministic, unlike the AP). q:"All granule cells in our sample featured Ca2+-spikes (in terms of dendritic Ca2+ entry)"
20. **No somatic electrical signature**: aligning to Ca²⁺-spike threshold shows no step in cuEPSP amplitude (p = 0.29), O/I ratio (p = 0.78), rate of rise (p = 0.52), rise time (p = 0.49) or half duration (p = 0.42, n = 22) (n = 25; Wilcoxon vs extrapolated linear fit; Fig 2D–F). q:"dritic ΔF/F is not substantially involved in the generation of Vm supralinearity"
21. **Spatial extent — regional, not global** (Fig 2B, 12 cells): exponential fit of dendritic ΔF/F vs distance from centre of the stimulated spine set: **λ = 61 ± 30 µm at Ca²⁺-spike threshold (ΔF/F at 200 µm = 0 %, n = 38 points); λ = 69 ± 47 µm at/near AP threshold or max spine number (ΔF/F at 200 µm = 8 %, n = 44 points)**. Most remote measurements were *proximal* to (soma-side of) the stimulation site. Signal amplitude and extent grow with spine number above threshold. q:"threshold: decay constant ± SD: λ = 61 ± 30 μm, ΔF/F(200 μm) = 0%, n = 38 data points"; q:"λ = 69 ± 47 μm, ΔF/F(200 μm) ="
22. Differs from the "classical" global LTS evoked by glomerular stimulation (all-or-none throughout the tree, broadens somatic EPSP). Authors suggest the global LTS initiation zone is probably not in the distal apical tree. q:"global Ca2+-spikes evoked by glomerular stimulation is probably not located in the distal"
23. **Absolute dendritic ΔF/F vs spine number: only in figures; not reported in text** except: residual 16 ± 9 % ΔF/F at 10 spines in mibefradil (finding 40) and 41 ± 20 % with a global AP (finding 30).

### E. Dendritic Na⁺ spike (D-spike) (Fig 3)

24. **Identification**: (a) somatic spikelets (7 of 18 supralinear cells) and/or (b) step increase in max dV/dt of cuEPSP; operationally the D-spike threshold = onset of supralinear O/I. q:"Spikelets were observed in 7 out of the 18 cells"
25. **Threshold in cells with all three events (n = 18): Ca²⁺-spike 5.1 ± 1.4, D-spike 6.5 ± 2.7, global Na⁺ spike 8.9 ± 1.7 spines** (RM-ANOVA F(2,53) = 20.75, p < 0.001; Holm–Sidak: Ca vs D p = 0.027; Ca vs AP p < 0.001; D vs AP p < 0.001; Fig 3C). q:"p < 0.001, Ca2+-spike: 5.1 ± 1.4, D-"; q:"spike: 6.5 ± 2.7, global Na+-spike: 8.9 ± 1.7 Holm–Sidak post hoc"
    - Discussion rounding: q:"mately 5 inputs; D-spike, approximately 7 inputs; global Na+-spike"
26. "D-spikes in approximately two thirds of granule cells" (Fig 3 title) — i.e. the supralinear 19/29.
27. At D-spike threshold: significant discontinuous increase of cuEPSP amplitude (p < 0.001), max rate of rise (p = 0.002, n = 18), **rise time** (p < 0.001, n = 18), half duration (p = 0.009, n = 16) (Fig 3D,F). Absolute values not in text, except rise-time increase "by almost approximately 10 milliseconds" (Discussion). q:"approximately 10 milliseconds observed here can be explained by the substantial latency of"
28. **D-spike latency: spikelet peak 21 ± 19 ms after uncaging onset (median 10 ms; n = 7 cells)**; Discussion: "approximately 10–20 milliseconds". Authors' inference: D-spikes are *not* spatially expanded spine spikes; spine spikes do not invade the dendrite even with clustered input. q:"milliseconds (median 10 milliseconds; n = 7 cells"; q:"D-spikes are not spatially expanded spine spikes"
29. Proposed contributors to delay: spine-neck filtering of EPSPs, A-type K⁺ current. D-spike initiation "most likely" at dendritic Nav hot-spots (speculative).

### F. Ca²⁺ signals in the activated spine and dendrite across event types (Fig 4)

30. Spine-1 ΔF/F is constant for 1–4 coactivated spines (Friedman χ²(3) = 4.80, p = 0.187) → used as normalisation baseline. q:"p = 0.187). Therefore, we averaged spine 1 ΔF/F for (co)stimulations of 1, 2, 3, and 4 spines"
31. From ~5 (text) / 6 (legend: "from −6 spines onwards") spines below AP threshold, spine and dendritic ΔF/F increase continuously.
32. **Step at Ca²⁺-spike threshold: spine ΔF/F ×1.44 ± 0.80** ([0] vs [−1/−2], n = 26 spines, p < 0.001). q:"threshold, a highly significant increase in ΔCa2+ occurred (by, on average, ±SD: 1.44 ± 0.80"
33. **Step at D-spike threshold: spine ΔF/F ×1.75 ± 0.85 (n = 18 spines, p < 0.001); dendrite ΔF/F ×1.76 ± 0.74 (n = 9; p = 0.015)**. Deterministic at threshold. q:"step-like increase in spine 1 ΔF/F (by 1.75 ± 0.85"; q:"Fig 4D right) and a significant increase in dendritic ΔF/F (by 1.76 ± 0.74"
    - *n discrepancy*: text says n = 18 spines / n = 9 dendrites; Fig 4D/E legend says n = 19 in 10 cells / n = 12.
34. **Global AP vs EPSP at the same (threshold) spine number: spine ΔF/F ×2.03 ± 1.11, absolute 84 ± 59 % ΔF/F (n = 18 spines); dendrite ×2.03 ± 1.12, absolute 41 ± 20 % ΔF/F (n = 11)**; p < 0.001 and p = 0.001 (legend: n = 20 pairs and n = 12 pairs — again slight n mismatch with text). q:"absolute 84% ± 59% ΔF/F"; q:"absolute 41% ± 20% ΔF/F"
35. **Relative to local input alone (spine spike only), a coincident global AP increases spine Ca²⁺ ×3.08 ± 1.32** → "highly supralinear" summation of local input and global spike. q:"its ensuing spine Na+-spike, global Na+-spikes increased spine Ca2+ entry by 3.08 ± 1.32"
36. Non-stimulated ("silent") spines were *not* measured here; assumed to follow the dendrite based on earlier work.

### G. Pharmacology

| Drug (n cells) | Somatic Vm | Spine-1 ΔF/F | Dendrite ΔF/F | Spikes |
|---|---|---|---|---|
| **TTX 0.5–1 µM** (n = 12) | Single + compound uEPSP amplitude **unaltered** (TTX effect F(1,119) = 0.97, p = 0.352). O/I: no overall effect (p = 0.385) but the control increase in O/I from 6→8 spines is abolished; O/I in TTX still significantly > 1. In 7 supralinear cells: step in max dV/dt (TTX effect p = 0.028) and rise time (interaction p < 0.001) at D-spike threshold removed; *sub*threshold rise times slowed by TTX. | Reduced at all spine numbers: **to 0.89 ± 0.54 of control**, p < 0.001 (n = 25 spines / 11 cells). Step at D-spike threshold abolished (p = 0.029, n = 13). | **to 0.75 ± 0.28 of control**, p = 0.014 (n = 12; ≥ 4 spines). At D-spike threshold: n.s. (n = 7). | Global AP (4/12 cells at 10 spines) always abolished. |
| **D-APV 25 µM** (n = 8) | cuEPSP amplitude **substantially reduced from 4 spines onwards** (interaction F(5,95) = 8.08, p < 0.001). Supralinear O/I (from 4 spines in control) → **linear**. Half duration reduced from 4 spines on: **at 8 spines τ_1/2 90 ± 53 ms control vs 37 ± 21 ms APV**. Max dV/dt unaffected (p = 0.176). | Strongly reduced at all strengths; **at 8 spines 0.25 ± 0.18 of control**, p < 0.001 (n = 15 spines); linear growth with spine number abolished. | **at 8 spines 0.14 ± 0.15 of control**, p = 0.003 → Ca²⁺ spike prevented. | Global AP (2 cells) and spikelets (1 cell; at 8 and 10 spines) abolished. |
| **Mibefradil 10 µM** (T-type; IC50 T 2.7 µM, L 18.6 µM) (n = 11) | No change up to 8 spines; at 10 spines cuEPSP reduced by **0.8 ± 1.4 mV** (p = 0.01); supralinearity at 10 spines reduced; kinetics unaltered. | **0.74 ± 0.31 of control**, p < 0.001 (n = 26 spines) at all spine numbers (incl. 1 spine). | **0.74 ± 0.38 of control**, p = 0.003; *not* abolished: **16 ± 9 % ΔF/F remains at 10 spines**. | Global AP (1 cell) abolished. |
| **+ Cd²⁺ 100 µM** after mibefradil (n = 4 cells) | cuEPSP unaltered | further reduced to **0.52 ± 0.26 of mibefradil = 0.41 ± 0.22 of control** (n = 8 spines; Cd effect p = 0.007) | "effectively abolished" | — |

Quotes: q:"toxin (TTX, n = 12 cells). Amplitudes of single and compound uEPSPs were unaltered"; q:"reduction to 0.89 ± 0.54 of control, p < 0.001"; q:"average reduction to 0.75 ± 0.28 of control, p = 0.014"; q:"ΔF/F: 0.25 ± 0.18 of control, p < 0.001"; q:"0.14 ± 0.15 of control, p = 0.003"; q:"τ_1/2 control 90 ± 53 milliseconds, APV 37 ± 21 milliseconds"; q:"significantly reduced by on average 0.8 ± 1.4 mV (p = 0.01"; q:"(spine 1: average ± SD 0.74 ± 0.31 of control ΔF/F, p < 0.001; dendrite: 0.74 ± 0.38 of control"; q:"remaining signal 16 ± 9% ΔF/F at 10 coactivated spines"; q:"signal to 0.52 ± 0.26 of mibefradil or 0.41 ± 0.22 of control (n = 8 spines)"

37. Authors' ranking of contribution to *somatic Vm* supralinearity: **NMDAR ≫ Nav > Cav (T, HVA ≈ none)**; morphology and spine spike ≈ none. q:"stronger effect on Vm supralinearity than Nav or Cav blockade"
38. NMDAR dependence is interpreted as NMDA-spike-like behaviour: cuEPSP half durations > 50 ms for higher spine numbers "in most cells". q:"gated here, compound uEPSP half durations extended >50 milliseconds for higher spine"
39. Not tested: A-type K⁺ blockers, L/N/P/Q-specific toxins, Ni²⁺ (not used), AMPAR antagonists. HVA subtype is inferred ("most likely … L-type … or other channel types").
40. Local spine Ca²⁺ (from cited Bywalez 2015): mostly NMDAR-mediated (unblocked by AMPAR EPSP alone), plus HVA Cav contribution gated by the spine spike; APV blocks uncaging-evoked spine ΔF/F to 65 % vs synaptic 50 % [garbled sense: "to 65% versus 50% of control" – from context this is the size of the NMDAR-dependent fraction / block]. q:"because (1) APV blocks uncaging-evoked spine ΔF/F slightly more than synaptic ΔF/F (to 65%"

### H. Morphology / input geometry (Fig 8, Table 1)

41. Regression of threshold spine number against 12 variables (Ca-spike n = 47 spine sets; D-spike n = 20; AP n = 31). **Only Ca²⁺-spike threshold correlates** with (i) **spine distribution** = mean pairwise distance along dendrite between stimulated spines (r² = 0.257, p < 0.001, slope 0.092 [spines per µm, presumably]) and (ii) **number of different branches** the set spans (r² = 0.310, p < 0.001, slope 1.713 spines per additional branch). D-spike and AP thresholds: no significant correlation with anything (trend for AP vs spine distribution r² = 0.077, p = 0.064; vs distance of first branchpoint from MCL p = 0.070). q:"Spine distribution                  0.257          <0.001    0.092     0.970"; q:"# of different branches                0.310          <0.001    1.713     0.993"
42. No dependence on: distance from soma or MCL, number of preceding bifurcations, spine neck length, head size, proximal dendrite diameter, single uEPSP amplitude, age. (Power of most null regressions is very low: 0.03–0.46.)
43. **Actual values of spine distances from soma / MCL, neck lengths, head sizes, branch numbers: not reported in the text** (only as x-axes of Fig 8). Only geometric numbers given: stimulation volume 70×70×~30 µm³; Ca²⁺-spike space constant "at least 60 µm covers the maximum spatial extent of spine sets"; cell bodies 14 ± 12 µm from MCL (described as "mean depth", in the sentence about proximity to MCL — ambiguous whether it is depth below MCL or below slice surface; context favours distance from MCL); spine density 1–2 spines per 10 µm (cited [27]), higher distally.
44. Authors' conclusion: superficial GC dendritic tree is electrotonically compact with strongly isolated spines; clustering helps only the Ca²⁺ spike. q:"granule cell’s dendritic tree is electrotonically compact"

### I. Resting potential

45. Resting Vm: Methods "close to –75 mV" (citing [33]); Introduction says "Vm = – 80 mV". No measured mean ± SD for this dataset is given. q:"hyperpolarized granule cell resting membrane potential Vm = – 80 mV"

---

## 3. Model-relevant parameters

| Parameter | Value | Note |
|---|---|---|
| Temperature | 22 °C | all kinetics are room-temp |
| Resting Vm | ≈ −75 mV (Methods) / −80 mV (Intro) | not measured statistic |
| Holding current limit | ≤ 25 pA | |
| Single-spine somatic uEPSP | 1.4 ± 1.4 mV (n = 272); trial SD ≈ 0.4 mV | supralinear cells 1.1 ± 0.6; linear cells 2.1 ± 0.6 |
| Stimulus | 1–2 ms glutamate pulse, all spines simultaneous | |
| Spines for Ca²⁺ spike | 5.5 ± 2.1 (n = 28); 5.1 ± 1.4 (n = 18); 5.3 ± 2.3 (non-spiking, n = 25) | deterministic at threshold |
| Spines for D-spike | 6.5 ± 2.7 (n = 18) | ≈ supralinearity onset 6.7 ± 2.6 (n = 19) |
| Spines for global AP | 9.0 ± 1.6 (n = 28); 8.9 ± 1.7 (n = 18) | only 34/111 cells; stochastic at threshold; lower limit |
| Somatic Vm at Ca²⁺-spike threshold | −67.8 ± 7.6 mV | i.e. ~7–12 mV above rest; (5.5 × 1.4 mV ≈ 7.7 mV — consistent with linear summation; my arithmetic) |
| Somatic AP threshold | −60.2 ± 8.8 mV | low → distal initiation |
| O/I ratio | ≈ 1 below D-spike (1.03 ± 0.13) → 1.77 ± 0.54 at D-spike; 1.53 ± 0.63 (all) / 1.86 ± 0.52 (supralinear) at AP threshold | |
| D-spike latency (spikelet peak) | 21 ± 19 ms, median 10 ms | |
| AP latency at threshold | 42 ± 40 ms; 2nd spike +86 ± 70 ms | |
| cuEPSP half duration at 8 spines | 90 ± 53 ms; 37 ± 21 ms in APV | peak-to-50 % decay |
| cuEPSP rise time step at D-spike | ≈ +10 ms | |
| Ca²⁺-spike spatial decay | λ = 61 ± 30 µm at threshold; 69 ± 47 µm near AP threshold | ΔF/F, OGB-1; mostly towards soma |
| Ca²⁺-spike detection | dendritic ΔF/F ≥ 8 % (100 µM OGB-1) | noise 5 % |
| Spine ΔCa²⁺ multipliers | ×1.44 at Ca-spike; ×1.75 at D-spike; ×2.03 AP vs EPSP at threshold; ×3.08 AP vs local-only | normalised to mean of 1–4 spines |
| Absolute ΔF/F with AP | spine 84 ± 59 %; dendrite 41 ± 20 % | OGB-1 100 µM (near saturation possible) |
| Channels implied | Spine: AMPAR, NMDAR (dominant Ca²⁺ source, and main driver of Vm supralinearity), Nav (spine spike), HVA Cav. Dendrite: T-type Cav (onset of Ca²⁺ spike; ~26 % of ΔF/F), HVA Cav (Cd-sensitive; remaining dendritic signal), Nav (D-spike; ~25 % of dendritic ΔF/F), putative A-type K⁺ (delay; cited, not tested) | **No conductance densities reported** |
| TTX effect on somatic EPSP amplitude | none | constrains: spine spike must be invisible at soma in amplitude |
| Cav density gradient | "apparently lower in the proximal apical dendrite" (cited [33]) | |
| Spine density | 1–2 per 10 µm (cited [27]); higher distally | |
| Clustering effect | Ca-spike threshold +0.092 spines per µm mean inter-spine distance; +1.7 spines per additional branch | D-spike/AP: none |
| Passive parameters (Rm, Cm, Ri, Rin, τm), spine neck resistance, dendritic diameters | **not reported** in this paper | neck resistance only referred to as "high" (Bywalez 2015) |

---

## 4. Authors' interpretation / proposed functional role

- GC apical dendrites are highly excitable: the full repertoire (local spine spike → regional Ca²⁺ spike → D-spike → global AP) is reachable with < 10 synchronous inputs to the apical dendrite alone.
- **Low threshold for lateral inhibition**: if the regional Ca²⁺ spike (~5 clustered inputs) can release GABA from neighbouring spines, lateral inhibition onset is low; regional Ca²⁺ spikes = substrate for *local* lateral inhibition; "multiple levels of compartmentalization".
- Stepwise increases of spine Ca²⁺ at each threshold could stepwise raise Pr_GABA (~0.3 for local stimulation) — the spine "knows" the dendrite's excitation level; coincident local + nonlocal activity is proposed as the standard scenario for GC-mediated lateral inhibition.
- **D-spikes** (short latency, can repeat at high rates in other species) are proposed as substrate for fast gamma oscillations independent of global APs.
- NMDARs are central: NMDA-spike-like prolongation intertwined with Ca²⁺ and Na⁺ spikes.
- Since ~20 MC/TCs per glomerulus and Pr_glu ≈ 0.5, one glomerular column alone probably cannot fire a GC from dendrodendritic input; needs axon-collateral input or theta bursts; but clustered uniglomerular input might suffice for local Ca²⁺ spikes.
- Ca²⁺ entry decoupled from somatic Vm → multiplexing / spine-independent plasticity (speculative).

---

## 5. Caveats and limitations (critical reading)

1. **Room temperature (22 °C)**; all kinetics/latencies (D-spike 10–20 ms, AP 42 ms, NMDAR decay) and likely thresholds would differ at 35–37 °C.
2. **Juvenile rats (P11–21)**; GC excitability and synapse density change with development (authors note no correlation with age within range, but power 0.04–0.08).
3. **Selection bias**: only superficial GCs near MCL (more excitable than deep GCs — acknowledged); AP threshold number comes from the 31 % of cells that fired (survivor bias → underestimate); Ca²⁺-spike thresholds were however similar in non-spiking cells.
4. **Perfect synchrony (1–2 ms) and spatial clustering** within ≤ 70×70×30 µm — a best case for dendritic spike initiation; real inputs have Pr_glu ≈ 0.5, jitter, and may be dispersed. Only apical EPL spines; no basal/proximal or centrifugal input.
5. **Uncaging ≠ synaptic release**: bypasses presynaptic Pr; extended axial PSF of holographic spots (2.7 µm vs 1.1 µm) may recruit extrasynaptic NMDARs → **NMDAR contribution possibly overestimated** (authors acknowledge). DNI also partially blocks GABA_A receptors (see Lage-Rupprecht 2020) → reduced tonic/phasic inhibition in the slice, possibly raising excitability; not discussed here.
6. **Dye buffering**: 100 µM OGB-1 (high affinity) adds buffer capacity, slows and may saturate Ca²⁺ signals (84 % ΔF/F in spines) → ΔF/F ratios compress large signals; "×2" factors are lower bounds on true ΔCa²⁺ ratios; Ca²⁺-dependent conductances (e.g. K_Ca, CDI) may be perturbed. The 8 % detection threshold means small sub-threshold dendritic Ca²⁺ entry (and its gradedness) is invisible — the Ca²⁺ "spike" is defined optically, with **no electrical signature and no demonstration of all-or-none regenerative behaviour**; it could be a graded T-type/NMDAR-driven Ca²⁺ entry crossing a detection threshold. Null hypothesis not excluded by the data in the text.
7. **D-spike is partly defined circularly** (threshold = onset of supralinear O/I); explicit spikelets in only 7/18 cells; TTX did not significantly change cuEPSP amplitude or O/I overall (only the 6→8 step). The supralinearity is predominantly NMDAR-dependent, so "D-spike causes supralinearity" vs "NMDA-spike with a Nav component" is not cleanly separated.
8. **Undersampling**: usually 2 trials per condition; single uEPSP SD/mean ≈ 0.3; ±0.2 O/I criterion; steps of 2 spines in pharmacology → threshold uncertainty ±1 spine.
9. Mibefradil at 10 µM is not T-type-specific (L-type IC50 18.6 µM; also known off-target effects — general knowledge); it also reduced single-spine ΔF/F by ~26 %, which is unexpected for a purely dendritic T-type role. Cd²⁺ n = 4 cells.
10. Somatic recording only; no dendritic Vm → spike initiation sites, local thresholds and amplitudes are inferred. Space-constant fits are on ΔF/F and mostly on the proximal side.
11. Silent (unstimulated) spines not imaged; **GABA release never measured** → link from Ca²⁺ spike to lateral inhibition is an inference (and Lage-Rupprecht 2020 argues release additionally needs local glutamate/NMDAR activation).
12. Inconsistent n's between text and legends (Fig 4), age range (P11–21 vs PND 11–18), and resting Vm (−75 vs −80 mV).
13. Morphological null correlations have very low statistical power (Table 1 "power" column mostly < 0.35), so "morphology barely matters" is weakly supported.
