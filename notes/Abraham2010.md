# Abraham et al. 2010 — Synaptic inhibition in the olfactory bulb accelerates odor discrimination in mice

*Neuron 65:399–411. Primary research (genetics + slice imaging + in vivo/in vitro physiology + behaviour). Source text: `txt/Abraham2010.txt`. Figures absent, legends present; Supplemental Information (Figs S1–S6, supplemental methods) is NOT in the file.*

**Text-quality warnings.**
- Minus signs and "~"/"Δ" symbols were dropped by pdftotext (e.g. membrane potentials print as "61.3 ± 6.0 mV"; "required 50 ms less" was "∼50 ms"; "GluA2DGCL" = GluA2ΔGCL).
- The passage reporting **recurrent IPSPs after GluN1 deletion** (txt lines ~659–683) is interleaved with Figure 7 axis labels; the sentence can be reconstructed but read it with care.
- Quotes are verbatim, short; they may be split across lines. Grep for a 3–5 word fragment.

---

## 1. Basic premise and central claims

**Premise.** Mice discriminate dissimilar odours in ~200 ms but need 70–100 ms more for very similar mixtures (Abraham et al. 2004). Models say GC-mediated inhibition of mitral cells refines odour representations. If so, changing the strength of that inhibition should change the extra time needed for similar odours.

**Design.** Change Ca2+ entry at GC glutamate receptors in opposite directions, restricted to the GC layer of the adult bulb (AAV-Cre injected into floxed mice), and follow the consequence at four levels: spine Ca2+ → mitral cell inhibition → behaviour.

**Logical chain.**

| Step | GluA2 deletion (AMPARs become Ca2+ permeable) | GluN1 deletion (NMDARs lost) |
|---|---|---|
| Spine Ca2+ transient | **larger** (shown) | **smaller, less variable** (shown) |
| Recurrent inhibition of mitral cells | **larger** in vivo and in vitro (shown, significant) | **"tendency to be reduced"** in vitro (trend only, Fig. S6C) |
| Mixture discrimination time | **faster** by ~54 ms | **slower** by ~62 ms |
| Simple-odour discrimination time | unchanged | unchanged |
| Accuracy, learning, memory | unchanged | unchanged |

**Conclusion drawn.** "inhibition of mitral cells controlled by granule cell glutamate receptors results in fast and accurate discrimination of similar odors" — i.e. inhibitory gain at the dendrodendritic synapse sets processing time bidirectionally, moving along the speed axis of the speed–accuracy trade-off without changing accuracy.

**What is shown vs inferred.** Shown: both manipulations change spine Ca2+ and discrimination time in opposite directions; GluA2 deletion increases recurrent IPSPs. Inferred: that the behavioural change is *caused by* the change in mitral cell inhibition; that GluN1 deletion reduces inhibition; anything about lateral inhibition.

---

## 2. Key facts and numbers stated

### Background stated in the Introduction

1. Simple odours discriminated "in as little as 200 ms"; similar mixtures need "70–100 ms longer" (Abraham et al. 2004).
2. "tens of mitral cells being associated with a single glomerulus"; GCs are "the most numerous type of inhibitory axonless interneurons in the OB" (Shepherd et al. 2007).
3. GC iGluRs are AMPA and NMDA type (Montague & Greer 1999; Sassoè-Pognetto & Ottersen 2000); GluA2 makes AMPARs Ca2+ impermeable (Seeburg et al. 2001) and is "functionally present in GCs at the dendrodendritic synapse" (Isaacson 2001; Jardemark et al. 1997).
4. Ca2+ through GC iGluRs "can trigger the release of GABA" (Chen et al. 2000; Halabisky et al. 2000; Isaacson 2001).
5. GC anatomy numbers (cell counts, GC:MC ratio, spine density, neck length, dendrite length): not reported.

### Genetic manipulations

6. **Method:** stereotaxic AAV-Cre (chimeric AAV1/2; CMV enhancer/chicken β-actin promoter) into the GC layer of GluA2(2lox) or GluN1(2lox) mice at **P21–28**; four injection spots, "around 200 to 400 nl" each. Titre 3.3 × 10^12 particles/ml.
7. **GluA2ΔGCL — fraction of GCs infected:** "42% ± 3%" Cre/NeuN colocalisation (mean ± SEM, n = 14 samples, seven mice), 5–6 weeks after injection. Authors note turnover means the fraction was "likely to be higher at the beginning".
8. **GluA2 protein (whole-OB immunoblot):** "74% ± 8%" of control (n = 103 samples, p < 0.001); GluA1 unchanged (97% ± 5%).
9. **Specificity:** "infected cells were almost exclusively found in the GC layer"; "Only few Cre-expressing cells were present in the mitral cell layer"; virtually none in AON, LOT, piriform. In the Discussion: "Although this approach is not perfect".
10. **Morphology:** no gross change; spines per dendritic length unchanged (Figs S1E–G; numbers not in main text).
11. **GluN1ΔGCL — fraction infected:** "45% ± 3%" (n = 9 samples, **two** mice). **GluN1 protein:** "68% ± 6%" of control (n = 22 samples, p < 0.001); GluA1 unchanged (92% ± 8%).
12. **A second line, GluA2ΔFB** (forebrain-specific GluA2 deletion; Shimshek et al. 2005), was used for the **in vivo** mitral cell recordings "To avoid craniotomies and duratomies in the recording area". Authors state OB GluA2 ablation is "virtually identical" in the two lines.
13. **Controls for behaviour:** GluA2(2lox) + PBS (n = 5) and C57BL6 + AAV-Cre (n = 8); they did not differ and were pooled.

### Spine Ca2+ (two-photon, OGB-1 100 µM, glomerular stimulation, slices P23–45)

14. Transients "were limited to the gemmule" and not detectable in the adjacent shaft.
15. **Control:** ∆F/F "53% ± 42% (n = 15 spines in 11 GCs)" (SD), median 33%, skewness 2.54 ("mostly smaller and a few large events").
16. **GluA2-depleted:** "73% ± 17% (n = 8 spines in 4 GCs)"; p < 0.01 (Mann–Whitney). (Fig. 2C histogram is of individual events: n = 20 control, n = 27 ΔGluA2.)
17. **GluN1-deleted:** "34% ± 10%" (12 spines); less variable (absolute deviation 10.0% ± 1.5% vs 23.7% ± 6.4%, p < 0.03); "no large events"; median 36%, skewness 0.10; 80th percentile 52.4% ± 9.6% vs 107.3% ± 54.5% (p < 0.03, one-tailed t). Authors: true decrease may be larger since ∆F/F "below 15% are generally not detectable".
18. Species note: in adult mice, compared with their juvenile rat data, "a lower efficiency of synaptic transmission and a slower evolution of the spine Ca2+ signal".
19. Other Ca2+ sources acknowledged: voltage-dependent Ca channels and internal stores (Egger et al. 2005).

### GC synaptic physiology after GluN1 deletion

20. **GC resting potential** unchanged: printed "82 ± 5 mV, n = 9, versus 79 ± 3 mV, n = 17" (signs lost; presumably −82 vs −79 mV). Fig. 6 legend: "membrane potential approximately 80 mV" (presumably −80).
21. **Evoked EPSP decay:** control 39.4 ± 4.0 ms vs ΔGluN1 23.9 ± 4.9 ms (n = 7 each, p < 0.05).
22. **Spontaneous EPSPs:** APV speeds control sEPSPs (32.6 ± 3.9 → 25.0 ± 2.7 ms, n = 7, p < 0.005) but not ΔGluN1 (23.0 ± 4.4 vs 24.7 ± 4.1 ms, n = 3).
23. **NMDAR current contributes at hyperpolarised somatic potentials** — authors' explanation: "a strong local depolarization of the spine independent of the membrane potential recorded at the soma" (citing Egger et al. 2005). Relevant premise for any spine model.

### Inhibition of mitral cells

24. **Protocol:** 2–20 APs evoked in one mitral cell by 3 ms current pulses, 8 ms interpulse interval; measure the following hyperpolarisation (recurrent IPSP).
25. **In vivo (ketamine 50 mg/kg / xylazine 5 mg/kg; GluA2ΔFB vs littermates), 20 APs:** control "2.9 ± 0.3 mV (n = 9)"; GluA2ΔFB "4.2 ± 0.4 mV (n = 15, p < 0.05, Mann-Whitney". ≈ **+45%**. Larger for 2, 5, 10 APs as well (Fig. 3E; one-tailed t tests).
26. In vivo pharmacology: blocked by gabazine, and by APV + NBQX (each 500 µM superfused).
27. Mitral cell basics not different (signs lost in txt): Vm 61.3 ± 6.0 vs 54.6 ± 4.0 mV; Rin 54.3 ± 10.5 vs 62.2 ± 6.4 MΩ; τ 7.1 ± 1.1 vs 9.8 ± 1.2 ms; respiration-coupled oscillation 5.4 ± 1.3 vs 4.4 ± 0.9 mV at ~3 Hz.
28. **In vitro (GluA2ΔGCL slices, P40–70, 23–26 °C), 20 APs:** peak IPSP "2.76 ± 0.35 mV, n = 11" control vs "4.55 ± 0.48 mV, n = 13" (p < 0.01). ≈ **+65%**.
29. **IPSP decay time constant:** "575 ± 47" ms control vs "1199 ± 120 ms" GluA2ΔGCL (p < 0.0001). ≈ **2.1×**.
30. **Pharmacology of the in vitro response (controls):** gabazine "66.4% ± 5.1% block" (n = 11); APV "39.4% ± 5.8% block" (n = 10); BAPTA-AM "61.2% ± 5.2% block" (n = 12). Authors: "the hyperpolarization reflects mostly recurrent inhibition".
31. **Why in vitro matters:** slicing removes cortical feedback and severs most mitral axons, so the change is intrinsic to the bulb.
32. **GluN1ΔGCL:** recurrent IPSPs in slices "showed a tendency to be reduced after GluN1-deletion compared with control (Figure S6C)". No amplitude, n or p value in the main text. **No in vivo recording** for GluN1. Authors: "the physiological impact of GluN1 ablation is less pronounced than deletion of GluA2".
33. **Lateral inhibition, odour-evoked inhibition, mitral odour responses, oscillations (gamma), GC firing:** not measured.

### Behaviour (go/no-go operant conditioning at a sampling port, water-restricted; experimenter blind)

34. **Odours:** simple pairs at 1% in mineral oil — cineol vs eugenol; amyl acetate (AA) vs ethyl butyrate (EB); pelargonic vs valeric acid. Difficult: 0.6% AA + 0.4% EB vs 0.4% AA + 0.6% EB.
35. **Discrimination time (DT) definition:** for each time point after odour onset, beam-break behaviour on S+ vs S− trials compared by bootstrapping; DT = last crossing of p = 0.05; "In very few cases… corrected after visual inspection". Measured over the final 300 trials at stable performance.

| Measure | Control | **GluA2ΔGCL** | p | Control | **GluN1ΔGCL** | p |
|---|---|---|---|---|---|---|
| n mice | 13 | 11 | | 9 | 10 | |
| **DT simple (AA vs EB), ms** | 222.5 ± 6.8 | 211.7 ± 10.9 | 0.4 | 232.1 ± 15.9 | 249.3 ± 22.6 | 0.5 |
| **DT mixture, ms** | 311.1 ± 11.8 | **257.1 ± 15.2** | < 0.01 | 316.2 ± 18.4 | **378.3 ± 15.4** | < 0.05 |
| Δ mixture DT vs control | | **−54 ms (−17%)** | | | **+62 ms (+20%, my calc.)** | |
| Extra time for mixture (mixture − simple; my calc.) | 89 ms | 45 ms | | 84 ms | 129 ms | |
| Accuracy simple, % | 97 ± 1 | 98 ± 1 | 0.4 | 96.8 ± 1 | 94.6 ± 1 | 0.2 |
| Accuracy mixture, % | 95 ± 2 | 96 ± 2 | 0.5 | 92.7 ± 2.1 | 90 ± 1.8 | 0.4 |
| Memory after 2 weeks | >80% both | | 0.3 | | | 0.1 |

(All mean ± SEM, Student's t test unless noted.)

36. Authors' framing: "this 17% decrease in ODT appears to be a rather small change", but the mixture-specific extra time "is reduced by a factor of two".
37. **Learning curves** indistinguishable (NIV analysis; GluA2: F(1,22) = 0.3, p > 0.5; GluN1: F(1,17) = 1.3, p > 0.2; one GluN1 comparison, first mixture training, p = 0.07).
38. Inter-trial interval indistinguishable (motivation control, Fig. S5B).
39. **Timeline:** behaviour started 1 week after surgery; whole protocol ≥ 5 weeks.
40. **Linking physiology to DT (Fig. 8B):** taking a 2 mV inhibition level, it "would be reached approximately 50 ms faster in GluA2-deleted cells and approximately 70 ms slower in GluN1-deleted cells". Offered as one possible account; alternative: altered spatiotemporal patterning.

### Mechanistic interpretation offered

41. GluA2 deletion: (i) more Ca2+ permeability → more local Ca2+ → may directly promote GABA release; (ii) doubly rectifying I–V; (iii) larger conductance → more depolarisation → more Cav recruitment.
42. GluN1 deletion: loss of direct synaptic Ca2+ pathway plus loss of prolonged Na+ influx → shorter EPSP, less depolarisation, less Cav activation → less GABA release.
43. **Other glutamatergic inputs to GCs** (mitral axon collaterals, centrifugal fibres; Balu et al. 2007) are "preferentially situated closer to the soma of GCs and not necessarily adjacent to GABA release sites"; the deletions would affect them too and "might gate the dendrodendritic synapse". Judged "unlikely to be substantial" given slice results.
44. **Bulb vs cortex:** forebrain-wide GluA2 deletion accelerated learning and impaired memory (Shimshek et al. 2005); bulb-restricted deletion did neither → OB = early processing; memory more likely in piriform.
45. **Cost of the gain of function:** speculation only (worse detection threshold, figure–ground separation); "this remains purely speculative".

### Not covered
GC modes (local / dendritic / global spikes), Nav, T-type vs HVA channels, IA, TRPC/ICAN, asynchronous release (though the doubled IPSP decay is relevant to it), release probability, inhibition onto GCs, awake GC activity, gamma oscillations, A17 comparison.

---

## 3. Open questions and controversies flagged by the authors

- **How do molecular changes become tens of ms of behaviour?** Speed of inhibition build-up vs quality of spatiotemporal patterning — unresolved.
- **Is the manipulation really GC-specific?** Layer-specific, "not perfect"; Blanes cells and deep short-axon cells also in the GCL, argued to be too few.
- **Dendrodendritic vs proximal (cortical / axon-collateral) synapses:** both are hit by the deletion.
- **Recurrent vs lateral inhibition:** only recurrent was measured; the Introduction speaks of inhibition "within and between mitral cells".
- **Why is wild type not the faster GluA2-less variant?** Unknown cost.
- **Compensation / morphology** after GluA2 loss: looked for, not found at the gross level.

---

## 4. Likely journal-club challenges

1. **"Did they show that inhibition *causes* the faster discrimination, or only that two things changed together?"**
   Correlation across two manipulations with opposite sign. The causal link is an inference; the paper's strongest sentence is "suggesting that accelerated odor discrimination was caused by increased inhibition". No rescue, no acute manipulation of inhibition.

2. **"For the NMDAR deletion, was inhibition actually reduced?"**
   Only as a trend ("tendency to be reduced", supplementary figure, slices only). The bidirectional claim at the level of mitral cell inhibition is therefore half demonstrated. Ca2+ and EPSP kinetics changes are solid.

3. **"Only ~40% of granule cells were hit. Is that enough?"**
   Evidently enough to change IPSPs by ~45–65% and behaviour by ~17–20%. Authors argue infection was probably higher early on. No dose–response.

4. **"Why is only the hard discrimination affected?"**
   Authors: dissimilar odours evoke distinct patterns needing "minimal processing"; similar mixtures need pattern separation, which inhibition provides. This is interpretation; no neural pattern data in the paper.

5. **"Accuracy didn't change. So is inhibition needed for discrimination at all?"**
   Per this paper, no — it sets speed, not the achievable accuracy, when the animal is free to take its time. Note accuracy was at ceiling (90–98%), so a ceiling effect cannot be excluded.

6. **"Is a 50 ms change real given how DT is computed?"**
   DT is a group-level statistical read-out (last p = 0.05 crossing of S+ vs S− beam-break curves) with occasional manual correction; experimenters were blind; two control groups agreed (301 vs 317 ms on mixtures, p = 0.5). Sample sizes 9–13 mice per group; p < 0.01 and p < 0.05.

7. **"Is the 'recurrent IPSP' really GC-mediated GABA?"**
   Gabazine blocked ~66% of it in slices; the remaining third is unexplained in the main text (intrinsic after-hyperpolarisation is my guess; not stated). APV blocked ~39%. PV+ EPL interneurons were not known as a major source in 2010 and are not considered.

8. **"Recurrent or lateral — which one matters for behaviour?"**
   The paper cannot say. Only self-inhibition of a single driven mitral cell was measured.

---

## 5. Caveats (critical reader)

- **The in vivo inhibition data are from a different mouse (forebrain-wide GluA2ΔFB), not the GC-layer-specific mouse used for behaviour.** In that line GluA2 is also deleted in cortex, so centrifugal drive could differ; the slice data in GluA2ΔGCL are the cleaner evidence. The figure title "GluA2 Deletion Results in Increased Recurrent Inhibition In Vivo" is accurate but easily misread as GC-specific.
- **In vivo recordings were under ketamine, an NMDAR antagonist** (general pharmacology; no specific citation in the paper). This is awkward for a synapse whose output is thought to be NMDAR-dependent, and may explain why no in vivo GluN1 experiment was attempted. Not discussed by the authors.
- **GluN1 arm is thin:** infection quantified in two mice; inhibition effect non-significant; GC-wide loss of NMDARs also alters integration of cortical/axon-collateral input and overall GC depolarisation, so the behavioural effect cannot be assigned to the reciprocal spine specifically.
- **GluA2 deletion is not a pure "more Ca2+" manipulation:** conductance and rectification change too (authors say so). The doubled IPSP decay (575 → 1199 ms) suggests prolonged/asynchronous release, not just larger release.
- **Ca2+ imaging sample is small and unbalanced** (8 spines in 4 GCs for ΔGluA2; control SD ±42%), and ∆F/F with 100 µM OGB-1 is a saturable, buffered read-out; detection floor ~15% biases toward large events.
- **Mixed statistics:** Mann–Whitney, two-tailed t, and one-tailed t tests are used in different panels without stated justification.
- **Protocol is unphysiological:** 20 APs at ~8 ms intervals injected into one mitral cell; IPSPs of 3–4.5 mV. How this maps onto odour-evoked inhibition is unknown.
- **Adult GC turnover:** behaviour spans 5+ weeks; newly born uninfected GCs dilute the manipulation over time (acknowledged).
- **Whole-bulb western blots** (74% and 68% of control) cannot give per-cell knockout efficiency.
- **Later re-description:** Egger & Kuner 2021 summarise this paper as GluN1 deletion "decreased recurrent inhibition" and place it on a regression line (r² = 0.96, four points); the original supports only a trend for that point.
- Supplementary data (S1–S6), which carry several of the key controls (spine counts, IPSP fits, GluN1 IPSPs), were not available to me.
