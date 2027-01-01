# Experiment index

## Confirmatory (pre-registered in docs/PRIMARIES.md)
| Script | Primary | Verdict |
|---|---|---|
| exp448_p1_target_memory.py | P1 target memory | PASS, superseded by exp468 (double-ε clamp) |
| exp449_p2_maintenance.py | P2 sustained > one-shot | superseded by exp469: dose was not matched |
| exp450_p3_engine_variant.py | P3 Gompertz-rate repair | FAIL |
| exp452_p3prime_odds_link.py | P3′ odds hazard link | FAIL |
| exp453_p5_p1_robustness.py | P5 P1 parameter robustness | PASS, superseded by exp470 |
| exp454_p4_information_loss.py | P4 information loss beyond noise | PASS (small) |
| exp456_p6_eps_time.py | P6 ε × exposure-time threshold | PASS, superseded by exp471 |
| exp457_p7_escape.py | P7 what must be repaired for escape | PASS |
| exp458_p8_repair_frontier.py | P8 repair-budget frontier | PASS |
| exp459_p9_which_clock.py | P9 noise clock carries synergy | PASS |
| exp460_p10_noise_feedback.py | P10 damage→noise feedback, state repair alone | FAIL (near miss) |
| exp477_r7p13_human_plateau.py | P13 human fit + plateau prediction | FAIL |
| exp478_r7p13prime_frailty.py | P13′ frailty repair | FAIL (shape right, level wrong) |
| exp479_r7p11_rate_by_mechanism.py | P11 rate set by mechanism | FAIL (elasticity 0.99; Weibull shape) |
| exp480_r7p12_costly_repair.py | P12 interior optimum under harm | FAIL (optimum beyond grid) |
| exp481_r7p14_2d_memory.py | P14 2D memory | FAIL (memory decays in 2D) |

## Round 9 corrections (pre-registered in docs/PRIMARIES_ROUND9.md)
| Script | Primary | Verdict |
|---|---|---|
| exp468_p1r_published_equations.py | P1R memory under the published equations | PASS |
| exp469_p2r_matched_dose.py | P2R sustained > dose-matched one-shot | FAIL, reversed |
| exp470_p5r_threshold_control.py | P5R threshold follows ε, not ε/γ | PASS |
| exp471_p6r_eps_time.py | P6R threshold follows ε·T | PASS |
| exp472_p11_mortality_form.py | P11 mortality is Gompertz-shaped | FAIL |

Exploratory or diagnostic: exp473 (after the clamp ends), exp474 (P2R at equal delivered dose), exp475 (voltage against duration), exp476 (dose exp449 really delivered).

## Round 10 (pre-registered in docs/PRIMARIES_ROUND10.md)
| Script | Primary | Verdict |
|---|---|---|
| exp482_p14r_dimension.py | P14R the rewrite persists in a 2-D sheet | FAIL: sheet 0/20 at 200 h, chain 20/20 |

Exploratory: exp483 (what makes it leak), exp484 (depth against dimension, chain and sheet side by side).

## Round 11 (pre-registered in docs/PRIMARIES_ROUND11.md)
| Script | Primary | Verdict |
|---|---|---|
| exp485_p14s_patch_lifetime.py | P14S every patch decays, lifetime as depth² | FAIL as frozen; the square law holds, the gates did not |

Exploratory: exp486 (a patch covering most of the tissue), exp487 (the untreated pattern washes out too).

## Review diagnostics
| Script | Purpose |
|---|---|
| exp447_beta_sensitivity.py | what sets Gompertz β (pre-registered audit check) |
| exp451_exploratory_h0_zero.py | post-hoc P3 follow-up (exploratory) |
| exp455_exploratory_odds_h0_zero.py | post-hoc P3′ follow-up (exploratory) |

## Foundational (reproduced by tests)
exp1_regeneration, exp2_cancer, exp3_gompertz, exp5_information, exp6_error_correction, exp8_fidelity.

## Everything else (exp4–exp446)
Exploratory record. These are not claims. The scripts stay in place because many import one another.
