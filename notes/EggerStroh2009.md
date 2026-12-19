# Egger & Stroh (2009) J Physiol 587.18:4467–4479
**"Calcium buffering in rodent olfactory bulb granule cells and mitral cells"**

Source text: `scratchpad/txt/EggerStroh2009.txt`. `L###` = line number in that file. In this file pdftotext **drops Δ and Ω entirely** (so `[Ca2+ ]AP` in the text usually means Δ[Ca2+]AP, `F/F` means ΔF/F, `1 G` means 1 GΩ). Quotes below are normalised; grep for the digits.

---

## 1. Basic premise and question

Dye-reported Ca transients in GCs decay several-fold more slowly than in pyramidal cells under the same indicator load. Two explanations were open: a large endogenous buffer capacity (κE), or slow extrusion (γ). The answer matters because the reciprocal spine shows asynchronous GABA release on a ~500 ms scale, and because all earlier Egger numbers were taken with 100 µM OGB-1, which itself buffers. They measured single-AP transients with different dyes and concentrations, converted to absolute [Ca], and extrapolated to zero added buffer (single-compartment model). Result: κE is ordinary (~100); **extrusion is slow**. Mitral-cell lateral dendrites were done as the other half of the synapse and as a control.

**Preparation**

| Item | Value | Where |
|---|---|---|
| Species / age | Juvenile Sprague–Dawley rat, P11–16 (60 animals); "B6" mice P16–43 (20 animals) | L117–119, L63–64 |
| Prep | Sagittal OB slices, 350 µm (rat), 250 µm (mouse) | L117–118, L63–64 |
| Temperature | Mostly RT (~21 °C); a subset raised to 32–36 °C at the same location | L81–87 |
| Recording | Somatic whole-cell current clamp, EPC-9; pipettes 4–8 MΩ, series 10–40 MΩ. GCs held −80 to −70 mV; rejected if > ~−30 pA holding | L67–70, L98–104 |
| Internal | 130 K-methylsulfate, 10 HEPES, 4 MgCl2, 4 Na2ATP, 0.4 NaGTP, 10 Na-phosphocreatine, 2 ascorbate, pH 7.2 | L71–74 |
| External | 125 NaCl, 26 NaHCO3, 1.25 NaH2PO4, 20 glucose, 2.5 KCl, 1 MgCl2, 2 CaCl2 | L79–81 |
| Indicators | **OGB-1 at 20, 50 or 100 µM**; OGB-6F 100 µM; Fluo-5F 100 µM (+ 25 µM Alexa 594) | L74–77 |
| Imaging | Two-photon 800 nm, 60× NA 1.0; line scans 2 ms; mostly proximal apical dendrite, 10–100 µm from soma, usually in the EPL; after 10–15 min of filling | L109–131, L276–277 |
| Stimulation | Single sAP (1 ms, 1 nA) at 0.1 Hz; saturating trains of 15 APs at 50 and 80 Hz, at < 0.03 Hz | L105–108, L133–138 |
| Method | Absolute [Ca] by Maravall et al. (2000): fmax from two train frequencies; OGB-1 Kd ≈ 200 nM, Rf ≈ 6. κB from Kd, [dye], [Ca]0, [Ca]AP. τ = (1 + κE + κB)/γ and Δ[Ca]AP = Δ[Ca]total/(1 + κE + κB) (Helmchen et al. 1996) | L135–212 |
| Stats | Wilcoxon (paired), Mann–Whitney (unpaired), Spearman; mean ± SD unless stated | L250–256 |

Data counts (rat GC): OGB-1 20 µM, 11 spines + 20 dendrites in 9 cells; 50 µM, 14 + 18 in 9 cells; 100 µM, 15 + 15 in 11 cells; Fluo-5F, 15 + 10 in 11 cells (L258–263).

---

## 2. Key findings

### Passive properties
1. **GC Rin "in the order of 1 GΩ"; Vrest −80 to −70 mV** (no mean ± SD). L93–96. **MC Rin ~200 MΩ; Vrest −60 to −53 mV** (L96–98). τm, AP properties: not reported.
2. Cells with GC morphology but bursting or fast-spiking patterns (n = 4 each) were excluded; their Δ[Ca]AP was "on average 177 ± 117% larger" (n = 20 locations) (L209–217).

### Resting Ca
3. **[Ca]0 = 51 ± 11 nM in dendrites (n = 53); 49 ± 12 nM in spines (n = 39).** L285–287: "51 ± 11 nM in dendrites (n = 53) and 49 ± 12 nM in spines (n = 39)". Selection criterion required [Ca]0 < 100 nM (L194–197), so the distribution is truncated.
4. Mouse GCs (P16–43 pooled): dendrite **51 ± 11 nM** (n = 18), spine **50 ± 11 nM** (n = 31) (L361–362). MC lateral dendrites: **55 ± 11 nM** (n = 44) (L392–394).

### Calibration
5. OGB-1 δfmax = **205 ± 27 %** (range 160–256; n = 85) (L191–193). Saturation factor at 80 Hz **85 ± 7 %** (SD; n = 40) (L239–241). Fluo-5F: Kd 1300 nM, κB ≈ 66, decay only (L169–171, L270–275). **κB values for OGB-1 at 20/50/100 µM: not given in the text** (Fig. 2 only).

### Extrapolation to zero added buffer — rat GC (Table 1, L299–328)
The table is intact in the text file but interleaved with the right-hand column; values below were read row by row and are consistent with the abstract.

| Parameter | Spine (total n = 55): mean (SD of fit) | Dendrite (total n = 63): mean (SD of fit) |
|---|---|---|
| **21 °C** | | |
| κE via τ | **138** (100) | **87** (55) |
| κE via Δ[Ca]AP | **107** (75) | **85** (13) |
| τ1/2 RT (ms) | **250** (90) | **250** (120) |
| Δ[Ca]AP (nM) | **250** (120) | **230** (33) |
| γ RT (s⁻¹) | **550** (340) | **360** (150) |
| **37 °C** | | |
| τ0 PT (ms) | **175** (60) | **175** (80) |
| γ PT (s⁻¹) | **870** (540) | **570** (240) |
| γ0 PT (µm s⁻¹) | **150** (90) | **170** (70) |

Abstract wording (L18–22): κE "80–90 in the dendrites and 110–140 in the spines"; γ "570 s⁻¹ for dendrites and 870 s⁻¹ for spines"; "decay time constant as ~200 ms for both"; single AP "~250 nM".

6. **Independent check with low-affinity dye OGB-6F (100 µM, 9 GCs):** τ1/2 = **270 ± 80 ms** at 13 dendritic locations, **250 ± 70 ms** in 9 spines (L353–366). This agrees with the extrapolated 250 ms and is the most direct measurement in the paper.
7. For comparison, a 100 µM OGB-1 example: τ1/2 = 650 ms (dendrite), 430 ms (spine) (Fig. 1 legend, L152–153).

### Spine vs dendrite
8. Paired spine/parent-dendrite ratios extrapolated to zero buffer: **0.94 ± 0.38 for Δ[Ca]AP; 0.79 ± 0.19 for τ0** (L378–381). So equal amplitude, slightly faster decay in the spine, as expected from surface-to-volume ratio.
9. Intrinsic (per-area) extrusion γ0 = γ/SVR is about the same in spine and dendrite (150 vs 170 µm/s), using SVR = 3/r for a sphere of r = 0.5 µm and 2/r for a cylinder of r = 0.6 µm (L385–405).

### Temperature
10. Same-location RT → 32–36 °C (n = 5 locations in 3 GCs; n = 3 in 2 MCs): [Ca]0 unchanged; **Δ[Ca]AP to ~80 %; τ1/2 to ~50 %**, giving Q10(τ1/2) ≈ 0.6 (L310–322). Extrapolation used Q10(τ) ≈ 0.63 from Egger et al. 2003 (L284–287). κE taken as temperature-independent; the change is assigned to γ.

### Mouse
11. Mouse GCs at 100 µM OGB-1 (two age groups, 10 and 14 cells): no significant difference from rat in [Ca]0, κE, τ1/2. Δ[Ca]AP in **mouse spines ~40 % smaller** than rat (p < 0.025). Slight decrease of dendritic Δ[Ca]AP with age (p < 0.05) (L354–375). Only one dye concentration, so mouse κE is by analogy, not extrapolation.

### Mitral cell lateral dendrites (Table 2, L461–476)
| Parameter | Mean | SD |
|---|---|---|
| κE via τ | **400** | 390 |
| κE via Δ[Ca]AP | **360** | 340 |
| τ1/2 RT (ms) | **270** | 90 |
| Δ[Ca]AP (nM) | **130** | 40 |
| γ RT (s⁻¹) | **1470** | 1360 |
| τ0 PT (ms) | **190** | 60 |
| γ PT (s⁻¹) | **3060** | 2830 |
| γ0 (µm s⁻¹) | **1320** | 1220 |

Data: OGB-1 20 µM, 16 locations in 5 cells; 50 µM, 15 in 4; 100 µM, 16 in 4 (L383–386). Saturation factor 84 ± 7 % (n = 21) (L394–396). MC lateral dendrite radius 0.86 ± 0.26 µm (n = 23), SVR = 2.3 µm⁻¹ (L404–406). So MC has ~4× the buffer and ~4× the extrusion; time course ends up similar.

### Error analysis
12. No correlation of [Ca]0, κB or peak [Ca] with background level (Fig. 5; L409–436).
13. Because intracellular Kd is probably higher than 200 nM, **κE is an upper limit and absolute [Ca] a lower limit** (L437–444). Rf + 25 % → κE −7 %, [Ca] +16 %; Rf = 8.5 → κE −10 % (L421–426).

**Not addressed:** any pharmacology (no blockers used), synaptic or LTS signals, membrane potential dependence, EPSPs, LLD. Extrusion mechanism (PMCA vs NCX vs SERCA) not dissected.

---

## 3. Model-relevant parameters

| Parameter | Value | Note |
|---|---|---|
| Resting [Ca]i, GC dendrite / spine | 51 ± 11 / 49 ± 12 nM | lower limit if in-cell Kd > 200 nM |
| Δ[Ca] per single sAP, dye-free | 230 nM dendrite / 250 nM spine | RT; ~80 % of this at 32–36 °C |
| Endogenous buffer ratio κE | dendrite 85–87; spine 107–138 | upper limit; mobile buffers may be washed out in whole-cell (L539–540) |
| Dye-free decay, RT | τ1/2 ≈ 250 ms (both); OGB-6F 250–270 ms | |
| Dye-free decay, 37 °C | τ ≈ 175 ms (both) | see ambiguity below |
| Extrusion rate γ, RT | 360 s⁻¹ dendrite; 550 s⁻¹ spine | γ = (1 + κE)/τ |
| Extrusion rate γ, 37 °C | 570 s⁻¹ dendrite; 870 s⁻¹ spine | |
| Per-area extrusion γ0, 37 °C | 170 µm/s dendrite; 150 µm/s spine | |
| Q10 of decay | ~0.6 (τ1/2 halves from 21 to 32–36 °C) | |
| **Spine head radius** | 0.46 ± 0.08 µm (n = 26, FWHM of line scans); 0.51 ± 0.07 µm EM (Woolf et al. 1991a, mouse P30/35); **0.5 µm assumed** | L239–242, L389–392 |
| **Apical dendrite radius** | 1.0–1.2 µm proximal to 0.4–0.6 µm distal (text says "radius", citing Woolf et al. 1991b); **0.6 µm assumed** | L392–395, L401–403. Worth checking against Woolf whether these are radii or diameters |
| Spine/dendrite apparent width ratio | 0.85 ± 0.23 rat (n = 26); 0.80 ± 0.22 mouse (n = 13) | L397–399 |
| Spine geometry | ≈ sphere; comparable to a 1 µm length of parent dendrite; 6× surface and 10× volume of a hippocampal spine | L591–593, L549–551 |
| Dendritic-shaft reciprocal synapses | exist on varicosities; density unknown | L588–591 |
| MC lateral dendrite | radius 0.86 ± 0.26 µm; κE 360–400; γ(37 °C) ≈ 3060 s⁻¹; Δ[Ca]AP 130 nM; [Ca]0 55 nM | |
| OGB-1 | Kd 200 nM, Rf 6 (assumed) | |
| Asynchronous release (literature, cited) | τ ≈ 500 ms at RT, Q10 2.3 ± 0.7 (n = 3) → ~150 ms at PT | L471–477 |

**Ambiguity in the decay numbers that affects a model.** The Table 1 row is labelled "τ1/2 RT = 250 ms" and the OGB-6F half-durations (250–270 ms) match it, so 250 ms is a *half-duration*. But γ RT in the table equals (1 + κE)/0.25 s (spine: 139/0.25 = 556; dendrite: 88/0.25 = 352), i.e. 250 ms was used as if it were τ. The text also states "τ = ln(2) × τ1/2" (L184), which is inverted (τ = τ1/2 / ln 2). And τ0 PT = 175 ms equals both 250 × ln 2 and (250 × 0.63^1.6)/ln 2, so the table cannot tell us which was done; γ PT = γ RT / 0.63 (one Q10 step, not 16 °C worth). **These consistency checks are my arithmetic, not statements in the paper.** If 250 ms is a half-duration, the RT exponential τ is ~360 ms and γ RT is ~30 % lower than tabulated. Given SDs of 40–60 % on γ this is within error, but for a model I would fit γ to the *measured OGB-6F half-duration* rather than take the tabulated γ at face value.

---

## 4. Authors' interpretation

- GC Ca dynamics are slow because **extrusion is sluggish** (γ ≈ 600–900 s⁻¹ at PT, at least 2× lower than in other neuron types they cite), not because buffering is high (κE ~100: above pyramidal spines at 20–60, far below Purkinje ~2000).
- Spine and dendrite handle Ca alike: no specialisation of the reciprocal spine in buffering or pumping.
- Native AP-evoked transient: ~250 nM, τ ≈ 175–200 ms at body temperature. That is on the scale of asynchronous release at PT (~150 ms), so slow clearance may contribute to it and feed Ca-dependent conductances such as ICAN.
- GC spines get less Ca per AP than hippocampal/cortical spines, attributed to their larger volume.
- MC lateral dendrites reach a similar time course by a different route (high κE, high γ). κE alone does not predict asynchronous release.
- Numbers are offered explicitly "for future modelling studies".

---

## 5. Caveats and limitations

- **Single-compartment model with a δ-function Ca source.** Valid for a brief sAP; the authors note it does not apply to LTS or synaptic Ca entry, which are prolonged (L614–618). It also ignores diffusion through the neck and buffer saturation.
- **Population extrapolation over three concentrations**, not within-cell loading curves (GCs fill too fast, L271–277). Three x-values per line; the SDs are propagated fit errors (spine κE 138 ± 100; MC κE 400 ± 390), so κE and γ are known to within roughly a factor of two.
- **κE via τ and via Δ[Ca] agree for dendrites (87 vs 85) but less for spines (138 vs 107).**
- **Assumed Kd and Rf.** Results scale with the assumed 200 nM; they state κE is an upper bound, [Ca] a lower bound.
- **Whole-cell dialysis** can wash out mobile endogenous buffers; κE may be underestimated on that count (opposite direction to the Kd bias).
- **Selection** on [Ca]0 < 100 nM, δfmax > 150 %, κB near the mean, regular firing: tidy data but it narrows the reported SDs and removes putative GC subtypes.
- **Proximal sites** (10–100 µm from soma) were preferred for dye equilibration, whereas reciprocal spines extend through the distal EPL where dendrites are thinner (higher SVR → faster decay expected).
- **Temperature correction** rests on n = 5 locations in 3 GCs plus the 2003 Q10; the 37 °C values are extrapolations, not measurements.
- **Geometry for γ0** uses assumed radii (0.5 and 0.6 µm) partly from mouse EM at P30–35 applied to P11–16 rat; spines are below optical resolution (0.3 µm lateral).
- **Juvenile animals**; adult-born GCs not sampled in rat. Mouse data at one dye concentration only.
- The τ vs τ1/2 bookkeeping issue described under Section 3.
- Only the somatically evoked AP was studied; with T-channels ~50 % of this signal (2003) and holding at −70 to −80 mV, Δ[Ca]AP will depend on holding potential, which was not controlled more tightly than that range.
