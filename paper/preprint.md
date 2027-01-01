# Exposure time, not time-scale separation, sets persistence in a minimal model of bioelectric pattern memory

**Draft preprint (q-bio.TO), revised 2027-01-01.** Author: Jack (ssmurfgg04-gif) · Code: github.com/ssmurfgg04-gif/bioelectric-cultivation

Every number below comes from a stored result file named beside it. Claims in earlier drafts that did not survive re-checking are listed in `docs/CLAIMS_AUDIT.md`, entries A21–A30.

## Abstract
A planarian whose bioelectric state is briefly disturbed can regenerate two heads, and keep doing so after later cuts without further treatment. Several models store this change in bistable voltage, in a slow tissue-memory variable, or in a hidden state. We take the simplest version, a voltage V that relaxes to a plastic target θ, and ask which of its assumptions actually do the work.

We simulate a 1-D chain of gap-junction-coupled cells under pre-registered gates with 20 seeds per arm. A 48 h depolarising clamp of the tail rewrites the regenerated pattern in 20/20 seeds and the rewrite survives two cuts. The same clamp for 24 h rewrites 0/20. Gap-junction block alone rewrites 0/20, which **disagrees with experiment**: a gap-junction blocker alone makes lasting two-headed worms.

Two assumptions carry the result. θ must be able to learn, which is true by construction, and regrown cells must copy θ from their neighbour: without copying, 0/20. Two others do not matter. θ need not be slow: at matched exposure, a target four times faster than voltage gives 20/20. The gap-junction block is not needed either.

What decides the outcome is learning rate times exposure. The rewrite appears at ε·T ≈ 1.24 (95% CI 1.20–1.27) if it is scored at a head-likeness above 0.7, and that value moves from 0.84 to 1.84 with the pass mark. The ratio ε/γ does not matter.

In a separate ageing-cohort model we report negative results. Correcting the target does nothing for lifespan (×0.9996, CI 0.9989–1.0004); the whole gain comes from clearing senescent cells. Given the same allowance of clearance, one early treatment beats spreading it out (×1.049 against ×1.010). Mortality in the model is not Gompertz-shaped, and no parameter we tested sets its rate.

## 1. Introduction
Patterns of membrane voltage carried by gap-junction-coupled tissue help instruct large-scale anatomy (Levin 2021). In planaria, three days in the gap-junction blocker octanol gives 25% two-headed worms (N = 593). Cut again in plain water, two-headed worms stayed two-headed in 100 of 100 cases, and worms that looked normal gave two heads in 23% (N = 155) (Durant et al. 2017; first shown by Oviedo et al. 2010). The altered voltage pattern itself is still present three weeks after a three-day ionophore soak (Pezzulo et al. 2021).

Many models address this:
- **Bistable voltage circuits** and voltage-to-transcription feedback (Pietak & Levin 2017; Cervera et al. 2020; Pezzulo et al. 2021), and a two-system model of the random outcomes (Grodstein & Levin 2022).
- **Stress passed through gap junctions** as the driver of repair (Blattner & Levin 2023).
- **A slow memory variable.** Cortés-Poza (2026) couples bistable voltage, a gene network and adaptive gap junctions to an explicit slow tissue-memory variable, and lets the target pattern emerge instead of prescribing it. That paper proves three results for reduced subsystems and compares slow memory with near-instant memory in simulation.
- **A hidden state carried between regenerations.** Blattner (2026) treats memory geometrically, fits a one-dimensional latent state to published octanol counts, and predicts a cryptic band of worms that look normal but give two heads when cut again.

**What this paper adds.** The idea of a plastic or slow memory variable is not new and we do not claim it. Our model is simpler than those above and prescribes more: the head and trunk voltages are put in by hand. What we add is a test of that simple version. The gates were fixed before the runs, each assumption is removed in turn, the threshold is measured together with what it depends on, and the failures are reported, including one against published data.

## 2. Model
For cells i on a chain with adjacency A and coupling G = g·A:

dV_i/dt = γ(θ_i − V_i) + Σ_j G_ij (V_j − V_i) + η_i(t)

dθ_i/dt = ε(V_i − θ_i) + s μ Σ_j A_ij (θ_j − θ_i)

Here s is the gap-junction scale (1 normally, 0.05 under block), which also multiplies G. Defaults: γ = 0.25 h⁻¹, g = 0.20 h⁻¹, ε = 0.04 h⁻¹, μ = 0.015 h⁻¹, σ_η = 0.3 mV h^(−1/2), N = 100 cells, dt = 0.1 h. The starting pattern is −20 mV in the head quarter and −50 mV elsewhere. Units are in `docs/UNITS.md`.

**Clamp.** V is held at the clamp voltage in cells 75–99 and θ follows the equation above. *Earlier drafts stated this equation, but the code applied the ε term twice per step to clamped cells. All collective runs here use the corrected form (`clamp_plasticity="single"`).*

**Cutting and regrowth.** Cells 85–99 are removed. New cells are added one at a time, and **each copies θ from the neighbour it grows from**, plus small noise. This rule is an assumption, and Section 4.1 shows that the memory rests on it.

**Readout.** Tail head-likeness h = clip((mean V_tail + 40)/15, 0, 1). It is a clipped straight line. "Rewritten" means h > 0.7.

**Ageing cohort.** A separate phenomenological model in years, not hours (`docs/UNITS.md`). Individuals of 64 cells accumulate senescent cells. The death hazard is k × the senescent fraction. Nothing converts between the two models.

## 3. Methods
**Pre-registration.** Gates were committed before each round: `docs/PRIMARIES.md` (P3), `docs/PRIMARIES_ROUND2.md` (P3′, P4) and `docs/PRIMARIES_ROUND9.md` (P1R, P2R, P5R, P6R, P11; commit b881868). Round 9 replaces earlier versions of P1, P2, P5 and P6 after errors were found. Its gates were **not blind**: exploratory runs on other seeds had already shown the likely direction of most of them. It uses fresh seeds and Holm–Bonferroni correction over its five primaries. P-values describe seed noise in a simulation, not evidence about animals.

**P1R (exp468, 20 seeds per arm).** Clamp at −20 mV with the block at 0.05 for 48 h, then two rounds of cutting. Variants: 24 h; block only; ε = 0; no block; regrowth without copying; ε = γ and ε = 4γ with the clamp shortened to keep ε·T at 1.92; clamp voltages from −40 to −10 mV; 1, 2, 5 and 10 cuts.

**P5R (exp470, 10 seeds per cell).** γ, g, ε, μ and noise at ×0.5 to ×2; γ alone from ×1/8 to ×8; ε and γ scaled together.

**P6R (exp471, 800 runs).** Four values of ε, ten durations from 3 to 96 h, 20 seeds. Logistic fit on log(ε·T), with confidence intervals from resampling seeds.

**P2R (exp469, 20 seeds, 400 individuals, 130 years).** Treatments start at 48. *As described:* 13 visits every 4 years, each pulling θ 10% back and clearing up to 3 senescent cells, against one visit with θ pulled back by 1 − 0.9¹³ and up to 39 cells cleared. *Matched:* each person's allowance is the number of senescent cells they carry at 48, used at once or spread over the 13 visits. *Parts:* pull only, clearing only. The readout is the Kaplan–Meier median over the untreated median of the same seed.

**P3 (exp450) and P3′ (exp452).** Does the senescence feedback rate h_sys set the slope of mortality, with the capped hazard (P3) and with the cap removed (P3′)? exp447 varies nine ageing parameters one at a time.

**P4 (exp454, 20 seeds).** Mutual information between mid-course voltage and final pattern, with ageing-like noise and junction loss switched on separately.

**P11 (exp472, 20 cohorts of 400).** Four mortality laws by maximum likelihood on ages 35–100, allowing for survival to 35 and for survivors at 100.

## 4. Results

### 4.1 Which assumptions carry the memory (P1R, `results/exp468_p1r_published_equations.json`)

| Arm | Rewritten (h > 0.7) | Mean h |
|---|---|---|
| Clamp 48 h, block, 2 cuts | 20/20 | 0.93 |
| Clamp 24 h | 0/20 | 0.57 |
| Block only | 0/20 | 0.00 |
| No block | 20/20 | 0.94 |
| Regrowth does not copy θ | 0/20 | 0.42 |
| ε = γ, same ε·T | 20/20 | 0.92 |
| ε = 4γ, same ε·T | 20/20 | 0.91 |
| ε = 0 (check, true by construction) | 0/20 | 0.00 |

- **Time-scale separation is not needed.** The target only has to be plastic.
- **ε = 0 is a check, not evidence.** With ε = 0 the clamp cannot reach θ, so failure is guaranteed.
- **Persistence rests on the copying rule.** The model assumes that regrown tissue inherits stored state. It does not explain it.
- **The dose response is a straight line with a ceiling, not a sigmoid.** Mean h rises by 0.052 per mV from −37.5 to −20 mV, with no mean more than 0.006 from the line, and passes one half at −28.9 mV. That is 70% of the way from trunk (−50) to head (−20). The *number of worms* rewritten is much steeper: 0/20 at −30 mV, 7/20 at −25 and 20/20 at −22.5.
- **The rewrite fades.** Mean h falls from 0.93 after two cuts to 0.78 after ten (difference 0.15, CI 0.12–0.17). With no cuts, the tail drifts back by 1.1 mV between one and three weeks after release (`results/exp473_exploratory_after_release.json`, exploratory). The rewritten state is long-lived but is not an attractor.

### 4.2 What sets the threshold (P5R and P6R, `results/exp470_p5r_threshold_control.json`, `results/exp471_p6r_eps_time.json`)
- **It is not ε/γ.** With γ changed 64-fold, so that ε/γ runs from 1.28 down to 0.02, the rewrite holds in 10/10 at every value. With ε/γ fixed at 0.16, halving both rates drops it to 1/10.
- **It is ε·T.** All four pairs with ε·T = 1.92 give 20/20. At 48 h, half the learning rate gives 0/20 and 1.5 times gives 20/20.
- **The value depends on the pass mark:**

| Rewritten means | ε·T at 50% | 95% CI |
|---|---|---|
| h > 0.5 | 0.84 | 0.82–0.87 |
| h > 0.7 | 1.24 | 1.20–1.27 |
| h > 0.9 | 1.84 | 1.79–1.91 |

- **Other parameters matter little.** γ, g, μ and noise at ×0.5 to ×2 give 10/10 in all 16 cells. ε at ×0.71 gives 8/10 and at ×0.5 gives 1/10.
- **Voltage trades against time** (`results/exp475_exploratory_voltage_duration.json`, exploratory). The exposure needed falls from 53 h at −25 mV to 11 h at 0 mV. The formula ε·T₅₀ = ln[(V_c + 50)/(V_c + 28.7)], with nothing refitted, is within 28% at all seven voltages.

### 4.3 Ageing cohort: maintenance (P2R fails, `results/exp469_p2r_matched_dose.json`)

| Arm | Median lifespan against untreated | Cells cleared per cohort |
|---|---|---|
| 13 visits, as described | ×1.059 (1.054–1.064) | 5,105 |
| One visit, up to 39 cells | ×1.046 (1.041–1.051) | 1,451 |
| Same allowance, spread out | ×1.010 (1.007–1.012) | 521 |
| Same allowance, at once | ×1.049 (1.044–1.055) | 1,530 |
| 13 visits, **target correction only** | **×0.9996 (0.9989–1.0004)** | 0 |
| One visit, target correction only | ×1.0002 (0.9993–1.0011) | 0 |
| 13 visits, clearing only | ×1.060 (1.055–1.066) | 5,111 |

- **The lifespan gain comes from clearing senescent cells.** Target correction alone does nothing.
- **Sustained treatment is ahead only because it clears more cells.** As described it beats the single visit by 0.013 (CI 0.008–0.018), with 3.5 times as many cells cleared.
- **With the same allowance, one early treatment wins** by 0.040 (CI 0.035–0.044), in 20 of 20 seeds. This reverses our earlier claim.
- **The spread-out arm delivers only a third of its allowance**, because many of the people with the most senescent cells die first. An exploratory run with larger allowances reads both schedules by cells actually cleared (`results/exp474_exploratory_delivered_dose.json`). They are level at about 450 cells. At higher doses the single early treatment is ahead: ×1.045 for 1,468 cells, against ×1.030 for 2,334 cells spread out.

### 4.4 Ageing cohort: mortality (P3, P3′ and P11 all fail)
- **Mortality is not Gompertz-shaped** (`results/exp472_p11_mortality_form.json`). Weibull fits best in 16 of 20 cohorts and lognormal in 4. Gompertz is never best, and is within 2 AIC units of the best in 1 of 20 (mean gap 13.1).
- **No parameter tested sets the rate.** The pre-registered test failed: the fitted slope *falls* as h_sys rises (elasticity −0.157 ± 0.036, `results/exp450_p3_engine_variant.json`). Of nine parameters varied in exp447, none reached the 0.5 bar; the largest was 0.439, for noise growth, and it was not monotone.
- **The capped hazard is not the cause.** Earlier drafts blamed it. P3′ removed the cap and failed too (−0.316 ± 0.020, `results/exp452_p3prime_odds_link.json`). Exploratory runs (exp455) point to the random time at which the first senescent cells appear.
- The fitted Gompertz slope, 0.053 ± 0.002 per year, is below the human range of roughly 0.07–0.10. Given the poor fit, it should not be read as a rate.

### 4.5 Information loss (P4, `results/exp454_p4_information_loss.json`)
Ageing-like noise with junction loss cuts the information that voltage carries about the final pattern from 1.55 to 0.48 bits. Noise alone explains 92% of that. Junction loss adds 0.08 bits (CI 0.06–0.10), and only when noise is present.

## 5. Discussion
In this model a transient voltage change lasts if it is held long enough for a plastic target to follow it, and if new tissue copies that target. Nothing else we varied was needed, including a separation of time scales.

**Where the model disagrees with experiment.**
1. **Block alone.** Octanol alone gives 25% two-headed worms (Durant et al. 2017). Here, block alone gives 0/20. Octanol-treated worms also develop a depolarised tail, and the model has no link from block to voltage. Without such a link it does not reproduce the founding experiment.
2. **Short exposures.** Three hours of ionophore gave 12–13% two-headed worms (Durant et al. 2019). Here 3 h gives 0/20. To rewrite in 3 h at −20 mV, ε would have to be about ten times larger. That study did not, as far as we could tell, cut those worms again, so it does not show that the change lasted.
3. **Random outcomes.** Worms give a stable mixture. This model gives nearly all or nothing, and has no cryptic state. Blattner (2026), Pezzulo et al. (2021) and Grodstein & Levin (2022) address that; we do not.

**Against other models.** Cortés-Poza (2026) finds that the forcing strength needed to switch the tissue is nearly independent of duration beyond a short minimum, and reads this as an energy threshold and not time integration. In our model the two trade off continuously. That is a difference an experiment can see (W5). The same paper finds that slow memory matters most near the switching threshold, while in our model its speed does not matter once exposure is matched.

**Persistence.** Pezzulo et al. (2021) report that the altered pattern was present at one and three weeks after treatment. They describe it as stronger at three weeks, but the two time points did not differ significantly. Our model agrees with persistence over that period, and predicts slight fading, not strengthening.

**Ageing.** Clearing senescent cells extends life in mice, and Karin et al. (2019) show that senescent cells which slow their own removal, with death at a threshold, reproduce the Gompertz law in mice and humans. Our cohort model lacks that saturating removal and does not produce the law. We read Section 4.4 as a limitation of this model, not a finding about ageing.

**Limitations.** One dimension, prescribed head and trunk voltages, a regrowth rule that assumes inheritance, a clipped readout with an arbitrary pass mark, and no absolute voltage data from planaria to fit. The ageing model is phenomenological and is not connected to the tissue model. Human-graph, cross-species and "human-range" claims from earlier work in this repository are withdrawn.

## 6. Predictions
Details and designs are in `docs/DATA_CONTACT.md`.

- **W1.** At fixed exposure, mean tail voltage after regeneration rises in a straight line with the imposed depolarisation, while the fraction of two-headed worms switches from none to all over a narrow range (under 8 mV here). *Refuted by* a plateau at an intermediate fraction across a wide dose range. The octanol data already hint at such a plateau.
- **W2.** The rewritten tail depolarisation weakens with each further cut. *Refuted by* a voltage pattern that stays constant over ten cuts. That two-headed worms stay two-headed when cut again is already known (Durant et al. 2017) and is not a prediction.
- **W3.** *Replaces the earlier W3, which existing data contradict.* If gap-junction block rewrites only by depolarising the tail, then preventing that depolarisation during octanol treatment should prevent lasting two-headedness. *Refuted by* lasting two heads without depolarisation. This adds a link the present model does not contain.
- **W4.** Blocking the re-setting of resting potential during exposure abolishes the lasting change. We found no report of this experiment, but the idea follows from any model with voltage-to-expression feedback. It needs a **blocker-only arm**, because the synthesis inhibitor chloramphenicol makes two-headed planarians by itself (Kohl & Flickinger 1966). Knocking down specific channels would be cleaner than a general inhibitor.
- **W5.** Weaker depolarisation can be made up for by longer exposure, along the curve in Section 4.2. *Refuted by* a voltage threshold that does not move with duration, as Cortés-Poza (2026) would suggest.

## References
- Blattner M. (2026) Hidden regenerative state in planarians: a geometric model of bioelectric memory using Tangential Action Spaces. *bioRxiv* 2026.04.01.715890. doi:10.64898/2026.04.01.715890
- Blattner M., Levin M. (2023) Long range communication via gap junctions and stress in planarian morphogenesis: a computational study. *Bioelectricity* 5(3):196–209. doi:10.1089/bioe.2023.0032
- Cervera J., Levin M., Mafe S. (2020) Bioelectrical coupling of single-cell states in multicellular systems. *J Phys Chem Lett* 11(9):3234–3241. doi:10.1021/acs.jpclett.0c00641
- Cortés-Poza Y. (2026) A hybrid mathematical framework for morphogenesis and regeneration. *J Math Biol* 93(3). doi:10.1007/s00285-026-02459-2
- Durant F. et al. (2017) Long-term, stochastic editing of regenerative anatomy via targeting endogenous bioelectric gradients. *Biophys J* 112(10):2231–2243. doi:10.1016/j.bpj.2017.04.011
- Durant F. et al. (2019) The role of early bioelectric signals in the regeneration of planarian anterior/posterior polarity. *Biophys J* 116(5):948–961. doi:10.1016/j.bpj.2019.01.029
- Grodstein J., Levin M. (2022) A computational approach to explaining bioelectrically induced persistent, stochastic changes of axial polarity in planarian regeneration. *Bioelectricity* 4(1):18–30. doi:10.1089/bioe.2021.0036
- Karin O. et al. (2019) Senescent cell turnover slows with age providing an explanation for the Gompertz law. *Nat Commun* 10:5495. doi:10.1038/s41467-019-13192-4
- Kohl D.M., Flickinger R.A. (1966) The role of DNA synthesis in the determination of axial polarity of regenerating planarians. *Biol Bull* 131(2):323–330. doi:10.2307/1539759
- Levin M. (2021) Bioelectric signaling: reprogrammable circuits underlying embryogenesis, regeneration, and cancer. *Cell* 184(8):1971–1989. doi:10.1016/j.cell.2021.02.034
- Oviedo N.J. et al. (2010) Long-range neural and gap junction protein-mediated cues control polarity during planarian regeneration. *Dev Biol* 339(1):188–199. doi:10.1016/j.ydbio.2009.12.012
- Pezzulo G., LaPalme J., Durant F., Levin M. (2021) Bistability of somatic pattern memories: stochastic outcomes in bioelectric circuits underlying regeneration. *Phil Trans R Soc B* 376(1821):20190765. doi:10.1098/rstb.2019.0765
- Pietak A., Levin M. (2017) Bioelectric gene and reaction networks: computational modelling of genetic, biochemical and bioelectrical dynamics in pattern regulation. *J R Soc Interface* 14(134):20170425. doi:10.1098/rsif.2017.0425
