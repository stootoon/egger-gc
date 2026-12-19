# Ona Jodar, Lage-Rupprecht, Abraham, Rose & Egger (2020) Front Synaptic Neurosci 12:551691

**"Local Postsynaptic Signaling on Slow Time Scales in Reciprocal Olfactory Bulb Granule Cell Spines Matches Asynchronous Release"** (Brief Research Report; doi 10.3389/fnsyn.2020.551691)

Source: `txt/OnaJodar2020.txt` (read in full to the reference list; line numbers refer to that file). **Mean ± SD** throughout (l.192). In the txt "Δ" is rendered as "1" ("1F/F", "1[Na+ ]i", "1GluN1").

---

## 1. Basic premise and question

Recurrent inhibition of mitral cells has a long asynchronous tail (hundreds of ms), and the lab had just shown (Lage-Rupprecht et al. 2020) that even unitary-like uncaging onto a single GC spine evokes GABA release up to ~500 ms later. But unitary EPSPs decay with τ < 50 ms at the soma, so something slower must happen locally in the spine. All previous spine Ca2+ data were recorded with 100 µM OGB-1 (K_d 200 nM), which distorts kinetics. Here they (i) re-measure uncaging-evoked spine **Ca2+** transients with a low-affinity dye (OGB-6F) to get near-physiological kinetics, (ii) measure uncaging-evoked spine **Na+** transients with SBFI to look for persistent cation influx (TRPC/I_CAN or local plateau), and (iii) re-analyse the kinetics of an existing adult-mouse data set (Abraham et al. 2010; glomerular stimulation; WT, GC-specific ΔGluN1, ΔGluA2). The point for a model: the **single-spine postsynaptic signal is slow** (Ca2+ t1/2 ~0.5 s; Na+ plateau ~0.6 s) even without a global spike.

**Preparation**

| Item | Juvenile rat experiments (new) | Adult mouse data (re-analysis of Abraham et al. 2010) |
|---|---|---|
| Species / age | Rat, **PND 11–19** (Ca2+), PND 11–18 (Na+) (l.225, l.259) | Mouse, **PND 36–66**; WT, ΔGluN1, ΔGluA2 (viral Cre in GCs, ≥2 weeks) (l.340–341, l.141–150) |
| Prep | Acute sagittal OB slices, 300 µm (l.143) | Acute OB slices |
| Temperature | **Room temperature 22 °C** (l.152–153) | not restated here (see Abraham et al. 2010) |
| Recording | Somatic whole-cell current clamp; GCs held near **−80 mV**; pipettes 6–7 MΩ (l.152–163) | whole-cell; compound EPSP at soma |
| Internal | 130 K-methylsulfate, 10 HEPES, 4 MgCl2, 2 ascorbic acid, 10 phosphocreatine-di-tris, 2.5 Na2ATP, 0.4 NaGTP + **1 mM SBFI** or **0.1 mM (100 µM) OGB-6F** (l.156–161) | **100 µM OGB-1** (l.341) |
| ACSF | 125 NaCl, 26 NaHCO3, 1.25 NaH2PO4, 20 glucose, 2.5 KCl, **1 MgCl2, 2 CaCl2** (l.150–152) | — |
| Stimulation | **Two-photon uncaging of DNI-glutamate (1 mM, 750 nm)** at single spine head, parameters "similar" to Bywalez et al. 2015; somatic current injection for sAP / 20 APs @ 50 Hz (l.189–199, l.223) | **Glomerular electrical stimulation**; spines searched for responses in GCs below the stimulated glomerulus |
| Imaging | Femto-2D-uncage; 840 nm (OGB-6F) or 800 nm (SBFI); line scans ~1 ms resolution (l.177–204) | two-photon line scans, up to 1,000–1,200 ms post-stim |
| Analysis | Rise time = 20–80 %; **t1/2 = time from peak to half-max**; SBFI: 10 % ΔF/F = 22.3 mM (l.162–173) | Response probability = detected responses / N stimulations (N = 14 ± 5 in WT) (l.174–178) |

---

## 2. Key findings

### A. Background values restated in the Introduction (from earlier papers — cite the originals when using)

1. Unitary EPSPs (spontaneous or TPU) are AMPAR+NMDAR mediated and decay "with a time constant <50 ms" at the GC soma (Bywalez et al. 2015) (l.98–102).
2. Endogenous Ca2+ buffer capacity in GC spines **κE ~120**; extrusion rate **γ ~500 s⁻¹ at RT** (Egger & Stroh 2009). Quote: "(∼120) ... extrusion from the spine cytosol is sluggish (rate γ ∼500 s−1 at RT)" (l.119–121).
3. Juvenile rat glomerular-stim spine Ca2+ (100 µM OGB-1; Egger et al. 2005): amplitude **~40 % ΔF/F**, rise within **~80 ms**; ~2/3 of spines decay by half within ~600 ms, ~1/3 "slow spines" with half durations > 1.5 s (l.123–127, l.70–72).
4. Unitary postsynaptic Ca2+ entry is "mainly mediated by NMDA receptors, with additional contributions by low- and high voltage activated Ca2+ channels and ... CICR"; Mg2+ relief via local "spine spike"; native GC AMPARs not Ca2+-permeable (l.75–81).
5. Asynchronous GABA release after unitary TPU lasts **up to ~500 ms** (Lage-Rupprecht et al. 2020) vs **> 1 s** in classical DDI protocols (l.95–97, l.459–460).

### B. TPU-evoked spine Ca2+ with low-affinity dye (100 µM OGB-6F, K_d ≈ 8 µM) — Fig. 1

6. Spine head (ΔF/F)TPU: amplitude **24 ± 9 %**, rise time (20–80 %) **55 ± 32 ms**, half duration **t1/2 = 445 ± 225 ms**; n = 11 spines. Quote: "of 24 ± 9%, a mean rise time of 55 ± 32 ms and a mean half duration t1/2 of 445 ± 225 ms (n = 11 spines" (l.226–227).
7. **Strictly localised to the spine head**: adjacent dendritic shaft **2 ± 1 %**; dendrite/spine ratio **0.09 ± 0.03**. Quote: "amplitude in adjacent dendritic shaft 2 ± 1%, ratio vs. spine head 0.09 ± 0.03" (l.229–230).
8. Averaged transient t1/2 **~550 ms** vs **~100 ms** for the single-bAP-evoked transient in the same spines (n = 8 of the 11). Quote: "averaged transient yielded a t1/2 of ∼550 ms" and "(n = 8, t1/2 of averaged 1F/F ∼100 ms" (l.232–234). ⇒ synaptic (TPU) spine Ca2+ decays ~5× more slowly than AP-evoked Ca2+ in the same spine when dye buffering is minimal. (Amplitude of the sAP-evoked OGB-6F transient: **not reported** numerically.)
9. Rise times not different from the OGB-1 TPU data set of Bywalez et al. 2015: **76 ± 57 ms, median 60 ms, n = 42**, P = 0.19 (Mann–Whitney) (l.238–241).
10. **No "slow spines"** (t1/2 > 1.5 s) with OGB-6F, also not in an additional excluded set of n = 12 spines (l.484–486). Authors suggest slow spines under OGB-1 reflect a Ca2+-dependent extrusion mechanism that is not engaged when Ca2+ is buffered.
11. Absolute Δ[Ca2+]: **not reported** (ΔF/F only).

### C. TPU-evoked spine Na+ (1 mM SBFI) — Fig. 2

12. Spine head −(ΔF/F)TPU = **4.9 ± 1.4 %**, converted to **Δ[Na+]i ≈ 10 mM**; n = 13 spines in 11 GCs. Quote: "had a mean amplitude of −(1F/F)TPU = 4.9 ± 1.4%" (l.258); "yielded a mean increase 1[Na+ ]i by ∼10 mM" (l.268–270). (4.9 % × 2.23 mM/% = 10.9 mM by their calibration.)
13. **Also present in the adjacent dendritic shaft**: dendrite/spine amplitude ratio **0.56 ± 0.38** (P < 0.001 vs spine). Quote: "mean amplitude ratio dendrite/spine 0.56 ± 0.38 of spine signal; P < 0.001" (l.263–264).
14. Kinetics in spine: rise time **250 ± 130 ms**; half duration **t1/2 = 890 ± 770 ms**, "including frequently observed plateau-like phases". Quote: "The average rise time was 250 ± 130 ms and the half duration t1/2 = 890 ± 770 ms in the spines" (l.270–271). Averaged spine signal shows an initial **plateau-like phase of ~600 ms**; dendrite signal mirrors the spine kinetics (l.300–303). (Abstract: "t1/2_Δ[Na+]i ∼1,000 ms".)
15. Spines were at **99 ± 35 µm** from soma with **neck length 5.9 ± 3.3 µm** (n = 12); no correlation of amplitude with distance or neck length, nor of spine/dendrite ratio with neck length (Fig. 2C legend l.287–289; l.294–298).
16. Comparison with bAP: 20 APs @ 50 Hz in a subset of the same spines gave (ΔF/F)50Hz = **−7.9 ± 3.1 %** (n = 9). Quote: "(1F/F)50H z = −7.9 ± 3.1% n = 9" (l.313). They extrapolate a single-AP signal of "(ΔF/F)AP ≈ –0.4 %, t1/2 ≈ 1.7 s" (Fig. 2A legend, l.344) and state the single-AP Na+ influx "was on the order of 0.4 mM" (l.311), i.e. TPU signal "~20-fold higher ... (∼10 vs. ∼0.4 mM)" (l.494–497).
   - **⚠ Unit inconsistency in the paper**: 7.9 %/20 = 0.4 **% ΔF/F**, which by their own calibration is **≈ 0.9 mM**, not 0.4 mM. The fold-ratio from the raw ΔF/F is 4.9/0.4 ≈ **12×**, not 20×. Either way TPU ≫ single bAP.
17. For comparison they cite hippocampal spine synaptic Na+ transients: t1/2 ~20 ms, ~5 mM (Miyazaki & Ross 2017) (l.306–307, l.503–506).
18. No pharmacology was done on the Na+ or OGB-6F signals in this paper (no TTX, APV, NBQX, TRPC blockers) — the source of the Na+ plateau is **inferred**, not shown.
19. Somatic voltage: "evidence for plateau-like states within GC spines could not be gathered from our somatic current clamp recordings" (l.472–473). uEPSP amplitudes for these experiments: **not reported**.

### D. Adult mouse spine Ca2+ responses to glomerular stimulation (100 µM OGB-1) — Figs 3–4

20. **WT**: responses strictly localised to spine heads; **response probability Pr = 0.10 ± 0.06** (n = 13 spines). Quote: "estimated response probability Pr 0.10 ± 0.06, n = 13 spines" (l.350, l.369). Compare ~0.5 in juvenile rat (l.508–509: "Pr (0.1 vs. 0.5)").
21. **WT time to peak (TTP)**: **420 ± 440 ms**, range starting at 20 ms, n = 14 events; 2 further events peaked beyond the 1,000 ms scan; including those, **TTPmin = 540 ± 510 ms**. Quote: "average time to peak (TTP) 420 ± 440 ms, beginning with 20 ms, n = 14 events" (l.373–374). TTP uncorrelated with amplitude (r = 0.32, P = 0.11). Slowly rising signals "never observed in the adjacent dendrite".
22. Single bAP-evoked transients in the same WT spines (9 of 13): **rise time 15 ± 4 ms**. Quote: "9 of the 13 spines, with mean rise times of 15 ± 4 ms" (l.369).
23. **ΔGluN1** (NMDAR-deficient GCs): TTP **580 ± 260 ms** (from 200 ms; n = 13 events; 4 beyond scan), **TTPmin = 740 ± 350 ms**; not different from WT (K–S P = 0.09). **Pr = 0.18 ± 0.15** (n = 7 spines), n.s. vs WT. Quote: "1GluN1 TTP 580 ± 260 ms, beginning with 200 ms, n = 13 events" (l.373–374). ⇒ slow rise does **not** require NMDAR Ca2+ entry.
24. **ΔGluA2** (Ca2+-permeable AMPARs): larger ΔF/F (amplitude distribution differs from WT, K–S P < 0.001; numeric amplitudes **not reported in text**); TTP **680 ± 250 ms** (from 400 ms; n = 7 events; **13 events beyond scan**); **TTPmin = 960 ± 270 ms** (K–S P < 0.02 vs WT). **Pr = 0.24 ± 0.13** (n = 8 spines; P = 0.006 in text, P = 0.0018 in Fig. 4A legend — **inconsistent**). Quote: "1GluA2 TTP 680 ± 250 ms, beginning with 400 ms, n = 7 events; 13 events with peak beyond scan" (l.404–406).
25. Link to output (from Abraham et al. 2010, MC hyperpolarisation after 20 APs @ 50 Hz): recurrent inhibition **t1/2 ~1,150 ms in ΔGluA2 vs ~600 ms in WT**; ΔGluN1 no significant change in duration, mild amplitude reduction. Quote: "(1GluA2: half duration t1/2 ∼1,150 ms; WT: t1/2 ∼600 ms)" (l.420).
26. Such delayed/slow-rising postsynaptic Ca2+ was "not observed in young rat GC spines" (l.543–544) → proposed developmental up-regulation.

### Things asked for but NOT in this paper

- Absolute [Ca2+] changes: not reported. Decay *time constants*: not reported (half-durations only).
- EPSP/uEPSP amplitudes and kinetics for these cells: not reported (only cited τ < 50 ms).
- Direct pharmacology of the slow signals: none. TRPC involvement: hypothesised, untested here.
- T-type / HVA / Nav / store contributions: only cited from earlier work; CICR proposed (not tested) for the adult slow rise.
- Global plateau/LLD: not measured here. Plasticity, paired-pulse: not addressed.

---

## 3. Model-relevant parameters

| Parameter | Value | Notes / source |
|---|---|---|
| Spine Ca2+ transient after unitary-like input (near-unbuffered) | ΔF/F 24 ± 9 % (OGB-6F 100 µM); rise 20–80 % 55 ± 32 ms; t1/2 445 ± 225 ms (avg trace ~550 ms) | juvenile rat, RT; target for spine Ca2+ dynamics *time course* |
| Spine Ca2+ transient after single bAP (same spines) | t1/2 ~100 ms (avg trace) | near-unbuffered decay for a brief Ca2+ pulse ⇒ consistent with κE ~120, γ ~500 s⁻¹ (τ ≈ (1+κE)/γ ≈ 0.24 s; my arithmetic, order-of-magnitude only) |
| Ca2+ compartmentalisation | dendrite/spine = 0.09 ± 0.03 | spine neck isolates Ca2+ (buffered D_Ca ~15 µm²/s cited in the 2017 paper) |
| Spine Δ[Na+] after unitary-like input | ΔF/F 4.9 ± 1.4 % ≈ 10–11 mM; rise 250 ± 130 ms; t1/2 890 ± 770 ms; plateau ~600 ms | requires persistent Na+ influx for hundreds of ms (AMPAR/NMDAR/Nav alone too brief) |
| Dendrite/spine Δ[Na+] ratio | 0.56 ± 0.38 | large — hard to reconcile with pure diffusion from a point source through a 6 µm neck; see caveats |
| Single-bAP spine Δ[Na+] | 0.4 % ΔF/F (≈ 0.9 mM by calibration; paper says "0.4 mM") | extrapolated from 20 APs @ 50 Hz: 7.9 ± 3.1 % (n = 9) |
| Spine neck length | 5.9 ± 3.3 µm (n = 12) | two-photon estimate, juvenile rat; "∼6 µm" |
| Spine distance from soma | 99 ± 35 µm | |
| Spine head size | "similar radius as the dendrite" (Egger & Stroh 2009) | cited (l.486–487) |
| Spine neck resistance | "predicted as ≥1 GΩ" (Bywalez et al. 2015) | cited (l.508–509); unit symbol dropped in txt ("≥1 G") |
| Endogenous buffer capacity κE | ~120 | cited (Egger & Stroh 2009) |
| Ca2+ extrusion rate γ | ~500 s⁻¹ at RT | cited (Egger & Stroh 2009) |
| NMDAR Ca2+ current duration | "expected to recede within less than 200 ms" | cited (l.463–465) |
| uEPSP decay at soma | τ < 50 ms | cited (Bywalez et al. 2015) |
| Asynchronous release window after unitary TPU | up to ~500 ms | cited (Lage-Rupprecht et al. 2020) |
| Release (response) probability MTC→GC spine | ~0.5 juvenile rat vs 0.10 ± 0.06 adult mouse | the adult value is an estimate from few events with noise |
| Adult mouse: delay/TTP of spine Ca2+ | 420 ± 440 ms (20 to > 1,000 ms) | NMDAR-independent; enhanced by Ca2+-permeable AMPARs → candidate CICR process |
| GC holding/resting potential | ~−80 mV | l.153–154 |
| Baseline [Na+]i | stated as 15 mM | but see caveat 3 (internal solution as listed contains only ~5.4 mM Na+) |

---

## 4. Authors' interpretation / proposed functional role

- With minimal dye buffering, local unitary-like input produces spine Ca2+ and Na+ elevations lasting **hundreds of ms**, "well compatible with asynchronous output" (window up to ~500 ms after unitary input).
- The Na+ signal is far larger and longer than expected from AMPAR/NMDAR currents plus a spine spike → postulate a **persistent Na+ entry** outlasting receptor activation: (a) local **TRPC1/4** activation downstream of NMDARs (by analogy with the global LLD in Stroh et al. 2012), and/or (b) a **local UP state / plateau potential** confined to the spine and filtered by the neck so that it is invisible at the soma; possibly Na+-dependent Src up-regulation of NMDARs as positive feedback.
- Large dendritic Na+ signal: attributed to large spine-head volume, weak Na+ extrusion, or the persistent-entry mechanism also being present in the shaft; dendritic Nav judged unlikely to contribute since a single spine's depolarisation is strongly attenuated in the dendrite.
- Absence of "slow spines" with low-affinity dye → slow spines under OGB-1 may reflect a Ca2+-dependent extrusion mechanism that is disabled by strong buffering.
- In adult mouse, an additional delayed, slowly rising spine Ca2+ signal (NMDAR-independent, enhanced by Ca2+-permeable AMPARs) — proposed **CICR triggered by VGCCs/CP-AMPARs**, developmentally up-regulated — provides another substrate for late release.
- Function: slow signals are too slow for odour discrimination per se (< 500 ms) and are suggested to serve learning/plasticity and to shape network oscillations. GC spines do "parallel processing on multiple time scales".

---

## 5. Caveats and limitations (critical reading)

1. **Brief report, small n, no pharmacology**: n = 11 spines (Ca2+), 13 spines (Na+). The central mechanistic claim (TRPC or local plateau) is untested — no APV/TTX/TRPC blockers/knockouts on the Na+ signal. Treat the "persistent Na+ influx" as an inference [Medium Confidence] and its molecular identity as [Speculative].
2. **Single-AP Na+ unit slip**: "0.4 mM" appears to be 0.4 % ΔF/F (≈ 0.9 mM). The "20-fold" comparison should be ~12-fold. Also note Ona-Jodar 2017 gives ~0.77 mM/AP by the same extrapolation in dendrites.
3. **Baseline [Na+]i**: the internal solution listed here uses phosphocreatine-**di-tris** (not Na-phosphocreatine as in the 2017 paper), giving only ~5.4 mM Na+ (2×2.5 Na2ATP + 0.4 NaGTP), yet the text says "Na+ concentration of 15 mM in the internal solution" (l.252). Either the Methods list is inaccurate for the SBFI experiments or baseline Na+ was lower than assumed; with the linearised calibration the Δ conversion is nominally baseline-independent only within 15–50 mM.
4. **Uncaging ≠ synaptic release**: TPU with 1 mM DNI-glutamate may activate extrasynaptic receptors and deliver a longer/larger glutamate transient than a vesicle; DNI-glutamate (like other caged glutamates) may also antagonise GABA_A receptors — relevant because reciprocal/feedback inhibition onto the spine could otherwise truncate the signal. Uncaging "parameters similar" to Bywalez et al. but the uEPSP sizes here are not reported, so "unitary-like" cannot be verified for this data set. A prolonged glutamate presence would itself prolong Na+ and Ca2+ signals.
5. **Dendritic Na+ ratio 0.56 ± 0.38** with a ~6 µm neck is surprising (authors agree). Alternative explanations they do not exclude: uncaging spill onto the shaft or neighbouring spines; SBFI signal contamination from the out-of-focus/neighbouring structure; the measured structure not being fully resolved. This weakens the claim that the signal is a purely local spine phenomenon.
6. **SBFI at 1 mM, low SNR**: slow, noisy transients; t1/2 = 890 ± 770 ms has SD ≈ mean; dendritic kinetics mostly unmeasurable. Photodamage or dye-related slowing during long uncaging/imaging sessions is not excluded; calibration is from somata (see 2017 notes).
7. **Room temperature, juvenile rat (P11–19)**: extrusion (pumps, NCX) is strongly temperature dependent; t1/2 values will be shorter at 35 °C. OGB-6F at 100 µM still adds some buffering (κ_dye ≈ 100/8 ≈ 12 at low Ca2+, small relative to κE ~120 — my estimate).
8. **AP-evoked vs TPU-evoked Ca2+ kinetics** compared on averaged traces ("∼100 ms" vs "∼550 ms"); no paired statistics on t1/2 given. The comparison also conflates source duration (NMDAR current lasting up to ~200 ms) with clearance.
9. **Adult mouse re-analysis**: retrospective, different species/age/dye (100 µM OGB-1, which slows and distorts rise/TTP) and stimulation (glomerular, compound, polysynaptic) than the rat experiments. Very few events (WT 14–16 events from 13 spines at Pr ~0.1; N = 14 ± 5 trials per spine) → Pr estimates and TTP distributions are fragile; many events truncated by the scan window (esp. ΔGluA2: 13 of 20). Delayed **presynaptic** firing of MTCs (long-latency glomerular activity) is a serious alternative for "slow rise"; the authors' argument against it (that ΔGluA2 wouldn't change presynaptic timing) is indirect — larger signals in ΔGluA2 simply make late small events detectable.
10. Viral knockouts are **partial** (mosaic), identified by reporter fluorescence; completeness of protein loss in each recorded spine is assumed.
11. P-value inconsistency for Pr WT vs ΔGluA2 (0.006 in text vs 0.0018 in legend).
12. Statements on κE, γ, neck resistance, uEPSP decay, asynchronous release window are **citations**, not new measurements — go to Egger & Stroh 2009, Bywalez et al. 2015, Lage-Rupprecht et al. 2020 for the primary numbers.
