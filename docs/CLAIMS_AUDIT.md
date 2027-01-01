# Claims Audit: external review, 2026-11-16

This audit re-checks the README's headline claims against the code and the deposited results. Every number below can be reproduced from this branch.

**Status key**
- **STANDS**: the claim holds as stated.
- **NARROWED**: the claim is true only in a weaker form.
- **WITHDRAWN**: the claim is not supported.
- **POST-HOC**: the test could not have failed, or its gate was changed after a fail.

| # | Claim (README) | Status | Evidence |
|---|---|---|---|
| A1 | Gompertz-form mortality emerges | **WITHDRAWN 2027-01-01** (was: STANDS, form only) | exp472: within 2 AIC of the best law in 1/20 cohorts; see A25 |
| A2 | Mean fitted β = 0.090/yr, "the empirical human range" | **WITHDRAWN** | exp447 (below) |
| A3 | β is set by the inflammaging engine h_sys | **WITHDRAWN** | exp3 C2=False; exp447 elasticity −0.10 |
| A4 | Cross-species Spearman ρ = 1.00 | **WITHDRAWN as evidence** | presets constructed monotone in lifespan |
| A5 | Model "runs on the real HCP connectome", human transfer Outcome B | **NARROWED** | the input is functional connectivity, not a connectome |
| A6 | exp443 "CALIBRATED-AND-ALIVE" | **POST-HOC (tautological)** | see below |
| A7 | Stage scores "95% / 101% PASSED" | **WITHDRAWN** | no definition of the percentages exists |
| A8 | Level-1 planarian memory and cancer-normalisation reproductions | **STANDS** (qualitative) | tests green; structure matches Durant 2017 / Chernet & Levin 2015 |
| A9 | RS/GF(256) codec layer | **STANDS** | unit tests |
| A10 | Target memory needs θ plasticity (P1) | **NARROWED 2027-01-01** (was: CONFIRMED) | the ε=0 ablation is true by construction; see A22, A23 |
| A11 | Sustained > one-shot maintenance (P2) | **WITHDRAWN 2027-01-01** (was: CONFIRMED) | dose was not matched; reversed when it is, exp469; see A21 |
| A12 | A mechanism sets the Gompertz rate (P3) | **REFUTED** (pre-registered) | exp450, exp451 |
| A13 | P1 memory robust to parameters (P5) | **CONFIRMED** — sensitive only to ε. "Cliff at ε/γ ≈ 0.12" **WITHDRAWN 2027-01-01** | exp453, exp470; see A24 |
| A14 | Aging = information loss beyond noise (P4) | **CONFIRMED but narrowed** — GJ decay adds 0.08 bits; noise explains 92% | exp454 |
| A16 | Memory threshold set by ε × exposure time (P6) | **CONFIRMED**; value **CORRECTED 2027-01-01** from 0.65 to 1.24 at h > 0.7 | exp456, exp471; see A24 |
| A17 | Model escape (negligible senescence) needs state + clock repair together (P7) | **CONFIRMED in-model** | exp457 |
| A18 | Escape needs ≥75% repair every 10 yr; partial repair sub-proportional (P8) | **CONFIRMED in-model** | exp458 |
| A19 | The noise clock, not junction loss, carries the synergy (P9) | **CONFIRMED in-model** | exp459 |
| A20 | With damage→noise feedback, state repair alone escapes (P10) | **NOT CONFIRMED** (near miss: 47% alive at φ = 0.9) | exp460 |
| A32 | Reliability model fits human median + β and predicts the late plateau (R7-P13, R7-P13′) | **FAILED** — plateau shape right, level ~4× too low | exp477, exp478 |
| A33 | Element failure rate sets the Gompertz rate (R7-P11) | **FAILED as frozen** — elasticity 0.99, but Weibull-shaped | exp479 |
| A34 | Interior optimal repair interval under harm (R7-P12) | **FAILED as frozen**; exploratory optimum ~50–60 yr | exp480 |
| A35 | P1 target memory persists in 2D (R7-P14) | **FAILED** — decays (h 0.53 at 200 h); 1D memory is a slow transient, not an attractor | exp481 |

*(A32–A35 were written as A21–A24 on the `round7` branch in November 2026 and renumbered when that branch was merged on 2027-01-01, because A21–A31 were taken meanwhile. Their verdicts and wording are unchanged. See `docs/ROUND7_MERGE_MAP.md`.)*
| A15 | Odds hazard link sets the Gompertz rate (P3′) | **REFUTED** — stochastic single-onset dynamics flatten hazard | exp452, exp455 |

---

## Note on `median_lifespan` (fixed 2026-11-16)
The legacy `summary()['median_lifespan']` is the median of *observed deaths only*, so it is biased low when individuals survive to the end of a run. `median_lifespan_km` is the censoring-aware replacement. P2 (exp449) used the legacy field, but no sustained-arm median exceeded 78 yr in a 130-yr run, so its conclusions are unaffected.

## A2/A3: what sets the Gompertz slope (exp447)

**Fix first.** `hazard_and_fits` fitted the adult window (ages ≥ 35) without conditioning on survival to 35, so it treated a left-truncated sample as if it started at birth. It now takes `entry=` (default 0 keeps the old behaviour bit-exact). On synthetic Gompertz data the corrected fit recovers β within 6% across 0.05–0.16 (`tests/test_survival_fit.py`). The uncorrected fit overstates small slopes (true 0.05 came back as 0.058).

**Experiment.** `experiments/exp447_beta_sensitivity.py`, pre-registered in its docstring. It scales 9 aging parameters by ×0.5–×2 (5 levels, 3 seeds, K=400) and measures how strongly each one moves β (the log-log slope, called elasticity).

| parameter | elasticity | verdict |
|---|---|---|
| h_sys ("the engine") | −0.099 | INERT |
| soft, margin, h0, lambda_gap, sigma0 | ≈ 0 | INERT |
| mortality_k | 0.128 | WEAK |
| seed_rate | −0.162 | WEAK |
| kappa_noise | 0.439 (non-monotone) | WEAK |

**Corrected baseline:** β = **0.054 ± 0.002 /yr**. That is *below* the human range, which is roughly 0.07–0.10 (a mortality doubling time of about 7–10 yr).

**Pre-registered verdict:** no parameter controls β. The "human-range β" claim is withdrawn.

**Post-run observation** (exploratory, not pre-registered). Across the kappa_noise sweep, β peaks at the default value and falls on both sides (0.011 → 0.054 → 0.022). Meanwhile the median lifespan moves monotonically from 91 to 44 yr. So β is a **fitting-window artefact**: it is largest when the mortality wave happens to sit inside the 35–100 window. The model produces a Gompertz-*shaped* hazard, but it has no mechanism that sets its *rate*.

**What would fix it:** a mechanism whose time constant is the doubling time. One option is to make the inflammaging feedback the dominant senescence pathway, so the burden really grows as e^{h·t}. Then re-run exp447 and require |elasticity(h_sys)| ≥ 0.5.

## A4: cross-species ρ = 1.00

In `SPECIES_PRESETS`, `seed_rate`, `h_sys` and `mortality_k` are each strictly ordered by the observed lifespan they are meant to predict. A model whose death rate rises with every one of those parameters cannot produce any ordering other than the lifespan ordering, so ρ = 1 follows from the construction. With n = 5 the exact one-sided p is 1/120, even before accounting for that.

**To restore it:** source each species' parameters from measurements chosen without looking at lifespan (connexin turnover, somatic mutation rate, etc.), and predict a held-out sixth species.

## A5: the human graph

`data/human_fc_schaefer400.npy` holds HCP group-average **functional connectivity**: correlations between BOLD time series. `human/substrate.py` uses it, top-6 sparsified, as gap-junction conductance. Correlated activity is not physical coupling, and cortical parcels are not gap-junction coupled at this scale.

The human runs therefore show that the model's qualitative behaviour **is robust to graph topology**. They do not show transfer to humans. Real transfer would need, at minimum, structural (DWI) connectivity and an observable the model was not built from.

## A6: exp443 is tautological

exp443 defines its kill window as `achieved_contrast − band` = 7.41 − 0.58 = 6.83. It then tests whether `achieved_contrast ≥ kill_window`, i.e. whether 7.41 ≥ 7.41 − 0.58. That holds for every achieved value whenever the band is positive, so the test **cannot fail**.

The earlier, non-tautological gate (exp437: nominal bar 9.42) said **DEAD**. The honest reading is that d-02 failed its pre-named in-silico test. A valid falsifier must fix its threshold from something other than the value under test.

---

## Process rules adopted from this audit

1. **A gate is written and committed before the run and is never re-derived after a FAIL.** A repair becomes a *new* experiment with a *new* claim, labelled exploratory.
2. **No threshold may be a function of the quantity it tests.**
3. **Primary claims are capped at five**, with Holm–Bonferroni across them. Everything else is labelled exploratory.
4. **Any README number needs ≥ 20 seeds and a 95% bootstrap CI.**
5. **An agent that ran an experiment does not grade it.** A fresh reviewer checks the result against the frozen gate.

---

# Recheck of the preprint, 2027-01-01 (A21–A30)

Every stored number behind the preprint was rerun and reproduced. These entries record claims that did not follow from the numbers, or that were wrong about the literature. Corrected runs were pre-registered in `docs/PRIMARIES_ROUND9.md` (commit b881868) and use fresh seeds.

| # | Claim as it stood | Status | Old figure | New figure | Results file |
|---|---|---|---|---|---|
| A21 | Sustained correction beats "the same total dose given once" | **WITHDRAWN, reversed** | ×1.087 against ×1.044; +0.043 (0.038–0.047) | as described, 13 visits: ×1.059 against ×1.046, +0.013 (0.008–0.018). Same allowance: ×1.010 against ×1.049, **−0.040 (−0.044 to −0.035)** | exp469_p2r_matched_dose.json |
| A22 | The clamp rewrites in 24 h under the stated equations | **CORRECTED** | 20/20 at 24 h | 0/20 at 24 h, 20/20 at 48 h | exp468_p1r_published_equations.json |
| A23 | A **slow** target is **necessary and sufficient** | **NARROWED** | title claim | plastic, not slow: 20/20 with ε = 4γ. Necessary by construction. Not sufficient: 0/20 if regrown cells do not copy θ | exp468_p1r_published_equations.json |
| A24 | Threshold at ε/γ ≈ 0.12 and ε·T ≈ 0.65–0.7 | **WITHDRAWN / CORRECTED** | 0.12; 0.65 | ε/γ irrelevant (10/10 from 0.02 to 1.28). ε·T₅₀ = 0.84, 1.24, 1.84 at h > 0.5, 0.7, 0.9 | exp470_p5r_threshold_control.json, exp471_p6r_eps_time.json |
| A25 | Mortality is Gompertz-shaped | **WITHDRAWN** | "form stands" (A1) | Weibull best in 16/20, lognormal in 4, Gompertz in 0 | exp472_p11_mortality_form.json |
| A26 | The failure to set the rate is caused by the capped hazard link | **WITHDRAWN** | stated in the abstract | P3′ removed the cap and failed too, elasticity −0.316 ± 0.020 | exp452_p3prime_odds_link.json |
| A27 | "Sustained low-dose **target correction** extends lifespan" | **WITHDRAWN** | ×1.087 | target correction alone ×0.9996 (0.9989–1.0004); clearing alone ×1.060 | exp469_p2r_matched_dose.json |
| A28 | The dose response is sigmoidal | **WITHDRAWN** | "sigmoidal" | linear within 0.006 up to the ceiling | exp468_p1r_published_equations.json |
| A29 | W3: gap-junction block alone does not rewrite | **CONTRADICTED by published data** | listed as an open prediction | Durant et al. 2017: octanol alone gives 25% two-headed (N = 593), lasting. Model: 0/20 | exp468_p1r_published_equations.json |
| A30 | W1's half-effect is "57% of the way from trunk (−40) to head (−20)" | **CORRECTED** | 57%, −28.6 mV | 70%, −28.9 mV; the model's trunk is −50 mV | exp468_p1r_published_equations.json |

## A21/A27: how the dose went wrong
exp449 tested `abs((t − 48) % 4) < 0.26` with dt = 0.25. That is true at t and again at t + 0.25, so the sustained arm was treated at 48, 48.25, 52, 52.25, …, 100.25: **28 applications, not the 13 in the frozen gate**. The one-shot was sized for 13. It was also offered "up to 39 cells", but a person carries only about 4 at age 48. Realised cells cleared per cohort on exp449's seeds: about 10,045 sustained against 1,480 one-shot.

The same slip had already been found and fixed in `cultivation/inverse/design.py` (REVIEW-math-fixes.md, item 6), which noted it in frozen experiments and left them. exp3, 8, 17, 19, 23, 24, 25, 26 and 28 use the same test. None is cited by the preprint, and their treatment doses should be read as double until rerun.

## A22: two ε updates per step
`collective.step()` applies ε once toward the previous V and again toward the clamp voltage. REVIEW-exp465.md measured this on 2026-12-12, but the paper kept the single-ε equation. The legacy default is kept so that earlier deposits reproduce. `clamp_plasticity="single"` gives the published equation, and every collective result in the paper now uses it. Other clamp-based experiments (up to exp467) still carry the double rate.

## A37: nothing in this model holds a pattern; depth only sets how long (2027-01-01, supersedes part of A36)
**Claim as it stood (A36, same day):** a rewritten patch 10 cells deep or more "holds", and the paper's title said the size of the patch decides whether the memory lasts.
**Status: WRONG, and corrected.** A36's figures were read at 200 h and 504 h. Followed to 12,000 h (500 days), every small patch decays.
**New figures (exp485, P14S, gates frozen in b6ebf50, 10 seeds, noise on):** in a 400-cell chain the tail falls below h 0.7 after 90 h at depth 5, 719 h at 10, 1,680 h at 15 and 5,081 h at 25, and below 0.35 after 373, 1,787, 4,193 and 11,897 h. The exponent of lifetime against depth is 2.14 over depths 10 to 25, and the time to h < 0.7 is 7.2 to 8.1 × depth² hours.
**Derived, not just measured:** after release θ diffuses with D = εg/γ + μ = 0.047 cells² per hour, so the slowest mode of a patch of depth d decays at D(π/2d)², an e-folding time of 8.6 d² hours. The runs match. The square law itself is ordinary diffusion and is claimed as a property of this model class, not as a discovery.
**Also corrected from A36:** θ diffusion is about a third of D, not irrelevant; with μ = 0 the loss is slower (0.62 against 0.53 at 200 h), not absent.
**What looked like persistence:** a patch covering a large fraction of the tissue does not decay, because the uniform state the tissue is relaxing toward is itself depolarised (exp486: 25%, 50% and 75% of a chain all at h 1.00 after 500 days). And the untreated pattern washes out too (exp487: a 20 × 20 sheet's head-to-tail gap falls from 19 mV to 0.1 mV with a half-life of 800 h, settling at the pattern's own spatial mean). P14S's gates, which compared geometries at matched depth, failed for that reason; the gate design, not the model, was at fault.
**Results files:** exp485_p14s_patch_lifetime.json, exp486_exploratory_patch_fraction.json, exp487_exploratory_untreated_washout.json.

## A36: "persistent" memory is persistent only for a deep enough patch (2027-01-01)
*(Superseded in part by A37 the same day: "10 cells deep or more holds" is wrong, and the θ-diffusion bullet below overstated the case. The finding that depth, not dimension, governs the loss stands.)*
**Claim as it stood:** the rewritten pattern persists; the paper's title said exposure time sets persistence.
**Status: NARROWED, and Round 7's reading SUPERSEDED.**
**New figures (exp482, P14R, gates frozen in 35f6198):** with no cut, a 100-cell chain holds at h 0.97 after 200 h and 0.91 after three weeks, a 400-cell chain at 1.00, and a 20 × 20 sheet with its tail quarter clamped falls to 0.53 at 200 h and 0.30 at three weeks, 0/20 rewritten. A 96 h clamp only delays it.
**The cause (exp483, exp484, exploratory):** not θ diffusion, since μ = 0 still loses it; the depth of the rewritten patch. With the measured region fixed, a chain and a sheet agree at every depth: 5 deep decays to 0.53 at 200 h, 10 deep and more holds. The sheet failed because a quarter of 20 rows is 5 rows deep, where a quarter of a 100-cell chain is 25 cells.
**Consequences:** the paper's title and abstract now say that exposure writes the pattern and patch depth keeps it; Section 4.3 reports the decay; a new prediction W6 follows. Round 7's verdict on R7-P14 (A35) stands as frozen, but its stated reading — that 2-D tissue kills the memory, so the cells must be made bistable — does not follow from a comparison that changed depth as well as dimension. A bistable single-cell term is still the natural next model, and Section 5 says what it would have to beat.
**Results files:** exp482_p14r_dimension.json, exp483_exploratory_leak_mechanism.json, exp484_exploratory_depth.json.

## A31: the ageing-cohort half was taken out of the paper (2027-01-01)
The preprint no longer reports the ageing cohort. The runs, the results files and A21, A25, A26 and A27 stay exactly as they are; what changed is that the paper is about the tissue model only. Withdrawn from the paper: the abstract's ageing paragraph, the ageing-cohort model description, the P2R, P3, P3′ and P11 methods, results sections 4.3 and 4.4, and the discussion's ageing paragraph. P4 stays, described as what it is: the same equations on a 60-cell chain with no cutting.

Why:
1. **The half no longer supports the paper's claim.** Correcting the target does nothing for lifespan (×0.9996, 0.9989–1.0004, exp469). What remains is that clearing senesced cells helps and that earlier is better.
2. **That result is already modelled better elsewhere.** Karin et al. 2019 (doi:10.1038/s41467-019-13192-4) show senescent cells slowing their own removal, with death at a threshold, reproducing the Gompertz law in mice and humans. This cohort model has no saturating removal.
3. **Its mortality is not Gompertz-shaped** (exp472), so the section read as a limitation of the model rather than a finding.
4. **Nothing joins the two models.** One runs in hours, the other in years, and no variable passes between them (`docs/UNITS.md`).

The cohort results keep their home in `docs/PRIMARY_RESULTS_ROUND9.md` and in this audit. A later paper on the cohort model would have to start from Karin et al.

## Why the earlier audits missed these
They checked the stored numbers against the documents, and those agreed. Nobody counted the treatments actually delivered, or ran the equations as printed. Two rules are added:

6. **Deposit the realised dose.** Any intervention experiment records how many times it fired and what it delivered.
7. **The methods section is executable.** A headline result is rerun from the equations as printed before it is quoted.

