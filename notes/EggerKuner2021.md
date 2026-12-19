# Egger & Kuner 2021 — Olfactory bulb granule cells: specialized to link coactive glomerular columns for percept generation and discrimination of odors

*Cell Tissue Res 383:495–506 ("At-a-glance" review + hypothesis). Source text: `txt/EggerKuner2021.txt`. Figures absent; legends only.*

Quotes are verbatim but short; a quote may be split across lines in the txt (and pdftotext inserted stray soft hyphens/spaces around "Ca2+", "NaV", "Pr_GABA"), so grep for a plain 3–5 word fragment.

---

## 1. Basic premise and central claims

**Premise.** GCs are the most numerous bulbar neurons and make a huge number of reciprocal synapses, yet several observations make their role puzzling. The paper lists six "enigmas" and proposes one mechanism that would dissolve most of them.

**The six enigmas (as posed):**

| # | Enigma | Key evidence cited |
|---|---|---|
| 1 | Why a spine (gemmule)? A17 cells do local reciprocal processing on smooth dendrites | Egger & Diamond 2020 |
| 2 | What triggers recurrent GABA release — NMDARs or HVA Ca channels? Early studies conflicted and used strong stimuli in zero Mg2+ | Schoppa et al. 1998; Isaacson & Strowbridge 1998; Chen et al. 2000; Halabisky et al. 2000; Isaacson 2001 |
| 3 | No functional GC→MC connection has ever been recorded from an identified GC | Egger et al. 2003; Schoppa 2006a; Isaacson 2001; Kato et al. 2013; Pressler & Strowbridge 2017 |
| 4 | GCs spike sparsely | Wellis & Scott 1990; Cang & Isaacson 2003; Kato et al. 2012; Cazakoff et al. 2014; Wienisch & Murthy 2016 |
| 5 | Silencing GCs barely changes MC firing rate or lateral inhibition in vivo | Fukunaga et al. 2014; Geramita & Urban 2017; Burton 2017 |
| 6 | Yet GC-specific molecular manipulations change odour discrimination time | Abraham et al. 2010; Nunes & Kuner 2015, 2018 |

**Logical chain of the hypothesis.**

1. **Mechanism (data).** A single MTC input makes the spine fire a local Nav-dependent "spine spike" (Bywalez et al. 2015; Nunes & Kuner 2018). GABA release then needs **both** HVA Ca channels **and** NMDARs, the latter located in the GABAergic active zone ("presynaptic" NMDARs) (Lage-Rupprecht et al. 2020).
2. **Inference 1.** Because NMDARs need glutamate, a GC action potential arriving at a spine that has *not* recently received glutamate releases little or no GABA. → "there will be only little AP-mediated release from a reciprocal spine without concurrent synaptic input onto this spine."
3. **Inference 2.** NMDARs stay glutamate-bound for a few ms to a few hundred ms → the NMDAR is a short-term memory of whether *that particular MTC* was recently active.
4. **Conclusion (hypothesis).** Lateral inhibition via GCs is "on demand": a GC global/regional spike only inhibits MTCs that are themselves active. Lateral inhibition therefore links **coactive** glomerular columns, is always bundled with recurrent inhibition, and leaves silent columns untouched.
5. **Functional claim.** This makes GCs a device for combinatorial coding: binding coactive columns (probably via gamma synchronisation) and aiding discrimination of similar odours, without a fixed topographic wiring.

**Status:** steps 1 = experimental [Medium Confidence — recent, mostly one lab + one collaborator lab]; steps 2–5 = inference/hypothesis [Speculative], explicitly worded as "we predict", "likely", "possibly".

---

## 2. Key facts and numbers stated

### Bulb organisation

1. **~1000 olfactory receptors** in rodents (Mombaerts 1999). Quote: "(~ 1000 in rodents".
2. **Inhibitory : excitatory ≈ 80% : 20%** of bulbar neurons, "the inverse of ratios in vertebrate cortex and hippocampus" (Shepherd et al. 2004).
3. **Two-stage inhibitory network** (glomerular layer; EPL) (Aungst et al. 2003).
4. **Definitions:** recurrent = feedback onto the exciting MTC; lateral = "interneuron feedforward onto MTCs other than the exciting MTC".
5. GCs are "the most numerous neuron population of the OB". GC number, GC:MC ratio, spines per GC, spine density, neck length, head size, dendritic length: not reported (Fig. 1a legend: image "Height… corresponds to 30 µm", "long and thin necks and large heads").
6. GCs have basal and apical dendrites, "both spinous"; axonless.
7. **Reciprocity of GC spines in EPL:** "solid ultrastructural evidence for the reciprocity of most GC spines within the EPL".
8. **Most GABAergic synapses on MC lateral dendrites are from GCs** (Bartel et al. 2015; Sailor et al. 2016; Matsuno et al. 2017).

### The reciprocal spine: mechanism of release

9. **Spine spike.** "the reciprocal spines fire local action potentials ('spine spikes') that in turn activate HVACCs." Relies on "tight electrical isolation of the spine head by the high spine neck resistance" (Bywalez et al. 2015). Neck resistance value: not reported here.
10. **Nav subtype.** "NaV1.2 was identified as the sole NaV channel alpha subunit expressed in mouse GCs" (Nunes & Kuner 2018); clusters in spines; "rather homogenously distributed" in the dendrite, with a "strong difference in Nav1.2 channel density between the soma and the proximal apical dendrite".
11. **AP needed for release.** Nav1.2 knockdown → recurrent IPSPs "strongly reduced" (Nunes & Kuner 2018; no number given here).
12. **Release probability.** "a low release probability of approximately Pr_GABA = 0.3" upon two-photon uncaging at a single spine (Lage-Rupprecht et al. 2020).
13. **NMDAR dependence + location.** Release "also dependent on NMDAR activation"; "ultrastructural demonstration of NMDARs within the GABAergic active zone of the spine" (Lage-Rupprecht et al. 2020).
14. **Cooperativity.** "Neither of the two Ca2+ sources can achieve this in isolation." Proposed: overlapping Ca2+ nano/microdomains of NMDARs and HVACCs near the release sensor.
15. **How the spike helps both sources:** (1) "rapid relief of Mg2+ block (Kampa et al. 2004) already during the upstroke of the AP"; (2) HVACC "tail current" on repolarisation (Nunes & Kuner 2018). Simulations: Aghvami et al. 2019.
16. **NMDAR kinetics.** "very slow activation kinetics of NMDARs (12–13 ms" (Monyer et al. 1992; Wyllie et al. 1998) → on first activation Ca2+ entry is reduced, offered as explanation for Pr ≈ 0.3.
17. **NMDAR memory window:** "a few milliseconds to a few hundreds of milliseconds (depending on the NMDAR subtype".
18. **Three release modes, increasing probability:** (1) unitary release on single MTC input; (2) repeated input to the same spine within the NMDAR window (e.g. MTC theta burst) → stronger recurrent inhibition; (3) GC AP invades spines, releases only from those primed by glutamate → lateral inhibition.
19. **PV+ cells as confound.** Recurrent inhibition in older paradigms "might also be exerted by other EPL interneurons such as PV+ cells"; PV+ cells lack substantial NMDAR current, so NMDAR antagonists are used to isolate the GC component (Najac et al. 2011; Geramita & Urban 2017).
20. T-type channels, IA, TRPC/ICAN, asynchronous release, release-machinery proteins: not discussed in this paper.

### Global and regional spikes

21. **AP initiation site** "likely to be located on the proximal apical dendrite" (Pressler & Strowbridge 2019).
22. **AP invades spines** "perfectly well… notwithstanding the electrical isolation" (Egger et al. 2003; Pressler & Strowbridge 2019); spine Vm during a back-propagated AP "will closely resemble that of the spine spike" (Aghvami et al. 2019).
23. **Low threshold for non-local signals.** "even global Na+ spikes require no more than ~ 9 simultaneous apical inputs" (Müller & Egger 2020); fewer for non-local dendritic Ca2+ and Na+ spikes (no number given here). Elsewhere: "(< 10)".
24. **Regional spikes.** Dendritic spikes "may not invade the entire apical dendrite or not propagate fully to the soma", also seen in vivo (Wienisch & Murthy 2016; Wallace et al. 2017) → branch-restricted lateral inhibition.
25. **Coincidence of local input + global spike** "substantially increased Ca2+ entry up to threefold" [citation not explicit at that sentence; the following sentence cites Aghvami et al. 2019]; summation is timing dependent and "might be even sublinear in the case of |∆t| < 10 ms" because of local inactivation of Navs and Cavs.
26. **Holographic multi-site uncaging** used to avoid inactivation that sequential uncaging would cause (Go et al. 2019).
27. **GCs can be fired from more than one glomerulus independently** (Chatterjee et al. 2016) → a GC "may belong to more than one column", probably closely spaced ones.
28. **Uniglomerular activation can fire GCs in vitro** (Schoppa et al. 1998; Egger 2008; Stroh et al. 2012; Burton & Urban 2015).
29. **Spine-specific plasticity** to sniff-like stimulation (Chatterjee et al. 2016).

### In vivo activity and network effect

30. **GC spiking:** hyperpolarised resting potential (value not reported); "sparse spontaneous spiking activity and low odor-evoked excitability in GCs in vivo under anesthesia" (Wellis & Scott 1990; Cang & Isaacson 2003); "higher activities were found in awake mice" (Kato et al. 2012; Cazakoff et al. 2014; Wienisch & Murthy 2016); "spike rates appear considerably lower than those of MCs". Firing rates in Hz: not reported.
31. **Drive of GC spiking unclear:** MTC dendritic vs axonal vs centrifugal input (Kishi et al. 1984; Schoppa 2006a; Pressler & Strowbridge 2017).
32. **GC silencing:** "had little effect on mitral cell spiking rate in vivo"; GCs "influence the relative timing of MC spiking" (Fukunaga et al. 2014; gamma: Kay 2015).
33. **Lateral inhibition without GCs:** MCs responding with pure inhibition to odour; "optogenetic silencing specifically of GCs had no effect on this lateral inhibition both in anesthetized and in awake animals, whereas silencing of glomerular inhibitory neurons did" (Fukunaga et al. 2014).
34. **PV+ EPL interneurons:** broad, long-range lateral inhibition; broadly tuned; suppressing them raises MTC activity (Kato et al. 2013; Miyamichi et al. 2013).
35. **GCL stimulation does inhibit MCs** (Chen et al. 2000; Egger et al. 2003; Arevian et al. 2008) — explained away as residual low Pr summed over many GCs, or activation of other inhibitory inputs (deep short-axon cells, EPL interneuron axons).
36. **Inhibition onto GCs:** only via the GABA-A β3 deletion ("removes all GABAergic input to GCs", Nunes & Kuner 2015). Sources of that inhibition not described.
37. **Centrifugal input:** mentioned only as a possible driver of GC spiking; not developed.

### Behaviour (go/no-go, discrimination time)

38. Mice reach >90% accuracy on 60:40 vs 40:60 binary mixtures after "about 300–600 trials" (Abraham et al. 2004).
39. Discrimination time (DT) "is independent of sampling behavior" (Bhattacharjee et al. 2019).

| Manipulation (in GCs) | Expected effect on GABA release | Recurrent inhibition (as stated) | Mixture DT change | Source |
|---|---|---|---|---|
| **GluA2 deletion** (Ca-permeable AMPARs) | ↑ | increased | **faster by 54 ms** | Abraham et al. 2010 |
| **GluN1 deletion** (no NMDARs) | ↓ | "decreased" | **slower by 62 ms** | Abraham et al. 2010 |
| **Nav1.2 knockdown** | ↓ | "strongly reduced" | **slower by 95 ms** | Nunes & Kuner 2018 |
| **GABA-A β3 deletion** (disinhibits GCs) | ↑ | increased | **faster by 33 ms** | Nunes & Kuner 2015 |

40. **Regression across the four manipulations** (Fig. 1c legend): ∆DT ratio vs recurrent inhibition ratio, "Linear regression r2 = 0.96, F = 43, p = .02". ∆DT = DT(mixture) − DT(monomolecular).
41. Stated generalisation: "more recurrent inhibition accelerates discrimination of similar stimuli and less recurrent inhibition slows it down."
42. **Only recurrent inhibition was measured**: "owing to technical limitations, only recurrent inhibition could be assessed"; "it is likely that also lateral inhibition scales according to this principle."
43. **Cell-type specificity argument:** viral Cre is "OB layer-specific, but not cell type-specific"; PV+ cells are ruled out because they mostly express GluA2-lacking AMPARs and negligible NMDARs (Kato et al. 2013; Miyamichi et al. 2013).

### The hypothesis (Fig. 2)

44. **Classical view (2a):** active column fires its GCs → GABA from all invaded spines → lateral inhibition of other columns regardless of their activity.
45. **New, one active column (2b):** only recurrent inhibition; "the propagating spike alone is not sufficient for GABA release".
46. **New, coactive columns (2c):** lateral input + columnar GC spike coincide → enhanced inhibition of the coactive column; symmetric if connectivity/activation symmetric → "possibly synchronized output"; silent column in between "will not be inhibited at all".
47. **Non-topographic by construction:** "does not require a specific, pre-established anatomical connectivity."
48. **Supporting prior evidence:** activity-dependent lateral inhibition between MC pairs — receiving MC inhibited only "within a certain range of its own firing, but never for low or no own firing" (Arevian et al. 2008); columnar activity labelling (Kauer & Cinelli 1993); pseudorabies transsynaptic tracing labelling dispersed columns rich in GCs (Willhite et al. 2006; Kim et al. 2011); simulations of columnar GC arrays and synchrony (McTavish et al. 2012).
49. **Functions invoked:** decorrelation of similar odour representations without topography (Cleland & Sethupathy 2006); gamma-band synchronisation/binding (Laurent et al. 1996; Kashiwadani et al. 1999; Schoppa 2006b; Brea et al. 2009; McTavish et al. 2012; Peace et al. 2017); energy saving; keeping inactive columns sensitive.
50. **Role of the global spike:** "global spikes mostly serve to enhance (but not trigger) a GC's output across coactive columns."
51. **Why sparse spiking is not a problem:** most GC activity is confined to spines/local dendritic spikes, invisible at the soma and possibly in field potentials.

---

## 3. Open questions and controversies flagged

- **Does GC-mediated inhibition matter at all?** "What then is the function of GC-mediated inhibition? Does it exist at all?" (posed, then answered by the hypothesis).
- **Does functional reciprocal connectivity exist?** Never shown in pairs.
- **Is release strictly conditional on glutamate?** GCL stimulation evokes MC inhibition; "Perhaps some small Pr_GABA from spiking GCs remains in the absence of glutamate".
- **Does a GC need a global spike for lateral inhibition?** The paper's position: a non-local (regional or global) spike is required to carry the signal to other spines, but it only *enhances* release at already-primed spines.
- **What drives GC spiking in vivo** — MTC dendrites, MTC axon collaterals, or cortex?
- **Isotropic vs patchy lateral inhibition** (Murthy 2011; Chae et al. 2019); most studies did not isolate the GC contribution.
- **Lateral inhibition was never measured** in any of the genetic manipulations.
- **Arevian et al. 2008 alternative:** activity dependence from summed GC recruitment rather than spine-level gating; authors say both can contribute.
- **Out of scope by declaration:** plasticity, adult neurogenesis, cortical processing.

---

## 4. Likely journal-club challenges

1. **"Fukunaga et al. silenced GCs and nothing happened to MC rates or lateral inhibition. Why should we care about GCs?"**
   Paper's answer: GCs do not set rate, they set *timing* (gamma) and provide conditional inhibition between coactive columns, "always in combination with recurrent inhibition, making it easy to miss experimentally". Behavioural effects of GC manipulations are offered as proof of relevance. Honest status: the hypothesis *predicts* an effect that standard assays would miss; that it exists is not shown.

2. **"What is the direct evidence that a GC action potential does not release GABA from an unstimulated spine?"**
   There is none of the direct kind (AP alone, no glutamate, measure release at an identified spine). The claim is inferred from (a) NMDAR dependence of uncaging-evoked release, (b) NMDARs in the active zone, (c) failure to find GC→MC pairs. The paper itself concedes GCL stimulation does inhibit MCs.

3. **"Isn't the NMDAR dependence just a postsynaptic depolarisation effect?"**
   The paper's counter is the ultrastructural finding of NMDARs within the GABAergic active zone and the cooperativity argument. Details are in Lage-Rupprecht et al. 2020, not here.

4. **"Release probability is 0.3 and one GC makes one contact per MTC. How can that do anything?"**
   Answered only qualitatively: Pr rises with repeated input and with coincident global spikes (Ca2+ up to threefold), and the effect is a population one. No quantitative estimate of the resulting IPSC is given.

5. **"Four genetic manipulations, a straight line with r² = 0.96 — convincing?"**
   It is four points (p = .02), from different studies over ~10 years, with different measures and controls; and the GluN1 point rests on a non-significant trend in the original paper (see `Abraham2010.md`). Suggestive, not strong.

6. **"The behavioural effect is tens of milliseconds and accuracy is unchanged. Is that functionally meaningful?"**
   The argument is relative: the *extra* time for mixtures is ~70–100 ms, so 33–95 ms is a large fraction. Whether that matters ethologically is not addressed.

7. **"Why is this better than PV cells doing broad lateral inhibition?"**
   Claimed advantage: specificity without dedicated wiring — functional lateral connectivity is "dynamically restricted to coactive columns". PV cells are assigned gain control. This division of labour is a proposal.

8. **"Is 'binding by gamma synchrony' needed for the hypothesis?"**
   No; the mechanism (conditional release) stands apart from the functional gloss (synchronisation, percept synthesis), which the authors call "a widely accepted idea" but do not test.

---

## 5. Caveats (critical reader)

- **Hypothesis paper by the two labs whose data it rests on.** Core mechanism cited to Lage-Rupprecht et al. 2020, Nunes & Kuner 2018, Bywalez et al. 2015, Müller & Egger 2020, Aghvami et al. 2019.
- **In vitro, juvenile, room-temperature caveats are not discussed here;** uncaging replaces physiological glutamate release (no MTC-side release, so no test of true reciprocity).
- **"On demand" lateral inhibition is, mechanistically, recurrent inhibition boosted by a cell-wide spike.** Whether to call that "lateral inhibition" is partly semantic: the extra inhibition of column 3 depends on column 1's activity, which is the lateral part.
- **The summary of Abraham et al. 2010 is stronger than the original:** here GluN1 deletion "decreased recurrent inhibition"; the original reports only "a tendency to be reduced" in slices. Also "GluN1 KO"/"NaV KO" wording, whereas these are partial (viral, ~40–45% of GCs) deletions/knockdowns.
- **Tension with Abraham 2010 on learning:** not raised here.
- **"up to threefold" Ca2+ increase** has no explicit citation at the sentence; check Müller & Egger 2020 / Aghvami et al. 2019.
- **The "~9 inputs" threshold** is from simultaneous holographic uncaging on one cell's apical dendrite in slice; physiological MTC inputs are neither perfectly synchronous nor guaranteed to cluster.
- **Unfalsifiability risk:** the hypothesis explains absent effects (silencing, pairs) as "easy to miss". The clean prediction to hold it to: lateral inhibition between two glomerular columns should appear only when both are active, should be NMDAR-dependent at the *receiving* MTC's synapses, and should vanish with GC-specific silencing in that two-column condition.
- Text contains an unfinished editorial note ("cross references to be added in proof").
