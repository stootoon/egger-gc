# Egger & Urban 2006 — Dynamic connectivity in the mitral cell–granule cell microcircuit

*Semin Cell Dev Biol 17:424–432 (review). Source text: `txt/EggerUrban2006.txt` (pdftotext; figures absent, legends only; the Supplementary parameter table is NOT in the text).*

Quotes are verbatim but short; because of the two-column layout a quote may be split over two lines in the txt, so grep for a 3–5 word fragment.

---

## 1. Basic premise and central claims

**Premise.** Mitral/tufted cells (MTCs) and granule cells (GCs) both release transmitter from their dendrites, at reciprocal dendrodendritic synapses. Because both sides of the synapse sit on excitable dendrites, *who inhibits whom* is not fixed by anatomy alone.

**Logical chain.**

1. **Anatomy sets an upper bound.** A back-of-envelope geometric estimate gives the number of GCs that connect two MTCs as a function of the distance between them. Result: connectivity falls steeply with distance (Section 3, Fig. 2C).
2. **Dendritic excitability gates that anatomy on both sides.**
   - MTC side: APs in the lateral dendrite attenuate, and their spread is regulated by IA and by GC inhibition itself (Section 4.1).
   - GC side: at least four distinct dendritic signals exist (global Na+ AP, regional dendritic Na+ spike, low-threshold Ca2+ spike, local single-spine signal), and each could trigger release from a different subset of spines (Section 4.2.2).
3. **Conclusion ("dynamic connectivity").** Functional connectivity is activity dependent: weak activity → mostly recurrent (self) inhibition via single spines; strong or widespread activity → global GC signals → lateral inhibition; and during a spike train, recurrent inhibition shortens the reach of the MTC dendritic AP, which in turn shrinks lateral inhibition (Section 5, Figs. 3–4).

**Confidence in the framework as stated in 2006:** the existence of the four signal types is data-based [Medium–High for existence]; the mapping of signal type → release → type of inhibition is explicitly hypothetical ("we do not know yet how the different dendritic signals relate to release from the reciprocal spine").

---

## 2. Key facts and numbers stated

### 2a. Bulb / MTC anatomy

1. **MTC number:** ~100,000 per bulb in rat (Allison 1953, ref 14). Quote: "number approximately 100,000 per bulb in the rat". Mitral and tufted numbers "comparable".
2. **Glomeruli:** ~1800 in rodent bulb, each with apical tufts of ~50 MTCs (ref 14). Quote: "about 1800 different glomeruli". (The connectivity estimate then uses 2000 glomeruli.)
3. **MTC primary dendrite** 3–7 µm diameter. Quote: "typically 3–7". MCL lies 200–450 µm from the glomerular layer.
4. **MTC lateral (secondary) dendrites:** 3–10 dendrites from soma; few branches (2–4 per dendrite); terminal field radius **850 µm (rabbit)** (Mori et al. 1983, ref 21); total secondary dendrite length ~**16,000 µm** (Orona et al. 1984; Mori et al. 1983). Quote: "is about 16,000". (The estimate uses 10,000 µm.)
5. **MTC release:** needs substantial depolarisation, "typically mediated by APs" (Xiong & Chen 2002), HVA channels of "P/Q and possibly N type" (Isaacson & Strowbridge 1998; Isaacson 2001).
6. **GABA-A α1 subunits** on MTC dendrites apposed to the GC release site (Panzanelli et al. 2004).
7. **No MTC–MTC synapses** ultrastructurally; glutamate spillover / autoreceptors (NMDA and AMPA) instead (refs 27–31, 35).

### 2b. GC anatomy

8. **Axonless; most common neuron** in the bulb. Quote: "The axonless olfactory bulb granule cells (GCs) are the most".
9. **GC:MC ratio ~50–100** (Shepherd & Greer 1998). Quote: "by a factor of approximately 50–100".
10. **GC somata** in "tightly packed groups of 2–10 cells" (Price & Powell 1970).
11. **Three morphological GC subtypes** differing in MTC partner (Orona et al. 1983).
12. **Adult neurogenesis** → coexisting maturation stages (Carleton et al. 2003).
13. **Apical dendrite:** branches and "spreads horizontally for between 30 and 200" µm (Orona et al. 1984). Basal dendrites extend "tens of microns" in the GCL.
14. **Dendrite diameter ~1 µm**, "sparsely spiny". Quote: "Both classes of dendrites are thin".
15. **Gemmules (large spines):** "∼10-fold the volume of conventional postsynaptic spines", density "**about 0.2 µm−1** on the ascending dendrite" (Price & Powell 1970; Rall et al. 1966; Woolf et al. 1991).
16. **Spine neck length / head diameter:** not reported in this paper.
17. **Number of output synapses per GC:** 100 synapses/GC is the value used in the estimate (stated as a parameter, no separate citation in the text).
18. **Glutamate-releasing GCs** mediating dendrodendritic excitation are mentioned (Didier et al. 2001).

### 2c. The reciprocal synapse

19. **Postsynaptic receptors on GC:** NMDARs and AMPARs; subunits NR1, NR2A, NR2B, GluR2/3, GluR4 (Shepherd & Greer 2004; Sassoè-Pognetto & Ottersen 2000). AMPA = fast spine depolarisation, NMDA = prolonged depolarisation.
20. **Mg2+ block normal.** Quote: "show normal sensitivity to Mg2+" (Schoppa et al. 1998).
21. **Extrasynaptic NMDARs** on GCs (Isaacson & Murphy 2001); coupled to Ca-activated K channels → "extrasynaptic inhibition of GCs" with high-frequency MTC activity.
22. **Ca2+ sources for GABA release:** "T-type and high-threshold VDCCs" (Isaacson 2001; Bischofberger & Schild 1996; Egger et al. 2005); and "Calcium influx through NMDA receptors may also directly contribute to release" (Isaacson & Strowbridge 1998; Chen et al. 2000; Schoppa et al. 1998; Halabisky et al. 2000).
23. **Asynchronous release:** "features a fast and a slow component, resulting in asynchronous release of GABA" — could explain slow dendrodendritic inhibition (Schoppa & Westbrook 1999 is ref 51 as cited).
24. **Synaptic reliability:** "upper limit for failure rate ∼50%" for MTC→GC transmission (Egger et al. 2005). GABA release probability from the spine: not reported (unknown in 2006).
25. **Release machinery proteins:** not reported for GCs; for MTCs "not known".
26. **Unitary GC→MTC effect is small / unmeasured:** inferred from "the failure to obtain recordings from coupled GC–MTC pairs" (Egger et al. 2003; pers. comm.). Consequence: "input from a large group of GCs will be required to delay – let alone prevent – MTC spiking".

### 2d. Other inputs to GCs

27. MTC axon collaterals; other local interneurons; "massive centrifugal cortical input" from ipsilateral olfactory cortex and (as written) "accessory olfactory nucleus"; neuromodulatory input from locus coeruleus and HDB. Quote: "Most of these centrifugal inputs also synapse directly on recip-". (Price & Powell 1970.) Inhibitory input onto GCs: only "other local interneurons" — no quantification.

### 2e. Connectivity estimate (Section 3)

28. **Synapses per MTC:** 10,000 µm × 1 synapse/µm = 10,000.
29. **Total reciprocal synapses, two routes:** via MTCs 50 × 2000 × 10,000 = **1000 × 10^6**; via GCs 100 × 100,000 × 50 = **500 × 10^6**. The two estimates differ by 2× (not commented on in the text).
30. **Assumptions:** homogeneous synapse density; MTC synapse density falling as 1/r on a disk (constant near soma); isotropy; no subnetworks; **exactly one contact per GC–MTC pair** (Woolf et al. 1991: a GC branch never contacts the same MC branch twice).
31. **Result:** the number of GCs linking two MTCs "drops off rather steeply—to 50% of the maximal value within 100 µm of distance, and to 10% within 500 µm". With glomerular diameter 120 µm: high for adjacent ring of glomeruli, "relatively strong" from 2nd to ~4th ring, very low beyond r_MC.
32. **Absolute N_AB values:** not reported in text (only in Fig. 2C, which is absent). Parameter set is in Supplementary information (not available here).
33. **Glomerulus-to-glomerulus:** scales with product of MTC numbers (~50²).
34. Functional connectivity "may decrease more rapidly with distance than our estimate suggests" because GC recruitment is nonlinear in input number.

### 2f. Dendritic excitability

35. **MTC lateral dendrite:** APs propagate actively, conduction velocity "just 10% of that of the cells' primary dendrites"; single APs attenuate (Margrie et al. 2001; Lowe 2002; Christie & Westbrook 2003) — "somewhat controversial" (Xiong & Chen 2002; Charpak et al. 2001). Depolarisation improves propagation via A-channel inactivation; GC inhibition causes further attenuation/failure.
36. **No dendritic patch recordings from GCs** — "our evidence on dendritic excitability thus relies on making inferences from calcium imaging data".
37. **Why GCs rarely spike in vivo:** hyperpolarised rest (no value given); **IA** delays/suppresses spiking (Schoppa & Westbrook 1999); extrasynaptic NMDAR→K(Ca) inhibition (Isaacson & Murphy 2001). GCs show a "high rate of spontaneous synaptic events" in vitro and in vivo.

### 2g. The four GC signalling modes (Section 4.2.2)

| Mode | Trigger | Mechanism | Spatial extent | Proposed inhibition |
|---|---|---|---|---|
| **Global Na+ AP** | suprathreshold, somatic | Na+ AP; Ca2+ entry "via low- and high-threshold VDCCs" (Egger et al. 2003; Zelles et al. 2006) | whole ascending dendrite; "AP initiation can happen anywhere within the GC dendritic tree" | lateral (+ recurrent) |
| **Dendritic Na+ spike / spikelet** | synaptic | Na+; seen as spikelets at soma (turtle, frog: Zelles et al. 2006; Pinato & Midtgaard 2005) | entire branches; "fails just short of the soma" | regional lateral |
| **Low-threshold Ca2+ spike (LTS)** | "sub-AP-threshold depolarization" | "depends entirely on low-voltage activated calcium channels" (Egger et al. 2005; Egger et al. 2003; Pinato & Midtgaard 2005) | "reliably spreads within the GC dendritic tree" | "global subthreshold lateral inhibition" |
| **Local spine signal** | single MTC input | NMDARs, VDCCs, release from internal stores (Egger et al. 2005); possibly Na+ "spine spike" (indirect evidence) | "restricted to the spine head" | self/recurrent inhibition of the exciting MTC |

38. Quote for the local mode: "This signal is most likely sufficient to trigger release". Quote for mini-neuron: "the GC spine may be capable of acting like a mini-".
39. **Modes interact:** "local summation of calcium signals" → coincidence detection → higher release probability or plasticity (hypothesis).
40. **In vivo GC activity:** "GCs spike comparatively little in vivo, mostly in response to high concentrations of odorant" (Margrie & Schaefer 2003; Wellis & Scott 1990; Mori et al. 1977; Luo & Katz 2001; Cang & Isaacson 2003). Firing rates, membrane potential values, awake vs anaesthetised: not reported.

### 2h. Timing and function

41. Recurrent inhibition "most effective during the period of 50–250 ms following a burst of MTC spiking".
42. Slowly decaying "(τ ∼ 350 ms) recurrent and lateral inhibition" proposed to enhance theta (4–10 Hz) respiration-coupled oscillations (Margrie & Schaefer 2003).
43. **Functions listed:** spatial contrast / sharpening MTC tuning (Yokoi et al. 1995); fast beta/gamma oscillations (Lagier et al. 2004; Nusser et al. 2001); synchrony via divergent GC output → "noise-induced synchronization" (Schoppa 2006; Galán et al. 2006); memory storage (Kendrick et al. 1992; Wilson & Sullivan 1994) — but "long-term plasticity of the dendrodendritic microcircuit has barely been studied".
44. Short-term plasticity differs on the two sides of the synapse (Dietz & Murthy 2005) — no numbers given.

### Not covered in this paper
TRPC / ICAN; Nav subtype; spine neck dimensions; GABA release probability; awake in vivo data; A17 comparison; behavioural data.

---

## 3. Open questions and controversies flagged by the authors

- **Which dendritic signal triggers release?** "we do not know yet how the different dendritic signals relate to release".
- **Is there a spine spike?** Only "indirect evidence" for Na+ channel involvement; "keeps haunting theorists of spine function".
- **Does the single-spine signal suffice for GABA release?** "most likely sufficient" — not shown.
- **Do MTC lateral-dendrite APs attenuate?** "somewhat controversial".
- **Is a single GC's inhibition strong enough?** No coupled GC→MTC pair ever recorded; population input presumed necessary.
- **Is the LTS the main carrier of lateral inhibition** (subthreshold global signalling), given sparse GC spiking in vivo?
- **Species differences:** dendritic spikelets are from turtle/frog (multipolar GCs); generalisation to rodent is open.
- **Connectivity estimate** depends on the 1/r density and one-contact assumptions; refinements promised ("will publish a detailed version elsewhere").
- **Plasticity** at the reciprocal synapse is essentially unstudied.

---

## 4. Likely journal-club challenges

1. **"How do you know GC spines release GABA without a somatic spike?"**
   Best answer here: AP-independent (TTX-resistant) self-inhibition in turtle/frog (Jahr & Nicoll 1980, 1982) and AP-independent lateral inhibition in rodent (Isaacson & Strowbridge 1998), plus spine-restricted Ca2+ transients (Egger et al. 2005). The review itself only says local Ca2+ is "most likely sufficient". Not directly demonstrated in 2006.

2. **"If GCs barely spike in vivo, how can they mediate lateral inhibition?"**
   The paper's answer: via the low-threshold Ca2+ spike, a global subthreshold signal. This is a proposal; no evidence in this paper that the LTS releases GABA.

3. **"Is the estimated connectivity curve real data?"**
   No. It is a geometric estimate from average anatomy with five simplifying assumptions; the absolute numbers are not in the text and the two totals for synapse number disagree by 2×. Only the *shape* (steep fall-off) is claimed to be robust.

4. **"Why believe GC dendrites are excitable if nobody has patched them?"**
   All evidence is Ca2+ imaging plus somatic recording; the authors say so explicitly.

5. **"What does 'dynamic connectivity' predict that fixed connectivity does not?"**
   That lateral inhibition is strongest early in an MTC spike train and for strongly/quickly activated glomeruli, then wanes as recurrent inhibition truncates dendritic AP spread (Fig. 4). No experimental test is presented.

6. **"Does one GC contact one MTC only once?"**
   Assumed, on the basis of Woolf et al. 1991 (branch-level observation) and orthogonal geometry. It is an assumption, flagged as failing near the MTC soma.

7. **"Is the inhibition onto MTCs from GCs at all?"**
   Not questioned in this 2006 review (PV+ EPL interneurons are not discussed). See Egger & Kuner 2021 for the later doubt.

---

## 5. Caveats (critical reader)

- **Heterogeneous species:** rat, mouse, rabbit (dendritic field radius), turtle and frog (dendritic spikelets, AP-independent self-inhibition) are combined into one picture.
- **Internal inconsistencies in the estimate:** 1800 vs 2000 glomeruli; 16,000 µm vs 10,000 µm dendritic length; 1000 vs 500 million synapses.
- **Reference list has duplicates** (refs 18/21, 24/26, 70/77 are the same papers), so reference numbers alone can mislead.
- "accessory olfactory nucleus" is written where the anterior olfactory nucleus is presumably meant (my reading; the text says "accessory").
- Mode → function mapping is conjecture. The later Egger lab papers (2015–2020) revise it substantially: the local mode becomes a Nav-dependent spine spike with HVA + NMDAR cooperation, and T-type channels are demoted from release to dendritic Ca2+ entry (see `EggerDiamond2020.md`, `EggerKuner2021.md`).
- The asynchronous-release statement is attributed to ref 51 (Schoppa & Westbrook 1999, the IA paper); the citation fits the IA claim better than the asynchronous-release claim. Check the primary source before quoting.
