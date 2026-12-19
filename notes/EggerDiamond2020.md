# Egger & Diamond 2020 — A17 amacrine cells and olfactory granule cells: parallel processors of early sensory information

*Front Cell Neurosci 14:600537 (mini review). Source text: `txt/EggerDiamond2020.txt`. Figures absent; legends only.*

Quotes are verbatim but short; a quote may be split across lines in the txt, so grep for a 3–5 word fragment.

---

## 1. Basic premise and central claims

**Premise.** Two axonless interneurons, the retinal A17 amacrine cell and the olfactory bulb GC, break Cajal's law of dynamic polarisation: the same dendrite receives input and delivers output. Both return GABAergic feedback to the very terminal that excited them.

**Logical chain.**

1. Both cells carry ~150–200 reciprocal synapses, and circuit geometry limits each cell pair to about one contact.
2. Both isolate those synapses electrically/chemically, so each synapse can work on its own → the cell is a **parallel processor** (many independent feedback microcircuits in one neuron).
3. But they reach that end by different means, and the differences are informative:

| Feature | **A17 amacrine cell** | **Olfactory GC** |
|---|---|---|
| Isolation device | very thin dendrite (~130 nm) between varicosities ~20 µm apart | long thin spine neck (~2 µm × ~230 nm) on a thick dendrite (~350–1100 nm) |
| Dendrite designed to… | attenuate (keep varicosities apart) | conduct (lets depolarisation traverse the arbor) |
| Fires APs? | no (most species); Nav ~3 nS, clamped by Kv | yes; global APs back-propagate; Nav in spines → spine spike |
| Postsynaptic glutamate receptor | Ca2+-permeable AMPARs (+ extrasynaptic NMDARs) | Ca2+-impermeable AMPARs + NMDARs |
| Ca2+ source for release | AMPAR Ca2+ alone can suffice; L-type Cav + CICR for a second component | N/P/Q Cav + NMDARs, cooperative, needs Nav boost |
| Cav types | mainly L-type | T- and L-type for dendritic/spine Ca2+; N/P/Q for release |
| BK channels | in varicosity; regulate one release component | present in GC but apparently not in reciprocal spines |
| Target receptors | GABA-A and GABA-C on rod bipolar terminal | GABA-A on MTC dendrite |
| Centrifugal input | none | powerful glutamatergic cortical feedback |
| Cell-class diversity | 1 of 63 amacrine types | ~6 morphological GC subtypes (likely underestimate) |
| Adult neurogenesis | no | yes |

4. **Conclusion.** A17s are single-purpose local feedback devices (rod pathway, near-threshold vision). GCs add a second layer: because they can spike, they can switch between independent local processing and cell-wide (lateral) signalling, and can be driven by cortex. Whether a GC spine can release GABA *without* its own glutamatergic input is left open.

---

## 2. Key facts and numbers stated

### GC anatomy

1. **Reciprocal synapses per cell:** "similar numbers of reciprocal synapses (150–200" for GCs and A17s (Price & Powell 1970a; Grimes et al. 2010; Geramita et al. 2016).
2. **GC apical dendrite diameter:** "quite thick (∼350–1,100 nm diameter" (Rall & Shepherd 1968).
3. **Spine neck:** "GC spine necks are long" — "(nearly 2 µm) and thin (∼230 nm diameter) and often contain mitochondria" (Woolf et al. 1991). Mitochondria "likely increase their axial resistance".
4. **Spine head size:** not reported (only "particularly large spines").
5. **All GC output is from apical dendritic spines** receiving input "primarily from the lateral dendrites of MTCs" (Price & Powell 1970b; Naritsuka et al. 2009).
6. **One contact per pair:** "a particular GC rarely contacts an MTC more than once" (Woolf et al. 1991).
7. **GC subtypes:** "current count of six morphological subtypes" (Breton-Provencher & Saghatelyan 2012; Nagayama et al. 2014; Takahashi et al. 2018).
8. **Gap junctions** between GCs (Reyher et al. 1991).
9. GC:MC ratio, GC numbers, spine density, dendritic length: not reported in this paper.

### A17 anatomy (for the comparison)

10. Dendrites "∼130 nm diameter", unbranched; varicosities "∼1 µm diameter" at "∼20 µm intervals" (Grimes et al. 2010; Zhang et al. 2002).
11. Each varicosity typically has **two** feedback synapses; the second is "∼500 nm from the ribbon" with BK channels and GABA-C receptors (Grimes et al. 2015).
12. A17 Nav conductance "∼3nS" (Grimes et al. 2010).
13. Amacrine types: "63 molecularly defined subtypes" (Yan et al. 2020).

### Channels and release in the GC spine

14. **Nav, two roles:** somatic APs "readily propagate into the EPL dendrites" (Egger et al. 2003; Pressler & Strowbridge 2019); and spine Navs "underlie local, regenerative events ('spine spikes')" that "allow a single MC input to elicit reciprocal feedback inhibition" (Bywalez et al. 2015; Nunes & Kuner 2018; Lage-Rupprecht et al. 2020).
15. **Kv:** GC dendrites express "A-type and delayed rectifier Kvs" (Hwang et al. 1993; Veh et al. 1995; Schoppa & Westbrook 1999) "that may limit interactions between spines, but they do not appear to influence signals from within reciprocal spines" (Bywalez et al. 2015).
16. **Cav division of labour:** "T-type and L-type channels mediate Ca2+ influx into dendrites and spines" (Egger et al. 2003, 2005; Pinato & Midtgaard 2003, 2005; Pressler & Strowbridge 2019; Müller & Egger 2020), "but N/P/Q-type Cavs (along with NMDA receptors…) provide the Ca2+ required for synaptic release" (Isaacson 2001; Lage-Rupprecht et al. 2020).
17. **BK:** GCs express BK (Isaacson & Murphy 2001) "although they do not appear to be present in the reciprocal spines" (Bywalez et al. 2015).
18. **CICR:** "may contribute to postsynaptic Ca2+ signals in GC spines" (Egger et al. 2005; Bywalez et al. 2015) "but its effect on feedback GABA release remains unclear".
19. **Receptors:** MTC glutamate "activates calcium-impermeable GluARs and GluNRs on GC spines" (Trombley & Shepherd 1992; Isaacson & Strowbridge 1998; Schoppa et al. 1998; Isaacson 2001). GABA-A on MC dendrites (Nicoll 1971).
20. **Release cascade:** AMPAR depolarisation, "amplified locally by Navs in GC spines" (Halabisky et al. 2000; Bywalez et al. 2015), "activates (N and P/Q) Cavs and relieves the Mg2+ block of GluNRs", both supplying Ca2+ for release, "most likely via a cooperative mechanism" (Lage-Rupprecht et al. 2020).
21. **Release probability, release machinery proteins:** not reported in this paper.
22. **Asynchronous release:** mentioned only functionally — GCs proposed to contribute to decorrelation and gain control "via the asynchronous release of GABA" (Friedrich et al. 2004; Abraham et al. 2010; Gschwend et al. 2015).
23. **TRPC / ICAN, IA specifics, T-type in release:** not discussed.

### Global signalling and inputs

24. **Thresholds for global signals are low:** "even though thresholds for such global signals are low" (Lage-Rupprecht et al. 2020; Müller & Egger 2020). No number given here.
25. **Centrifugal input:** "GCs also receive powerful glutamatergic, centrifugal inputs" (Price & Powell 1970c; Balu et al. 2007; Pressler & Strowbridge 2017); these "may drive GC spiking and facilitate lateral inhibitory signaling". Inhibitory input onto GCs: not discussed.
26. **No paired-recording proof:** "definitive experiments with paired MTC-GC recordings have remained elusive" (Isaacson 2001; Kato et al. 2013; Pressler & Strowbridge 2017).
27. **In vivo GC firing rates, Vm, anaesthetised vs awake:** not reported.

### Function

28. **Output is decorrelated:** in both systems feedback inhibition is "largely decorrelated, possibly providing a low-noise inhibitory tone that may enhance the fidelity of feedforward signals".
29. **Contrast enhancement doubted:** analogous centre-surround roles were proposed for GCs (Yokoi et al. 1995) "but lateral interactions between MTCs were found later to be sparse and spatially dispersed" (Fantana et al. 2008; Kim et al. 2011; Lehmann et al. 2016). Chemotopy "may not constitute a general rule" (Murthy 2011).
30. **GC impact questioned:** "the overall impact of GCs on MTC spiking frequency has been questioned" (Fukunaga et al. 2014; Burton 2017); other interneurons contribute (PV etc.: Kato et al. 2013; Miyamichi et al. 2013).
31. **Oscillations:** reciprocal MTC–GC interactions "underlie fast oscillations that pace MTC spiking" (Lagier et al. 2004; Fukunaga et al. 2014), potentially synchronising coactive glomeruli.
32. **Key inference:** "GCs may be unable to inhibit MTCs in neighboring, quiescent glomeruli" (citing Fukunaga et al. 2014 for the in vivo observation) — yet "GCs may mediate lateral interactions when they are activated more broadly, i.e., if neighboring glomeruli are activated simultaneously" (Lage-Rupprecht et al. 2020).
33. **A17 function:** feedback proposed to "increase the gain and sharpen the time course of transmission between RBCs and A2s" for single-photon signals (Grimes et al. 2015). Coincident activation of many varicosities could make them interact, but such stimuli "are unlikely to occur during scotopic (night) vision" (Dunn et al. 2006).
34. **MTC tuft as "bipolar cell analogue":** proposed by the authors (Chen et al. 1997; Yuan & Knöpfel 2006) — an analogy, not a finding.

---

## 3. Open questions and controversies flagged

- **Can a GC spine release GABA without its own glutamatergic input?** "it remains unclear whether GC spines can release GABA without direct glutamatergic input from MTCs." This is the crux for classical lateral inhibition.
- **Do GCs matter for MTC rate at all?** (Fukunaga et al. 2014; Burton 2017.)
- **No connected GC→MTC pair has been recorded.**
- **Role of CICR in GABA release** unknown.
- **GC molecular diversity** poorly characterised; neonatal vs adult-born GCs may differ.
- **Function of the two A17 release components** unidentified.
- **Is chemotopy / centre-surround even the right frame** for the bulb?

---

## 4. Likely journal-club challenges

1. **"Why compare a retinal cell with an olfactory one — is this more than an analogy?"**
   The shared motif (axonless, reciprocal feedback onto the exciting terminal, ~150–200 synapses, one contact per pair) is anatomical fact. The functional equivalence ("parallel processor") is established for A17 by imaging (Grimes et al. 2010) and argued for GCs from uncaging data (Lage-Rupprecht et al. 2020). The paper does not claim homology.

2. **"If the GC wants independent spines, why have a thick, excitable dendrite and action potentials?"**
   The paper's reading: GCs do *both* — local feedback per spine and, when broadly activated or cortically driven, cell-wide signalling. A17s only do the first. The functional payoff of the second mode is asserted, not shown.

3. **"What stops one spine from talking to its neighbour?"**
   Neck geometry (long, thin, mitochondria-filled) and possibly dendritic Kv. Evidence cited is Bywalez et al. 2015; no direct voltage measurement in the spine is reported here.

4. **"Does GC inhibition actually change mitral cell firing?"**
   The paper concedes this has been questioned (Fukunaga et al. 2014; Burton 2017) and shifts the claim toward spike timing/oscillations and conditional lateral inhibition. No quantitative answer here.

5. **"Why does the GC need NMDARs when the A17 gets by with Ca-permeable AMPARs?"**
   Not answered mechanistically here; flagged as a "striking difference". The Egger & Kuner 2021 hypothesis supplies an answer (NMDAR as activity memory making lateral output conditional).

6. **"Is GC lateral inhibition dead, then?"**
   No: the claim is that it is *conditional* — absent onto quiescent glomeruli, present between coactive ones. Marked "may".

7. **"What does cortical feedback do in this picture?"**
   "may drive GC spiking and facilitate lateral inhibitory signaling" — speculative; no data in this review.

---

## 5. Caveats (critical reader)

- **Mini review, heavily self-cited on the GC side;** the central mechanistic claims rest on Bywalez et al. 2015 and Lage-Rupprecht et al. 2020, the latter cited here as a **bioRxiv preprint**.
- **Numbers come from different species and eras** (Rall & Shepherd 1968 rabbit modelling for dendrite diameter; Woolf et al. 1991 EM for necks).
- The neck figure here ("nearly 2 µm") should be checked against the primary papers before being used as a model parameter; the review gives a single rounded value with no spread.
- The abstract sentence "shaping many parallels, signaling pathways independently" is garbled in the published text (not a pdftotext artefact as far as I can tell).
- The statement that GC AMPARs are Ca2+-impermeable is the wild-type premise that Abraham et al. 2010 manipulate (GluA2 deletion).
- "T-type and L-type mediate Ca2+ influx… but N/P/Q provide Ca2+ for release" is a sharper division than the 2006 review, where T-type channels were listed among those that "may contribute to the calcium influx that is required for vesicle fusion". The two reviews disagree on T-type involvement in release; treat as revised view, not settled fact.
