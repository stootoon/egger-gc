# Stroh, Freichel, Kretz, Birnbaumer, Hartmann & Egger (2012) J Neurosci 32(17):5737–5746

**"NMDA Receptor-Dependent Synaptic Activation of TRPC Channels in Olfactory Bulb Granule Cells"**

Source: `txt/Stroh2012.txt` (read in full; line numbers below refer to that file). **Grep note**: in this txt "±" is rendered as "⫾", "=" as "⫽", "<" as "⬍", "~" as "⬃", "Δ" as "⌬", "τ" as "␶", "µ" as "␮" and superscript minus as "⫺"; the quotes below are normalised, so grep for the bare numbers (e.g. `17.7`, `176`) rather than the full quoted string. All averages in this paper are **mean ± SD** ("All averages are given ±SD", l.145).

---

## 1. Basic premise and question

Earlier work in frog (Hall & Delaney 2002) and rat (Egger 2008) GCs had shown that a *synaptically* evoked Na+ spike is followed by a long-lasting depolarisation (LLD, "plateau", attributed to a Ca2+-activated non-selective cation current, I_CAN) and a slow, global extra Ca2+ entry carried by T-type channels; the molecular identity of I_CAN was unknown. The paper tests the hypothesis that **TRPC channels are the molecular correlate of I_CAN in GCs**, using mouse knockouts (TRPC1−/−, TRPC4−/−, TRPC1/4 DKO; GC-specific NR1 KO). They ask (i) is the LLD present in mouse, (ii) does it need NMDARs in the GC itself, (iii) does it need group I mGluRs, (iv) which TRPC subunits, and (v) does it matter for GC output (asynchronous recurrent inhibition of mitral cells). It matters because it identifies a slow (hundreds of ms) depolarising conductance, gated by coincidence of synaptic NMDAR activation and a Na+ spike, that could prolong Ca2+ entry and GABA release from the reciprocal spine.

**Preparation**

| Item | Value (source) |
|---|---|
| Species | Mouse, either sex; WT Bl6 and 129SvJ; TRPC-deficient mice on mixed 129SvJ background (l.98, l.104) |
| Age | Slices P16–P213 overall (l.104); glomerular-stim experiments P17–P132 (l.164); age groups P16–22 (n=32), P32–42 (n=6), P66–139 (n=7) (l.183–184) |
| Prep | Acute sagittal OB slices, 250 µm (l.102–103) |
| Temperature | **Room temperature (~21 °C)** (l.108) |
| GC recording | Whole-cell current clamp, EPC-9; K-methylsulfate internal (130 K-MeSO4, 10 HEPES, 4 MgCl2, 4 Na2ATP, 0.4 NaGTP, 10 Na-phosphocreatine, 2 ascorbate, pH 7.2) (l.110–114) |
| Indicator | **100 µM OGB-1** (Ca2+), two-photon at 800 nm, Olympus Fluoview 300 (l.114, l.75–77) |
| ACSF | 125 NaCl, 26 NaHCO3, 1.25 NaH2PO4, 20 glucose, 2.5 KCl, **1 MgCl2, 2 CaCl2** (l.116–117) |
| Stimulation | **Glomerular electrical stimulation** (500–800 µA, 100 µs) → EPSP or synaptic AP ("glAP"); **somatic current injection 1 ms, 1000 pA** → "sAP" (l.136–138, l.163–164) |
| GC selection | Mostly superficial GCs near the mitral cell layer (l.129–133) |
| Holding | GCs held at −70 to −80 mV; cells needing >50 pA holding current rejected (l.139–141) |
| MC recording (DDI) | Voltage clamp, Cs-methylsulfate internal + 10 TEA + 10 mM QX-314; **Mg2+-free ACSF**; step −70 → 0 mV for 20 ms; Rs < 20 MΩ; DDI sampled every 60–120 s (l.121–124, l.143–145, l.69–71) |
| Drugs | D-APV 25 µM; YM289189 [sic] 10 µM (mGluR1) + MPEP 40 µM (mGluR5) (l.117–120, l.224–226) |

Definition used throughout: **τ1/2 = half-duration from the peak onward** (for Vm: from onset of the LLD/ADP right after the Na+ spike to half its maximum amplitude) (l.122–126). Data are often expressed as the ratio **sAP-ADP / glAP-ADP** ("the smaller the ratio, the stronger the synaptic contribution", l.126–129).

---

## 2. Key findings

### A. LLD after synaptic spikes in WT mouse GCs (Fig. 1)

1. **Resting potential**: −79 ± 4 mV (n = 17). Quote: "The average resting potential was at Vm = −79 ± 4 mV (n = 17)" (l.138–139).
2. **LLD after glAP**: amplitude above rest **17.7 ± 6.4 mV**; half-duration **τ1/2 = 176 ± 175 ms**; n = 49 GCs. Quote: "mean amplitude above resting potential, 17.7 ± 6.4 mV; mean half-duration τ1/2, 176 ± 175 ms; n = 49 GCs" (l.169–170). Note the SD ≈ mean: highly skewed/variable.
3. **ADP after current-evoked sAP** (same cells): amplitude **11.1 ± 4.7 mV**, τ1/2 **42 ± 22 ms**; p < 0.001 for both vs LLD (Wilcoxon). Quote: "11.1 ± 4.7 mV and a mean half-duration τ1/2 of 42 ± 22 ms (p < 0.001 for both" (l.173–175).
4. **LLD outlasts the just-subthreshold glomerular EPSP**: τ1/2 **166 ± 174 ms vs 88 ± 58 ms**, n = 39, p < 0.001. Quote: "(τ1/2, 166 ± 174, vs 88 ± 58 ms; n = 39; p < 0.001)" (l.177–178). Authors conclude LLD needs both synaptic input and a Na+ AP.
5. **Age**: LLD present in all three age groups (P16–22 n=32; P32–42 n=6; P66–139 n=7); amplitude and duration "decreased slightly with age" (no numbers given per group); LLD vs ADP p < 0.005 in all groups (l.181–190).
6. **Ca2+ transients (OGB-1 ΔF/F), glAP vs sAP, same locations**:
   - τ1/2: **1200 ± 800 ms (glAP) vs 750 ± 460 ms (sAP)**, n = 40 spines in 27 cells, p < 0.001. Quote: "(τ1/2, 1200 ± 800 ms, vs 750 ± 460 ms; n = 40 spines in 27 cells" (l.160).
   - Amplitude: **39 ± 15 % vs 33 ± 14 % ΔF/F**; amplitude ratio glAP/sAP **1.21 ± 0.28**, p < 0.001. Quote: "(39 ± 15 vs 33 ± 14%; amplitude ratio glAP/sAP, 1.21 ± 0.28; p < 0.001)" (l.162–163).
   - **No significant spine vs dendrite difference** for either data set; pooled (text says "n = 51 locations", l.165; Fig. 1D legend says "n = 43 dendrites and spines", l.155 — **inconsistent n within the paper**; the text also says "n = 40 spines in 27 cells").
   - The extra Ca2+ signal is thus **global** (spine and parent dendrite alike).

### B. NMDAR dependence (Fig. 2A–C)

7. **25 µM D-APV on the LLD** (n = 15 cells): τ1/2 **235 ± 236 → 92 ± 44 ms**; amplitude **20.8 ± 8.1 → 15.6 ± 6.8 mV**; p < 0.002 for both. Quote: "(235 ± 236 vs 92 ± 44 ms; 20.8 ± 8.1 vs 15.6 ± 6.8 mV; p < 0.002 for both; n = 15 cells)" (l.177–178).
8. **APV on Ca2+ transients**: τ1/2 ratio glAP/sAP **2.26 ± 1.10 → 0.92 ± 0.08** (n = 6, p < 0.025); amplitude ratio **1.34 ± 0.29 → 1.06 ± 0.12** (n = 7, p < 0.025). Quote: "τ1/2 ratio glAP/sAP, control, 2.26 ± 1.10, vs APV, 0.92 ± 0.08; n = 6" (l.180–182). (Legend of Fig. 2B says n = 6 locations.)
9. **APV does not change the sAP-evoked Ca2+ transient**: amplitude 28 ± 8 % vs 26 ± 10 % ΔF/F. Quote: "mean amplitude, control, 28 ± 8%, vs APV, 26 ± 10%" (l.183–184).
10. **GC-specific NR1 knockout** (viral Cre in GluN1-2lox mice; MTCs not infected): no plateau in any GC. glAP/sAP ratio **0.97 ± 0.10 (amplitude)** and **1.00 ± 0.14 (τ1/2)**; absolute sAP-ADP amplitude 13.0 ± 5.6 mV, τ1/2 29 ± 19 ms; **n = 5 cells**. Quotes: "The mean glAP/sAP ratio was 0.97 ± 0.10 for the amplitude and 1.00 ± 0.14 for τ1/2" (l.193–194); "ADP amplitude, 13.0 ± 5.6 mV; ADP_τ1/2, 29 ± 19 ms; n = 5 cells" (l.210–211). This rules out a purely presynaptic (MTC autoreceptor) explanation for the APV effect.

### C. Not group I mGluR dependent (Fig. 2D)

11. **10 µM YM289189 + 40 µM MPEP** (≥10 min wash-in; n = 5 cells): LLD τ1/2 **297 ± 287 → 336 ± 315 ms**; amplitude **22.2 ± 5.6 → 21.6 ± 5.3 mV** (no decrease; no p value given). Quote: "(297 ± 287 vs 336 ± 315 ms; 22.2 ± 5.6 vs 21.6 ± 5.3 mV; n = 5 cells" (l.230–231).

### D. TRPC1/TRPC4 knockouts (Figs 3–5)

12. **Expression**: TRPC4 and TRPC1 protein in GCL and EPL (immunofluorescence + EM; absent in TRPC1/4/5 TKO or no-primary controls); **TRPC5 not observed in GCs** (data not shown) (l.213–216, l.233–236). Mitral cells express TRPC1 and TRPC4; tufted cells TRPC1 only; neither in ORN axons (data not shown) (l.328–332).
13. **TRPC4−/−**: sAP/glAP-ADP **τ1/2 ratio 0.64 ± 0.16 (n = 14) vs WT 0.38 ± 0.23 (n = 49)**; reported p < 0.001. Quote: "(0.64 ± 0.16, n = 14, vs 0.38 ± 0.23, n = 49; p < 0.001 for both)" (l.223–224). The sentence then says "the ADP ratios, the absolute mean ADP amplitude, and τ1/2 were similar in TRPC4−/− and WT (p > 0.05 for all)" — **the wording is ambiguous** ("p < 0.001 for both" although only a τ1/2 ratio is quoted; and "ADP ratios ... similar"). Fig. 3D legend indicates amplitude-ratio significance by asterisks only; numeric amplitude ratios for single KOs are **not reported in the text**. → Plateau reduced but not abolished.
14. **TRPC1/4 DKO**: plateau "almost completely absent"; both amplitude and τ1/2 ratios significantly different from WT (n = 21 vs n = 49; p < 0.001 for both); absolute sAP-ADP amplitude and τ1/2 unaltered (p > 0.05). **Numeric DKO Vm ratios not reported in the text** (Fig. 3D only). (l.241–250)
15. **Residual glAP-ADP in DKO = the EPSP**: in DKO, EPSP τ1/2 just below threshold **71 ± 54 ms** vs glAP-ADP τ1/2 **69 ± 38 ms** (n = 21). Quote: "TRPC1/4 DKO (71 ± 54 vs 69 ± 38 ms; n = 21)" (l.256–257). EPSP τ1/2 not different between DKO and WT (p = 0.40).
16. **TRPC1−/−** (n = 7 GCs): partial reduction; single KOs differ from DKO in τ1/2 ratio (TRPC1−/− vs DKO p < 0.05; TRPC4−/− vs DKO p < 0.02; Kruskal–Wallis then Mann–Whitney with Bonferroni–Holm). **Numeric TRPC1−/− ratios not reported in the text.** Quote: "TRPC1−/− vs DKO, p < 0.05, and TRPC4−/− vs DKO, p < 0.02" (l.271–273). Overall Kruskal–Wallis p < 0.0001 for both ratios (Fig. 3D legend, l.300).
17. **Extra Ca2+ entry abolished in DKO** (Fig. 5): (ΔF/F)glAP vs (ΔF/F)sAP amplitude **36 ± 13 vs 35 ± 14 %**; τ1/2 **580 ± 380 vs 590 ± 340 ms**; n = 28 locations in 11 cells; both p > 0.1. sAP/glAP ratios **0.97 ± 0.08 (amplitude) and 1.04 ± 0.20 (τ1/2)**, not different from 1 (p > 0.25, single-sample t test). Quotes: "(36 ± 13 vs 35 ± 14% and 580 ± 380 vs 590 ± 340 ms; n = 28 locations in 11 cells" (l.284–286); "(0.97 ± 0.08 and 1.04 ± 0.20, p > 0.25, single-sample t test)" (l.291–292).

### E. Excitability and morphology unchanged in DKO (Table 1, l.342–360; mean ± SD, Mann–Whitney)

| Parameter | WT (n) | TRPC1/4 DKO (n) | p |
|---|---|---|---|
| Input resistance | 1.07 ± 0.39 GΩ (20) | 0.89 ± 0.44 GΩ (19) | 0.14 |
| Na+ spike amplitude (sAP) | 105 ± 10 mV (35) | 111 ± 16 mV (20) | 0.08 |
| Na+ spike half-width | 1.9 ± 0.4 ms (18) | 2.1 ± 0.4 ms (19) | 0.11 |
| No. of APs at 50 pA, 800 ms | 8.8 ± 3.7 (30) | 7.7 ± 3.8 (14) | 0.24 |
| Extracellular stim. threshold | 620 ± 420 µA (35) | 620 ± 380 µA (23) | 0.33 |
| Just-subthreshold EPSP τ1/2 | 88 ± 58 ms (39) | 71 ± 54 ms (21) | 0.40 |
| Apical dendrite length | 240 ± 150 µm (25) | 215 ± 110 µm (9) | 0.67 |
| No. of branchpoints | 2.6 ± 1.1 (25) | 2.0 ± 1.7 (9) | 0.24 |

Additional: fraction of cells silent at 50 pA: **0.35 (WT) vs 0.39 (DKO)**. Quote: "the fraction of silent cells was 0.35 in the WT and 0.39 in the DKO" (l.331). (The table layout in the txt is slightly garbled, but each number can be matched to its row.)

### F. Asynchronous recurrent inhibition of mitral cells (Fig. 6)

18. **DDI decay** (MC voltage clamp, 20 ms step to 0 mV, 0 Mg2+, QX-314): τ1/2 **DKO 70 ± 30 ms (n = 8) vs WT 280 ± 140 ms (n = 7)**, p < 0.005. Quote: "DKO, 70 ± 30 ms, n = 8 cells, vs WT, 280 ± 140 ms, n = 7 cells" (l.389).
19. **DDI charge**: **WT 143 ± 115 nA·ms vs DKO 43 ± 27 nA·ms**, p < 0.025. Quote: "larger in the WT (143 ± 115 nA ms) than in the DKO (43 ± 27 nA ms; p < 0.025)" (l.395–396).
20. DDI amplitudes highly variable, not significantly different (values not reported); no amplitude–half-duration correlation (WT r = −0.27; DKO r = −0.31) (l.390–394).

### Things asked for but NOT in this paper

- Rise times / decay time constants (exponential τ) of Ca2+ transients: **not reported** (only half-durations τ1/2).
- Absolute [Ca2+] or [Na+] changes: **not reported** (ΔF/F only, 100 µM OGB-1).
- Unitary EPSP/uEPSP amplitudes: **not reported** (only τ1/2 of just-subthreshold compound glomerular EPSP).
- Nav, T-type, HVA pharmacology: **not tested here** (T-type involvement in the slow Ca2+ entry is cited from Egger 2008, not shown here).
- Store involvement: not tested here; ryanodine/IP3 statements are citations to Egger et al. 2005 (l.416–418).
- Flufenamic acid / intracellular buffering block of I_CAN: cited from earlier frog/rat work (l.45–47), not repeated.
- Plasticity, paired-pulse ratios: **not reported**.
- The plateau *current* itself (voltage clamp, reversal potential, conductance): **not measured** — only the voltage LLD in current clamp.

---

## 3. Model-relevant parameters

| Parameter | Value | Notes / source |
|---|---|---|
| GC resting Vm | −79 ± 4 mV (n=17) | K-MeSO4 internal, RT; no LJP correction stated (l.138) |
| GC input resistance | 1.07 ± 0.39 GΩ (n=20) | WT, Table 1 |
| Na+ spike amplitude (somatic, sAP) | 105 ± 10 mV (n=35) | Table 1 (presumably from holding potential; reference not stated) |
| Na+ spike half-width | 1.9 ± 0.4 ms (n=18) | RT (~21 °C) — will be shorter at physiological T |
| Firing to 50 pA, 800 ms | 8.8 ± 3.7 APs (n=30) → ~11 Hz | 35 % of WT cells silent at 50 pA |
| Apical dendrite total length | 240 ± 150 µm (n=25) | Biocytin/Neurolucida; superficial GCs |
| Apical dendrite branchpoints | 2.6 ± 1.1 | Table 1 |
| ADP after single somatic AP | 11.1 ± 4.7 mV above rest; τ1/2 42 ± 22 ms | intrinsic (non-synaptic) component |
| LLD after synaptic AP | 17.7 ± 6.4 mV above rest; τ1/2 176 ± 175 ms (n=49) | heavy-tailed; APV subset had 235 ± 236 ms; mGluR subset ~300 ms |
| LLD in APV | 15.6 ± 6.8 mV; τ1/2 92 ± 44 ms | ≈ EPSP-like remaining time course |
| Just-subthreshold glomerular EPSP τ1/2 | 88 ± 58 ms (WT), 71 ± 54 ms (DKO) | compound EPSP via glomerular stim; includes NMDAR component at 1 mM Mg |
| Global ΔF/F for single sAP | 33 ± 14 % (τ1/2 750 ± 460 ms) | 100 µM OGB-1: decay is dye-slowed; spine ≈ dendrite |
| Global ΔF/F for glAP | 39 ± 15 % (τ1/2 1200 ± 800 ms) | ratio glAP/sAP amplitude 1.21 ± 0.28; τ1/2 ratio ≈ 1.6 (from means) or 2.26 ± 1.10 in the APV subset |
| Gating requirement for TRPC/LLD | synaptic NMDAR activation (GC-autonomous) AND a Na+ spike | sAP alone → no LLD; subthreshold EPSP alone → no LLD; NR1 KO → none |
| mGluR1/5 requirement | none | n = 5 |
| TRPC subunits | TRPC1 + TRPC4 (both contribute; DKO abolishes); TRPC5 not detected | single KO partial |
| Effect on output | DDI τ1/2 280 → 70 ms; charge 143 → 43 nA·ms in DKO | MC recording, 0 Mg2+ |
| TRPC channel density, single-channel conductance, reversal potential, Ca2+ dependence (K_d, Hill), activation/deactivation kinetics | **not reported** | must be fitted to LLD amplitude/time course |

Modelling hints from the data (my inference, flagged as such): the LLD adds roughly **+6–7 mV** over the intrinsic ADP in amplitude (17.7 vs 11.1 mV) and prolongs half-duration ~4× (176 vs 42 ms); with Rin ≈ 1 GΩ a steady extra depolarisation of ~6 mV would correspond to a net inward current of order ~6 pA at the soma [Speculative — the paper gives no current measurement, and T-type channels contribute regeneratively].

---

## 4. Authors' interpretation / proposed functional role

- TRPC1 and TRPC4 (as heteromers; TRPC1 possibly also as homomers, since a reduced plateau survives in TRPC4−/−) are the molecular substrate of the synaptic I_CAN/plateau in GCs.
- Activation is **downstream of the GC's own NMDARs**, not group I mGluRs — a novel ionotropic-receptor route to TRPC activation; they speculate about Ca2+-activated PLCδ, Src kinase / caveolin scaffolds, but the pathway is not resolved (l.421–459).
- **Coincidence detection**: NMDAR-mediated Ca2+ rise must be boosted by the Na+ spike (extra Mg2+ unblock and/or VDCC activation) to trigger TRPC (l.460–466).
- The LLD activates T-type channels → slow global Ca2+ entry (from Egger 2008) → promotes **asynchronous GABA release**, hence slower-decaying recurrent (and probably lateral) inhibition. TRPCs are "not the only effectors" of slow output (asynchronous release persists in TTX per Isaacson & Strowbridge 1998 and is not fully blocked in DKO).
- Possible coupling to slow respiration-locked oscillations via T-channel activation/inactivation.
- Current-evoked and synaptically evoked spikes are not equivalent — relevant for STDP paradigms.

---

## 5. Caveats and limitations (critical reading)

1. **Room temperature (~21 °C)**: LLD and Ca2+ kinetics, TRPC gating and extrusion will all be faster at 35–37 °C; the half-durations cannot be transferred directly.
2. **100 µM OGB-1** (high-affinity, K_d ~200 nM) adds substantial buffer capacity: ΔF/F amplitudes are compressed/saturating and decays (τ1/2 ~0.75–1.2 s) are dominated by dye buffering. No conversion to [Ca2+]. The buffer could also dampen Ca2+-dependent TRPC activation itself (I_CAN was reported sensitive to increased buffering in earlier work), so the measured LLD may *underestimate* the unbuffered one.
3. **Huge variability**: SD ≈ mean for LLD τ1/2 (176 ± 175 ms), implying a skewed distribution; mean-based model targets are fragile. Medians not given.
4. **Global, constitutive knockouts** for TRPC1/4: MCs also express TRPC1/4 and tufted cells TRPC1, so reduced DDI τ1/2 in the DKO could be partly **presynaptic/MC-side** or network (e.g. altered MC glutamate release or MC LLD), not solely GC-autonomous. The GC-side controls (Table 1, EPSP τ1/2) reduce but do not eliminate this concern. Only the NR1 deletion was GC-specific.
5. **Small n** for key controls: NR1 KO n = 5 cells; mGluR block n = 5; TRPC1−/− n = 7; DDI n = 7 vs 8. The mGluR null result is based on n = 5 with very large variance — low power; and the completeness of mGluR block was not verified in these slices (relies on literature).
6. **DDI measured in 0 Mg2+ with a 20 ms step to 0 mV** — a strong, non-physiological drive in which NMDAR activation does not require depolarisation; relevance to the Na+-spike-gated LLD in 1 mM Mg2+ is indirect. The GC is not recorded in the DDI experiments, so it is unknown whether GCs spiked/expressed an LLD.
7. **No direct measurement of the TRPC current** (no voltage clamp, I–V, pharmacology such as flufenamic acid or SKF-96365 in mouse); "I_CAN" is inferred from current-clamp LLD. T-type involvement in the Ca2+ signal is assumed from rat (Egger 2008).
8. **Compound stimulation**: glomerular stimulation activates many MTCs and network activity; number/location of active synapses on the recorded GC is unknown; the stimulated spine was not identified (imaging locations are arbitrary spines/dendrites reporting a *global* signal).
9. **Internal inconsistency in n** for the imaging data set (n = 40 spines in 27 cells; n = 51 locations pooled; legend n = 43 dendrites and spines). Also ambiguous wording for TRPC4−/− statistics ("p < 0.001 for both"); numeric single-KO and DKO Vm ratios are only in Fig. 3D.
10. **Wide age range (P16–P213)** pooled; mixed genetic backgrounds (Bl6 and 129SvJ WT).
11. LLD defined relative to ADP; the ADP itself (11 mV, 42 ms) has unidentified ionic basis here.
12. Drug name "YM289189" in the Methods is probably a typo for YM-298198 (cf. the Fukunaga et al. 2007 reference in their list) — my inference.
