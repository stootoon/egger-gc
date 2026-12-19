# Egger, Svoboda & Mainen (2003) J Neurosci 23(20):7551–7558
**"Mechanisms of lateral inhibition in the olfactory bulb: efficiency and modulation of spike-evoked calcium influx into granule cells"**

Source text: `scratchpad/txt/Egger2003.txt`. `L###` = line number in that file. Quotes are verbatim except that pdftotext glyphs are normalised (`⫾`→±, `⌬`→Δ, `⫺`→−, `␶`→τ, `␮`→µ), so grep for the plain digits (e.g. `0.81`), not the symbols.

---

## 1. Basic premise and question

GCs are axonless and release GABA from the same spines that receive mitral/tufted (M/TC) input. It was known that self-inhibition works without GC spikes (in TTX), but GCs do spike in vivo, and nobody had asked what a GC action potential actually does to the output sites. The authors imaged Ca transients along the apical dendrite and in spines after a single somatically evoked AP, to ask (i) does the AP invade the whole tree, including the spines in the EPL, and (ii) what Ca channels does it recruit. The surprise was that AP-evoked Ca influx is strongly graded by the pre-spike membrane potential, with the signature of T-type channel inactivation. This matters because it makes "global" (AP-driven) lateral inhibition a modulable quantity rather than all-or-none.

**Preparation**

| Item | Value | Where |
|---|---|---|
| Species / age | Juvenile Sprague Dawley rat, P10–P16 | L80–81 |
| Prep | Acute OB slices, 350 µm. Methods say **sagittal** (L80); Results say **horizontal** (L118) — internal inconsistency in the paper | L80, L118 |
| Temperature | Room temperature, 21 °C, "unless stated otherwise"; a subset at 34–36 °C | L94–95, L159 |
| Recording | Somatic whole-cell current clamp, Axopatch 200B; pipette 5–8 MΩ, series 15–40 MΩ; junction potential −5 mV | L100–103, L89 |
| Internal | 130 K-methylsulfate, 10 HEPES, 4 MgCl2, 4 Na2ATP, 0.4 NaGTP, 10 Na-phosphocreatine, 2 ascorbate, pH 7.2 | L83–85 |
| External | 127 NaCl, 25 NaHCO3, 1.25 NaH2PO4, 25 glucose, 2.5 KCl, 1 MgCl2, 2 CaCl2 | L87–89 |
| Indicator | OGB-1, 100 µM; two-photon at 810 nm; line scans | L85–86, L97 |
| Stimulation | Single AP by brief somatic current injection (3 ms, 30–60 pA) from ~−70 mV; for the IPSP experiment, extracellular stimulation near GC somata while recording a mitral cell, in APV 50 µM + CNQX 10 µM | L103–104, L134–135, L344–349 |
| Stats | Wilcoxon matched-pairs signed-ranks; Spearman; all values ± SD unless stated | L111–114 |
| Sample | 367 dendritic locations and 158 spines in 102 cells | L149–150 |

---

## 2. Key findings

### Passive / firing properties
1. **Input resistance 0.81 ± 0.35 GΩ** (mean ± SD, n = 72). L127–128: "GC input resistance was 0.81 ± 0.35 GΩ (mean ± SD; n = 72; Schoppa et al., 1998)". The Schoppa citation sits inside the parenthesis; I read it as "comparable to", but it is ambiguous.
2. **Membrane time constant 30 ± 14 ms** (n = 15). L128–130: "the membrane time constant was 30 ± 14 msec (n = 15)".
3. **Resting potential −69.3 ± 5.2 mV** (n = 32). L130–132: "resting membrane potential was −69.3 ± 5.2 mV (n = 32)".
4. **Soma diameter ~8 µm**. L120: "small cells (~8 µm diameter soma)".
5. **AP and ADP.** 3 ms, 30–60 pA pulses gave single spikes followed by large afterdepolarisations (L134–136). Long steps gave late-onset firing at low current (attributed to IA) and a "plateau" pattern at higher current (attributed to ICAN) (L136–142). Bursting or rebound spikes "very rarely" seen (L143–144). **AP threshold, amplitude, half-width: not reported.** The only threshold-related number is that "just below AP threshold" pulses averaged **−40.9 ± 6 mV** (L316–317).
6. **ADP decay τ = 80 ± 50 ms** (n = 15, Vm = −70 mV). L287–289: "ADP (decay time constant τ = 80 ± 50 msec; n = 15; Vm = −70 mV)".

### AP-evoked Ca transients: amplitude and spatial profile
7. Single APs gave detectable transients at almost all locations (L148–150). **Not saturating:** 20 APs at 50 Hz gave a plateau **3.5 ± 1.6 ×** the single-AP amplitude (range 1.5–6.8; n = 30 in 13 cells). L150–153: "plateau calcium levels 3.5 ± 1.6 times the amplitude of (ΔF/F)AP".
8. **Requires Na spikes:** blocked by 1 µM TTX with the somatic waveform matched by extra current (n = 8 locations, 7 cells). L154–156. Percentage block not given.
9. **Amplitude does not decrement with distance**; it increases from the soma and plateaus at the start of the EPL (Fig. 1B, 2A,B; n = 98 cells, normalised to the value at the MCL). L174–184. **Absolute population mean (ΔF/F)AP: not reported in the text** (only the normalised profile; the one absolute value is 34 ± 17 % in the 12 spines of finding 14).
10. **Spine = dendrite in amplitude:** spine/dendrite ratio **1.08 ± 0.49** (n = 152 pairs; p > 0.5). L186–188. For trains, S/D = **0.90 ± 0.14** (n = 21; p < 0.01). L190.

### Decay kinetics
11. **Dendritic decay τ = 780 ± 380 ms** at RT (n = 145 locations). L157–158: "slow (τ = 780 ± 380 msec; n = 145 locations)".
12. **At 34–36 °C, τ = 410 ± 120 ms** (n = 15; p < 0.005 for paired experiments, n = 10). L159–160.
13. **Spine decays faster than adjacent dendrite:** **640 ± 50 vs 750 ± 50 ms** (**SEM**; n = 52; p < 0.002). L191–193. Decay τ is independent of distance from soma (dendrites r = 0.11, n = 145; spines r = 0.03, n = 63). Fig. 2C legend, L180–182.

### Spontaneous synaptic spine transients
14. n = 12 spines, 27 events, all but two in the EPL (L197–198). Spine vs dendrite **41 ± 11 vs 1 ± 3 % ΔF/F** (p < 0.001). L200–201. Rise time **70 ± 37 ms** vs **16 ± 6 ms** for the AP transient (n = 12; p < 0.005). L234. Amplitude similar to the AP transient in the same spines: **41 ± 11 vs 34 ± 17 %** (n = 12; p > 0.25). L236–237.

### Voltage dependence (the core result)
15. **(ΔF/F)AP falls with depolarisation and grows with hyperpolarisation.** Linear slope in dendrites **−1.20 ± 0.86 (%ΔF/F)/mV** (n = 75 in 43 neurons). L236–237.
16. **Stronger in spines than adjacent dendrites: −2.07 ± 1.71 vs −1.26 ± 1.04 (%ΔF/F)/mV** (n = 27 in 19 neurons; p < 0.01). L238 + L292 — **this sentence is split across a page break in the text file**; I am confident of the pairing but check it.
17. Not explained by the somatic spike: AP width and peak both *increased* slightly with depolarisation (n = 5). L293–295. Slope independent of distance (r = −0.12 / −0.03 for dendrites/spines; n = 67/27). L296–298.
18. **Boltzmann fits** (only locations with strong dependence): Ca transient **V0.5 = −76.1 ± 7.4 mV, k = 9.8 ± 5.1 mV** (n = 25 locations, 13 cells). L305–308. ADP in the same 13 cells: **V0.5 = −78.1 ± 5.3 mV, k = 8.1 ± 1.9 mV**. L308 + L242 — **split across a page break; the "k = 8.1 ± 1.9" lands 60 lines earlier in the file**. Example cell (Fig. 4B legend, L217–218): V0.5 = −80.5 mV, k = 8.9 mV (Ca); −80.3 mV, k = 10.2 mV (ADP). Methods summary: "V ≈ −76 mV and k ≈ 10 mV" (L109).
19. **Time course of the modulation:** ±20 mV prepulses from ~−70 mV (to ~−50 / ~−90 mV), durations 100, 250, 500, 1000 ms. After 500 ms, ratio depolarised/hyperpolarised **R_D/H = 0.66 ± 0.18** (n = 32), nearly saturated; single-exponential **τ ≈ 290 ms**. L305–307, legend L283–286.

### Pharmacology
| Drug | Effect on (ΔF/F)AP amplitude | Effect on voltage slope, (%ΔF/F)/mV | n, p | Line |
|---|---|---|---|---|
| **Ni2+ 100 µM** | to **50 ± 16 %** of control | **−1.68 ± 0.91 → −0.29 ± 0.41** | 12 locations, 6 cells; p < 0.002 both | L257–266 |
| **Mibefradil 1–10 µM** | to **49 ± 12 %** of control | **−1.20 ± 1.00 → −0.29 ± 0.28** | 14 locations, 5 cells; p < 0.001 both | L270–276 |
| **TTX 1 µM** | blocked (no %) | — | 8 locations, 7 cells | L154–156 |

20. Both blockers abolished or reduced the ADP **without changing the Ca rise time** (n = 10). L282–285. Authors infer the ADP is a Ca-activated current, not the T-current itself (L289–292).
21. The residual ~50 % had negligible voltage dependence, so is "not carried by LVA calcium channels" (L277–282). **The HVA subtype was not tested here** (no Cd, nifedipine, conotoxin, agatoxin).
22. Mibefradil did not change spiking: current to elicit one AP (n = 5), spikes per 500 ms step (n = 3), or response to oscillatory current (n = 5). L292–297.

### Subthreshold Ca entry
23. 500 ms depolarisation to just below threshold (**−40.9 ± 6 mV**) gave **42.3 ± 20.6 % ΔF/F** (n = 23). L315–321. Reduced by 10 µM mibefradil to **27 ± 10 % of control** (n = 9; p < 0.005). L325–327.
24. Authors' rule of thumb: depolarisations "must exceed ~25 mV threshold from resting potential before calcium channels are substantially activated" (L462–465).

### Output onto mitral cells
25. With APV 50 µM + CNQX 10 µM, extracellular stimulation near GC somata gave small IPSPs in mitral cells: **0.83 ± 0.51 mV** (n = 6), decay **τ = 300 ± 200 ms** (n = 6). L349–352.
26. **Mibefradil 10 µM reduced these IPSPs by 48 ± 6 %** (p < 0.025). L353–354. Spontaneous IPSPs unaffected (n = 3). Bicuculline 50 µM abolished them (n = 3). L357–360.
27. Paired GC–mitral recordings were attempted (n > 100) and abandoned for lack of connected pairs. L341–344.

**Not addressed in this paper:** EPSP sizes, NMDAR/AMPAR contributions, stores, endogenous buffer capacity, resting [Ca], extrusion rates, absolute [Ca], long-lasting depolarisations. LTS not named as such, though the "characteristic hump" in the near-threshold voltage trace is noted (Fig. 6C legend, L288–289).

---

## 3. Model-relevant parameters

| Parameter | Value | Note |
|---|---|---|
| Rin | 0.81 ± 0.35 GΩ (n = 72) | somatic, RT |
| τm | 30 ± 14 ms (n = 15) | |
| Vrest | −69.3 ± 5.2 mV (n = 32) | junction potential −5 mV stated; whether values are corrected is not stated |
| Soma diameter | ~8 µm | |
| Dendrite diameter, spine dimensions | not reported | |
| Example soma depth | 120 µm below MCL | Fig. 2A legend (L175); one cell |
| Example spine distance | 111 µm from soma | Fig. 3A legend (L212); one spine |
| Just-subthreshold Vm | −40.9 ± 6 mV | proxy for spike threshold with a 500 ms step |
| ADP decay τ | 80 ± 50 ms at −70 mV | Ca-activated (ICAN-like) |
| T-channel steady-state inactivation (inferred from Ca) | V0.5 = −76.1 ± 7.4 mV, k = 9.8 ± 5.1 mV | from ΔF/F, not current |
| T-channel (de)inactivation time constant | ~290 ms | between ~−90 and ~−50 mV, RT |
| T-type fraction of AP Ca signal at −70 mV | ~50 % | Ni and mibefradil agree |
| HVA fraction | ~50 %, voltage-independent −90 to −60 mV | subtype unknown |
| Subthreshold T activation | substantial at ~−40 mV; negligible below ~−45 mV (~25 mV above rest) | 500 ms steps |
| AP Ca decay τ (100 µM OGB-1) | 780 ± 380 ms RT; 410 ± 120 ms at 34–36 °C | dye-slowed; see Egger & Stroh 2009 for dye-free values |
| Spine vs dendrite decay | 640 ± 50 vs 750 ± 50 ms (SEM) | |
| Spine/dendrite AP amplitude ratio | 1.08 ± 0.49 | implies similar channel complement per unit volume |
| Spatial profile of AP Ca | rises with distance, plateau in EPL | constrains active backpropagation: no decrement |
| Spine–dendrite Ca coupling | none over ~100 ms (41 vs 1 % ΔF/F) | strong diffusional isolation |
| Ca rise time, AP | 16 ± 6 ms | |
| Ca rise time, spontaneous synaptic | 70 ± 37 ms | |
| GC→MC unitary-ish IPSP | 0.83 ± 0.51 mV, decay 300 ± 200 ms | compound, extracellular stimulation |

Channel densities, conductances, current kinetics: **not reported** (no voltage clamp of Ca currents).

---

## 4. Authors' interpretation

- The somatic AP invades the entire apical tree and all spines, so it is a "global lateral inhibition" signal.
- About half of the AP-evoked Ca is through T-type channels, which are partly inactivated at rest (V0.5 ≈ −76 mV vs rest ≈ −70 mV). Subthreshold polarisation over a few hundred ms therefore scales GC output in both directions.
- Functional proposals: adaptation of lateral inhibition during prolonged MC firing; a "gate" for centrifugal (cortical, HDB) control; periodic modulation by theta/respiration-locked subthreshold input.
- A threshold for *local* lateral inhibition is suggested, since single spine events do not spread and subthreshold Ca entry needs ~25 mV of depolarisation.
- Slow Ca decay may contribute to asynchronous release.

---

## 5. Caveats and limitations

- **Voltage is inferred from Ca, at the soma.** The "Boltzmann" is a fit to ΔF/F vs somatic holding potential, restricted to the subset of locations with strong dependence (25 locations, against 75 dendrites + 31 spines with slope measurements). The population-wide measure is a linear slope. V0.5 and k are not a channel inactivation curve.
- **100 µM OGB-1** adds substantial buffer: amplitudes are compressed and decays prolonged (the 780 ms is not the native time course).
- **Room temperature, P10–16.** T-channel kinetics and the 290 ms time constant will be faster at 37 °C; the paper gives only the Ca decay at 34–36 °C.
- **Pharmacology is not clean.** Ni 100 µM also blocks R-type; mibefradil at 1–10 µM hits HVA channels. The authors acknowledge this (L362–366) and lean on the subthreshold-step result. No selective HVA blocker was used, so the "other 50 %" is unidentified.
- **The IPSP experiment (n = 6) is indirect.** Extracellular stimulation in the GCL; mibefradil could act on excitability of stimulated elements or on mitral cells. Their controls (GC excitability, spontaneous IPSPs n = 3) are thin.
- Somatic current injection sets Vm at the soma; the claim that polarisation reaches distal dendrites rests on the distance-independence of the slope.
- sagittal vs horizontal slice inconsistency (minor, but orientation affects how much of the tree is preserved).
- Spontaneous synaptic events: n = 12 spines, origin (M/TC vs centrifugal) unknown.
