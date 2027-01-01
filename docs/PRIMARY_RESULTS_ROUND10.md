# Primary Results, Round 10 (gates frozen in docs/PRIMARIES_ROUND10.md, commit 35f6198)

> **Corrected the same day by Round 11** ([PRIMARY_RESULTS_ROUND11.md](PRIMARY_RESULTS_ROUND11.md), audit A37). Everything below was read at 200 h and 504 h. Followed to 12,000 h, **every small patch decays**: "10 cells deep or more holds" is wrong, and the lifetime goes as about 8 × depth² hours. θ diffusion contributes about a third of the decay, so the bullet below that dismisses it overstates. The finding that depth, not dimension, sets the loss stands.

| Primary | Verdict | Primary p | Claim supported |
|---|---|---|---|
| P14R: the rewrite persists in a 2-D sheet under the published equations (exp482) | **FAIL** (G10a pass, G10b fail, G10c fail, G10d pass) | 1.9 × 10⁻⁶ | **no** |

The gates were not blind: Round 7's direction was known (see the freeze file). Seeds 9500–9519 are fresh.

## P14R (exp482, 20 seeds per arm, `results/exp482_p14r_dimension.json`)
Mean tail head-likeness h after the clamp is released. "Rewritten" is h > 0.7.

| Geometry and arm | 0 h | 20 h | 50 h | 100 h | 200 h | 504 h | Rewritten at 200 h |
|---|---|---|---|---|---|---|---|
| chain100, 48 h clamp | 1.00 | 1.00 | 1.00 | 1.00 | 0.97 | 0.91 | 20/20 |
| chain400, 48 h clamp | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 20/20 |
| **sheet 20×20, 48 h clamp** | 1.00 | 0.88 | 0.79 | 0.68 | **0.53** | 0.30 | **0/20** |
| sheet 20×20, 96 h clamp | 1.00 | 1.00 | 0.98 | 0.86 | 0.69 | 0.42 | 0/20 |
| chain100 / sheet, block only | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0/20 |
| chain100 / sheet, ε = 0 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0/20 |
| sheet 20×20, bottom half clamped (exploratory) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.85 | 20/20 |

- Round 7's finding **replicates** under the published equations and a 48 h exposure: in a sheet whose clamped tail is the usual quarter, the rewrite leaks away.
- **It is not a slow start.** Doubling the exposure to 96 h delays the loss but does not stop it (0.69 at 200 h, 0.42 at 504 h).
- **It is not the cell count.** A 400-cell chain, the same size as the sheet, holds at 1.00 out to 504 h.
- The last row is the clue: the same sheet holds perfectly when the clamped block is deeper.

## What actually sets it: depth, not dimension (exploratory)
`results/exp483_exploratory_leak_mechanism.json`, `results/exp484_exploratory_depth.json`.

**θ diffusion is not the cause.** Turning μ off entirely still loses the pattern (h 0.62 at 200 h against 0.53 at the default, 10 seeds). Doubling μ makes it slightly worse (0.46). The loss is the voltage coupling pulling the rewritten region back through its boundary, with θ following V.

**Depth is the cause.** With the measured region held fixed — the last 5 cells of a chain, or the last 5 rows of a sheet — and only the depth of the clamped region changed:

| Depth of the rewritten region | Chain, h at 200 h | Sheet, h at 200 h | Chain at 504 h | Sheet at 504 h |
|---|---|---|---|---|
| 5 | 0.53 (0/10) | 0.53 (0/10) | 0.25 | 0.30 |
| 10 | 0.99 (10/10) | 1.00 (10/10) | 0.81 | 0.85 |
| 15 | 1.00 | 1.00 | 0.99 | 1.00 |
| 25 | 1.00 | 1.00 | 1.00 | 1.00 |

The two geometries agree at every depth. A 20 × 20 sheet failed where a 100-cell chain passed because the sheet's tail quarter is 5 rows deep while the chain's tail quarter is 25 cells deep. Dimension enters only through that.

## What this changes
1. **Round 7's reading is superseded.** Its conclusion — that 2-D tissue kills the memory, so the single-cell term must be made bistable — rests on a comparison that also changed the depth. The verdict (P14/R7-P14 FAIL) stands as frozen; the explanation does not. Recorded as audit A36.
2. **The paper's persistence claim is narrowed.** Writing the pattern needs ε·T. Keeping it needs a rewritten region at least about 10 cells deep. Below that the state decays with a half-life of roughly 200 h whatever the dimension, so it is not an attractor.
3. **A new prediction (W6).** Rewrite a small patch and a large one in the same animal: the small patch should revert and the large one hold.
