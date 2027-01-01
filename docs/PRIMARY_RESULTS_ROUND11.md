# Primary Results, Round 11 (gates frozen in docs/PRIMARIES_ROUND11.md, commit b6ebf50)

| Primary | Verdict | Claim supported |
|---|---|---|
| P14S: every rewritten patch decays, with a lifetime going as the square of its depth (exp485) | **FAIL as frozen** (G11a fail, G11b not computable, G11c fail) | partly, and the gates were badly drawn |

Not blind, as the freeze says. Seeds 9800–9809, noise on, 12,000 h (500 days) after release.

## What the runs show (exp485, 10 seeds, `results/exp485_p14s_patch_lifetime.json`)
Time after release at which the mean tail h first falls below 0.7 and below 0.35.

| Geometry | Depth | T₀.₇ (h) | T₀.₃₅ (h) | h at 12,000 h | T₀.₇ / depth² |
|---|---|---|---|---|---|
| chain, 100 cells | 5 | 91 | 364 | 0.00 | 3.7 |
| chain, 100 cells | 10 | 705 | 1,745 | 0.00 | 7.0 |
| chain, 100 cells | 15 | 1,673 | 4,108 | 0.02 | 7.4 |
| chain, 100 cells | 25 | 4,824 | — | 0.37 | 7.7 |
| chain, 400 cells | 5 | 90 | 373 | 0.00 | 3.6 |
| chain, 400 cells | 10 | 719 | 1,787 | 0.00 | 7.2 |
| chain, 400 cells | 15 | 1,680 | 4,193 | 0.03 | 7.5 |
| chain, 400 cells | 25 | 5,081 | 11,897 | 0.34 | 8.1 |
| chain, 400 cells | 40 | — | — | 0.73 | — |
| sheet, 20 × 20 | 5 | 91 | 403 | 0.12 | 3.7 |
| sheet, 20 × 20 | 10 | 1,137 | — | 0.56 | 11.4 |
| sheet, 20 × 20 | 15 | — | — | 0.99 | — |

**The square law holds for the chain.** Fitting log T₀.₇ against log depth over depths 10 to 25 gives an exponent of **2.14**; including depth 5 it is 2.5, because at that depth the measured region is the patch itself and it starts losing at once. T₀.₇ is 7.2 to 8.1 × depth² hours.

**The equations predict that constant.** After release the voltage settles onto the slow target, so θ obeys a diffusion with

  D = ε·g/γ + μ = 0.047 cells² per hour,

and a patch of depth d relaxes through its slowest mode at D(π/2d)², an e-folding time of 4d²/(π²D) = **8.6 d² hours**, against the measured 7.2 to 8.1 d² for the time to fall to h = 0.7. The derivation and the runs agree. **θ diffusion is about a third of D** (0.015 of 0.047), not a side effect: Round 10's bullet saying it plays no part was wrong. Turning it off slows the loss (h 0.62 against 0.53 at 200 h, exp483) instead of stopping it.

## Why the gates failed, and what that taught
- **G11a (everything decays below h = 0.35).** Failed: the sheet at depths 10 and 15 never did. The gate was drawn on depth alone, and those two arms had the clamp covering **half and three quarters of the whole sheet**. A chain does the same thing at the same fractions (exp486: 25%, 50% and 75% rewritten all sit at h 1.00 after 12,000 h), so it is the fraction rewritten, not the geometry.
- **G11b (exponent between 1.8 and 2.2).** Not computable as written, because the 40-cell-deep arm had not crossed 0.7 by the end of the run (its predicted time is about 12,800 h). On the depths that did cross, the exponent is 2.14, inside the band.
- **G11c (sheet within 25% of chain at matched depth).** Failed at depth 10 (1,137 h against 719 h, a 58% gap) for the same reason: matched depth there means 50% of the sheet against 2.5% of the chain. At depth 5, where both are small patches, the two agree to 2% (91 h against 90 h).

## What is really going on (exp486, exp487, exploratory)
These equations hold no pattern at all. There is no term pulling θ back toward a stored anatomy, so the tissue relaxes toward **one uniform voltage equal to the spatial mean of the pattern**, in a time that goes as the square of the distance involved.

- A patch decays because it is a local bump that diffuses away: lifetime ≈ 8 d²/1 hours.
- A patch covering most of the tissue does not decay, because the uniform state it is heading for is itself depolarised. That is the trunk being outnumbered, not a cell-level memory (`results/exp486_exploratory_patch_fraction.json`).
- **The untreated pattern washes out too** (`results/exp487_exploratory_untreated_washout.json`). With no clamp and no block, the head-to-tail gap in a 20 × 20 sheet falls from 19 mV to 0.1 mV with a half-life of 800 h, settling at −44.9 mV, which is the pattern's own spatial mean (−44.0). In a 100-cell chain the gap halves over 500 days; in a 400-cell chain it has barely moved, because washout time grows with the square of the tissue.

So "persistence" in this model is always a race against washout, and in the sheet the baseline washes out within weeks. Any comparison of treated against untreated over long times has to say which is being measured.

## What this changes in the paper
1. The title and abstract no longer say the patch "holds" or that size decides "whether it lasts". Depth sets **how long**, with the square law and its constant.
2. Section 4.3 reports the lifetimes, the derivation of D, and the untreated washout as a limit of the model.
3. W6 becomes a scaling test: doubling the depth should roughly quadruple the lifetime, where a bistable circuit predicts no dependence at all.
4. Audit A37 records this, and supersedes the part of A36 that said a patch 10 cells deep or more holds.
