# Primary Results (gates frozen in docs/PRIMARIES.md, commit 6d64990)

> **CORRECTED 2027-01-01. Read [PRIMARY_RESULTS_ROUND9.md](PRIMARY_RESULTS_ROUND9.md) for current figures.** The numbers on this page reproduce, but two do not mean what was claimed:
> - **P2's dose was not matched.** The sustained arm fired 28 times, not 13 (48, 48.25, 52, 52.25, …). With 13 visits the difference is +0.013 (0.008–0.018), not +0.043. With the same per-person allowance **the one-shot wins**, ×1.049 against ×1.010. The gain comes from clearing senesced cells: target correction alone gives ×0.9996 (0.9989–1.0004).
> - **P1's clamp applied ε twice per step**, unlike the published equations. Under those equations the 24 h clamp rewrites 0/20, and 48 h rewrites 20/20.

| Primary | Verdict | Primary p | Holm threshold | Confirmed |
|---|---|---|---|---|
| P1 target memory (exp448) | **PASS** (4/4 gates) | 9.5 × 10⁻⁷ | 0.0167 | ✅ |
| P2 sustained > one-shot (exp449) | **PASS** (2/2 gates) | 1.0 × 10⁻⁴ | 0.025 | ✅ |
| P3 engine sets Gompertz rate (exp450) | **FAIL** (0/2 gates) | 1.0 | 0.05 | ❌ |

## P1: target memory (20 seeds, 100–119)
- **Arm A** (−20 mV clamp under GJ block, then 2 amputations): rewritten in **20/20** seeds.
- **Arm B** (GJ block only): not rewritten in **20/20**.
- **Arm C** (same protocol as A, but ε = 0 so θ cannot learn): not rewritten in **20/20**. **θ plasticity is necessary** for the memory.
- **Arm D** (dose), seed-mean tail head-likeness: −35 mV → 0.17, −30 → 0.43, −25 → 0.68, −20 → 0.94, −15 → 1.00. The response is monotone, with a half-effect near −29 mV. *[Corrected 2027-01-01: this said "sigmoidal". The steps are 0.26, 0.26, 0.25, then the ceiling: a clipped straight line.]*

**Caveat:** arm A sits at the ceiling (20/20). Seed noise does not challenge the result at these parameters, so the robustness claim is about seed noise, not parameter noise. A global parameter sweep remains on the roadmap.

## P2: maintenance schedule (20 seeds, 200–219, K=400 each)

| Arm | Mean ratio to no intervention | 95% CI |
|---|---|---|
| Sustained (10% pull + 3 cells cleared, every 4 yr from 48) | ×1.087 | 1.081–1.093 |
| Dose-matched one-shot at 48 | ×1.044 | 1.041–1.048 |
| Difference | +0.043 | 0.038–0.047 |

*[Withdrawn 2027-01-01, audit A21: "At the same total dose, spreading the correction over time roughly doubles the lifespan benefit." The doses were not the same, and at matched dose the result reverses.]*

## P3: Gompertz-rate repair (FAIL)
In the engine-dominant variant (h0 × 0.1), β *falls* as h_sys rises (elasticity −0.16 ± 0.04), and β / h_sys goes from 1.19 down to 0.24. The repair does not work.

**Exploratory diagnosis** (exp451 plus a burden trace; not a primary):
- Setting h0 = 0 makes things worse (elasticity −4.7). The adult hazard goes flat.
- *[Refuted by P3′ the same day: removing the cap did not help. See PRIMARY_RESULTS_ROUND2.md.]* The cause is structural. Death hazard is `mortality_k × sen_frac`, and `sen_frac` is capped at 1, so the hazard can never exceed k = 0.12/yr.
- A larger h_sys pushes the burden toward saturation *earlier*, so the adult window sees a plateau instead of exponential growth.
- **Next repair (unregistered):** make the death hazard exponential in burden, e.g. `k·(exp(c·sen_frac) − 1)`, or let organ-level failure, not a mean fraction, set death. This must be pre-registered as P3′ before it runs.

## What the project can now claim
*(Rewritten 2027-01-01. The old wording is in CLAIMS_AUDIT.md, A21–A30.)*
1. In this model a transient clamp leaves a lasting, amputation-surviving change if it is held long enough for a **plastic** target to follow (ε·T), **and** if regrown cells copy that target. The target need not be slow.
2. In this aging model **the lifespan gain comes from clearing senesced cells**. Target correction alone does nothing, and at matched allowance one early clearance beats spreading it out.
3. The aging model's mortality is **not** Gompertz-shaped, and no parameter tested sets its rate.
