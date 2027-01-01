# Primaries, Round 10 — frozen 2027-01-01, before any run

One primary. It re-tests Round 7's P14 (`docs/PRIMARIES_ROUND7.md`, frozen 17 November 2026, run as exp481) under the equations the paper prints. Round 7's run used the legacy clamp, which applied ε twice per step, and a 24 h exposure; it found 0/20 rewritten in a 20×20 sheet and mean h 0.53 at 200 h after release, against 0.97 for the 1-D chain.

**Not blind.** The November result is known and its direction is expected. These gates are written to make the test decidable, not to discover the direction. Fresh seeds (9500–9519) are used and nothing is refitted.

## P14R — does the rewrite persist in a 2-D sheet under the published equations?

Same equations and defaults as P1R (`docs/PRIMARIES_ROUND9.md`): γ = 0.25, g = 0.20, ε = 0.04, μ = 0.015, σ = 0.30, dt = 0.1 h, `clamp_plasticity="single"`. Clamp at −20 mV with the gap-junction scale at 0.05 for 48 h, then release and restore the junctions. No amputation: this asks whether the rewritten state holds by itself, which is what "attractor" means. Cutting in 2-D would need a regrowth rule the code does not have, and is out of scope.

Geometries, each with a head fifth at −20 mV and the rest at −50 mV, and the tail quarter clamped:

| Name | Cells | Tail measured |
|---|---|---|
| chain100 | 100 in a line | 75–99 |
| chain400 | 400 in a line | 300–399 |
| sheet20 | 20 × 20 grid | rows 15–19 |

chain400 separates size from dimension: it has the same cell count as the sheet.

Arms, 20 seeds each (9500–9519): **A48** clamp 48 h; **A96** clamp 96 h (a longer exposure, to tell a slow start from leakage); **B** block only, no clamp; **C** clamp with ε = 0. Head-likeness h of the tail is read at 0, 20, 50, 100, 200 and 504 h after release. "Rewritten" means h > 0.7, as everywhere else in this repository.

### Gates
- **G10a.** chain100, A48: rewritten in ≥ 18/20 seeds at 200 h. (Replicates P1R's persistence on this protocol.)
- **G10b.** sheet20, A48: rewritten in ≥ 18/20 seeds at 200 h. **This is the claim under test.**
- **G10c.** sheet20, A96: rewritten in ≥ 18/20 seeds at 200 h. (Does a longer exposure rescue it?)
- **G10d.** Controls, both geometries: arm B and arm C give h < 0.35 in ≥ 18/20 seeds at 200 h.

**P14R passes only if all four pass.** The primary p-value is a two-sided binomial test of G10b's count against 1/2. One primary, so no multiplicity correction.

### Recorded as exploratory, not gated
chain400; a sheet whose clamped region is the bottom half rather than the tail quarter (to see whether the loss is driven by the boundary between clamped and unclamped tissue); the whole decay curve including the 504 h point; and the mean tail voltage at each time.

### What each outcome means for the paper
- **Pass:** the 2-D failure was an artefact of the double-ε clamp and the short exposure, and the paper's persistence claim stands, with the geometry stated.
- **Fail:** the rewritten state is a slowly decaying transient, not an attractor, and it decays faster as cells gain neighbours. The paper must say so in the abstract, the results and the limitations, and the title claim has to be narrowed to what a chain does.
