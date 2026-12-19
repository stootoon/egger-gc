# Egger (2008) Eur J Neurosci 27:2066–2075
**"Synaptic sodium spikes trigger long-lasting depolarizations and slow calcium entry in rat olfactory bulb granule cells"**

Source text: `scratchpad/txt/Egger2008.txt`. `L###` = line number in that file. In this file pdftotext renders the minus sign as `)` (e.g. `)76 ± 7 mV` = −76 ± 7 mV), µ as `l` (`50 lm` = 50 µM), τ as `s`, Δ as `D`, Ω as `W`. Quotes below are normalised; grep for the digits.

---

## 1. Basic premise and question

By 2005 there was a puzzle: the T-type LTS and the Na action potential both invade the whole GC tree and both produce global Ca entry, so what distinguishes them functionally? This paper compares, in the same cell and location, three events: an AP evoked by somatic current (**sAP**), an AP evoked synaptically by glomerular stimulation (**glAP**), and the **LTS**. The finding is that the synaptic AP, and only the synaptic AP, is followed by a **long-lasting depolarisation (LLD)** and a larger, slower global Ca signal. Pharmacology suggests a chain NMDAR → Ca-activated non-selective cation current (ICAN) → sustained depolarisation → T-type Ca entry. The broader point is that somatically injected spikes miss part of what a real synaptic spike does.

**Preparation**

| Item | Value | Where |
|---|---|---|
| Species / age | Juvenile Sprague–Dawley **or Wistar** rat, P11–16 | L59–60 |
| Prep | Sagittal OB slices, 350 µm | L59 |
| Temperature | Room temperature (~21 °C), all experiments | L81–82 |
| Recording | Somatic whole-cell, mostly current clamp; Axopatch 200B or EPC-9; pipettes 4–8 MΩ, series 10–40 MΩ. Cells held at −70 to −80 mV; rejected if > 30 pA holding | L90–93, L69–72 |
| Internal (CC) | 130 K-methylsulfate, 10 HEPES, 4 MgCl2, 4 Na2ATP, 0.4 NaGTP, 10 Na-phosphocreatine, 2 ascorbate, pH 7.2 | L66–68 |
| Internal (VC) | 125 Cs-methylsulfate, 10 HEPES, 20 TEA, 4 MgCl2, 2.5 Na2ATP, 0.4 NaGTP, 10 Na-phosphocreatine, 2 ascorbate; TTX 500 nM in bath | L77–81 |
| External | 125 NaCl, 26 NaHCO3, 1.25 NaH2PO4, 20 glucose, 2.5 KCl, 1 MgCl2, 2 CaCl2 (slightly different from 2003/2005) | L72–73 |
| Indicator | OGB-1, 100 µM; two-photon 800 nm; line scans at 2 ms | L69, L87, L91–92 |
| Stimulation | Glomerular electrode, 100 µs pulse, set just at AP threshold: **1.9 ± 3.0 mA** (range 0.005–10 mA). sAP: 1 ms, 1 nA somatic | L83–89 |
| Inclusion | Only GCs in which a single glomerular pulse could evoke an AP | L82–84 |
| Analysis | All ΔF/F decays as half-time τ1/2. LLD half-duration = time from LLD onset just after the spike to half its maximum | L146–154 |
| Stats | Wilcoxon matched-pairs; mean ± SD | L158–161 |

---

## 2. Key findings

### Passive properties
1. **Rin = 0.83 ± 0.35 GΩ; Vrest = −76 ± 7 mV; τm "on the order of 30 ms"** (n not given). L93, L65–67: "resistance of the investigated granule cells was 0.83 ± 0.35 GΩ, their resting potential was −76 ± 7 mV". Note Vrest is ~7 mV more negative than in 2003 (−69.3 mV); junction-potential handling is not stated here.

### Electrical signature (Table 1, n = 48 GCs; L117–134)
| | sAP | glAP | p (Wilcoxon) |
|---|---|---|---|
| **AP peak amplitude (mV)** | **38 ± 12** | **29 ± 16** | < 0.001 |
| **Level of ADP / LLD (mV)** | **−55 ± 9** | **−44 ± 9** | < 0.001 |
| **Half-duration of ADP / LLD (ms)**, range | **40 ± 20** (15–102) | **222 ± 257** (28–1400) | < 0.001 |

2. "AP peak amplitude" of 38 mV is small for an amplitude measured from rest; **the paper does not say whether this is absolute peak potential (+38 mV) or amplitude from some baseline**. I could not resolve it from the text.
3. glAP amplitude was not correlated with LLD half-duration or level (r = −0.11 / −0.21) (L138–141).
4. LLD ≈ ten-fold the ADP duration; very variable between cells (L176–180). Plateau present "in more than 90% of GCs tested" (L505–506).
5. **LLD outlasts an LTS-bearing EPSP in the same cell:** EPSP half-duration **150 ± 190 ms** vs LLD **250 ± 280 ms**, ratio **1.62 ± 0.61** (n = 34; p < 0.001) (L316–319, L233–235).
6. Inconsistency: the text twice uses 80 ms as "the upper value of the measured range for the ADP" (L228–230, L277–278), but Table 1 gives the ADP range as 15–102 ms.

### Ca signal after the synaptic AP
7. **(ΔF/F)glAP: 42 ± 23 % in dendrites (n = 89); 38 ± 18 % in spines (n = 67**, excluding synaptically active spines). Spine/dendrite ratio **1.03 ± 0.43** (n = 65). L145–149.
8. **Decay:** spines τ1/2 = **900 ± 580 ms** (n = 37); spine/dendrite ratio **1.14 ± 0.62** (n = 35), n.s. (L150–153).
9. **glAP vs sAP, same location:** amplitude ratio **1.37 ± 0.50** (dendrites, n = 98) and **1.53 ± 1.14** (spines, n = 68), p < 0.001 both (L231–232). Rise time **71 ± 62 vs 15 ± 7 ms** (n = 44; p < 0.001) (L233–235). Decay τ1/2_glAP = **1090 ± 580 ms**; ratio to sAP **1.39 ± 0.60** (n = 67; p < 0.001) (L236–238).
10. **glAP vs LTS, same location:** dendrites **46 ± 22 vs 19 ± 13 %** (n = 62; p < 0.001); spines **45 ± 23 vs 18 ± 11 %** (n = 40; p < 0.001) (L217–221).
11. Rise time, LTS vs glAP: dendrites **112 ± 65 vs 67 ± 54 ms** (n = 20; p < 0.001); spines **83 ± 30 vs 52 ± 24 ms** (n = 16; p < 0.01) (L288–290).
12. Decay, LTS vs glAP: **940 ± 490 vs 1030 ± 580 ms** (n = 20 dendrites; n.s.). Excluding cells with LLD < 80 ms: **1080 ± 480 vs 1320 ± 600 ms** (n = 26 dendrites and spines; p < 0.025) (L223–232).
13. Propagation: Fig. 1C (137 dendritic locations, 48 cells) shows glAP, sAP and LTS amplitudes vs distance from the MCL; all three spread through the tree (L107–108, L213–215). Numerical profile not in the text.

### LLD and Ca decay co-vary
14. τ1/2 of (ΔF/F)glAP correlates with LLD half-duration: **r = 0.54** (70 dendritic locations), **r = 0.53** (39 non-active spines), p < 0.001 (L245–247).
15. Splitting at LLD = 80 ms: "fast" locations τ1/2 = **600 ± 280 ms** (n = 43), like sAP at the same sites (**520 ± 220 ms**); "slow" locations **1340 ± 600 ms** (n = 78); p < 0.001 Mann–Whitney. Slow-group LLD half-duration **310 ± 280 ms** (n = 32) (L244–245, legend L277–281).

### Pharmacology
| Manipulation | LLD half-duration (% ctrl) | (ΔF/F)glAP amplitude (% ctrl) | Other | n, p | Line |
|---|---|---|---|---|---|
| **D-APV 50 µM** | **36 ± 10** | **66 ± 15** (dendrites), **62 ± 25** (spines) | In APV, glAP = sAP: **21 ± 11 vs 21 ± 10 % ΔF/F**; τ1/2 **640 ± 280 vs 690 ± 280 ms** (n = 7) | 6 cells, p < 0.025; 7 + 7 locations, p < 0.01 | L260–270 |
| **D-APV 20 µM**, VC at −80 mV | — | — | EPSC amplitude **101 ± 11 %**, decay τ **97 ± 9 %**: no presynaptic effect | 7 GCs | L278–283 |
| **Flufenamic acid 50 µM** | **63 ± 23** | **64 ± 21** (dendrites), **48 ± 22** (spines) | τ1/2 of glAP Ca to **82 ± 20 %** (p < 0.025, n = 7); sAP τ1/2 101 ± 11 %; ADP, sAP Ca, spike amplitudes unchanged; F0 105 ± 22 / 95 ± 14 %; washout restored LLD (1 expt) | 7 cells, p < 0.025; 7 dendrites p < 0.01; 5 spines p < 0.05 | L299–309, L370–385 |
| FFA 50 µM on **LTS** | — | (ΔF/F)LTS **84 ± 36 %**, n.s. | | 7 dendrites and spines | L314–315 |
| **BAPTA 1 mM** intracellular | "blocked or strongly reduced in all cases" (no number in text) | — | glAP becomes almost identical to sAP after 20 min (Fig. 5F legend) | 6 cells | L323–328, L360–366 |
| **Mibefradil 10 µM** | **unchanged**: control 230 ± 380 ms, ratio **1.17 ± 0.39** | **47 ± 21** | | 12 locations in 6 cells, p < 0.005; LLD n = 6 | L382–393, L237–244 |
| **500 ms prepulse to −50 ± 2 mV** (inactivates T) | **unchanged**: level −56 ± 11 vs −55 ± 11 mV (ratio 1.00 ± 0.04); duration 260 ± 250 vs 250 ± 150 ms (ratio 1.05 ± 0.36) | glAP = sAP after prepulse: **44 ± 19 vs 45 ± 18 %** (6 locations); τ1/2 ratio **1.00 ± 0.09** (5 locations). Without prepulse the glAP/sAP ratio was **1.22 ± 0.14** (p < 0.01) | | 4 cells | L395–410 |

16. In the mibefradil sentence (L383–384) the parenthetical "(42 ± 16% ΔF/F, n = 12 locations in six cells" is ambiguous: I read it as the control amplitude, but the text does not say.
17. FFA did not fully reduce (ΔF/F)glAP to (ΔF/F)sAP in amplitude or decay (L381–383).

### What does *not* evoke the LLD
18. **VDCC Ca entry alone:** voltage-clamp steps from −70 mV in 10 mV increments up to "20 mV" (I read +20 mV), 2 ms or 200 ms, Na and K channels blocked. Long steps above −50 mV evoked Ca currents; **no delayed current after the step** (n = 5; data not shown; **Ca current amplitudes not reported**) (L334–349).
19. **Long suprathreshold current steps:** no plateau or after-firing (n = 54). Prior hyperpolarisation to −90 to −100 mV did not help (n = 8) (L351–361).
20. **sAP and LTS/large EPSPs** do not evoke it (L45–48, L314–320). So NMDAR activation *and* a Na spike are both required (L363–365).

### Voltage dependence
21. (ΔF/F)glAP vs holding potential: **−0.5 ± 0.7 (%ΔF/F)/mV** in 14 dendritic locations, **−0.8 ± 0.9** in 6 spines (rough: lines through 2–3 points). Weaker than sAP in 2003 (−1.2 and −2.1) (L416–422, L498–504).

### Summation of local input with the global glAP
22. 13 of 85 tested spines had local input coincident with a glAP; analysed in 12 (L158–162).
23. syn alone **51 ± 28 %**; glAP alone **33 ± 20 %**; both **84 ± 32 %** (n = 12; p < 0.005 either vs both) (L167–170).
24. Ratio combined/sum = **1.05 ± 0.23**. In 6 of these an LTS accompanied the EPSP (inflating "syn"); excluding them, ratio = **1.21 ± 0.21** (n = 6), "either linear or supralinear" (L170–180).

**Not addressed:** TTX on the glAP Ca signal, NBQX/CNQX, Cd, nifedipine, stores (argued against only via the LLD–Ca correlation, L251–254), buffering, absolute [Ca], temperature.

---

## 3. Model-relevant parameters

| Parameter | Value | Note |
|---|---|---|
| Rin | 0.83 ± 0.35 GΩ | |
| Vrest | −76 ± 7 mV | cf. −69.3 mV in 2003 |
| τm | ~30 ms | |
| sAP peak | 38 ± 12 mV | reference level unclear |
| glAP peak | 29 ± 16 mV | smaller, more variable; consistent with dendritic initiation and attenuation to soma (authors' suggestion, L549–557) |
| ADP after sAP | level −55 ± 9 mV; half-duration 40 ± 20 ms | cf. ADP decay τ 80 ± 50 ms in 2003 |
| **LLD after glAP** | level **−44 ± 9 mV**; half-duration **222 ± 257 ms** (range 28–1400) | ICAN-like plateau; heavy-tailed across cells |
| LLD requirements | NMDAR (APV: duration to 36 %), intracellular Ca (1 mM BAPTA blocks), FFA-sensitive (to 63 %), needs Na spike + synaptic input | AND-gate |
| LLD independent of | T-channels (mibefradil; prepulse inactivation) | |
| T-type share of glAP Ca | ~53 % blocked by mibefradil | |
| "Extra" Ca of glAP over sAP | ×1.37 (dendrite), ×1.53 (spine) in amplitude; ×1.39 in τ1/2 | entirely abolished by APV or by T-inactivating prepulse |
| Ca rise times (100 µM OGB-1) | sAP 15 ± 7 ms; glAP 71 ± 62 (paired) / 67 ± 54 / 52 ± 24 ms; LTS 112 ± 65 / 83 ± 30 ms | |
| Ca half-decay (100 µM OGB-1) | sAP ~520–690 ms; glAP 1090 ± 580 ms; LTS 940 ± 490 ms | |
| Amplitude ranking | glAP 46 % > sAP (~glAP/1.37) > LTS 19 % | same locations |
| HVA activation | Ca currents with 200 ms steps above −50 mV | amplitudes not given |
| T inactivation time constant | "~200 ms" quoted in Discussion (L473–474) citing 2003, where the value was ~290 ms | minor discrepancy |
| Local + glAP in spine | ratio 1.05 ± 0.23 (all), 1.21 ± 0.21 (pure local, n = 6) | mildly supralinear |
| Threshold stimulus | 1.9 ± 3.0 mA | setup-specific |

Morphology, channel densities, ICAN conductance/reversal/Ca-sensitivity: **not reported**.

---

## 4. Author's interpretation

- **Sequence (Fig. 7):** synaptic input + Na spike → Ca entry in active spines via NMDARs and VDCCs → ICAN activation at the synapse → long depolarisation → T-type channels throughout the tree stay active → slow global Ca.
- T-channels "bridge" a local trigger to a global Ca signal; the LLD itself is not a T-current.
- **Function:** the slow global Ca could drive the **asynchronous, ~500 ms GABA release** known at this synapse, complementing IA-based delay mechanisms. Afterwards T-channel inactivation gives a refractory period of hundreds of ms for both LTS and a second plateau.
- **Hierarchy of global signals:** LTS = weak, slow-onset lateral inhibition; glAP = strong, fast-onset plus slow tail.
- At least five spine activation modes: local; LTS; glAP; local + LTS (linear); local + glAP (supralinear).
- AP initiation site unknown; the smaller, variable somatic glAP suggests dendritic initiation in some cells.

---

## 5. Caveats and limitations

- **ICAN identification is by exclusion plus a non-specific drug.** FFA (even at 50 µM) acts on Na channels, gap junctions, Cl channels and possibly NMDARs (acknowledged, L321–323). BAPTA shows Ca-dependence but not channel identity. No reversal potential, no ion substitution, no voltage-clamp isolation of the current.
- **Where ICAN is, and how a local trigger makes a cell-wide depolarisation, is not shown.** The scheme places it at the synapse; nothing localises it. How many spines must be active is unknown, since the stimulus is a compound glomerular volley at spike threshold.
- **T-channel role in the extra Ca rests on mibefradil (also blocks ~50 % of sAP Ca) and on prepulses (n = 4 cells).** The prepulse result is the cleaner one, but a 500 ms depolarisation to −50 mV also changes NMDAR Mg block, driving force and IA availability.
- **APV 50 µM also shortens EPSPs and reduces LTS Ca (2005).** The presynaptic control was done at 20 µM and at −80 mV, where NMDAR current is mostly blocked anyway.
- **Selection bias:** only GCs that spike to a single glomerular pulse (55 % in 2005). The LLD may be specific to strongly connected cells.
- **Huge cell-to-cell variability** (LLD 28–1400 ms; SD > mean). Means are poor summaries; a model should probably treat LLD strength as a distributed parameter.
- **Room temperature, P11–16, 100 µM OGB-1, somatic dialysis** (ICAN is Ca-dependent and the dye is a Ca buffer; 1 mM BAPTA abolishes the LLD, so 100 µM OGB-1 may already attenuate it).
- Vrest here (−76 mV) vs 2003 (−69 mV): at −76 mV T-channels are more de-inactivated, which favours the T-dependent component.
- Single-author paper; several key negatives are "data not shown" (VC steps, n = 5; hyperpolarising prepulses, n = 8).
- The 80 ms vs 102 ms ADP upper bound and the unspecified reference for "AP peak amplitude".
