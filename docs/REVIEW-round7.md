# Round 7 review (agent D) — three pre-registered decisive tests

Gates were frozen in `docs/ROUND7_PREREG.md` before any run; verdicts
below are computed by the scripts from those gates, not chosen after
the fact. All runs used the design in the prereg (no seed/K reductions,
no dropped cells; runtimes 43 s / 12 s / 215 s). No existing file was
edited; prototypes are in-script (exp463 subclass, exp461
`SemanticsCohort` reuse).

| Exp | Claim tested | Verdict | Headline numbers |
|---|---|---|---|
| exp461 (C1/GU-B) | death = RS decode failure | **FAIL** | 0/3 non-degenerate cells pass; median ΔAUC vs senesced fraction −0.096, vs −fidelity −0.244 |
| exp462 | ε·T threshold = ln 2 vs 0.646 | **INCONCLUSIVE** (CI excludes both) | ε·T₅₀ = 0.605, 95% CI [0.592, 0.618]; displacement at fit = 45.4% |
| exp463 | k-of-N flips Gompertz elasticity sign | **FAIL** | elasticity(k=1) = −0.039; all k=2…6 also negative (−0.081…−0.139, entry-35 fit); base-hazard reference −0.113 replicates exp447's −0.099 |

A clean FAIL is a successful round: all three claims are now sharper
than they were, two of them dead in their stated form.

---

## exp461 — senescence-as-syndrome (GU-B): FAIL, decisively

**Gate (prereg):** binary frontier-failure AUC ≥ both baselines + 0.05
in a majority of non-degenerate (k × snapshot-age) cells, levels=16.

**Result:** 0/3 non-degenerate cells pass; 9/12 cells are degenerate
because frontier failure is already near-ubiquitous at age 40
(failure rate 0.95–1.00). In the surviving cells (k=6) AUC(fail) =
0.51–0.52 against AUC(senesced fraction) = 0.59–0.62 and
AUC(−fidelity) = 0.75–0.77. Every secondary tells the same story:

- Continuous frontier excess `2e+s−(n−k)`: AUC 0.65–0.69, still well
  below fidelity (0.75–0.77) at every age.
- Levels=8 (coarser quantization, the C1 confound mitigation): binary
  failure comes closer (k=6, age 40: 0.629) but never beats fidelity,
  and the continuous excess (0.68–0.71) still loses to it.
- Spearman vs remaining lifespan: decode success ρ = 0.02–0.07;
  fidelity ρ = 0.48–0.53 (the exp8 clock, replicated).
- True-codec arm (RS-engineered target, `rs_erase_decode` + CRC, k=8):
  decode failure rate = 1.000 at every snapshot age, AUC = 0.50.
  Live clusters are essentially never all symbol-correct at 16 levels.

**Why it fails (mechanism):** the error count e saturates the frontier
long before death. Median e at first failure is 6 of 12 live clusters
already at the age-40 snapshot: ordinary drift/noise at 4 mV
quantization makes most clusters "wrong-symbol", so `2e+s > n−k` is
true for ~everyone ~always and carries no mortality signal. Mortality
in this cohort tracks the 7-level per-cell fidelity clock (ρ≈0.5),
not an RS frontier.

**S3 secondary (broadcast halves correctable burden): not supported,
and the test is saturated.** Mean s at first failure: stasis 0.039 vs
broadcast 0.041 clusters (ratio 1.06); mean e: 6.13 vs 6.12; AUCs of
the two arms agree within ~0.01 in every cell. Because failure already
fires at the first snapshot for 88% of individuals via e alone, there
is no burden frontier left for broadcast to halve. (The prereg's
median-ratio readout was 0/0 — both medians are 0 — so the means are
the honest readout; the JSON records both.)

**Meaning for GU-B:** "death is decode failure" is dead in its sharp
frontier form for this cohort. It does not merely lose by a little; the
frontier variable is saturated by sub-quantum drift that the biology
(7-level fidelity mortality) ignores. GU-B would need the decoder's
alphabet to match the mortality alphabet (7 levels, per-cell not
cluster-mean) — at which point it stops being an RS claim.

**Confounds:** quantization mismatch (declared in prereg; levels=8
secondary also fails vs fidelity); 10-yr snapshot coarseness; binary
AUC ceiling (continuous-excess secondary removes this excuse and still
fails); engineered-arm erasure-only decode (no error probing) — but the
frontier primary already embodies the probing bound.

**Follow-up if GU-B is revisited:** define e at the *mortality's own*
quantization (7 levels, fraction of cells per cluster wrong, not
cluster-mean symbol) and test whether a burden like `2e+s` at *that*
alphabet beats fidelity; expect it to collapse into fidelity itself,
which would close GU-B by identity rather than by failure. Do not
re-run the 16-level version.

## exp462 — ε·T fine grid: INCONCLUSIVE by the gate; both constants excluded

**Gate (prereg):** PASS(ln2) iff 95% CI of ε·T₅₀ includes 0.693 and
excludes 0.646; PASS(0.646) iff reverse; else INCONCLUSIVE.

**Result:** ε·T₅₀ = **0.605**, 95% bootstrap CI **[0.592, 0.618]**
(logistic on log ε·T, slope 16.0; raw-scale fit 0.607, same). The CI
excludes ln 2 by a wide margin and also excludes 0.646. Verdict per
gate: **INCONCLUSIVE** — more precisely, both candidate constants are
rejected by this protocol's data, and the true protocol threshold sits
below both. Cell success fractions rise smoothly 2/20 (0.55) → 8/20
(0.57) → 10/20 (0.61) → 14/20 (0.65) → 18/20 (0.69) → 20/20 (0.75+);
there is no ambiguity in the fit, only in what constant (if any) it
means.

**What this does to the ln 2 story:** the half-displacement identity
is dead *as an exact constant for this protocol*. At the fitted
threshold θ has displaced 1−e^{−0.605} = **45.4%** toward the clamp —
near, but measurably not, the 48% of the coarse-grid fit and not the
50% midpoint. The deposited 0.646 was indeed a grid-resolution
artefact (the accidental-discovery note suspected exactly this): on
the coarse grid the two ε·T=0.64 cells split 5/10 and 3/10 and dragged
the logistic fit up; on the fine grid those ε·T values succeed
13–14/20. What survives intact is the P6 product law itself (ε×T
collapse, now located at 0.605 ± 0.013 in this protocol) — the
dimensionless threshold is real, its value is protocol-bound.

**Gamma-invariance (secondary):** ε·T₅₀ by gamma: 0.25 → 0.601,
1.0 → 0.627, 4.0 → 0.627 (CIs [0.549,0.624], [0.534,0.665],
[0.534,0.665]; spread 0.026). No strong gamma dependence — the
constant is roughly gamma-invariant across a 16× gamma range, with
γ=1 and γ=4 indistinguishable (tracking saturates). Reciprocity
secondary: ε=0.02 tracks the main curve (0.58 @0.62, 0.92 @0.693);
ε=0.08 sits above it (0.92 @0.62) — short, intense exposures write
slightly easier than pure ε·T predicts. Small effect, 12 seeds/cell.

**Confounds:** the clamp is leaky (junctions at 0.05 during exposure,
mu_theta laplacian on), so θ's true displacement during the clamp is
not exactly 1−e^{−εT}; post-release readout (amputation rounds) adds
its own dynamics between write and measurement. Both push the
*effective* threshold off ln 2 without contradicting a half-displacement
mechanism in the idealised ODE.

**Follow-up (the decisive one):** log θ(t) during the clamp and
measure actual displacement at write/no-write boundary per seed;
repeat with junction block → 0 (perfect clamp). If ε·T₅₀ → ln 2 as
leak → 0, ln 2 is the ideal-ODE constant and 0.605 is the leak-shifted
value — a clean, publishable resolution either way. Also worth one
gamma=0.0625 arm (below the tested range, where tracking should break
invariance if it is going to).

## exp463 — k-of-N Gompertz cure: FAIL; anti-law strengthened

**Gate (prereg):** PASS iff elasticity(k=1) < 0 and some k≥2 has
elasticity > 0 with lifespan still decreasing in h_sys.

**Result:** elasticity(k=1) = **−0.039 < 0** ✓, but **no k flips**:
entry-35 elasticities k=2…6 = −0.081, −0.099, −0.116, −0.123, −0.139 —
monotonically *more* negative with k. The untruncated (entry=0) fit
agrees and is more negative still (−0.125 → −0.183), so this is not
the [35,100] window artefact. Per-seed elasticities are negative in
18/18 (k, seed) combinations. Median lifespan decreases with h_sys at
every k ✓ (e.g. k=6: 68.8 → 61.8 yr from ×0.5 to ×2). The harness is
validated by its reference arm: unmodified base cohort gives
elasticity −0.113, replicating exp447's −0.099 with fresh seeds.

**What reliability accumulation *did* do:** it raised β's level at
fixed h_sys (at ×0.5 h_sys: β 0.059 (k=1) → 0.069 (k=6)) — k-of-N
makes the hazard more Gompertz-shaped, as reliability theory says —
but it did not change the sign of dβ/dh_sys. Speeding the engine
still flattens the fitted hazard.

**Meaning for the anti-law:** the accidental-discovery prediction —
"elasticity flips sign past a critical k*" — is falsified for this
prototype class. The reason is visible in the design: h_sys acts
*systemically* (global senesced burden feeds every cell), so
subsystem failure times stay strongly coupled — death remains
onset-dominated no matter how many subsystems must fail, because all
subsystems fail together when the shared burden crosses. A sum of
waiting times only Gompertzifies if the waits are (near-)independent;
here they are not. The anti-law therefore survives in a stronger
form: not just single-onset contagion, but *coupled* accumulation
also cannot raise β with engine speed.

**Confounds:** deterministic threshold death (by design — pure
reliability); 50% subsystem-failure threshold is a chosen constant;
subsystems share the systemic h_sys coupling (the likely mechanism of
failure, above); h_sys also competes with the error-driven
senescence term (h0·exp(excess/soft)) which exp447 showed dominates
senescence at defaults — h_sys is a weak lever on the whole cascade
(median lifespan moves only ~45→… in relative terms, 61→57 yr at k=1
across a 4× h_sys range). No cell had degenerate fits (all levels ≥4
finite betas; no heavy censoring).

**Follow-up (the version that could still work):** decouple the
subsystems — make h_sys act *locally per subsystem* (each subsystem's
inflammaging driven by its own burden, global burden term removed),
so failure times are near-independent sums. The preregistered
prediction to test then: elasticity flips positive. A cheaper analytic
companion: simulate pure independent Erlang subsystem clocks with
rate ∝ h_sys and confirm the entry-35 fit returns positive elasticity
there — if it doesn't, the window artefact eats the cure even in the
ideal case and the anti-law is about fitting, not dynamics.

---

## Cross-cutting

- **GU-B:** dead in frontier form (exp461). Fidelity is the clock;
  RS syndromes at mismatched quantization are noise about it.
- **ln 2 law:** dead as an exact protocol constant (exp462 CI
  [0.592, 0.618] excludes 0.693); alive as an approximate
  half-displacement picture (45%) pending the leak→0 test. The
  deposited 0.646 should be retired in favour of 0.605 ± 0.013
  (this protocol, fine grid, fresh seeds).
- **Gompertz anti-law:** strengthened (exp463). Four prior variants
  plus coupled k-of-N all give negative elasticity; β's level is
  movable by architecture (k raises it) but its h_sys-slope is not,
  in anything tried so far. The remaining live cure is *independent*
  subsystem accumulation (GU-C-adjacent mechanisms that set their own
  time constant remain the other open route; not tested this round).
- **Method note:** all three verdicts were computable from the frozen
  gates with no discretionary calls; the one prereg readout that
  degenerated (exp461 S3 median ratio, 0/0) is reported via its means
  in the JSON rather than silently repaired.
