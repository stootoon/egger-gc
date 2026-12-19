# Chatterjee, Perez de los Cobos Pallares, Loebel, Lukas & Egger (2016) Neural Plasticity 2016:9124986

**"Sniff-Like Patterned Input Results in Long-Term Plasticity at the Rat Olfactory Bulb Mitral and Tufted Cell to Granule Cell Synapse"** (doi 10.1155/2016/9124986)

Source: `txt/Chatterjee2016.txt` (main text read in full, l.1–917; reference list from l.918 skimmed only). Line numbers refer to that file. All averages **± SD** unless indicated (l.132). In the txt, numbers are intact; italic variables appear as maths-italic unicode (𝑛, 𝑃, 𝑟), so grep for the digits rather than "n =".

---

## 1. Basic premise and question

MTC activity during odour sampling comes in gamma-frequency bursts locked to the respiratory (theta) rhythm, resembling hippocampal theta–gamma coupling, a pattern known to induce long-term plasticity elsewhere. Whether the MTC→GC (reciprocal) synapse itself shows long-term plasticity was barely known (LTD after TBS in the EPL: Ma et al. 2012; LTP only shown for cortical inputs onto GCs). The authors stimulate single glomeruli (the sensory input pathway) in rat OB slices, record compound EPSPs in GCs in current clamp, and test theta-burst stimulation (TBS), its components (θ-only, γ-only), and a "single-sniff" single-burst protocol (SBS). They ask which patterns induce LTD/LTP, whether induction needs NMDARs or postsynaptic spikes, whether it is input-specific, and (via CV/quantal analysis) where it is expressed. For a GC model: it gives the short-term dynamics of MTC→GC EPSPs at 4 and 40 Hz, the compound EPSP size distribution, quantal estimates (N, p, q), and plasticity rules that are **NMDAR-dependent but independent of somatic spikes**.

**Preparation**

| Item | Value (source) |
|---|---|
| Species / age | **Rat (Wistar), juvenile, PND 11–17** (l.64–65) |
| Prep | Acute **sagittal** OB slices, 300–350 µm (l.126, l.64) |
| Temperature | **Room temperature (~21 °C)**, "due to the fragility of long-term granule cell recordings" (l.76–77) |
| Recording | Somatic whole-cell **current clamp**, EPC-9; pipettes 6–8 MΩ; series resistance 10–40 MΩ (l.67–69) |
| Internal | 130 K-methylsulfate, 10 HEPES, 4 MgCl2, 4 Na2ATP, 0.4 NaGTP, 10 Na-phosphocreatine, 2 ascorbate, pH 7.2 (l.70–72). **No indicator dye** (no imaging in this paper) |
| ACSF | 125 NaCl, 26 NaHCO3, 1.25 NaH2PO4, 20 glucose, 2.5 KCl, **1 MgCl2, 2 CaCl2** (l.74–75) |
| GC properties | Rin "on the order of 1 GΩ"; Vrest −80 to −70 mV; cells with holding current "above ~−30 pA" rejected; Vm drift → rejected (l.80–87) |
| Stimulation | **Glomerular electrical stimulation** with custom 4-channel electrode (Teflon-coated Ag wires 75 µm, 200 µm spacing), STG 1004, mostly **100–400 µA**; not minimal stimulation → compound EPSPs (l.90–117) |
| Monosynaptic check | Stim → first GC EPSP latency **5.6 ± 2.4 ms (n = 28)**; stim → MC AP peak latency 4.9 ± 4.4 ms (n = 6; from Egger et al. 2005) (l.131–137) |
| Protocol | Control 10 min @ 0.1 Hz → induction pattern ×10 @ 0.1 Hz (same intensity) → ≥30 min @ 0.1 Hz (l.140–149) |
| Induction patterns | **TBS**: 5 bursts of 4 stimuli @ 40 Hz, bursts @ 4 Hz (20 stimuli); **θ-only**: 5 stimuli @ 4 Hz; **γ-only**: 20 stimuli @ 40 Hz; **SBS**: 1 burst of 4 stimuli @ 40 Hz (l.156–161) |
| Criterion | Stable change in long-term mean EPSP amplitude ≥ ±10 % (10–30 min post-induction) (l.188–190, l.274–277) |
| Drug | D-APV 25 µM, bath-applied from the beginning (l.323–326) |

---

## 2. Key findings

### A. Basic MTC→GC transmission (Fig. 1, §3.1)

1. **Compound EPSP amplitude** (non-minimal glomerular stimulation, no APV): **8.9 ± 6.4 mV, median 8.3 mV, range 1.4–31.2 mV, n = 52**. Quote: "8.9 ± 6.4 mV, median 8.3 mV, range 1.4–31.2 mV" (l.286–287).
2. **Unitary EPSP** (cited, not measured here): "median unitary EPSP size at the soma of 2 mV [30]" (l.282–283); Discussion: "∼2 mV [unpublished observations, [30]]" (l.756–758). One synaptic contact per MTC–GC pair assumed (Woolf et al. 1991).
3. **Barrage of network activity** after the first EPSP in "roughly half of the experiments"; uncorrelated with first-EPSP amplitude (r = −0.05, n = 45). Only the first EPSP is analysed (l.290–297).
4. **CV of EPSP amplitude**: **0.35 ± 0.15 (n = 32)**. Quote: "inputs to a single GC was 0.35 ± 0.15" (l.298–299). log CV vs log mean amplitude is linear with slope **−0.55 ± 0.06 (control)** and **−0.56 ± 0.08 (long-term)** (bootstrap SD, 200 replicas) (l.301–305; Fig. 1c legend).
5. **Stability without induction**: first 10 min 100 ± 28 % (n = 177 data points) vs last 10 min **101 ± 29 %** (n = 172 data points), 5 experiments, 30 min (l.306–313). Fig. 4c "no induction": **99 ± 7 %, ΔLT 5 ± 5 %, n = 11** (5 no-induction + 6 hetero-glomerular control channels) (l.530–532, l.539–540).
6. Failures "very rarely observed" (l.179–180).
7. EPSP kinetics (rise, decay τ): **not reported** numerically. Half duration τ1/2 of the compound EPSP is used only as a network-activity index ("substantial network activity (τ1/2 EPSP > 100 ms, n = 16" of 31; l.495–496).

### B. Short-term plasticity (Fig. 2a–d)

8. **4 Hz (θ-only), n = 10 GCs**: EPSP2/EPSP1 = **0.99 ± 0.12** (P = 0.15); EPSP5/EPSP1 = **0.69 ± 0.15** (P < 0.01). Quote: "(the paired pulse ratio) was 0.99±0.12 (𝑃 = 0.15) and from the fifth to the first 0.69 ± 0.15" (l.330–332).
9. **40 Hz (25 ms interval), n = 10 GCs**: EPSP2/EPSP1 = **0.77 ± 0.51** (P < 0.05); EPSP5/EPSP1 = **0.28 ± 0.23** (P < 0.01). Quote: "ratio of the second EPSP amplitude to the first was 0.77 ± 0.51 (𝑃 < 0.05) and from the fifth to the first 0.28 ± 0.23" (l.333–335).
   - Paired pulses show either facilitation or depression (prevalence of depression); always depression after > 2 pulses (l.325–329).
   - Measurement caveat (theirs): later amplitudes measured from Vm just before each stimulus artefact (no decay fit possible at 40 Hz) → later amplitudes "slightly underestimated" (l.133–139). Values are from current-clamp EPSPs, so they include postsynaptic summation/nonlinearities, not pure release dynamics.
10. PPR at 40 Hz did **not** predict direction or magnitude of long-term plasticity (n = 24; r = 0.28, P = 0.18; r = 0.31, P = 0.17) (l.492–497).
11. Two independent glomerular inputs sum **linearly or supralinearly**: ratio reported as "sum individual stimulations to combination **1.35 ± 0.53**", n = 13 GCs, P < 0.05 vs linear. Quote: "individual stimulations to combination 1.35 ± 0.53" (l.567–569). Supralinearity mostly for summed EPSPs > 10 mV; attributed to T-type Ca2+ channels or NMDARs. (**Wording ambiguity**: as literally written, sum/combination > 1 would mean *sub*linear; the authors' statement of supralinearity implies the ratio is combination/sum. Fig. 5c legend says n = 14. Lukas et al. 2018 says "in 13 out of 15 experiments the summed response was the same or below the simultaneous stimulation response".)

### C. TBS → LTD (Fig. 1d–g, Fig. 4a)

12. **TBS induces LTD**: to **73 ± 13 % of control** in n = 10 of 14 experiments (P < 0.005); all 14: **82 ± 19 %** (P < 0.005). Quote: "(to 73 ± 13% of control, 𝑛 = 10 of 14 experiments, 𝑃 < 0.005" (l.279–280); "average depression reached 82 ± 19% of control" (l.282). ΔLT = 21 ± 15 % (Fig. 4 table, l.532).
13. **Rapid onset**: first 3.33-min bin after induction already below the last control bin (Wilcoxon P < 0.01, n = 10) and not different from the 5th bin after (P = 0.45) (l.287–296).
14. **Not saturated**: in 2 of 3 cells a second TBS 30 min later gave further LTD to **75 ± 9 %** of the already depressed EPSP (l.297–302).
15. **Independent of postsynaptic spiking**: spikes occurred during induction in 7 of 14 experiments; long-term mean **87 ± 10 % (with spikes) vs 76 ± 24 % (without)**, n = 7 each, P = 0.18. Quote: "(𝑛 = 7 each, 87 ± 10% with spikes versus 76 ± 24% without, 𝑃 = 0.18)" (l.309–310).
16. No correlation with barrage activity (control EPSP τ1/2 vs LTD: r = −0.31, P = 0.32; change in τ1/2: r = −0.25, P = 0.44; n = 12) nor with control EPSP amplitude (P = 0.94) (l.284–286, l.312–322).
17. **NMDAR-dependent**: in 25 µM APV, TBS → **104 ± 17 % of control (n = 6)**, P < 0.05 vs TBS without APV. Quote: "in LTD (104 ± 17% of control, 𝑛 = 6, 𝑃 < 0.05 versus TBS" (l.327–328).
18. Example cell: control mean 8.1 mV → long-term 6.3 mV (Fig. 1e legend).

### D. θ-only and γ-only (Fig. 2e–f, Fig. 4a)

19. **θ-only** (5 @ 4 Hz): **87 ± 21 %**, n = 8, P = 0.11 vs 100 % (2 experiments without plasticity); ΔLT 20 ± 13 %.
20. **γ-only** (20 @ 40 Hz): **88 ± 10 %**, n = 9, P = 0.07 vs 100 % (3 without plasticity); ΔLT 12 ± 7 %. Quote: "(“𝛾-only”; 88 ± 10%, 𝑛 = 9, 𝑃 = 0.07 versus no change" (l.334–335).
21. Neither significantly different from TBS statistically ("could not be proven ... due to the large variance") (l.397–400). γ-only ΔLT was significantly lower than SBS ΔLT (P < 0.05); all paradigms' ΔLT exceeded no-induction controls (vs SBS, TBS: P < 0.005; vs θ-only, γ-only: P < 0.05) (l.486–491).

### E. Single-burst ("single-sniff") stimulation → bidirectional plasticity (Fig. 3, Fig. 4)

22. **SBS (4 @ 40 Hz, ×10 @ 0.1 Hz), n = 32**: **LTD to 76 ± 10 % (n = 13); LTP to 145 ± 40 % (n = 10); no effect n = 9**. Quote: "LTD: 76 ± 10% of control, 𝑛 = 13 ... LTP: 145 ± 40%, 𝑛 = 10 ... no effect: 𝑛 = 9" (l.413–414).
23. Overall mean of all SBS experiments: **104 ± 37 %** in the text (l.416) but **104 ± 27 %** in the Fig. 4 table (l.531) — **inconsistent SD**; ΔLT = **25 ± 27 %** (Fig. 4 table). Interpreted as net-zero "homeostatic" plasticity.
24. Onset: not yet significant in the first bin, significant by the second bin (3.3–6.7 min) for LTP (n = 10, P < 0.01) and LTD (n = 12, P < 0.005) (l.396–403). (**n for the LTD group varies**: 13 in text, 12 in this test, 10 in Fig. 3c legend.)
25. **Independent of GC Na+ spikes and of maximal somatic depolarisation** during induction (no-spike experiments: r = −0.29, P = 0.41, n = 18) (l.404–408).
26. **Larger EPSPs show less plasticity** than small EPSPs (Fig. 3d; no statistic given in text) (l.408–410).
27. Not cell-specific: in 4 GCs with two inductions on different glomerular channels, outcomes differed between channels within the same cell (LTD + LTP in two cells; none + LTD or LTP in the other two) (l.499–l.549).
28. **NMDAR-dependent**: SBS in 25 µM APV → **95 ± 9 %, ΔLT 6 ± 7 %, n = 5**; no plasticity in any of 5; P < 0.02 vs control SBS (ΔLT and variance). Quote: "(𝑛 = 5, 95 ± 9%, ΔLT = 6 ± 7%, Figure 4(b)" (l.551–553).
29. **Input-specific ("homoglomerular")**: induced pathway ΔLT **24 ± 14 %** vs non-induced control pathway ΔLT **3 ± 3 %**, n = 6, P < 0.025; control pathway long-term mean 98 ± 5 % (Fig. 5e). Quote: "ΔLT = 24 ± 14%, total change in control pathways ΔLT = 3 ± 3%" (l.553–554). Not tested for TBS-LTD.
30. Examples: LTP 5.1 → 9.4 mV; LTD 6.2 → 4.9 mV (Fig. 3 legend).

### F. Fig. 4 synopsis table (l.528–532; all ± SD)

| Protocol | n | Mean LT (% control) | ΔLT = \|LT − 100 %\| |
|---|---|---|---|
| TBS | 14 | 82 ± 19 % | 21 ± 15 % |
| θ-only | 8 | 87 ± 21 % | 20 ± 13 % |
| γ-only | 9 | 88 ± 10 % | 12 ± 7 % |
| SBS | 32 | 104 ± 27 % (text: ± 37 %) | 25 ± 27 % |
| SBS in APV | 5 | 95 ± 9 % | 6 ± 7 % |
| No induction | 11 | 99 ± 7 % | 5 ± 5 % |
| TBS in APV (text only) | 6 | 104 ± 17 % | not reported |

### G. Expression mechanism: quantal/CV analysis of SBS data (Fig. 6; n = 20 connections)

31. Fitted **release probability**: **p_control = 0.25 ± 0.05; p_long-term = 0.28 ± 0.07** (unchanged). Quote: "𝑝control = 0.25 ± 0.05 and 𝑝long-term = 0.28 ± 0.07" (l.730–731). (Note: p was fitted as a *single common value* across connections per phase; the ± is from bootstrapping.) Mean ⟨p⟩ = 0.265 (Fig. 6 legend).
32. **Quantal size**: **q_control = 0.82 ± 0.41 mV; q_long-term = 0.78 ± 0.35 mV**, not correlated with efficacy; ⟨q⟩ = 0.80 mV. Quote: "0.82 ± 0.41 mV and 𝑞long-term = 0.78 ± 0.35 mV" (l.721–722).
33. **Number of release sites N** strongly correlated with EPSP amplitude (control r = 0.91; long-term r = 0.82; P < 0.001 in text, "< 0.01" in legend), and **ΔN correlated with plasticity (r = 0.83)** → plasticity attributed to addition/removal of release sites. N values up to ~100–200 per compound input (Fig. 6a axis; N = EPSP/(⟨p⟩⟨q⟩), e.g. 8.9 mV → ~42 sites — my arithmetic).
34. Reconciliation with optical quantal analysis (Pr ≈ 0.5 per reciprocal spine, Egger et al. 2005): they predict **~3 release sites per synaptic contact** (1 − (1 − p)³ = 0.49) and note q ~0.75 mV × 3 sites ≈ ~2 mV unitary EPSP (l.746–759).

### Things asked for but NOT in this paper

- Ca2+/Na+ imaging, spine vs dendrite transients, absolute concentrations: **none**.
- uEPSP kinetics; EPSP rise/decay constants: not reported.
- Channel pharmacology other than APV (no Nav, T-type, HVA, mGluR, TRPC, store manipulations): **none** — mechanistic statements about these are speculation in the Discussion.
- Knockouts: none. Plateau/LLD: not analysed (TRPC mentioned only speculatively). Asynchronous release: not measured.
- Expression duration beyond ~30–40 min; reversal/depotentiation: not tested.

---

## 3. Model-relevant parameters

| Parameter | Value | Notes / source |
|---|---|---|
| GC Rin | ~1 GΩ ("on the order of") | l.80–81 |
| GC Vrest | −80 to −70 mV | l.81–82 |
| Unitary EPSP at soma | median ~2 mV | cited (Egger et al. 2003 / unpublished) |
| Compound glomerular EPSP | 8.9 ± 6.4 mV (median 8.3; 1.4–31.2), n = 52 | ⇒ roughly 1–15 co-active unitary inputs per glomerulus onto one GC at these intensities (my inference) |
| Quantal size q | ~0.8 mV (0.82 ± 0.41) | population CV fit, somatic |
| Release probability per site p | ~0.25–0.28 | single fitted population value |
| Release sites per contact | ~3 (predicted) | to match per-spine Pr ≈ 0.5 |
| CV of compound EPSP | 0.35 ± 0.15; CV ∝ mean^−0.55 | |
| Synaptic latency (stim → EPSP) | 5.6 ± 2.4 ms | RT |
| STP @ 4 Hz | A2/A1 = 0.99 ± 0.12; A5/A1 = 0.69 ± 0.15 | n = 10; depression |
| STP @ 40 Hz | A2/A1 = 0.77 ± 0.51; A5/A1 = 0.28 ± 0.23 | n = 10; strong depression, variable PPR (some facilitation); later amplitudes underestimated |
| Summation of two glomerular inputs | linear to supralinear (ratio 1.35 ± 0.53), supralinear mostly when sum > 10 mV | suggests regenerative dendritic mechanism (T-type/NMDAR) recruited above ~10 mV somatic EPSP |
| Spiking during bursts | APs in 7/14 TBS experiments | spike threshold reached by summation in about half the cells |
| LTD rule | TBS ×10 @ 0.1 Hz → ~−18 % (all) / −27 % (responders); onset < 3.3 min; repeatable | NMDAR-dependent; spike-independent |
| Bidirectional rule | SBS ×10 @ 0.1 Hz → LTD (−24 %, 13/32), LTP (+45 %, 10/32), none (9/32); net ≈ 0 | NMDAR-dependent; spike-independent; input-specific; smaller inputs more plastic |
| Expression locus (inferred) | change in N (release sites), p and q constant | interpreted as *presynaptic* site number in abstract; see caveats |
| Barrage activity | present in ~50 % of recordings | depends on electrode placement (ON bundle vs glomerulus) |

---

## 4. Authors' interpretation / proposed functional role

- MTC→GC synapses can undergo both LTD and LTP ("proof of principle for LTP at this synapse"), so they could store olfactory memory locally in the bulb.
- "Plastic resonance" for **short bursts**: single sniff-like bursts are the most effective inducer (largest ΔLT); long 40 Hz trains with the same number of stimuli as TBS are least effective. Rapid onset (minutes) and few stimuli needed → could operate during an ongoing odour search.
- SBS plasticity is net-zero ("homeostatic") across synapses — re-tunes individual MTC–GC contacts (recurrent/lateral inhibition weights) without changing total GC drive; TBS-LTD reduces overall GC excitation and hence lateral inhibition from the active glomerulus.
- Induction is **local to spines** and NMDAR-dependent: NMDARs are activated by the strong local AMPAR-driven spine depolarisation irrespective of global spikes (citing Bywalez et al. 2015), so STDP is "unlikely to play a role at GC reciprocal spines". Proposed cooperative Ca2+ summation with two thresholds for LTP/LTD.
- Expression via rapid addition/removal of release sites (N), or possibly via changes in spine neck resistance (which would be seen at the soma as an amplitude change); γ-only might induce changes invisible at the soma. Negative feedback via mGluRs or TRPC channels is floated to explain weak γ-only plasticity [Speculative, theirs].

---

## 5. Caveats and limitations (critical reading)

1. **What synapse is being measured?** Glomerular stimulation gives a *compound* EPSP that may include (a) dendrodendritic MTC→GC spine inputs, (b) MC/TC axon-collateral inputs on proximal GC dendrites, (c) polysynaptic/network contributions. The authors acknowledge facilitating cases may reflect axon-collateral inputs. The plasticity cannot be assigned unambiguously to reciprocal spines, nor can presynaptic (MTC/glomerular) plasticity be excluded — e.g. changes in MTC excitability or glomerular circuits after burst stimulation would also be "homoglomerular" and NMDAR-dependent (APV was bath-applied and blocks MTC/glomerular NMDARs too; they concede this, l.851–854).
2. **Classification by a ±10 % criterion** with baseline noise of similar size: no-induction controls have ΔLT 5 ± 5 % and pointwise SD of ~28 %. Sorting 32 SBS experiments post hoc into LTD/LTP/none and then reporting group means (76 %, 145 %) is selection on the outcome; the unbiased statement is "mean 104 %, increased variance". The claim of *bidirectional plasticity* rests on the variance being larger than in controls/APV (ΔLT 25 ± 27 % vs 5 ± 5 % and 6 ± 7 %), which is supported (P < 0.005; P < 0.02), but the LTP group is n = 10 with one or two large values evidently driving the mean (SD 40 %).
3. **TBS-LTD vs θ-only / γ-only**: no significant differences between protocols (their own statement); θ-only and γ-only produce means (87–88 %) very close to TBS (82 %). The claim that TBS is special is weak; only γ-only vs SBS ΔLT differs (P < 0.05, no multiple-comparison correction stated).
4. **Current clamp only**: EPSP amplitude changes could arise from changes in GC intrinsic/dendritic properties (T-type availability, Vm drift — see Lukas et al. 2018 Note 6: −0.61 mV EPSP per mV Vm), not synaptic weight. Rin/Vm before vs after induction are not reported quantitatively here. No series-resistance compensation issues for EPSPs, but Rs 10–40 MΩ is high.
5. **Quantal analysis is weak evidence for the expression locus**: a single common p is fitted across all connections; compound inputs from many MTCs violate the simple binomial assumptions; a CV∝mean^−0.5 slope arises generically whenever inputs differ mainly in the number of independent units — including *number of activated MTCs/fibres* — and "N" cannot distinguish presynaptic release sites from the number of functional (e.g. unsilenced) postsynaptic contacts or changes in recruitment of presynaptic cells. "Addition or removal of presynaptic release sites" within minutes is a strong interpretation.
6. **Room temperature, juvenile (P11–17) rats**, bulb circuitry still maturing (their own caveat); frequencies chosen at the low end of θ/γ because of RT. No dye in the pipette, but long whole-cell recordings (≥ 50 min) risk washout of plasticity machinery.
7. **Short-term plasticity values** come from compound current-clamp EPSPs with later amplitudes underestimated and with voltage-dependent boosting/shunting, so A5/A1 = 0.28 at 40 Hz is not a clean estimate of presynaptic depression. PPR SD (0.51) is huge.
8. **Internal inconsistencies**: SBS mean SD (37 % vs 27 %); SBS-LTD n (13/12/10); summation n (13 vs 14) and direction of the 1.35 ratio; P-level for correlations (0.001 vs 0.01); some reference numbers in the Discussion appear shifted (e.g. [59] cited both for proximal-input facilitation and for spine-neck plasticity).
9. Statistics are non-parametric with small n per group and no correction for multiple protocol comparisons; no blinding possible; exclusion criteria (Vm drift, EPSP drift, contaminated traces) are applied by the experimenter and numbers excluded are not reported.
10. Spike-independence is judged from **somatic** spikes; local spine spikes or dendritic events (invisible at the soma) could still be required.
