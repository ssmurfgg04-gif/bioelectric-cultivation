# Primaries, Round 11 — frozen 2027-01-01, before any run

One primary. Round 10 (`docs/PRIMARY_RESULTS_ROUND10.md`) read the rewritten patch at 200 h and 504 h after release and reported that a patch 10 cells deep or more "holds". That was a statement about a window, not about the model. These equations are linear, so every patch should decay in the end, and depth should only set how long it takes. This round tests that, and tests the rate against what the equations predict.

**Not blind.** The direction is expected, and a separate noiseless calculation has already been seen. Fresh seeds (9800–9809), noise on, nothing refitted.

## P14S — does every rewritten patch decay, with a lifetime that grows as the square of its depth?

Same equations and defaults as P1R and P14R: γ = 0.25, g = 0.20, ε = 0.04, μ = 0.015, σ = 0.30, dt = 0.1 h, `clamp_plasticity="single"`, a 48 h clamp at −20 mV with the gap-junction scale at 0.05, then release. No cutting. h is read on the last 5 cells of a chain, or the last 5 rows of a sheet, every 50 h out to 12,000 h (500 days).

Geometries and clamp depths: chain of 100 cells (5, 10, 15, 25); chain of 400 cells (5, 10, 15, 25, 40); 20 × 20 sheet (5, 10, 15 rows).

**What the equations predict.** After release the voltage settles quickly onto the slow target, V ≈ θ − (g/γ)Lθ with L the graph Laplacian, so θ obeys dθ/dt ≈ −D·Lθ with an effective diffusion

  D = ε·g/γ + μ = 0.04 × 0.20 / 0.25 + 0.015 = 0.047 cells² per hour.

A patch of depth d against free tissue has its slowest mode at rate D·(π/2d)², so its lifetime should go as d²/D, i.e. about 8.6 d² hours for an e-folding and of that order for any fixed threshold. Note that θ diffusion μ is about a third of D, not a side effect.

### Gates
- **G11a (nothing lasts).** Every arm of every geometry falls below h = 0.35 before 12,000 h.
- **G11b (square law).** Fitting log T₀.₇ against log depth on the 400-cell chain over depths 5 to 40 gives a slope between 1.8 and 2.2, where T₀.₇ is the time after release at which mean h first falls below 0.7.
- **G11c (geometry does not matter).** At depths 5, 10 and 15, T₀.₇ for the sheet is within 25% of T₀.₇ for the 400-cell chain.

**P14S passes only if all three pass.** One primary, so no multiplicity correction.

### Recorded as exploratory, not gated
The measured decay rate of the tail against the predicted D(π/2d)²; T₀.₃₅ for every arm; the 100-cell chain, where the head is close enough to matter; and the whole curve.

### What each outcome means for the paper
- **Pass:** the paper must stop saying that a deep patch holds. Depth sets how long, roughly with its square, and nothing lasts for ever. W6 becomes a scaling test.
- **Fail on G11a:** some depth really is stable, which would be surprising in a linear model and would need explaining before anything is claimed.
- **Fail on G11b or G11c:** the lifetime has some other dependence, which must be measured and stated rather than asserted.
