# Copilot instructions — bioelectric-cultivation house rules

This repo runs falsification-first computational biology: a bioelectric
cell-collective model is validated against published planarian
experimental data (PlanformDB 2.5.0, in `data/planform/`). Non-negotiable
discipline when generating or editing code here:

**Canonical status docs (check these before trusting any claim status):**
`docs/STATUS.md` (current verdicts + P1–P10 scoreboard),
`docs/CLAIMS_AUDIT.md` (2026-11-16 audit), `docs/REVIEW-claims-verification.md`
and `docs/REVIEW-organization.md` (2026-12-12 reviews), and
`docs/REPO_INDEX.md` (directory/file map). `docs/FALSIFICATION.md`,
`docs/HISTORY.md` and `docs/NIGHT_LOG.md` are unaudited historical
ledgers — do not cite them as current verdicts.

## Bit-exactness discipline

- `cultivation/bioelectric/collective.py::regrow()` is the regeneration
  mechanism. New capabilities MUST be additive keyword parameters that
  are INERT at their defaults: identical RNG draw sequence, identical
  floating-point operations when the parameter is at its default.
- Before proposing any model change, run:
  `python3 scripts_dev/verify_m26_bitexact.py` — exp29's recorded
  per-seed errors must reproduce to 1e-9. Then `python3 -m tests.run_tests`.
- Never "clean up" float expressions in the step/regrow hot paths;
  `x * 1.0 + 0.0 * y` patterns are load-bearing bit-exactness guards.

## Pre-registration discipline

- Every experiment (`experiments/expNN_*.py`) writes its criteria INTO
  the docstring BEFORE the outcome query runs. Never edit a criterion
  after seeing results; re-register under a new name and record the
  change in `docs/FALSIFICATION.md` (historical ledger — see above).
- Serial execution with BLAS threads pinned:
  `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1`.
- Results go to `results/expNN_*.json`, deterministic given seeds.

## Where things live

- `docs/STATUS.md` — canonical current status (stands / withdrawn /
  narrowed + P1–P10+ scoreboard). Read this first for claim verdicts.
- `docs/REPO_INDEX.md` — full directory/file map (what each top-level
  dir is for).
- `docs/CLAIMS_AUDIT.md` — 2026-11-16 external audit (A1–A20).
- `docs/REVIEW-claims-verification.md` /
  `docs/REVIEW-organization.md` — 2026-12-12 reviews (claim re-check;
  organization/reproducibility + phased plan).
- `docs/PRIMARIES*.md` / `docs/PRIMARY_RESULTS*.md` — frozen primaries
  gates and their results.
- `docs/FALSIFICATION.md` — the historical falsification ledger
  (Level N per experiment; unaudited, predates the 2026-11-16 audit).
- `docs/NIGHT_LOG.md` — overnight research loop log (historical,
  unaudited) + next-night queue.
- `README.md` — status banner (defers to STATUS.md) + "What's here" map.
