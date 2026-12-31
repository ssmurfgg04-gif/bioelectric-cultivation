# Primary Hypotheses, Round 9: corrections. FROZEN 2027-01-01

Same rules as `docs/PRIMARIES.md`: this file is committed and pushed before any run below, and its gates are never edited afterwards. A repair is a new experiment, so P1, P2, P5 and P6 keep their old deposits and get corrected successors with an `R`.

## Why this round exists

A recheck of the preprint on 2027-01-01 reproduced every stored number, but found that several claims did not follow from them:

1. **P2's dose was not matched.** The schedule test in exp449 fires twice per visit (28 applications, not 13), and "up to 39 cells" at age 48 clears only the ~4 cells that exist.
2. **The code and the published equations disagree.** `collective.step()` applies ε twice per step to clamped cells. Coded from the paper's equations, the 24 h clamp does not rewrite.
3. **ε/γ was named as the threshold**, but the stored P5 sweep already shows 10/10 at ε/γ = 0.08.
4. **"Gompertz-shaped"** was never tested with censoring and truncation handled.

**These gates are not blind.** The recheck ran exploratory probes on old seeds (100–119, 200–219, 700–719) before this file was written, so the expected direction of most gates was known. Fresh seeds make the numbers independent of those probes. Two parts had not been looked at in any form: the exposure-matched fast-target arms (P1R, arm G) and the per-person dose-matched arm (P2R, G2Rb).

**Seeds** (never used before): P1R 9100–9119, P2R and P11 9200–9219, P5R 9300–9309, P6R 9400–9419.

**Multiplicity.** Holm–Bonferroni over the five primaries at family α = 0.05. In P1R, P5R and P6R the p-value describes seed noise only: it is not evidence about animals.

**Code added before freezing** (default bit-exact): `BioElectricCollective(clamp_plasticity="single")`, which applies the published equation to clamped cells. All collective runs in this round use it.

---

## P1R: target memory under the published equations (exp468)

Clamp −20 mV, gap-junction scale 0.05, then 2 amputation rounds, as in exp448, but with single ε and a **48 h** clamp (ε·T = 1.92, the exposure the old code really delivered in 24 h). 20 seeds per arm. "Rewritten" is h > 0.7; "not rewritten" is h < 0.35.

| Arm | Change | Gate |
|---|---|---|
| A | none | G1Ra: rewritten ≥ 18/20 |
| A24 | 24 h clamp (the old protocol, published equations) | G1Rb: rewritten ≤ 2/20 |
| B | block only, no clamp | G1Rc: not rewritten ≥ 18/20 |
| E | clamp only, no block | G1Rd: rewritten ≥ 18/20, i.e. the block is not needed |
| F | regrown cells do not copy θ from their neighbour | G1Re: rewritten ≤ 2/20, i.e. persistence rests on the regrowth rule |
| G | ε = γ (T = 7.7 h) and ε = 4γ (T = 1.9 h), same ε·T | G1Rf: rewritten ≥ 18/20 in both, i.e. θ need not be slow |
| D | clamp from −40 to −10 mV in steps of 2.5 | G1Rg: over the doses with 0.02 < mean h < 0.98, no mean is more than 0.03 from the least-squares line, i.e. linear, not sigmoidal |
| H | 1, 2, 5, 10 rounds; and 2 rounds 14 days apart | reported: does the rewrite fade? |
| C | ε = 0 | reported as a check, **not a gate**: with ε = 0 the clamp cannot reach θ, so failure is true by construction |

**Primary p.** One-sided exact binomial, arm A against 10/20. **PASS** = G1Ra and G1Rc. The other gates each settle one sentence of the paper.

## P2R: maintenance with the dose actually matched (exp469)

AgingCohort defaults, K = 400, 130 yr, dt = 0.25. Readout: per-seed Kaplan–Meier median lifespan over the untreated median of the same seed.

- **S13:** the schedule P2 described. Exactly 13 visits (48, 52, …, 96), each a 10% θ pull and up to 3 cells cleared.
- **O39:** the P2 one-shot at 48 (θ pull 1 − 0.9¹³, up to 39 cells).
- **S-match / O-match:** each person has a budget B, the number of senesced cells they carry at 48. O-match clears all B at 48. S-match may have cleared at most ⌈B·j/13⌉ by visit j. Pulls as above. This is the only one-shot/sustained match the model allows, because a one-shot cannot clear cells that do not exist yet.
- **Decomposition:** S13 with the pull only, S13 with clearing only, O39 with the pull only.

Applications and cells cleared are counted and deposited.

**Gates.**
- **G2Ra (as described):** 95% bootstrap CI of mean(S13 − O39) has its lower bound > 0.
- **G2Rb (dose matched):** the same for S-match − O-match. If instead the upper bound is < 0, the verdict is "one-shot better at matched dose".
- **G2Rc (target correction alone does nothing):** the 95% CI of the ratio lies inside [0.99, 1.01] for both pull-only arms.

**Primary p.** Two-sided paired sign-flip test of S-match − O-match (10 000 flips). The claim "sustained beats the same dose given once" survives **only if G2Rb passes**.

## P5R: what the threshold depends on (exp470)

P1R arm-A protocol, 10 seeds per cell.

- **G5Ra:** γ, g, μ and noise at ×0.5, ×0.71, ×1.41, ×2: rewritten ≥ 8/10 in all 16 cells. ε at the same scales is reported.
- **G5Rb (γ does not matter):** γ × {1/8, 1/4, 1/2, 1, 2, 4, 8}, so ε/γ runs from 1.28 to 0.02: rewritten ≥ 8/10 everywhere.
- **G5Rc (ε does, at constant ε/γ):** ε and γ scaled together, ε/γ fixed at 0.16: rewritten ≤ 2/10 at ×0.5 and ≥ 8/10 at ×1.

**Primary p.** One-sided exact binomial of the 160 G5Ra runs against 0.5. **PASS** = all three. A pass on G5Rb and G5Rc withdraws "threshold at ε/γ ≈ 0.12".

## P6R: the ε·T threshold under the published equations (exp471)

ε × {0.5, 0.75, 1, 1.5}, T ∈ {3, 6, 12, 16, 24, 32, 40, 48, 64, 96} h, 20 seeds (800 runs). Per-seed h is deposited.

- **G6Ra (rescue):** the four pairs with ε·T = 1.92, (0.5, 96), (0.75, 64), (1, 48), (1.5, 32), are each rewritten in ≥ 18/20.
- **G6Rb (product, not time):** at T = 48, ε × 0.5 is rewritten in ≤ 2/20 and ε × 1.5 in ≥ 18/20.
- **G6Rc (collapse):** the ε·T₅₀ fitted at each ε separately is within 15% of the pooled fit.

**Primary p.** One-sided exact binomial of the 80 matched-pair runs against 0.5. **PASS** = all three.

**Reported:** pooled ε·T₅₀ with a 95% bootstrap CI (resampling seeds) at pass marks h > 0.5, 0.7 and 0.9. The threshold is never to be quoted without its pass mark.

## P11: is the mortality Gompertz-shaped? (exp472)

Untreated default cohorts, seeds 9200–9219, K = 400. Gompertz, Weibull, lognormal and Gompertz–Makeham by maximum likelihood, conditioned on survival to 35 and censored at 100. Sensitivity windows: 35–130 and 0–130.

- **G11:** Gompertz has the lowest AIC, or is within 2 of the lowest, in ≥ 10/20 cohorts.

**FAIL** withdraws "Gompertz-shaped" (audit A1). **Primary p.** One-sided exact binomial of that count against 0.5.
