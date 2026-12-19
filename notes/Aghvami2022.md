# Aghvami, Kubota & Egger (2022) Front. Neural Circuits 16:933201

**Anatomical and Functional Connectivity at the Dendrodendritic Reciprocal Mitral Cell–Granule Cell Synapse: Impact on Recurrent and Lateral Inhibition**

Source text: `(pdftotext of the Zotero PDF) Aghvami2022.txt`. This file is a **two-column layout**, so lines interleave left/right columns; quotes `q:"…"` are verbatim single-column fragments (kept short so they sit on one line). Equations (Eqs 1–10, L584–690) are badly garbled by the extraction; I report their structure as far as it is recoverable and flag it. Units: "100 cm" = 100 Ω·cm, "< 5 M" = < 5 MΩ (Ω dropped).

This is mainly a **modelling/synthesis paper**: literature-derived anatomy + one small new histology data set + NEURON simulation of a passive MC lateral dendrite + an analytical mean-field connectivity model. Most numbers are *chosen parameters or model outputs*, not measurements.

---

## 1. Basic premise and question

Two things had recently become available: (i) quantitative densities of inhibitory synapses along MC lateral dendrites (mouse) and better counts of MCs per glomerulus (~10), and (ii) the lab's own unitary GC-spine→MC IPSC data (Lage-Rupprecht 2020). The paper asks: **how strong is GC-mediated recurrent inhibition of a MC given these numbers, and how many GCs anatomically interconnect two MCs / two glomerular MC ensembles as a function of distance** (the substrate for lateral inhibition)? They (a) verify synapse density in juvenile rat, (b) derive a unitary conductance (~0.2 nS) and simulate unitary and summed IPSPs in a tapered passive MC lateral dendrite, and (c) update the Egger & Urban (2006) 2D mean-field connectivity model, then weight it by electrotonic attenuation. Restricted to MC–GC (tufted cells and EPL interneurons excluded). Underlying hypothesis (from Lage-Rupprecht 2020): anatomical connectivity is isotropic; functional GC-mediated lateral inhibition occurs only between co-active columns.

### Preparation / methods

| Item | Value | Quote |
|---|---|---|
| New histology | Juvenile rat **P14**, acute 300 µm slices (from Chatterjee 2016 experiments); MCs filled with biocytin, anti-VGAT immunostain, confocal z-stacks (0.2 µm), top 5 µm analysed; **n = 14 segments from 2 MC proximal lateral dendrites** | q:"of n = 14 dendritic segments from 2 MC proximal lateral"; q:"of juvenile rats (P14; see Chatterjee et al., 2016 for ethics" |
| Functional data | Re-used from Lage-Rupprecht 2020 (juvenile rat slices, room temp, 2P single-spine glutamate uncaging, MC voltage clamp) | q:"(from Lage-Rupprecht et al.," |
| MC simulation | NEURON 7.4 + Python; morphology from Orona 1984 / Mori 1983: 1 primary + 5 similar lateral dendrites, tapering 4 → 0.5 µm; passive and active versions | q:"dendrite and five similar lateral dendrites tapered non-linearly" |
| Connectivity model | Analytical/numerical integration in IGOR; ±10 % robustness tests | |
| Temperature, recording mode, indicators | not applicable to the new data (simulation temperature **not reported**) | |

---

## 2. Key findings

### A. Anatomical numbers (Table 1 + text)

1. **Inhibitory synapse density on juvenile rat MC lateral dendrites (new data): lower limit 0.65 ± 0.26 µm⁻¹ (unambiguous puncta), upper limit 0.83 ± 0.33 µm⁻¹ (incl. ambiguous)**; mean segment length 19.2 ± 4.7 µm, total length 269 µm; fairly homogeneous along the dendrite (density vs distance: MC1 P = 0.012, MC2 P = 0.127, 1-tailed, n = 7 points each). LM contact identification has ~80 % correct hit rate (Karube 2004). q:"a lower limit of 0.65 ± 0.26 µm−1 (n = 14 lateral dendrite"; q:"upper limit including ambiguous puncta: 0.83 ± 0.33 µm−1 ;"; q:"mean segment length 19.2 ± 4.7 µm, total analyzed length"
2. Literature (mouse): Sailor 2016 **0.64 ± 0.37 µm⁻¹** (n = 56 segments, mean length 78 ± 20 µm, 50 ± 29 puncta/segment); Bartel 2015 **1.1 µm⁻¹**; Matsuno 2017 ≈ 1.2 µm⁻¹ proximally; **< 10 % of puncta are parvalbumin⁺** → ~90 % of inhibitory inputs from GCs; GC-free stretches probably < 10 µm. q:"inhibitory synapse density of 0.64 ± 0.37 µm−1 (n = 56"; q:"a mean linear density of 1.1 µm−1 . Similar values can be"; q:"was below 10%. Similarly, Bartel et al. (2015) argued"
3. **Effective density used in model: n_LDMC_eff = 1 µm⁻¹** (0.65 µm⁻¹ scaled up because dendrites meander vertically: true length exceeds the 850 µm field span by 300 µm, ~35 %; model geometry scaled by 0.75). q:"accordingly, such that the effective density n_LDMC eff is 1 µm−1"; q:"850 by 300 µm or ∼35%, we accounted for this property by"
4. **MC lateral dendrites**: number N_LDMC = 5; total length L_LDMC = 12 500 µm per MC (avg of type I and II; Orona 1984, rat); effective projected length 10 000 µm; dendritic field radius R_MC = 850 µm (range 500–1300 µm); 15 branch points; branch points at b1,2,3 = 150, 550, 750 µm. (Elsewhere: "12000 µm MCs versus 5000 µm TCs".) q:"(2)        Total Length of MC lat.         L_LDMC         12500 µm"; q:"the total dendritic lengths (12000 µm MCs versus 5000 µm"
5. **Reciprocal synapses per MC: N_synMC = L_LDMC·n_LDMC = L_eff·n_eff = 10 000**; ≈ 2000 per lateral dendrite (my division; text later says "∼200 GC spine inputs per lateral dendrite" *releasing*). q:"NsynMC = L_LDMC ·n_LDMC = L_LDMC eff·n_LDMC eff = 10000"; q:"there are up to 10,000 reciprocal spines per MC of which up"
6. **Reciprocal spines per GC: N_recGC = 200** (Price & Powell 1970b; Shepherd & Greer 2004; Geramita 2016); used only for cross-validation. q:"(10)       Number of reciprocal            NrecGC         200"
7. **GC numbers**: total 2.2·10⁶ at 2 weeks, 5·10⁶ in adult rat (Richard 2010); **1.5·10⁶ GCs** assigned to the MC subnetwork (MC synapses ≈ 70 % of MC+TC synapses). EPL interneurons < 1·10⁵ (mouse). **GC areal density n_GC ≈ 0.075 µm⁻²** on a 2D EPL sheet A_EPL ≈ 20 mm² (EPL volume 6.6 mm³ / depth 300–400 µm). q:"nGC ≈ 1.5·106 /20 mm2 = 0.075 µm−2 ."; q:"(9)        Total number of GCs             NGC            1.5·106            2.2·106 at"
8. **GC dendritic field radius R_GC = 50 ± 40 µm (SD)** (Orona 1983 n = 40 cells; own 2P-filled GCs n = 29 cells — virtually identical means). q:"of RGC = 50 ± 40 µm (S.D.)."
9. **MCs per glomerulus N_MC_GL = 10**; 4000 glomeruli in rat; sister MC somata spread over ~200 µm radius, mean distance ~50 µm; effective glomerular diameter ≈ 70 µm when tiled on A_EPL (5000 µm² per glomerulus); Fig 5 uses 2·r_GL = 120 µm bars. q:"(4000 glomeruli in rat ⇒ area per glomerulus ≈ 5000 µm2 ,"
10. **Bookkeeping consistency check**: GC view 1.5·10⁶ × 200 = **300·10⁶** output synapses; MC view 10 MCs × 10⁴ µm × 1 µm⁻¹ = 10⁵ per glomerulus × 4000 = **400·10⁶** (includes ≥ ~10 % non-GC synapses) → "roughly consistent". q:"number of GC spine output synapses of 300·106 ."; q:"1989) is 400·106 . This synapse number also contains synapses"
11. GC dendritic lengths, GC spine density along the GC dendrite: **not reported** in this paper.

### B. Unitary synaptic strength (derived from Lage-Rupprecht 2020)

12. Measured urIPSC 12 ± 8 pA (n = 32) at V_hold = +10 mV, E_Cl = −130 mV; ×2 for DNI block of GABA_A current → **g_syn = I/(V_hold − E_Cl) = 170 ± 120 pS** (model uses **200 pS**; abstract "on the order of 0.2 nS"). Cross-check: predicts −15 pA at −70 mV with E_Cl = +16 mV, i.e. −7.5 pA in DNI, vs measured −8 ± 4 pA (n = 5). q:"gsyn = Isyn /(Vhold − ECl ) = 170 ± 120 pS. Using this conductance"; q:"value is very close to the measured mean value of −8 ± 4 pA"
13. Physiological unitary current: **I_syn = 3.4 ± 2.4 pA** at V_m = −60 mV, E_Cl = −80 mV; **1.7 pA** with E_Cl = −70 mV. (Lage-Rupprecht 2020 had said "on the order of 5 pA" and "at best 0.5 mV".) q:"ECl = −80 mV), we obtained Isyn = 3.4 ± 2.4 pA. For lack of"; q:"in vivo, where then Isyn = 1.7 pA."
14. GABA transient in model: square pulse 1 mM GABA for 3 ms; Destexhe (1998) GABA_A kinetics; no conductance gradient along dendrite assumed. q:"mimicking a single square pulse of 1 mM GABA release for 3 ms"

### C. Simulated recurrent inhibition (Fig 2)

15. **Unitary IPSP at soma ≈ 0.03 mV for proximal input; < 0.01 mV beyond 700 µm** (Discussion: "< 0.05 mV" even for proximal) — below somatic noise (σ = 0.11 mV at −60 mV, Diba 2004) → undetectable individually. q:"order of 0.03 mV for proximal input and below 0.01 mV"; q:"a GC spine is <0.05 mV, i.e., below the noise threshold at"
16. **Attenuation with distance almost linear** (attributed to tapering, not branching); **somatopetal space constant ≈ 650 µm** (cf. McIntyre & Cleland 2016: λ 850 µm for 2 µm dendrite). Model geometry is scaled by 0.75, so real attenuation is stronger (a synapse at 800 µm in model ≈ 1100 µm real). Distal synapses produce much larger *local* IPSPs (high input resistance). q:"constant is on the order of 650 µm, close to the space"; q:"located at 800 µm in the model is located at 1100 µm in the"
17. Kinetic constraint used for fitting: spontaneous MC IPSPs at −60 mV — rise time 12 ± 7 ms, half duration 40 ± 15 ms (n = 27 IPSPs in 9 MCs; Egger 2005 data). q:"12 ± 7 ms, half duration 40 ± 15 ms, n = 27 IPSPs in 9"
18. **Summation of many simultaneous inputs on one dendrite**: 200 equidistant co-active synapses (Fig 2D; amplitude only in figure — **not reported in text**); amplitude vs number saturates at **~1000 co-active synapses at −67.5 mV** (i.e. ~7.5 mV hyperpolarisation from −60 mV; maximal possible 20 mV for E_Cl = −80 mV) because of driving-force loss *and* mutual shunting of distal by proximal inputs. q:"at ∼1000 coactive synapses that lies at −67.5 mV, well below the"
19. **Recurrent inhibition after one MC AP**: fraction of synapses releasing = **P_rec = 0.15** (= Pr_glu 0.5 × Pr_GABA ≈ 0.3) with onset latencies drawn from the (smoothed, Gamma-fitted) measured latency distribution → IPSP reduced and broadened (Fig 2F; amplitude **not reported in text**); additionally spread to 500 ms in another run. "Up to 10,000 reciprocal spines per MC of which up to 15 %" release → "∼200 GC spine inputs per lateral dendrite" [10 000 × 0.15 / 5 = 300 by my arithmetic; the text's ~200 seems to refer to the 200-synapse simulation]. q:"Prec = 0.15 (Lage-Rupprecht et al., 2020; Figure 1D), and"; q:"of GABA from ∼ 200 GC spine inputs per lateral dendrite:"
20. Conclusion: a single GC spine is functionally negligible at the MC soma; recurrent inhibition is a population effect (hundreds of spines) that can substantially hyperpolarise the soma and delay (not prevent) spiking.

### D. Connectivity model (Figs 3–5)

Assumptions: (1) homogeneous GC/synapse density in a 2D EPL sheet; (2) synapses uniform along MC lateral dendrites; (3) radially symmetric MC synaptic density n(r) ∝ 1/r on a disc of radius R_MC, plus extra 1/r rings starting at each branch point radius, constant inside 10 µm, Gaussian-smoothed σ = 40 µm; (4) isotropic connectivity; (5) **one reciprocal contact per connected GC–MC pair**.

21. **P(GC connected to a given MC)**: P_A(r_A) = N_A(r_A) / (n_GC·π·R_GC²), where N_A ≈ n_A(r_A)·π·R_GC² is the number of that MC's synapses inside the GC's dendritic field; N_recGC cancels. Simplifies to P_A ≈ n_A(r_A)/n_GC (my simplification of Eqs 3+6). Value: **"on the order of < 0.1" for GCs whose field does not overlap the MC soma region**; Discussion: model predicts **> 10 %** for GCs directly below a MC vs **3–5 %** measured in slices (Pressler & Strowbridge 2017) and 4 % (Kato 2013). P(two contacts) ≈ P₁² < 10⁻². q:"order of <0.1 for GCs whose dendritic fields do not overlap with"; q:"(Pressler and Strowbridge, 2017, 3–5% compared to our >10%;"
22. **GC ↔ glomerular ensemble (10 MCs)**: P(at least one contact) = 1 − (1 − P₁)¹⁰, close to 1 for a GC directly below the glomerulus; binomial correction for multiple contacts. q:"1 − (1 − P1 )10 , with the probability for no contact at all being"
23. **Pairwise MC–GC–MC connectivity**: P_AB(r) = P_A(r_A)·P_A(r_B); number of shared GCs N_AB(d_AB) = n_GC ∫_F P_AB dF over the overlap area of the two MC fields (Eq 9; garbled). Absolute N_AB values are **only in Fig 5 (not in text)**.
24. **Three regimes** of connectivity vs distance. Single MC pair: highest for same glomerulus / first ring of adjacent glomeruli, quick drop, second drop at d_AB > R_MC = 850 µm (somatic high-density regions no longer overlap the other cell's dendrites). **Glomerular ensembles**: initial drop to 50 % extends "well into the fourth ring"; intermediate regime from 4th to at least the **11th** ring; negligible beyond. q:"into the fourth ring of glomeruli. The switch to the intermediate"; q:"intermediate region ranged from the fourth ring to at least the"
25. **Intraglomerular number**: maximally **≈ 50 000 GCs** interconnect MCs within one glomerular ensemble = ~25 % of the ≈ 210 000 GCs within the ensemble's dendritic field (n_GC·π·(R_MC + 100 µm)²). q:"a glomerular ensemble (≈50.000 GCs), these would constitute"; q:"the glomerulus‘ MCs (nGC ·π·(RMC + 100 µm)2 ≈ 210.000 GCs)."
26. **Functional impact** I = P × normalised IPSP attenuation (applied only on the *receiving* MC side; AP propagation in the *sending* MC's lateral dendrite assumed non-decremental): high-impact regime narrows to **three rings** of glomeruli; impact beyond is substantially reduced. Changing the attenuation slope by ±25 % has only weak effect. q:"high impact between two MC ensembles was narrowed to three"
27. **Robustness (±10 % parameter change)**: only R_MC and R_GC change the *shape* of the connectivity function; all others only scale it (sensitivities: N_MC_GL +21/−19 %, R_MC ~±20 %, n_eff ±20 %, L_eff ±20 %, N_GC −11/+8 %, A_EPL ±10 %, R_GC ±2 %, branch points 0 to −5 %).

### E. Quantitative argument: recurrent vs lateral inhibition

28. **Recurrent**: one MC AP invades all lateral dendrites → up to ~10 000 × 0.15 ≈ 1500 spines release GABA nearly synchronously (plus asynchronous tail) → summed, shunting-limited somatic IPSP of several mV despite ~0.03 mV unitary size. Not enough to veto the glomerulus-driven spike, but can delay/synchronise.
29. **Lateral**: unitary size tiny + attenuation (λ ≈ 650 µm) + inputs from one other MC/column are far fewer and less coincident than the recurrent volley → "unlikely … [to] exert a substantial influence on somatic spike timing". Lateral inhibition is activity-dependent (needs glutamate at the releasing spine and a GC that has crossed its (local) spike threshold from > 1 input) → its main effect is argued to be **amplification of recurrent inhibition in spines of GCs belonging to co-active columns**, rather than a separate inhibitory stream. q:"inhibition will be to amplify recurrent inhibition from the sets"; q:"will exert a substantial influence on somatic spike timing (see"
30. Anatomical substrate nevertheless substantial and isotropic out to ~11 glomerular rings → permits flexible, learned, "patchy" functional connectivity.
31. Comparison to data: shape resembles Christie et al. 2001 (slice IPSC vs glomerular stimulation distance); other models (Kersen 2022) find 50 % drop at 200–300 µm rather than ~100 µm, without an intermediate regime. q:"at 200–300 µm distance (rather than at 100 µm), but then"

---

## 3. Model-relevant parameters

| Parameter | Value | Source / status |
|---|---|---|
| **MC lateral dendrite geometry (model)** | 5 lateral dendrites + 1 primary; each 850 µm span; branch points at 150, 550, 750 µm (3 per dendrite, 15 total); diameter taper: 4→2.5 µm (seg 1), 2.5→2 (seg 2), 2→1 (seg 3), 1→0.5 µm (seg 4) | Fig 2A legend; model choice (rabbit/rat literature) |
| MC axial resistivity R_a | 100 Ω·cm | model (fitted to IPSC/IPSP kinetics) — q:"dendritic tree. In both cases, the axial resistance is set to be" |
| MC membrane conductance g_m | 2e−4 S/cm² (R_m = 5 kΩ·cm²) | model fit — q:"cm and the membrane conductance is 2e−4 S/cm2 . These" |
| MC C_m, active conductances | **not reported** | |
| MC resting / test potential | −60 mV | model |
| E_Cl | −80 mV (or −70 mV) | model; experiments −130 mV / +16 mV |
| Unitary GC→MC conductance | 170 ± 120 pS (derived); 200 pS (model) | derived from n = 32 urIPSCs |
| Unitary IPSC (physiol.) | 3.4 ± 2.4 pA (E_Cl −80) / 1.7 pA (E_Cl −70) at −60 mV | derived |
| Unitary somatic IPSP | ~0.03 mV proximal; < 0.01 mV beyond 700 µm | simulation |
| GABA transient / kinetics | 1 mM, 3 ms square; Destexhe 1998 GABA_A | model |
| Target IPSP kinetics | rise 12 ± 7 ms; half duration 40 ± 15 ms (sIPSPs, −60 mV) | Egger 2005 data |
| MC somatopetal λ (IPSP) | ≈ 650 µm, ~linear decay | simulation |
| Saturation of summed IPSP | ~1000 synapses on one dendrite → −67.5 mV | simulation |
| P_rec (MC AP → GABA back) | 0.15 (= 0.5 × ~0.3) | Lage-Rupprecht 2020 / Egger 2005 |
| Pr_Glu (MC→GC) | 0.5 | Egger 2005 |
| Release latency distribution | Gamma fit to Lage-Rupprecht Fig 1E (parameters **not reported**); extended to 500 ms in one run | |
| Synapse density on MC lateral dendrite | 0.65 ± 0.26 (lower) – 0.83 ± 0.33 (upper) µm⁻¹ measured P14 rat; 1 µm⁻¹ effective | new data n = 2 MCs |
| Reciprocal synapses per MC | 10 000 | derived |
| Reciprocal spines per GC | 200 | literature |
| GCs in MC subnetwork | 1.5·10⁶ (of 2.2·10⁶ at 2 wk; 5·10⁶ adult) | literature-derived |
| n_GC (areal) | 0.075 µm⁻² | derived |
| A_EPL | 20 mm² (15–25) | literature |
| R_GC (horizontal dendritic field radius) | 50 ± 40 µm | Orona 1983 (n = 40) + own (n = 29) |
| R_MC | 850 µm (500–1300) | literature |
| MCs per glomerulus | 10 | literature (mouse) |
| Glomeruli | 4000 (rat) | Royet 1989 |
| GCs per GC-field: MC synapses "seen" | N_A = n_A(r)·π·R_GC² | Eq 3 |
| P(GC–MC connected) | < 0.1 away from soma; > 0.1 directly below soma (vs 3–5 % measured) | model |
| GCs linking MCs of one glomerulus | ≈ 50 000 (max) | model |
| GC biophysics (passive, channels, spine neck) | **not in this paper** | see Aghvami 2019 |

Useful derived numbers for a network model (my arithmetic from their parameters, flagged as such): GCs under one MC dendritic field ≈ 0.075 × π × 850² ≈ 1.7·10⁵; MC synapses 10⁴ → an MC contacts ≤ ~6 % of GCs in its field; a GC with 200 spines contacts up to 200 distinct MCs (assumption 5), drawn from ~N_MC within reach.

---

## 4. Authors' interpretation / proposed functional role

- Single GC-spine inputs are individually sub-noise at the MC soma; **GC inhibition matters only as coordinated population output** — which naturally happens for recurrent inhibition after a MC AP.
- Summed recurrent IPSP is shunting-limited; it delays rather than prevents MC spikes → **synchronisation (gamma/beta), spike timing**, not rate suppression.
- Anatomy provides dense, isotropic MC–GC–MC connectivity within the home column and first ~4 rings, substantial to ~11 rings; functional impact narrower (~3 rings).
- GC-mediated lateral inhibition is activity-dependent ("on demand", presynaptic-NMDAR coincidence mechanism) and should act mainly by **boosting recurrent inhibition in co-active columns**; EPL interneurons and glomerular circuits probably dominate classical broad lateral inhibition.
- Isotropic substrate + plasticity could yield learned patchy functional connectivity.
- Authors' own caveat: results "should certainly not be taken as precise predictions".

---

## 5. Caveats and limitations (critical reading)

1. **New anatomical data set is tiny**: 14 segments, 269 µm, from **2 MCs**, proximal dendrites only, light-microscopic colocalisation (~80 % hit rate; authors call it a "qualitative test"). VGAT puncta include non-GC inputs (≥ ~10 %).
2. **Cross-species / cross-age parameter mixing**: rat (Orona), rabbit (Mori; branch points), mouse (synapse density, MCs per glomerulus); juvenile function with partly adult anatomy; GC number changes > 2× with development.
3. **Unitary conductance** rests on: n = 32 MCs from one study at room temperature; a factor-2 correction for DNI block (sIPSC amplitude reduced to 0.47); imperfect space clamp at +10 mV; only proximal (< 50 µm) synapses; assumption of no distance gradient. SD is 70 % of the mean (170 ± 120 pS).
4. Unitary IPSP estimate (~0.03 mV) is ~10× smaller than the earlier back-of-envelope 0.5 mV in Lage-Rupprecht 2020 (5 pA × 100 MΩ) — the difference reflects the low model input resistance (g_m = 2e−4 S/cm², i.e. R_m = 5 kΩ·cm², is leaky) and filtering; the passive parameters were fitted to kinetics, **MC input resistance of the model is not reported**, so the absolute IPSP size is weakly constrained.
5. **Passive λ of lateral dendrites is experimentally unconstrained** (authors say so); geometry scaled by 0.75; tapering profile from rabbit. Simulation temperature and active properties ("both a passive and an active dendritic tree" mentioned, but only passive results described) unclear.
6. **P_rec = 0.15** assumes Pr_glu = 0.5 and Pr_GABA ≈ 0.3 are independent and uniform; Pr_GABA is an upper-limit estimate from uncaging; it ignores that after a real MC AP many GCs get multiple inputs and may generate nonlocal spikes that raise Pr (the very effect the lab proposes). Lage-Rupprecht 2020 quoted ≈ 0.2 — inconsistent between the two papers. The "~200 inputs per lateral dendrite" figure does not follow exactly from 10 000 × 0.15 / 5 = 300.
7. **Mean-field 2D connectivity model**: ignores EPL depth segregation (superficial vs deep GCs / MC vs TC sublaminae), actual dendritic trajectories, clustering, and learned specificity. It **overpredicts measured pair connectivity** (> 10 % vs 3–5 %; authors attribute to slicing damage and mean-field overestimate). Assumption 5 (one contact per pair) and isotropy (assumption 4) are untested at scale. R_GC = 50 ± 40 µm has a huge SD and the result's *shape* is sensitive to R_MC and R_GC.
8. Functional "impact" weights only passive IPSP attenuation to the soma; it ignores local dendritic effects of inhibition on AP propagation in lateral dendrites (branch-specific gating), GC activation thresholds (how many MC inputs a GC needs — cf. Mueller & Egger 2020: ≥ 5 clustered), release timing, and short-term plasticity. So the recurrent-vs-lateral comparison is an argument from plausibility, **not a simulation of lateral inhibition**.
9. Key quantitative outputs (N_AB curves, summed IPSP amplitudes for 200 synapses, effect of asynchrony) are only in figures; the text gives few absolute values.
10. Tufted cells (and their distinct, more superficial GC partners — the superficial GCs studied in Mueller & Egger 2020!) are excluded, so the model's "MC–GC" network is mostly about *deep* GCs, whereas the lab's GC physiology is mostly from superficial GCs near the MCL — a mismatch to bear in mind when combining the papers into one model.
