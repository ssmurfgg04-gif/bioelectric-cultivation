# Primary Results, Round 9: corrections (gates frozen in docs/PRIMARIES_ROUND9.md, commit b881868)

| Primary | Verdict | Primary p | Holm threshold | Claim supported |
|---|---|---|---|---|
| P5R: threshold follows ε, not ε/γ (exp470) | **PASS** (3/3) | 6.8 × 10⁻⁴⁹ | 0.010 | yes |
| P6R: threshold follows ε·T (exp471) | **PASS** (3/3) | 8.3 × 10⁻²⁵ | 0.0125 | yes |
| P1R: memory under the published equations (exp468) | **PASS** (7/7 gates) | 9.5 × 10⁻⁷ | 0.0167 | yes |
| P2R: sustained beats dose-matched one-shot (exp469) | **FAIL, reversed** | 1.0 × 10⁻⁴ (two-sided, favours one-shot) | 0.025 | **no** |
| P11: mortality is Gompertz-shaped (exp472) | **FAIL** (1/20) | 1.0 | 0.05 | **no** |

The gates were not blind (see the freeze file). The reruns use fresh seeds.

## P1R (20 seeds, 9100–9119)
- 48 h clamp: **20/20**, mean h 0.929. 24 h clamp: **0/20**, mean h 0.572. Block only: 0/20.
- No gap-junction block: 20/20. Regrowth without copying θ: 0/20 (mean h 0.419).
- At matched ε·T, ε = γ and ε = 4γ: 20/20 each. θ need not be slow.
- Dose response: linear within 0.006 from −37.5 to −20 mV, then the ceiling. Half-effect −28.9 mV, which is 70% of the way from −50 to −20.
- Seeds rewritten by dose: 0/20 at −30 mV, 1/20 at −27.5, 7/20 at −25, 20/20 at −22.5.
- Fading: mean h is 0.952, 0.929, 0.871 and 0.780 after 1, 2, 5 and 10 cuts. With 14 days between two cuts: 17/20.

## P2R (20 seeds, 9200–9219, K = 400)

| Arm | Ratio to untreated (95% CI) | Visits | Cells cleared per cohort |
|---|---|---|---|
| S13, as described | ×1.0588 (1.0537–1.0639) | 13 | 5,105 |
| O39, one-shot | ×1.0456 (1.0406–1.0507) | 1 | 1,451 |
| S-match | ×1.0096 (1.0073–1.0119) | 13 | 521 |
| O-match | ×1.0494 (1.0444–1.0547) | 1 | 1,530 |
| S13, pull only | ×0.9996 (0.9989–1.0004) | 13 | 0 |
| S13, clearing only | ×1.0604 (1.0553–1.0655) | 13 | 5,111 |
| O39, pull only | ×1.0002 (0.9993–1.0011) | 1 | 0 |

- As described, S13 − O39 = +0.0132 (0.0081–0.0178), 17/20 seeds, with 3.5 times the cells cleared.
- Same allowance, S-match − O-match = **−0.0397 (−0.0444 to −0.0352)**, 0/20 seeds.
- **The lifespan gain comes from clearing senesced cells. Target correction alone does nothing.**
- **Limit of the match.** The allowances were equal, the delivered doses were not: S-match cleared a third as many cells. In three cohorts checked, every unused unit belonged to someone who died before 96. People who died between 48 and 60 carried 15.6 senesced cells on average at 48; those who lived past 80 carried 0.8.
- **At equal delivered dose** (exp474, exploratory, 10 seeds): level at about 450 cells (×1.009 once, ×1.008 spread). At 1,468 cells once gives ×1.045, while 2,334 cells spread out give ×1.030.

## P5R (10 seeds per cell, 9300–9309)
- γ, g, μ, noise at ×0.5–×2: 10/10 in all 16 cells. ε: 1/10 at ×0.5, 8/10 at ×0.71, 10/10 at ×1.41 and ×2.
- γ × 1/8 to × 8 (ε/γ from 1.28 to 0.02): 10/10 at every value.
- ε/γ fixed at 0.16, both rates scaled: 0/10, 1/10, 10/10, 10/10 at ×0.25, ×0.5, ×1, ×2.

## P6R (800 runs, seeds 9400–9419), rewritten out of 20 at h > 0.7

| ε multiplier | 3 h | 6 | 12 | 16 | 24 | 32 | 40 | 48 | 64 | 96 |
|---|---|---|---|---|---|---|---|---|---|---|
| ×0.5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 13 | 20 |
| ×0.75 | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 19 | 20 | 20 |
| ×1.0 | 0 | 0 | 0 | 0 | 0 | 15 | 20 | 20 | 20 | 20 |
| ×1.5 | 0 | 0 | 0 | 0 | 20 | 20 | 20 | 20 | 20 | 20 |

ε·T₅₀ is 0.84 (0.82–0.87), 1.24 (1.20–1.27) and 1.84 (1.79–1.91) at pass marks h > 0.5, 0.7 and 0.9. Never quote it without the pass mark.

## P11 (20 cohorts, seeds 9200–9219)
Ages 35–100: Weibull best in 16, lognormal in 4, Gompertz in 0. Gompertz is within 2 AIC of the best in 1/20, with a mean gap of 13.1. On 35–130 and 0–130 it is never best either (mean gaps 31.7 and 50.6). Fitted β = 0.053 ± 0.002 per year.

## Exploratory
- **exp473.** With no cut, mean tail V goes from −25.3 mV at one week to −26.4 mV at three weeks after a 48 h clamp: slow fading, in 20/20 seeds. A 3 h clamp leaves h = 0.
- **exp475.** Exposure needed falls from 53 h at −25 mV to 11 h at 0 mV. The formula with no refitting is within 28% at all seven voltages.

## Reruns of earlier deposits, same date
exp447, exp448, exp449, exp450, exp452, exp453, exp454, exp455, exp456 and exp457 were rerun unchanged. All stored values reproduce, to within rounding in the 15th significant digit. What changed in this round is what the numbers mean, not the numbers.
