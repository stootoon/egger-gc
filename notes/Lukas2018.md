# Lukas, Holthoff & Egger (2018) Methods Mol Biol 1820:157–166 (Chapter 13)

**"Long-Term Plasticity at the Mitral and Tufted Cell to Granule Cell Synapse of the Olfactory Bulb Investigated with a Custom Multielectrode in Acute Brain Slice Preparations"** (in *Olfactory Receptors: Methods and Protocols*; doi 10.1007/978-1-4939-8609-5_13)

Source: `txt/Lukas2018.txt` (main text read in full, l.1–431; reference list not read). Line numbers refer to that file.

**Nature of the paper**: a methods/protocol chapter. It contains essentially **no new data set**; the plasticity results are those of Chatterjee et al. 2016 (their ref. [13]). The few new quantitative items are in the Notes (Vm–EPSP correlation, summation statistics). Treat it as a methods companion to `Chatterjee2016.md`.

---

## 1. Basic premise and question

Studying plasticity at the MTC→GC synapse requires (i) stimulating the sensory input pathway (single glomeruli) rather than an arbitrary set of EPL fibres, (ii) an independent control pathway onto the same GC to demonstrate input specificity, and (iii) very stable long (≥ 50 min) whole-cell recordings from tiny GCs. The chapter describes how to build a cheap (< 2 € per electrode) custom multi-wire stimulation electrode with tip spacing down to 100 µm, how to place it on OB slices to stimulate neighbouring glomeruli independently, and the practical criteria for acceptable long-term GC recordings and analysis. Its relevance for modelling is mainly as a record of the experimental conditions and of artefacts (Vm-dependence of the EPSP amplitude) that qualify the plasticity data.

**Preparation (as stated in this chapter)**

| Item | Value (source) |
|---|---|
| Species | Rat (rat OB slice in Fig. 2b; rat glomeruli ~100–120 µm, l.161–162). Age: **not reported** here (Chatterjee 2016: PND 11–17) |
| Slice | Acute OB slices; **horizontal slices recommended** (Note 5, l.370) — note Chatterjee 2016 states *sagittal* |
| Temperature | **Room temperature (~21 °C)** for all long-term experiments (Note 7, l.394–396) |
| Recording | Whole-cell (current clamp implied; EPSPs); pipettes 6–8 MΩ, borosilicate (l.138–139) |
| Internal | 130 K-methylsulfate, 10 HEPES, 4 MgCl2, 4 Na2ATP, 0.4 NaGTP, 10 Na-phosphocreatine, 2 ascorbate, pH 7.2 (l.135–137); no indicator |
| ACSF | 125 NaCl, 26 NaHCO3, 1.25 NaH2PO4, 20 glucose, 2.5 KCl, 1 MgCl2, 2 CaCl2 (l.129–131) |
| Stimulation | Glomerular (or olfactory-nerve) electrical stimulation through custom 4-channel electrode: Teflon-coated silver wire 75 µm (140 µm coated); thread lead ~250 µm to hit next-to-neighbouring glomeruli; STG stimulator, max 800 µA/channel (l.122–123, l.160–163, l.201–206) |
| Stim. strength | "between 50 and 200 pA" (l.221–222) — **almost certainly a typo for µA** (Chatterjee 2016: "100–400 µA") |
| Holding / quality | Leak current > −30 pA at holding potential of **−80 mV** → discard; Vm kept stable within 2–3 mV (l.237–249) |

---

## 2. Key findings / quantitative content

1. **Protocol** (identical to Chatterjee 2016): control 10 min @ 0.1 Hz (text also mentions "12–15 min of control recording", l.252); induction pattern ×10 @ 0.1 Hz at the same intensity; long-term ≥ 30 min @ 0.1 Hz (l.254–263). Recording must last "the required 50 min" (l.240).
2. **Induction patterns**: TBS = 5 bursts × 4 stimuli @ 40 Hz, bursts @ 4 Hz; θ-only = 5 @ 4 Hz; γ-only = 20 @ 40 Hz; SBS = one burst of 4 @ 40 Hz. Quote: "five bursts at 40 Hz with four APs each, spaced at 4 Hz" (l.284–285). Frequencies chosen "at the lower end of γ and Θ ... because ... room temperature" (l.285–288).
3. **Independence of two glomerular channels**: second channel stimulated with a 5 s offset; in "13 out of 15 experiments the summed response was the same or below the simultaneous stimulation response" (n = 15) — i.e. linear or supralinear summation, indicating non-overlapping synapse sets "and also nonlinear interactions" (l.275–281). Fig. 2b example shows linear summation. Given one responding channel, the likelihood of a second responding channel was "close to 100%" (l.270–272).
4. **Vm-dependence of EPSP amplitude (Note 6; new data)**: in a subset of experiments, EPSP amplitude decreased linearly with depolarisation: slope **−0.61 ± 0.19 mV EPSP per mV Vm**, offset at extrapolated Vm = 0 of **−29 ± 9 mV**, n = 5 experiments; implied "reversal" ≈ **−50 mV** rather than ~0 mV. Quote: "slope of −0.61 ± 0.19 mV EPSP amplitude per mV Vm and a mean offset at the extrapolated Vm = 0 of −29 ± 9 mV (n = 5" (l.384–386). Not explained by driving force; authors suggest active dendritic conductances inactivating at depolarised Vm, "e.g., T-type Ca2+ channels" (l.387–393).
5. **EPSP kinetics / barrages (Note 8)**: intraglomerular stimulation directly activates MTC apical dendrites and "usually EPSPs with a decay time constant below 100 ms are elicited"; stimulation on the olfactory nerve bundle more often yields **barrages** of EPSPs via long-lasting glomerular network activation (l.403–411). Barrages in "about 50% of recordings", uncorrelated with first-EPSP amplitude; no difference in plasticity induction (l.311–319, l.412–414).
6. **Temperature note (Note 7)**: they state (citing their refs [28, 29]) that endogenous buffer capacity of GCs, and Ca2+ transients and EPSP amplitudes elicited by two-photon uncaging, "were not strongly affected by a switch from room temperature to near-physiological temperatures" (l.398–402). No numbers given here.
7. **Analysis rules**: discard traces contaminated by spontaneous activity before or during the EPSP rise; analyse only the first EPSP (identified by latency); CV = SD/mean during control vs the later 20 min of the long-term phase; plasticity criterion ≥ ±10 % change of long-term mean; cross-experiment averages weighted by number of clean traces (l.296–338).
8. **Results summary (from Chatterjee 2016, restated qualitatively)**: homosynaptic, bidirectional long-term plasticity at the MTC→GC synapse; "our group was the first to show long-term potentiation at this synapse" (l.56–59). No magnitudes given in this chapter.

### Things asked for but NOT in this paper

Ca2+/Na+ transients, absolute concentrations, uEPSP amplitudes, pharmacology (APV etc.), knockouts, plateau/LLD, asynchronous release, plasticity magnitudes/time courses, paired-pulse ratios: **not reported here** (see `Chatterjee2016.md` for plasticity magnitudes, NMDAR dependence and short-term plasticity).

---

## 3. Model-relevant parameters

| Parameter | Value | Notes / source |
|---|---|---|
| GC holding potential | −80 mV; leak > −30 pA rejected | recording-quality criterion only; Rin not reported in this chapter |
| Sensitivity of compound EPSP amplitude to Vm | −0.61 ± 0.19 mV per mV (n = 5, subset of experiments) | apparent "reversal" ≈ −50 mV; suggests a voltage-inactivating boosting conductance (T-type suggested) contributing substantially to somatic compound EPSP amplitude at −80 mV. A useful qualitative target: hyperpolarised GC → boosted EPSP |
| Compound EPSP decay (intraglomerular stim) | time constant "below 100 ms" | RT |
| Two-glomerulus summation | linear to supralinear in 13/15 | |
| Barrage probability | ~50 % of recordings | depends on stimulation site (ON bundle) |
| Glomerulus diameter (rat) | ~100–120 µm | l.161–162 |
| Induction protocols | TBS / θ-only / γ-only / SBS, ×10 @ 0.1 Hz | see `Chatterjee2016.md` |
| Temperature dependence of κE, uncaging Ca2+ transients and uEPSPs | "not strongly affected" RT → near-physiological | cited, no numbers |

---

## 4. Authors' interpretation / proposed functional role

- Glomerular stimulation mimics activation of the sensory input pathway; the multielectrode allows independent stimulation of neighbouring glomeruli and thereby the demonstration that MTC→GC plasticity is homosynaptic ("homoglomerular").
- Multi-site stimulation also raises the chance of finding connected inputs and of evoking postsynaptic GC spikes (used in another study from the lab, their ref. [17]).
- Electrical stimulation is presented as a cheap, fast alternative to optogenetic input activation.
- The Vm–EPSP correlation is attributed to dendritic integration with active conductances (e.g. T-type channels) that inactivate with depolarisation.

---

## 5. Caveats and limitations (critical reading)

1. **No independent data**: the chapter cannot be counted as a replication of Chatterjee et al. 2016 — same experiments, same lab.
2. **The Vm–EPSP dependence is a significant confound for the plasticity results**: a 2–3 mV drift (their tolerated range) × 0.61 mV/mV ≈ 1.2–1.8 mV, i.e. **~15–20 % of a typical 8–9 mV compound EPSP** — the same size as the reported LTD and above the ±10 % plasticity criterion. The authors say they screened for Vm–amplitude correlation combined with drift and discarded such experiments, but the screening is post hoc, the relation was seen only in "a subset" (n = 5 analysed), and slow changes in the underlying conductance (rather than Vm) would not be caught.
3. Typographical/consistency issues: stimulation strength given in "pA" (should be µA); horizontal slices recommended here vs sagittal slices stated in Chatterjee 2016; control period "10 min" vs "12–15 min"; summation n = 15 here vs n = 13/14 in Chatterjee 2016.
4. Room temperature; the claim that RT→physiological temperature has little effect on buffering/uncaging responses is cited without numbers, and does not address temperature effects on kinetics, extrusion, or plasticity induction (they say plasticity at physiological temperature "remains to be elucidated").
5. Monopolar surface wires of 75 µm on ~100 µm glomeruli: current spread to neighbouring glomeruli, the olfactory nerve layer, or directly to MTC dendrites/EPL is not quantified; "independence" is tested only by summation, which shows non-overlap of synapse sets on the recorded GC but not that each wire activates a single glomerulus.
6. Trace exclusion for "contamination" and experiment exclusion for drift are experimenter judgements; numbers excluded are not reported.
