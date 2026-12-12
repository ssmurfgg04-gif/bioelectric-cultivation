# Status — bioelectric-cultivation (canonical, 2026-12-12)

This is the canonical current-status page. It distils the README status
banner and [CLAIMS_AUDIT.md](CLAIMS_AUDIT.md) (2026-11-16 audit), checked
against [REVIEW-claims-verification.md](REVIEW-claims-verification.md)
(2026-12-12 independent re-check). If any other doc disagrees with this
page on a verdict, this page + CLAIMS_AUDIT win.

**Repo type:** exploratory simulation toolkit + pre-registered primaries.
Not a completed result; earlier "PROJECT COMPLETE" / stage-percentage
banners are retired (see Withdrawn).

## What stands

- **Level-1 qualitative reproductions** — planarian two-head memory and
  cancer normalisation (exp1/exp2; single-run per case, structure matches
  Durant 2017 / Chernet & Levin 2015). Memory half upgraded to 20-seed
  confirmatory status by P1 below.
- **Gompertz *form* of emergent mortality — with caveat.** Form only, and
  only under exp3's lax criterion: in the adult (≥35) window the best fit
  is Weibull in 3/3 seeds (Gompertz AIC gaps +17…+32, "within 60");
  Gompertz wins the narrow 35–70 window whose construction recodes
  survivors as deaths at 70. No parameter sets the rate (below).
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
| P1 | Transient clamp rewrites target; ε=0 abolishes; monotone dose-response | **PASS** (20/20; half-effect ≈ −28.6 mV) | `exp448_p1_target_memory.py` | `results/exp448_p1_target_memory.json` |
| P2 | Sustained beats dose-matched one-shot maintenance | **PASS** (×1.087 vs ×1.044) | `exp449_p2_maintenance.py` | `results/exp449_p2_maintenance.json` |
| P3 | Engine-dominant variant: h_sys sets Gompertz β | **FAIL** (elasticity −0.16) | `exp450_p3_engine_variant.py` (+exploratory exp451) | `results/exp450_p3_engine_variant.json` |
| P3′ | Odds hazard link lets h_sys set β | **FAIL** (elasticity −0.32) | `exp452_p3prime_odds_link.py` (+exploratory exp455) | `results/exp452_p3prime_odds_link.json` |
| P4 | Aging loses information beyond noise alone | **PASS, small** (young 1.553 → full 0.482 bits; GJ decay adds **+0.083 bits** beyond noise; noise explains 92%) | `exp454_p4_information_loss.py` | `results/exp454_p4_information_loss.json` |
| P5 | P1 memory robust to ×0.5–×2 parameter changes (only ε matters) | **PASS** (400 runs; ε×0.5 → 0/10, ×0.71 → 8/10) | `exp453_p5_p1_robustness.py` | `results/exp453_p5_p1_robustness.json` |
| P6 | Memory threshold = plasticity × exposure time; collapse at ε·T ≈ 0.65 | **PASS** gates (pooled logistic εT₅₀ = 0.646; per-ε precision is looser than "0.64–0.72 at every ε") | `exp456_p6_eps_time.py` | `results/exp456_p6_eps_time.json` |
| P7 | Escape needs state + clock repair together | **PASS** (both every 10 yr → 83% alive at 300 yr; either alone ~0–7%) | `exp457_p7_escape.py` | `results/exp457_p7_escape.json` |
| P8 | Escape needs ≥75% repair every 10 yr (or 100% every 20 yr) | **PASS** on stored means (per-seed fractions not deposited) | `exp458_p8_repair_frontier.py` | `results/exp458_p8_repair_frontier.json` |
| P9 | Synergy is state × **noise** clock; junction repair irrelevant | **PASS** (state+noise 85% alive@300; state+junction 0%) | `exp459_p9_which_clock.py` | `results/exp459_p9_which_clock.json` |
| P10 | With damage→noise feedback (φ=0.9), state repair alone escapes | **FAIL** near miss (47% alive@300, 0/5 seeds escape) | `exp460_p10_noise_feedback.py` | `results/exp460_p10_noise_feedback.json` |

## Where details live

- Gates + results: [PRIMARIES.md](PRIMARIES.md) /
  [PRIMARY_RESULTS.md](PRIMARY_RESULTS.md) (and ROUNDS 2–6 siblings).
- Audit detail: [CLAIMS_AUDIT.md](CLAIMS_AUDIT.md) (A1–A20);
  independent re-check: [REVIEW-claims-verification.md](REVIEW-claims-verification.md);
  repo hygiene / reorganization plan: [REVIEW-organization.md](REVIEW-organization.md);
  directory map: [REPO_INDEX.md](REPO_INDEX.md).
- ⚠ [FALSIFICATION.md](FALSIFICATION.md), [HISTORY.md](HISTORY.md) and
  [NIGHT_LOG.md](NIGHT_LOG.md) are **unaudited historical ledgers** —
  withdrawn claims may appear there; bracketed `[AUDIT 2026-11-16: …]`
  notes mark the known instances. Do not cite them as current verdicts.
- Draft preprint: [paper/preprint.md](../paper/preprint.md) — predates
  rounds 4–6 (P7–P10 absent).
