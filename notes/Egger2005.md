# Egger, Svoboda & Mainen (2005) J Neurosci 25(14):3521–3530
**"Dendrodendritic synaptic signals in olfactory bulb granule cells: local spine boost and global low-threshold spike"**

Source text: `scratchpad/txt/Egger2005.txt`. `L###` = line number in that file. Quotes are verbatim except that pdftotext glyphs are normalised (`⫾`→±, `⌬`→Δ, `⫺`→−, `␶`→τ, `␮`→µ); grep for the plain digits.

---

## 1. Basic premise and question

The 2003 paper used somatic current injection. Here the question is what *synaptic* input from mitral/tufted cells does to GC spines and dendrites when the GC does not fire a Na spike. Two things were unknown: (i) whether a single M/TC input produces a Ca signal confined to one spine, and from which sources; (ii) what carries TTX-insensitive lateral inhibition, and whether it is regional ("dendritic subunits") or cell-wide. They stimulated a single glomerulus and imaged spines and adjacent dendrite. They found a strictly spine-confined signal (NMDAR + VDCC + CICR) and, with larger EPSPs, an all-or-none T-type low-threshold spike (LTS) that was always global. The two summate roughly linearly in a spine.

**Preparation**

| Item | Value | Where |
|---|---|---|
| Species / age | Juvenile Sprague Dawley rat, P11–15 | L73–74 |
| Prep | Sagittal OB slices, 350 µm | L73 |
| Temperature | Room temperature, 21 °C, all experiments | L86–87 |
| Recording | Somatic whole-cell **current clamp**, Axopatch 200B; pipettes 4–7 MΩ, series 10–35 MΩ; junction potential −5 mV. Cells needing > 20 pA holding rejected | L93–95, L83, L102 |
| Solutions | Same internal and ACSF as 2003 (K-methylsulfate; 1 Mg / 2 Ca) | L76–83 |
| Indicator | OGB-1, 100 µM; two-photon 810 nm; line scans at 2 ms resolution | L78–80, L108 |
| Stimulation | ACSF-filled glass electrode (~1 MΩ) **in a glomerulus**; 0.01–10 mA; GC patched vertically below. Intensity set where the EPSP just saturates; subthreshold intensities used in cells that could spike | L96–102, L136, L182–184, L204–205 |
| Inclusion | EPSP > 5 mV. Each spine tested with ≥ 10 stimuli at 0.1 Hz, often paired (20 ms) during search | L104–106, L112–115 |
| Analysis | S/N > 2 for amplitude/failure analysis; synaptic decay reported as half-duration τ1/2, not exponential τ | L204–214 |
| Stats | Wilcoxon matched-pairs; mean ± SD unless stated | L152–156 |

Mitral-cell control: rest ≈ −60 mV (n = 8); 7 of 8 fired at 10 mA, always a single spike (L137–141).

---

## 2. Key findings

### Basic numbers
1. **Resting potential ≈ −70 mV** (L178–180, citing 2003); in the voltage-dependence set **−72 ± 3 mV** (n = 24) (L466–467). Rin, τm: not reported here.
2. **EPSP at the chosen intensity: 23 ± 10 mV.** L193–194: "the average EPSP amplitude was 23 ± 10 mV (Fig. 3E)".
3. **Hit rate:** 60 of 599 tested spines responsive, in 42 of 90 cells (L195–197). 5 of these below the MCL (L201).
4. **Na APs could be evoked synaptically in 55 % of GCs** (L203–204).
5. No rundown of local responses: 91 ± 11 % of baseline after 15 min (n = 4 spines) (L126–130).

### Local synaptic spine signal
6. **Stochastic, failure rate 47 ± 28 %** (range 5–90 %); a lower bound (L209–212, L207–209).
7. **Amplitude (ΔF/F)syn = 40 ± 21 %** (range 15–130 %; n = 34 spines). L221–222. The text also says "**median, 55%**", which is hard to reconcile with a mean of 40 % and a right-skewed range — **possible typo in the paper; treat the median with suspicion**.
8. **Confined to the spine head:** adjacent dendrite **3 ± 4 %**. L287–289.
9. No correlation between spine location and amplitude (r = 0.01) (L286–287).
10. **Slow rise: 84 ± 28 ms** (range 40–138 ms; n = 22), vs sAP transient **15 ± 7 ms** (87 dendritic locations). L226–229.
11. **Decay:** in 28 of 39 spines, τ1/2_syn = **600 ± 300 ms**, similar to τ_sAP = **610 ± 360 ms** (r = 0.65, p < 0.005). In the other 11, τ1/2 > 1500 ms ("slow spines", often with high spontaneous activity). L236–245.

### Pharmacology of the local signal
| Manipulation | (ΔF/F)syn, % of control | (ΔF/F)sAP same spines | EPSP amplitude | n, p | Line |
|---|---|---|---|---|---|
| **APV 50 µM** | **51 ± 17** | 97 ± 20 | 97 ± 11 (p > 0.2; n = 11) | 9 spines; p < 0.002 | L350–359 |
| **Thapsigargin 10 µM** (10 min) | **57 ± 21** | 78 ± 8 | 102 ± 8 (n = 5) | 5; p < 0.05 | L357–370 |
| **APV 50 µM + Ni2+ 100 µM** | **7 ± 10** (mean ΔF/F 2 ± 3 %) | — | 80 ± 16 (p > 0.09) | 5; p < 0.05, χ² | L384–397 |
| **APV added on top of thapsigargin** | **41 ± 16** of thapsigargin-alone | — | — | 4 | L410–411 |
| **Thapsigargin 10 µM + APV 50 µM** | **29 ± 13** | 84 ± 30 (n = 5) | 96 ± 25 | 6; p < 0.05 Mann–Whitney | L414–418 |
| **Mibefradil 10 µM** (at ~−70 mV) | **71 ± 10** | — | — | 5; p < 0.05 | L429–432 |

12. APV sped the EPSP decay: "99 ± 53 vs 38 ± 13 ms, or 43 ± 12% of control; n = 11; p < 0.002" (L342–343). The sentence order is ambiguous but arithmetic implies **control 99 ms → APV 38 ms**. What "decay" is (τ or half-width) is not specified.
13. APV sped the rise of (ΔF/F)syn to 63 ± 33 % of control (p < 0.05; n = 6); no effect on sAP rise (106 ± 21 %) (L344–346).
14. Thapsigargin: no consistent effect on rise (86 ± 23 %), no change in F0 (99 ± 27 %; n = 7) (L364–377).
15. Mibefradil: no effect on rise of syn (101 ± 22 %) or sAP (103 ± 33 %) transients (L432–434).
16. **Signal remains spine-confined in APV** (L350–351), so the VDCC component is also local.
17. **AMPAR Ca entry excluded** because APV + Ni leaves nothing (L401–403).
18. **Stores are engaged by CICR, not mGluR/IP3** (inferred from APV + Ni abolishing the signal) (L398–401). T-channels are unlikely to trigger CICR: thapsigargin reduced the sAP signal (**78 ± 8 %**, n = 4) but not the LTS signal (**97 ± 18 %**, n = 3 cells) (L455–460).
19. Authors' bookkeeping in the Discussion: T-channels carry "**all of the LTS-mediated and ~30% of the local synaptic Ca2+ signal** ... as well as ~50% of sAP-mediated" (L563–565).

### Voltage dependence of the local signal
20. **Hyperpolarisation to −80 to −90 mV strongly inhibited (ΔF/F)syn** in all cells (n = 9 spines in 7 cells; p < 0.001, Kruskal–Wallis). Size of the reduction is in Fig. 7 only: **not reported numerically**. L477–479.
21. **Depolarisation to −60 to −50 mV gave no increase**; a plateau (L486–488, L465–466). F0 unchanged (106 ± 22 %; n = 22 measurements in 9 spines) (L468–470). Interpretation: VDCC inactivation offsets the gain in NMDAR current.
22. Somatic EPSP amplitude grew with hyperpolarisation but did not compensate the holding shift (L480–482).

### Low-threshold Ca spike (LTS)
23. Seen in **48 cells** with larger EPSPs: Ca in dendrites *and* spines (L248–250).
24. **All-or-none:** near threshold, trial-to-trial flips (n = 17 cells); ΔF/F steps discontinuously with EPSP size (L255–261).
25. **EPSP with vs without LTS, same cell, same stimulus:** amplitude **34 ± 8 vs 23 ± 5 mV**; half-duration **84 ± 37 vs 66 ± 32 ms** (n = 13 cells; p < 0.001 both). L262–266. (Fig. 3F legend says n = 12 cells — minor mismatch.) Across cells the distributions overlap (L268–273).
26. **Spine = dendrite:** spine amplitude **23 ± 16 %**; spine/dendrite ratio **1.05 ± 0.49** (n = 80) (L275–278).
27. **Smaller than sAP in the same dendritic location: 22 ± 17 vs 42 ± 25 %** (n = 137; p < 0.001) (L299–301).
28. **Rise time 88 ± 54 ms** in dendrites (n = 53), **85 ± 53 ms** in spines (n = 36) (L303–304).
29. **Decay:** τ1/2 = **900 ± 520 ms** dendrites (n = 38), **820 ± 410 ms** spines (n = 22), vs sAP τ = 710 ± 350 and 690 ± 380 ms at the same sites (p < 0.01, p < 0.02) (L305–310). Note this compares a half-duration with an exponential τ.
30. **Always global.** "we never observed the calcium spike signal (ΔF/F)LTS to be restricted to a small dendritic region or dendritic branch only" (L289–290).

### Pharmacology of the LTS
| Manipulation | (ΔF/F)LTS, % of control | EPSP | n, p | Line |
|---|---|---|---|---|
| **Mibefradil 10 µM** | **16 ± 11** (dendrites), **9 ± 8** (spines) | amplitude 94 ± 10 % (n = 5, n.s.); half-duration **81 ± 41 → 53 ± 38 ms** (n = 5; p < 0.05) | n = 8 and 6; p < 0.01, p < 0.025 | L322–329 |
| **APV 50 µM** | **58 ± 12** | amplitude 99 ± 11 %; duration to **41 ± 12 %** (n = 6) | 9 dendrites and spines; p < 0.005 | L334–338 |
| **Thapsigargin 10 µM** | 97 ± 18 | — | 3 cells | L457–458 |

31. Authors' reading: T-channels generate the LTS; NMDARs prolong the depolarisation and so increase T-channel Ca, with little direct NMDAR Ca in the dendrite (L339–342).
32. Legend mismatches: Fig. 4B says n = 14 locations (9 dendrites, 5 spines) vs text n = 8 and 6; Fig. 4C/D and Fig. 5/6 legends say "**10 µM APV**" whereas the text says **50 µM** throughout. Unresolved from the text.

### Summation of local and global signals
33. In 12 spines, per-trial 2×2 design: local only **34 ± 10 %**; LTS only **33 ± 13 %**; both **74 ± 26 %** (p < 0.002 for either vs both). L491–492.
34. **Ratio combined/(sum of parts) = 1.11 ± 0.16** (n = 12): approximately linear (L492–497).
35. In other active spines where an LTS always accompanied the input: spine **74 ± 30 %**, dendrite **25 ± 14 %** (n = 12) (L497–501).

### Morphology
36. **Spine neck length 2.6 ± 1.3 µm** (n = 19), from 10 × 10 µm frame scans at 128 × 128 pixels. L428–430: "was 2.6 ± 1.3 µm (n = 19) (data similar to that of Woolf et al., 1991a)".

**Not addressed:** NBQX/CNQX, Cd, nifedipine, TTX on the local signal (the "spine spike" question is left open, L524–531); Na-spike signals; IA; endogenous buffering; absolute [Ca]; long-lasting depolarisations.

---

## 3. Model-relevant parameters

| Parameter | Value | Note |
|---|---|---|
| Vrest | ~−70 mV; −72 ± 3 mV (n = 24) | |
| Spine neck length | 2.6 ± 1.3 µm (n = 19) | light microscopy; pixel ≈ 0.08 µm but optical resolution coarser |
| Neck diameter, neck resistance, head size | not reported | authors argue Rneck "considerably higher" than pyramidal spines; no number |
| Compound EPSP at soma (saturating glomerular stim) | 23 ± 10 mV | not unitary |
| Unitary EPSP | not reported | |
| EPSP sub- vs supra-LTS | 23 ± 5 → 34 ± 8 mV; half-duration 66 ± 32 → 84 ± 37 ms | LTS adds ~11 mV and ~18 ms at the soma |
| LTS threshold (somatic Vm) | not reported as a number | Fig. 3B plots ΔF/F vs peak depolarisation; value not in text |
| Release/response failure rate per spine | 47 ± 28 % (lower bound) | |
| Local spine Ca: source split at −70 mV | NMDAR-dependent ~50 %; store (CICR) ~43 %; Ni-sensitive VDCC = remainder after APV+thapsigargin ~29 %; T-type ~29 % | fractions overlap (CICR is downstream of NMDAR and VDCC entry); they do not add to 100 % |
| Local spine Ca kinetics (100 µM OGB-1) | rise 84 ± 28 ms; τ1/2 600 ± 300 ms | dye-slowed |
| Spine → dendrite Ca spill | 3 ± 4 % vs 40 ± 21 % | |
| NMDAR contribution to EPSP | decay 99 → 38 ms in APV; amplitude unchanged | constrains NMDA/AMPA ratio and NMDA kinetics at RT |
| LTS Ca amplitude | 22 ± 17 % ΔF/F; ~half of sAP (42 ± 25 %) | uniform over the tree |
| LTS Ca kinetics | rise 88 ± 54 ms; τ1/2 900 ± 520 ms | |
| LTS dependence | T-type (mibefradil: to 9–16 %); NMDAR sets duration (APV: to 58 %) | |
| Local + LTS in a spine | linear, ratio 1.11 ± 0.16 | |
| Voltage dependence of local signal | suppressed at −80 to −90 mV; flat from −70 to −50 mV | shape only; numbers in Fig. 7 |

Channel densities and kinetics: not reported.

---

## 4. Authors' interpretation

- **Local signal = substrate for pure self-inhibition.** One M/TC activates one spine; Ca and, by inference, voltage stay in the spine head. Because VDCCs with the same properties sit on spine and dendrite, confinement of a VDCC-mediated signal implies **electrical compartmentalisation by the long neck** ("local passive boosting or spine spike"). A regenerative spine event is raised as a possibility but they note that if it exists it need not be Na-dependent, since recurrent inhibition survives TTX.
- **LTS = subthreshold global signal**, candidate for TTX-insensitive lateral inhibition. They looked for regional signals and did not find them, but explicitly allow that in vivo shunting, different input patterns, or development could produce them.
- **Coincidence of local input and LTS** roughly doubles spine Ca: proposed as a Hebbian associative signal within the reciprocal spine.
- T-channels as a gain control for lateral inhibition, gated by slow/respiratory or centrifugal input.

---

## 5. Caveats and limitations

- **Electrical compartmentalisation is inferred, not measured.** No voltage imaging; the argument is "VDCC Ca is in the spine but not the dendrite". An alternative they only partly address is that the VDCC component in the spine is small and sits near the detection floor in the dendrite, where volume is larger.
- **The VDCC component is defined by subtraction and by Ni 100 µM**, which does not separate T, R or other HVA types. Mibefradil 10 µM (n = 5) is the only evidence for T specifically, with the same selectivity concerns as in 2003.
- **Small n for every pharmacological arm** (4–9 spines), no washout possible (cells die at 25–45 min, L134–137), so drug effects are before/after in the same spine with only a 4-spine rundown control.
- **Selection:** only 10 % of spines responded; only cells with EPSP > 5 mV; analysis restricted to S/N > 2. The amplitude distribution is biased upward and the failure rate downward.
- **Stimulus is a compound glomerular volley.** The 23 mV EPSP reflects many synapses; "single M/TC input" at the imaged spine is plausible (stochastic, all-or-none) but not demonstrated. Number of co-active spines is unknown, which matters for interpreting the LTS threshold.
- **LTS "always global" is limited by sampling** along one apical dendrite in juvenile slices at RT, with the soma patched and dialysed.
- **Room temperature, P11–15, 100 µM OGB-1** (buffering compresses amplitudes, slows decays; linear summation could partly reflect indicator behaviour, though they state signals were below saturation).
- **Thapsigargin** also cut the sAP signal by 22 %, so some of its effect on the synaptic signal may be non-specific.
- Mean/median inconsistency for (ΔF/F)syn, the 10 vs 50 µM APV legend mismatch, and n mismatches between text and legends.
- Comparison of τ1/2 (synaptic, LTS) against exponential τ (sAP) is apples to oranges: τ1/2 = 0.69 τ for a single exponential, so the "slower" LTS decay is larger than the raw numbers suggest.
