# Status — bioelectric-cultivation (canonical, 2027-01-01)

This is the canonical current-status page. It distils the README status
banner and [CLAIMS_AUDIT.md](CLAIMS_AUDIT.md) (2026-11-16 audit), checked
against [REVIEW-claims-verification.md](REVIEW-claims-verification.md)
(2026-12-12 independent re-check). If any other doc disagrees with this
page on a verdict, this page + CLAIMS_AUDIT win.

Updated 2027-01-01 after a recheck of the preprint: see CLAIMS_AUDIT A21–A30 and
[PRIMARY_RESULTS_ROUND9.md](PRIMARY_RESULTS_ROUND9.md).

**Repo type:** exploratory simulation toolkit + pre-registered primaries.
Not a completed result; earlier "PROJECT COMPLETE" / stage-percentage
banners are retired (see Withdrawn).

## What stands

- **Level-1 qualitative reproductions** — planarian two-head memory and
  cancer normalisation (exp1/exp2; single-run per case, structure matches
  Durant 2017 / Chernet & Levin 2015). Memory half upgraded to 20-seed
  confirmatory status by P1 below.
- **Memory by exposure (P1R, P5R, P6R).** In the model, a clamp writes a lasting
  change once ε × exposure time is large enough, provided regrown cells copy the
  stored target. The target need not be slow. This **disagrees with experiment**
  on gap-junction block alone (model 0/20, worms 25%).
- **Nothing holds a pattern; depth sets how long (P14R, P14S, rounds 10 and 11).**
  A rewritten patch decays in about 8 × depth² hours: 90 h at 5 cells, 719 h at
  10, 5,081 h at 25. That is what the equations give, since θ diffuses with
  D = εg/γ + μ = 0.047 cells² per hour. A patch covering most of the tissue does
  not decay only because the uniform state is then depolarised, and the
  untreated head-to-tail gradient washes out as well (half-life 800 h in a
  20 × 20 sheet). Every result here is about a transient.
- **RS/GF(256) codec layer** — modules + unit tests pass where runnable
  (full suite needs scipy/sklearn in the environment).

## Withdrawn (do not cite)

| Claim | Why | Replacement |
|---|---|---|
| β ≈ 0.090/yr, "the empirical human range" (A2) | Original fit ignored left truncation; figure not reproducible from any deposit | Corrected β = **0.054 ± 0.002**/yr (exp447); below the human range (~0.07–0.10) |
| β is set by the inflammaging engine h_sys (A3) | exp3 C2=False; exp447 elasticity for h_sys = **−0.099** (INERT); no parameter passes the \|e\|≥0.5 bar | No controlling parameter found |
| Cross-species Spearman ρ = 1.00 as evidence (A4) | `SPECIES_PRESETS` are monotone in lifespan by construction, so ρ = 1 is forced; stored exp4 p = 1.4e-24 is bogus (exact n=5 floor 1/120 ≈ 0.0083) | — |
| Stage percentages / "PROJECT COMPLETE" / "101% PASSED" (A7) | No definition of the percentages exists anywhere | This page |
| Aged MI = 0.83 bits (exp5 framing) | Matches no deposit: exp5 stores **0.44 bits** at age 1.0 (0.4426; `results/exp5_information.json`) | P4 numbers below |
| Gompertz *form* of mortality (A1, A25) | Weibull best in 16/20 cohorts, Gompertz within 2 AIC in 1/20 | No form claim |
| Sustained beats the same dose once (A11, A21) | Dose was not matched: 28 applications, not 13 | At matched allowance one early clearance wins, ×1.049 against ×1.010 |
| Target correction extends lifespan (A27) | The gain came from clearing senesced cells | Target correction alone: ×0.9996 (0.9989–1.0004) |
| A **slow** target is necessary and sufficient (A23) | 20/20 with a target 4× faster than V; 0/20 without the copying rule | A *plastic* target plus inheritance at regrowth |
| Memory threshold at ε/γ ≈ 0.12 (A24) | 10/10 from ε/γ = 0.02 to 1.28 | ε·T₅₀ = 1.24 at pass mark h > 0.7 |
| Capped hazard explains the P3 failure (A26) | P3′ removed the cap and failed too | Cause open; random onset is the exploratory lead |

## Narrowed / post-hoc

- **Human extension (A5, narrowed):** the substrate is HCP group-average
  **functional** connectivity (BOLD correlations, Schaefer-400,
  top-6 sparsified; `human/substrate.py`), not a structural connectome.
  Results show qualitative behaviour is robust to graph topology — not
  human transfer. "Outcome B" language in HUMAN_EXTENSION.md is
  superseded by its scope-correction banner.
- **exp443 substrate-calibrated falsifier (A6, POST-HOC/tautological):**
  kill window = achieved − band, tested against achieved, with G3
  hard-coded PASS — it cannot fail. Its results deposit is absent from
  the repo. The original exp437 gate (bar 9.42) said **DEAD** for d-02.
- **P4 information loss (narrowed):** real but small and mostly noise
  (see table).

## Pre-registered primaries P1–P10+ (gates frozen in PRIMARIES*.md)

| # | Claim | Verdict | Script | Results file |
|---|---|---|---|---|
| P1 | Transient clamp rewrites target; ε=0 abolishes; monotone dose-response | **PASS**, superseded by P1R (double-ε clamp) | `exp448_p1_target_memory.py` | `results/exp448_p1_target_memory.json` |
| P2 | Sustained beats dose-matched one-shot maintenance | **WITHDRAWN** by P2R: the dose was not matched | `exp449_p2_maintenance.py` | `results/exp449_p2_maintenance.json` |
| P3 | Engine-dominant variant: h_sys sets Gompertz β | **FAIL** (elasticity −0.16) | `exp450_p3_engine_variant.py` (+exploratory exp451) | `results/exp450_p3_engine_variant.json` |
| P3′ | Odds hazard link lets h_sys set β | **FAIL** (elasticity −0.32) | `exp452_p3prime_odds_link.py` (+exploratory exp455) | `results/exp452_p3prime_odds_link.json` |
| P4 | Aging loses information beyond noise alone | **PASS, small** (young 1.553 → full 0.482 bits; GJ decay adds **+0.083 bits** beyond noise; noise explains 92%) | `exp454_p4_information_loss.py` | `results/exp454_p4_information_loss.json` |
| P5 | P1 memory robust to ×0.5–×2 parameter changes (only ε matters) | **PASS**, superseded by P5R | `exp453_p5_p1_robustness.py` | `results/exp453_p5_p1_robustness.json` |
| P6 | Memory threshold = plasticity × exposure time; collapse at ε·T ≈ 0.65 | **PASS**, value superseded by P6R: 1.24 at h > 0.7 under the published equations | `exp456_p6_eps_time.py` | `results/exp456_p6_eps_time.json` |
| P7 | Escape needs state + clock repair together | **PASS** (both every 10 yr → 83% alive at 300 yr; either alone ~0–7%) | `exp457_p7_escape.py` | `results/exp457_p7_escape.json` |
| P8 | Escape needs ≥75% repair every 10 yr (or 100% every 20 yr) | **PASS** on stored means (per-seed fractions not deposited) | `exp458_p8_repair_frontier.py` | `results/exp458_p8_repair_frontier.json` |
| P9 | Synergy is state × **noise** clock; junction repair irrelevant | **PASS** (state+noise 85% alive@300; state+junction 0%) | `exp459_p9_which_clock.py` | `results/exp459_p9_which_clock.json` |
| P10 | With damage→noise feedback (φ=0.9), state repair alone escapes | **FAIL** near miss (47% alive@300, 0/5 seeds escape) | `exp460_p10_noise_feedback.py` | `results/exp460_p10_noise_feedback.json` |

## Round 11 (gates in PRIMARIES_ROUND11.md)

| # | Claim | Verdict | Results file |
|---|---|---|---|
| P14S | Every patch decays, with a lifetime going as depth² | **FAIL as frozen**; the square law holds (exponent 2.14, 7–8 × depth² hours), the gates compared geometries at matched depth and should not have | `results/exp485_p14s_patch_lifetime.json` |

Exploratory beside it: a patch covering most of the tissue does not decay (`results/exp486_exploratory_patch_fraction.json`), and the untreated pattern washes out too (`results/exp487_exploratory_untreated_washout.json`). Details in [PRIMARY_RESULTS_ROUND11.md](PRIMARY_RESULTS_ROUND11.md).

## Round 10 (gates in PRIMARIES_ROUND10.md)

| # | Claim | Verdict | Results file |
|---|---|---|---|
| P14R | The rewrite persists in a 2-D sheet under the published equations | **FAIL**: sheet 0/20 at 200 h, chain 20/20 | `results/exp482_p14r_dimension.json` |

Exploratory beside it: the cause is the depth of the rewritten patch, not θ diffusion and not the dimension (`results/exp483_exploratory_leak_mechanism.json`, `results/exp484_exploratory_depth.json`). Details in [PRIMARY_RESULTS_ROUND10.md](PRIMARY_RESULTS_ROUND10.md).

## Round 7, merged from its branch on 2027-01-01 (gates in PRIMARIES_ROUND7.md)

| # | Claim | Verdict | Results file |
|---|---|---|---|
| R7-P11 | Element failure rate sets the Gompertz rate | **FAIL** as frozen (elasticity 0.99, but Weibull-shaped) | `results/exp479_r7p11_rate_by_mechanism.json` |
| R7-P12 | Interior optimal repair interval under harm | **FAIL** as frozen (optimum beyond the grid) | `results/exp480_r7p12_costly_repair.json` |
| R7-P13 | Reliability model fits human median and β, and predicts the plateau | **FAIL** (0/150 sets) | `results/exp477_r7p13_human_plateau.json` |
| R7-P13′ | Frailty repair of the above | **FAIL** (shape right, level ~4× low) | `results/exp478_r7p13prime_frailty.json` |
| R7-P14 | Memory persists in 2-D | **FAIL** (superseded reading, see A36) | `results/exp481_r7p14_2d_memory.json` |

Renames on merge: [ROUND7_MERGE_MAP.md](ROUND7_MERGE_MAP.md).

## Round 9 corrections (gates in PRIMARIES_ROUND9.md)

| # | Claim | Verdict | Results file |
|---|---|---|---|
| P1R | Memory under the published equations | **PASS**: 48 h 20/20, 24 h 0/20, block only 0/20 | `results/exp468_p1r_published_equations.json` |
| P2R | Sustained beats dose-matched one-shot | **FAIL, reversed**: −0.040 (−0.044 to −0.035) | `results/exp469_p2r_matched_dose.json` |
| P5R | Threshold follows ε, not ε/γ | **PASS** | `results/exp470_p5r_threshold_control.json` |
| P6R | Threshold follows ε·T | **PASS**: 1.24 (1.20–1.27) at h > 0.7 | `results/exp471_p6r_eps_time.json` |
| P11 | Mortality is Gompertz-shaped | **FAIL**: 1/20 | `results/exp472_p11_mortality_form.json` |

## Where details live

- Gates + results: [PRIMARIES.md](PRIMARIES.md) /
  [PRIMARY_RESULTS.md](PRIMARY_RESULTS.md) (and ROUNDS 2–6 and 9 siblings).
- Audit detail: [CLAIMS_AUDIT.md](CLAIMS_AUDIT.md) (A1–A37);
  independent re-check: [REVIEW-claims-verification.md](REVIEW-claims-verification.md);
  repo hygiene / reorganization plan: [REVIEW-organization.md](REVIEW-organization.md);
  directory map: [REPO_INDEX.md](REPO_INDEX.md).
- ⚠ [FALSIFICATION.md](FALSIFICATION.md), [HISTORY.md](HISTORY.md) and
  [NIGHT_LOG.md](NIGHT_LOG.md) are **unaudited historical ledgers** —
  withdrawn claims may appear there; bracketed `[AUDIT 2026-11-16: …]`
  notes mark the known instances. Do not cite them as current verdicts.
- Draft preprint: [paper/preprint.md](../paper/preprint.md), with a PDF beside
  it — rewritten 2027-01-01 on Round 9 and Round 10 figures, and about the
  **tissue model only**. The ageing-cohort results were taken out of it (A31);
  they stay in this repository. P7–P10 are left out on purpose.
