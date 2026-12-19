# Lage-Rupprecht, Zhou, Bianchini, Aghvami, Mueller, Rózsa, Sassoè-Pognetto & Egger (2020) eLife 9:e63737

**Presynaptic NMDARs cooperate with local spikes toward GABA release from the reciprocal olfactory bulb granule cell spine**

Source text: `(pdftotext of the Zotero PDF) LageRupprecht2020.txt`. Quotes `q:"…"` are verbatim from that file (whitespace-normalised). All values mean ± SD (stated in Methods), non-parametric tests (Wilcoxon paired; Mann-Whitney unpaired).

**IMPORTANT text-extraction garbling in this file** (quotes reproduce the garbled form so they can be grepped):
- `μ` is rendered as `m`: "50 mM" = 50 µM, "25 mM D-APV" = 25 µM, "1 mM w-conotoxin" = 1 µM ω-conotoxin, "mm" = µm, "100 mM OGB-1" = 100 µM. Genuinely millimolar values (ACSF/internal recipes "(in mM)") are unaffected. **"1 mM DNI" is therefore ambiguous in the txt** (1 mM or 1 µM); 1 mM is the plausible reading (Mueller & Egger used 0.6 mM DNI; Aghvami 2022 does not restate it) — verify against the PDF.
- Minus signs are frequently dropped: "holding potential of 70 mV" = −70 mV (cf. "Vhold = – 70 mV" elsewhere and Aghvami 2022 Fig 1D legend "−70 mV, +10 mV").
- `Δ` → `D` ("D_area", "DF/F"), `Ω` → `W` ("MW", "GW"), `≈` → `»`, `→` → `!`, `↔` → `$`.

---

## 1. Basic premise and question

Reciprocal MC↔GC dendrodendritic inhibition had been demonstrated only with strong stimulation (MC depolarised to 0 mV for 20–50 ms, often in 0 Mg²⁺), which floods the EPL with glutamate; and paired MC–GC recordings had never shown functional GC→MC transmission. Bywalez et al. 2015 had shown that a unitary input triggers a Nav-dependent local "spine spike" that gates HVA Ca²⁺ channels — suggesting the spine is a "mini-neuron" — but whether **a single, purely local input actually releases GABA back onto the MC** was unknown. The authors uncaged glutamate (2P) at a single GC spine apposed to a proximal lateral dendrite of a voltage-clamped MC and recorded uncaging-evoked reciprocal IPSCs (urIPSCs), then tested dependence on Nav, HVACC and NMDAR. They found release at Pr ≈ 0.3, requiring Nav **and** HVACC **and** NMDAR; simulations and immunogold EM support NMDARs sitting at the GABAergic release site ("presynaptic NMDARs"). Consequence proposed: GABA release needs glutamate bound at that spine → GC lateral inhibition only onto *co-active* MCs.

### Preparation

| Item | Value | Quote |
|---|---|---|
| Species | Juvenile rat: Wistar or VGAT-Venus transgenic, either sex | q:"w-Tg(SLc32a1-YFP*)1Yyan) of either sex (P11 – P19)" |
| Age | P11–P19 (physiology); EM: 3-month-old rats (n = 4) | q:"labeling was performed on cryosubstituted rat olfactory bulbs (n = 4 animals, 3 months" |
| Slices | Acute **sagittal** OB slices, 300 µm | q:"Sagittal olfactory bulb brain slices (thickness 300 mm)" |
| Temperature | Incubation 33 °C 30 min; **experiments at room temperature (22 °C)** | q:"Experiments were performed at room temperature (22˚C)" |
| ACSF (mM) | 125 NaCl, 26 NaHCO3, 1.25 NaH2PO4, 20 glucose, 2.5 KCl, **1 MgCl2**, 2 CaCl2 | q:"All experiments were performed at physiological" |
| Recording | **MC somatic whole-cell voltage clamp** at +10 mV (main; Cs-methanesulfonate internal, 1 NaCl → E_Cl ≈ −130 mV per Aghvami 2022) or −70 mV (initial; high-Cl⁻ backfill → E_Cl ≈ +16 mV per Aghvami 2022); QX-314 10 mM inside; pipettes 5–6 MΩ. MC current clamp for AHP experiments (K-methylsulfate internal). MCs with leak > 200 pA discarded. | q:"main body of experiments, near the reversal potential of ionotropic glutamate receptors" |
| Dyes | MC: Alexa 594 50 µM. Control GC imaging: OGB-1 100 µM (+ Alexa 594 50 µM), or OGB-6F 100 µM | q:"Alexa 594 (red, 50 mM)" |
| Stimulation | **Single-spot 2D two-photon uncaging** of DNI-glutamate (750 nm, **1 ms pulse**, ≈ 15 mW at site), spot 0.2–0.5 µm from MC dendrite/GC spine head (Venus-labelled GC spines as guide); in 8 of 44 successful MCs (18 %; WT rats) "blind" uncaging at 4 spots along the dendrite. Depth 10–30 µm. 1 TPU per min in example; stability protocol 0.033 Hz. | q:"The uncaging pulse duration was 1 ms"; q:"wise the visibility of spines in the Venus-VGAT rats was compromised) and the uncaging power was" |
| Location | All uncaging sites proximal, **< 50 µm from MC soma** | q:"All uncaging spots were located proximally, at distances < 50 mm from the MC soma" |
| DNI | 1 mM (see garbling note), closed 12 ml circuit, ≥ 10 min wash-in | q:"DNI was used in 1 mM concen-" |
| Drugs | TTX 500 nM; ω-conotoxin MVIIC 1 µM (N/P/Q-type; + cytochrome C 1 mg/ml); D-APV 25 µM; bicuculline 50 µM; gabazine 20 µM; 10 min wash-in | L863–866 |
| Simulation | NEURON GC model of Aghvami et al. 2019 (ModelDB 244687); 5-state NMDAR (Destexhe 1998); HVACC from Hemond 2008 adjusted | L1015–1018 |

---

## 2. Key findings

### A. Evidence that a single spine releases GABA (urIPSCs; Fig 1)

1. **Responses detectable in ~30 % of tested MCs (total n = 166 MCs; 44 successful)**, and in responsive cells only in a subset of trials. q:"Responses were detectable in ~ 30% of tested"; q:"n = 44 MCs). In most experiments, a single uncaging spot was positioned near the region of interest"
2. **GABAergic**: bicuculline 50 µM blocked triggered responses completely (n = 7 MCs, p < 0.01). q:"which invariably blocked responses completely (Figure 1C, n = 7 MCs, p<0.01, Wilcoxon test)"
3. **urIPSC amplitude: 12 ± 8 pA (n = 32 MCs at +10 mV)**, smaller than spontaneous IPSCs **22 ± 12 pA** (n = 14 MCs; p < 0.001, Mann-Whitney). At −70 mV (TTX-control subset): 7.8 ± 3.6 pA (n = 5); at +10 mV in that subset 15.4 ± 12.4 pA (n = 7). q:"The amplitude of triggered urIPSCs was on average 12 ± 8 pA (in n = 32 MCs clamped to +10"; q:"(sIPSCs, n = 14 MCs; 22 ± 12 pA; p<0.001, Mann-Whitney test"; q:"control amplitudes for 70 mV: 7.8 ± 3.6 pA, n = 5 MCs; for +10 mV: 15.4 ± 12.4 pA, n = 7 MCs)"
4. **DNI itself partially blocks GABA_A receptors**: sIPSC amplitude reduced to 0.47 ± 0.16 of control (n = 14, p < 0.001); sIPSC frequency increased 1.9 ± 1.2-fold (baseline 4.5 ± 2.1 Hz). So true unitary IPSCs are ~2× larger than measured. q:"0.47 ± 0.16 of control (n = 14 MCs, p<0.001, Wilcoxon test"; q:"increased the basal frequency by on average 1.9 ± 1.2 times (mean value before DNI: 4.5 ± 2.1 Hz"
5. **Release probability Pr_GABA = 0.34 ± 0.11 (range 0.13–0.60; n = 44 MCs)**, estimated from 5–30 TPU trials per cell (mean reported as "7.5 ± 1.7 stimulations"). Authors regard it as an *upper limit* (DNI disinhibition → possible homeostatic up-regulation; detection bias toward high-Pr connections; developmental down-regulation). q:"The average release probability from the reciprocal spine was estimated as Pr_GABA = 0.34 ± 0.11"; q:"(Figure 1E, range 0.13–0.60, based on n = 44 MCs"; q:"release probability Pr_GABA was estimated based on 5–30 TPU samplings with a mean of 7.5 ± 1.7"
6. **Whole-microcircuit efficiency**: with Pr_Glu ≈ 0.5–0.75, P_reciprocal = Pr_Glu · Pr_GABA ≈ 0.2. q:"microcircuit can be estimated as Preciprocal = Pr_Glu . Pr_GABA » 0.2"
7. **Latencies** (from TPU onset; n = 36 MCs in Fig 1E; not normally distributed): first peak **within 10 ms (n = 13 MCs)**; second peak **around 30 ms (n = 19 MCs in range 10–50 ms)**; delayed tail (n = 3 MCs). **Fastest urIPSCs within 2 ms** of TPU onset. Discussion says "~30 % of urIPSCs occurred within 10 ms" (13/35 = 37 % by my count of the Results numbers — minor inconsistency) and "10–30 ms" for the next group (Results: 10–50 ms). Temporal jitter window of a given connection: 3 ± 2 ms (n = 35 MCs). q:"post TPU onset (n = 13 MCs), a second peak around 30 ms (n = 19 MCs within the range 10–50 ms)"; q:"fastest urIPSCs were detected within 2 ms"; q:"repetitively occurred within the same time window (width 3 ± 2 ms, n = 35 MCs)"
8. **Asynchronous release** in the 500 ms after TPU vs 500 ms before (n = 27 MCs, p < 0.001 both): integrated activity Δ_area **+0.50 ± 0.55** relative to pre; event number **+0.25 ± 0.37** relative to pre (pre: 2.40 ± 1.83 pAs; 26.1 ± 14.9 events — the unit/window of the event count is unclear; 26 events per 500 ms would be 52 Hz, inconsistent with 4.5 Hz baseline ×1.9; probably summed over trials — **unclear in text**). Still significant after subtracting the synchronous urIPSC area (p < 0.005). **Total duration of recurrent inhibition 179 ± 137 ms (range 32–533 ms, n = 26 MCs).** q:"mean increase of integrated activity D_area + 0.50 ± 0.55 relative to ‘pre’ value"; q:"duration of recurrent inhibition was on average 179 ± 137 ms (range 32–533 ms, n = 26 MCs"
9. **Stability**: last vs first responses ≥ 10 min apart: ratio 0.95 ± 0.15 (n = 7 MCs, p = 0.74). q:"(Figure 1F, n = 7 MCs, ratio last to first 0.95 ± 0.15, p=0.74, Wilcoxon test)"
10. **Spine specificity of TPU (GC Ca²⁺ imaging controls)**: stimulated spine (ΔF/F)_TPU = 52 ± 22 %; neighbouring non-stimulated spine (4.1 ± 2.2 µm away, range 1.5–6.8 µm; n = 11 pairs) 2 ± 2 % (p < 0.002); dendrite between 1 ± 2 % (n.s. vs 0). Spine:dendrite ΔF/F ratios 46:2 (OGB-1 100 µM; Bywalez 2015) and 24:2 (OGB-6F 100 µM; Ona Jodar 2020). q:"While the mean amplitude (DF/F)TPU in the stimulated spine set (DF/F)TPU = 52 ± 22% was similar to"; q:"stimulated spine heads 4.1 ± 2.2 mm, range 1.5–6.8 mm"; q:"transients in the non-stimulated spines (amplitude 2 ± 2%, p<0.002 vs stimulated spine"
11. Estimated physiological impact: fast IPSC "on the order of 5 pA" near MC rest after correcting for DNI block and E_Cl; with R_in 100 MΩ → ≤ 0.5 mV somatic hyperpolarisation per spine. q:"tions close to the MC resting potential the size of the fast IPSCs is on the order of 5 pA"; q:"will exert a somatic hyperpolarization of at best 0.5 mV"

### B. Pharmacology of urIPSCs (Figs 2–4)

Drug effects are computed on averaged amplitudes scaled by success rate (so they include changes in Pr).

| Blocker | urIPSC amplitude (fraction of control) | Δ_area (fraction of control) | sIPSC frequency | sIPSC amplitude | Corr. of urIPSC reduction with sIPSC-frequency reduction |
|---|---|---|---|---|---|
| **TTX 500 nM** (Nav) | **0.17 ± 0.34** (n = 12 MCs, p < 0.005, Cohen's d = 2.54) | 0.28 ± 0.21 (n = 10, p < 0.005) | 0.24 ± 0.17 (n = 10, p < 0.005) | 1.36 ± 0.68 (n.s.) | r = 0.23, p = 0.26 (n = 10) |
| **ω-conotoxin MVIIC 1 µM** (N/P/Q HVACC) | **0.08 ± 0.14** (from 11.3 ± 5.7 pA; n = 8 MCs, p < 0.005, d = 6.6) | 0.39 ± 0.23 (n = 9, p < 0.005) | 0.53 ± 0.15 (n = 7, p < 0.01) | 1.00 ± 0.12 (n.s.) | r = 0.38, p = 0.19 (n = 7) |
| **D-APV 25 µM** (NMDAR) | **0.22 ± 0.21** (from 13.8 ± 8.6 pA; n = 10 MCs, p < 0.002, d = 3.7; range 0.00–0.68; every cell reduced) | 0.40 ± 0.28 (n = 10, p < 0.003) | 0.27 ± 0.23 (n = 10, p < 0.005) | 0.93 ± 0.29 (p = 0.19) | r = 0.23, p = 0.26 (n = 10) — *identical r and p to the TTX entry; possible copy error in paper or coincidence* |
| Bicuculline 50 µM | complete block (n = 7) | — | 0.13 ± 0.10 (n = 6, p < 0.01) | — | — |

Effects of TTX, CTX and APV on amplitude and Δ_area were statistically indistinguishable from each other (CTX vs TTX p = 0.35 / 0.15; APV vs TTX p = 0.12 / 0.19; APV vs CTX p = 0.08 / 0.47).

Quotes: q:"0.17 ± 0.34 of control (Figure 2D, n = 12 MCs, p<0.005, Cohen’s d = 2.54, Wilcoxon test"; q:"Materials and methods; Figure 2D, n = 10 MCs, p<0.005)"; q:"0.24 ± 0.17 of control"; q:"to a fraction of 0.08 ± 0.14 of con-"; q:"trol (from a mean amplitude of 11.3 ± 5.7 pA; n = 8 MCs, p<0.005, Cohen’s d = 6.6"; q:"0.22 ± 0.21 of control (from a mean amplitude of 13.8 ± 8.6 pA, n = 10 MCs, p<0.002"; q:"to a variable degree (range 0.00–0.68 of control)"; q:"While APV also substantially reduced sIPSC frequency, to 0.27 ± 0.23 of control"

12. **Conclusion**: Nav → HVACC activation is required (classical "mini-neuron" release), **and** NMDAR activation is also required; neither alone suffices.

### C. Independent (non-uncaging) evidence: MC AP afterhyperpolarisation (Fig 4E,F)

13. Single MC AP AHP at −70 mV: amplitude −9.2 ± 2.2 mV (n = 18), half duration 43 ± 25 ms (n = 13). **APV reduces AHP amplitude to 0.86 ± 0.11 of control** (p < 0.0001; 17/18 MCs; d = 0.86); half duration unchanged (1.02 ± 0.42). Gabazine 20 µM alone: to 0.71 ± 0.10 (n = 7; p = 0.08 vs APV). **Occlusion**: second drug (APV after GBZ or vice versa) gives no further reduction (0.97 ± 0.09 of first-drug amplitude, n = 12, p = 0.16). q:"tude DVm = – 9.2 ± 2.2 mV (n = 18) and a mean half duration t1/2 = 43 ± 25 ms (n = 13)"; q:"0.86 ± 0.11 of control (p<0.0001, Wilcoxon test, Cohen’s d = 0.86; reduction in 17 of 18 MCs)"; q:"(to 0.71 ± 0.10 of control, n = 7 MCs, p=0.08 vs APV, Mann-Whitney test, not shown)"; q:"(0.97 ± 0.09 of amplitude in the presence of first drug, n = 12 MCs, p=0.16, Wilcoxon test"
    - Context: in juvenile rat the synaptic part of the AHP is only ~20–30 % relative to the K⁺ component (Duménieu 2015, cited).

### D. The presynaptic-NMDAR argument

14. **Logic**: (i) Bywalez 2015: NMDAR Ca²⁺ entry into the spine is independent of Nav (AMPAR EPSP alone relieves Mg²⁺ block because of the high neck resistance), yet (ii) blocking Nav or HVACC abolishes release, and (iii) blocking NMDARs — which does *not* prevent the spine spike — also abolishes release. Hence NMDAR Ca²⁺ and HVACC Ca²⁺ must *cooperate* at the release sensor → requires temporal overlap + co-localisation (< 100 nm).
15. **Temporal overlap (simulation, Fig 5)**: the spine spike transiently boosts the NMDAR Ca²⁺ current (further Mg²⁺ unblock during upstroke/overshoot) — a fast NMDAR "Ca²⁺ spikelet" that starts before the HVACC current and overlaps with it; text: "tightly overlaps with it within >1 ms" [sic — likely "<1 ms"/"~1 ms" garbled or original wording; **check PDF**]. With release ∝ [Ca]⁴ the summed currents give an "overlap bonus"; without Navs (NMDAR current un-boosted) the cooperative effect is negligible. Robust to 50–200 % variation of R_neck, g_AMPA, g_Na/K as long as a spine spike occurs; larger g_AMPA or R_neck → earlier activation and more overlap. The Nav-boost contributes almost nothing to total NMDAR-mediated ΔF/F (explains why Bywalez 2015 saw no Nav effect on NMDAR Ca²⁺). q:"mediated Ca2+ spikelet begins even before the HVACC-mediated current and tightly overlaps with"; q:"proportional to the fourth power of local D[Ca2+]"
16. **Model nominal values** (Aghvami 2019 model): **R_neck = 1.7 GΩ, g_AMPA = 2000 pS, g_Na = 0.5 S/cm²** (varied with g_K proportionally). q:"model are 1.7 GW, 2000 pS and 0.5 S/cm2 respectively"
17. **Ultrastructure (immunogold EM, adult rat; Fig 6)**:
    - Symmetric (GABAergic, GC→MC) and asymmetric (glutamatergic, MC→GC) profiles on the same spine are **contiguous in 44 %** and **< 100 nm apart in a further 36 %** of n = 60 cases. q:"ous (44% of n = 60 cases, examples Figure 6A2, A3, cumulative plot Figure 6B) or closer than 100"
    - **GluN1 gold density**: non-synaptic spine membrane 50 particles / 84.5 µm / 138 segments = **0.6 /µm**; symmetric 70 / 32.7 µm / 120 profiles = **2.1 /µm**; asymmetric 394 / 28.6 µm / 111 profiles = **13.8 /µm**. Symmetric > non-synaptic, p = 0.000029 (K-S). q:"symmetric profiles (mean 2.1 particles/mm) and 394 particles along 28.6 mm of 111 asymmetric pro-"
    - **GluN2A/B**: non-synaptic 5 / 10.0 µm / 24 = **0.5 /µm**; symmetric 89 / 14.0 µm / 46 = **6.4 /µm**; asymmetric 96 / 6.1 µm / 25 = **15.7 /µm**; symmetric > non-synaptic p = 0.000048. Symmetric labelling stronger for GluN2A/B than GluN1 (p = 0.00042). q:"membrane segments (mean 0.5 particles/mm), 89 particles along 14.0 mm of 46 symmetric profiles"
    - Radial distribution: at symmetric synapses, particles lie mainly on the **GC side** (mirror image of asymmetric synapses, where the peak is just inside the GC postsynaptic membrane + cleft); few particles > 20 nm on the MC side → not MC autoreceptors at release sites.
    - Segment lengths (GluN1): non-synaptic 610 ± 400 nm (n = 138), symmetric 270 ± 120 nm (n = 120), asymmetric 260 ± 110 nm (n = 111) — useful as active-zone/PSD profile lengths. q:"symmetric profiles (GluN1: mean non-synaptic segment length: 610 ± 400 nm, n = 138; symmetric"
18. **Stated consequence**: any GABA output from a GC spine requires glutamate at that spine; a back-propagating/global GC AP alone (which looks like a spine spike in Vm) would *not* release GABA ("except perhaps for GC action potential bursts"). Offered as the explanation for the failure to find GC→MC connections in paired recordings. q:"AP is rather unlikely to cause release of GABA by itself"
19. Acknowledged counter-evidence: GCL stimulation evokes MC inhibition even in APV (Chen 2000; Egger 2003; Arevian 2008) — authors suggest residual release or other inhibitory inputs.

---

## 3. Model-relevant parameters

| Parameter | Value | Note |
|---|---|---|
| Temperature | 22 °C | |
| [Mg²⁺]o / [Ca²⁺]o | 1 mM / 2 mM | |
| Glutamate stimulus | 1 ms uncaging pulse, single spine | calibrated to unitary Ca²⁺ transients (Bywalez 2015) |
| Spine (ΔF/F)_TPU, 100 µM OGB-1 | 52 ± 22 % (this study); spine:dendrite 46:2 (OGB-1), 24:2 (OGB-6F) | Ca²⁺ confined to spine head |
| Pr_GABA (per local activation) | 0.34 ± 0.11 (0.13–0.60) | upper limit per authors |
| Pr_Glu (MC→GC) | ≈ 0.5–0.75 (cited) | |
| P_reciprocal | ≈ 0.2 | (Aghvami 2022 uses 0.15) |
| urIPSC latency | min ≤ 2 ms; mode 1 < 10 ms (n = 13), mode 2 ~30 ms (10–50 ms, n = 19), tail (n = 3) | from TPU onset; RT |
| Asynchronous release | detectable to 500 ms; total duration 179 ± 137 ms (32–533 ms) | |
| urIPSC amplitude | 12 ± 8 pA at +10 mV (in DNI, ~50 % GABA_A block); 7.8 ± 3.6 pA at −70 mV (high Cl⁻) | → g ≈ 170 pS (Aghvami 2022) |
| Physiological unitary IPSC / IPSP | ~5 pA; ≤ 0.5 mV for R_in 100 MΩ | estimate (Aghvami 2022 simulation gives much smaller IPSP, ~0.03 mV) |
| Release requirements | Nav (TTX → 0.17), N/P/Q HVACC (CTX → 0.08), NMDAR (APV → 0.22) — AND-like | |
| Release sensor assumption | ∝ [Ca]⁴; Ca source ≤ 100 nm from sensor | assumption/literature, not measured |
| R_neck (model) | 1.7 GΩ | from Aghvami 2019 |
| g_AMPA (model) | 2000 pS | from Aghvami 2019 |
| g_Na (model, spine) | 0.5 S/cm² (with coupled g_K) | from Aghvami 2019 |
| NMDAR model | 5-state (Destexhe 1998) | |
| HVACC model | Hemond 2008, adjusted | |
| NMDAR immunogold density (GluN1 / GluN2A/B) | asym 13.8 / 15.7; sym 2.1 / 6.4; non-syn 0.6 / 0.5 particles/µm | relative presynaptic:postsynaptic NMDAR ≈ 0.15–0.4 (my ratio) |
| Active zone / PSD profile length | sym 270 ± 120 nm; asym 260 ± 110 nm | adult rat |
| AZ–PSD separation | contiguous 44 %; < 100 nm 36 % | |
| MC AHP | −9.2 ± 2.2 mV; t½ 43 ± 25 ms; GABA_A part ≈ 29 % (GBZ), NMDAR-dependent part ≈ 14 % | juvenile rat, RT |
| MC sIPSC | 22 ± 12 pA (pre-DNI, +10 mV), 4.5 ± 2.1 Hz | |
| GC passive properties, spine geometry, channel densities other than above | not reported here (see Aghvami 2019 / Bywalez 2015) | |

---

## 4. Authors' interpretation / proposed functional role

- The reciprocal spine is a functional **mini-neuron**: AMPAR EPSP → Nav spine spike → HVACC → GABA release, with fast (≥ 2 ms) and asynchronous (to 500 ms) components, at physiological Mg²⁺ from a single input.
- **Presynaptic NMDARs gate output**: release needs coincident NMDAR- and HVACC-mediated Ca²⁺ in the same microdomain. Therefore output is *synapse-specific and activity-dependent*: only spines whose MC partner has just released glutamate can release GABA.
- Predicts little or no GC-mediated lateral inhibition from activation of a single glomerular column; **lateral inhibition "on demand" between co-active columns** (coincidence of nonlocal GC spike with local glutamate). Proposed role: binding/synchronising co-active glomerular columns (gamma), sparing inactive columns; cortical glutamatergic inputs to spines might similarly enable output (speculative).
- Low Pr_GABA (~0.3) leaves room for boosting by coincident non-local spikes (extra spine Ca²⁺; cf. Mueller & Egger 2020).
- Reconciles older DDI literature: long depolarising steps recruit NMDAR-dependent, TTX-insensitive release via EPSP summation; short steps rely on the spine spike.
- Explains the absence of GC→MC unitary connections in paired recordings.
- Behavioural consistency (cited): GC-specific GluN1 knock-down slows mixture discrimination by ~60 ms, Nav knock-down by ~85 ms.

---

## 5. Caveats and limitations (critical reading)

1. **Room temperature, juvenile (P11–19)**; latencies and Pr will differ at physiological temperature/age (authors expect Pr to decrease with age). EM is from 3-month-old rats — different age from physiology.
2. **Low yield and selection**: responses in ~27–30 % of 166 MCs; Pr estimated only from responders with on average ~7.5 trials (range 5–30) → large binomial uncertainty per cell (e.g. 0.13 ≈ 1/7.5), floor effects, bias to high-Pr connections. The reported SD of trial number ("7.5 ± 1.7") is hard to reconcile with a 5–30 range.
3. **Detection of urIPSCs on a high spontaneous background (several Hz, increased by DNI)** via visual inspection of repeated time-locked events; false positives possible, particularly for long-latency events (authors concede).
4. **DNI blocks ~50 % of GABA_A current and disinhibits the network** — raises ambient glutamate/excitability; Pr could be homeostatically elevated; ambient glutamate could pre-load NMDARs.
5. **Uncaging over-activates NMDARs** relative to synaptic release (~65 % vs ~50 % NMDAR share of spine ΔF/F) and may reach extrasynaptic/presynaptic NMDARs that synaptic glutamate might not reach as effectively. The AHP control addresses this only partially: the APV effect there is small (14 % of AHP) and **cannot distinguish presynaptic NMDARs from postsynaptic NMDAR contributions to GC spine depolarisation/Ca²⁺** or from network effects (MC autoreceptors, GC excitation via other pathways).
6. **Pre- vs postsynaptic NMDAR is not separable pharmacologically.** Bath APV blocks all NMDARs. The claim that APV "does not prevent GC spine spike generation" relies on Bywalez 2015, not on measurements here; an alternative null: NMDAR current contributes depolarisation or bulk Ca²⁺ needed for release without being in the active-zone nanodomain. The EM shows NMDARs *at/near* symmetric membranes (2.1–6.4 vs 13.8–15.7 particles/µm at PSDs), which is supportive but, given 44 % contiguity of AZ and PSD and ~20–30 nm immunogold resolution, lateral spill-over of PSD labelling into adjacent symmetric profiles is hard to exclude from the text alone.
7. **Simulation is illustrative, not quantitative**: NEURON cannot resolve nanodomain [Ca²⁺]; overlap is assessed only as FWHM timing, amplitudes ignored (authors say so); 4th-power rule is assumed.
8. The strong inference "a global GC AP alone cannot release GABA" is **not tested directly** (no GC AP + MC IPSC experiment); contradicted in part by GCL-stimulation studies in APV (acknowledged) and qualified by "except perhaps for bursts".
9. All three blockers also cut sIPSC frequency by 47–76 %, i.e. strong network effects; lack of correlation with urIPSC reduction (n = 7–10, r ≈ 0.2–0.4) is weak evidence of independence (low power). Identical r/p reported for TTX and APV correlations.
10. TTX experiments mix −70 mV (n = 5, K⁺/Cs⁺ high-Cl internal) and +10 mV (n = 7) recordings; SD of TTX effect is large (0.17 ± 0.34) — some cells apparently retained substantial responses in TTX (cf. "Sodium channel activation is required for *most* urIPSCs").
11. Only **proximal (< 50 µm)** MC lateral-dendrite synapses were tested; the GC partner (cell type confirmation, superficial vs deep GC, which spine) is unidentified — VGAT-Venus labels all GABAergic processes; identity as GC spines is by morphology/location and APV sensitivity (PV cells argued to lack NMDAR component).
12. Voltage clamp at +10 mV with Cs/QX-314 in a large MC: imperfect space clamp; amplitude → conductance conversions are approximate.
13. The Pr here is for *local* activation with uncaged glutamate that is always "present"; it cannot be transferred unmodified to release triggered by a nonlocal spike.
