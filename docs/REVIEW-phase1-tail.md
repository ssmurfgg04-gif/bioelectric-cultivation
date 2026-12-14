# REVIEW — Phase-1 tail: exp401–446 `write_result` conversion + helper-signature audit

Date: 2026-12-14. Agent: fixer A (Phase-1 tail). Scope: `experiments/exp401_*.py` …
`exp446_*.py` only, plus this report. `experiments/_common.py` was **not** modified
(no helper met the lift criterion — see §1). No deposits regenerated; no git add/commit.
Continuing the exp447–463 conversion (`75da6ee`, newest-first per
`docs/REVIEW-organization.md` Phase 1).

**Result: 40 of 46 converted, 6 skipped. 0 helpers lifted this pass (`_p` was already
lifted into `_common` by the earlier pass).**

## 1. Helper-signature audit (all `experiments/*.py`, AST-based)

Method: parsed every experiment file with `ast`, collected all `def run_arm` /
`def pin_floor` / `def restore_floor` / `def _p`, grouped by exact signature
(`ast.unparse(args)`) and by AST body hash (structure + names).

| Helper | Defs (files) | Distinct signatures | Body variance | Verdict |
|---|---|---|---|---|
| `run_arm` | 20 (19 files) | **15** — `(arm: str, seed)` ×4, `(arm, medium, seeds: list[int])` ×2, `(protocol, plane, cut_f, seed)` ×2, and 12 singletons (e.g. `(deep: bool)`, `(arm, seed, budget=6)`, `(ifc, latch, drive_strength)`, 17-param variants) | 19 distinct AST bodies; the only identical pair is exp148+exp167, signature `(arm, medium, seeds)`, body calls file-local `decode()`/`outcome_key()` | **Not lifted.** No signature+body group reaches ≥3 (max pair = 2, and closure-bound to defs in each file). Signatures *and* bodies diverge per experiment, as expected — forcing a unification would invent an abstraction no three files share. |
| `pin_floor` | 17 (17 files) | 1 — `()` for all | 5 AST-body groups (×5, ×4, ×4, ×3, ×1) differing **only** in the floor constant name: `DEP163_FLOOR` (exp173/174/183/188/193), `DEP169_FLOOR` (exp177/180/185/190), `DEP160_FLOOR` (exp181/198/199/204), `DEP148_FLOOR` (exp169/178/201), `DEP166_FLOOR` (exp170). Template: `for m in PIN_MODULES: if hasattr(m, "NEURAL_SPEC_MIN"): m.NEURAL_SPEC_MIN = DEP<era>_FLOOR` | **Not lifted.** Signature identical, body template identical modulo the constant — but the body reads two caller-module globals (`PIN_MODULES`, the per-era `DEP*_FLOOR` value). A verbatim lift into `_common` would read `_common`'s globals (nonexistent) and no existing file could call it; a usable lift needs a *new* parameterized signature, which fails the identical-signature criterion. Zero defs/uses in exp401–446. |
| `restore_floor` | 17 (17 files) | 1 — `()` for all | 1 AST body ×17, byte-identical template: `for m in PIN_MODULES: … m.NEURAL_SPEC_MIN = _PIN_SAVE[m.__name__]` | **Not lifted** (same reason): identical signature+body, but bound to caller-module globals `PIN_MODULES`/`_PIN_SAVE`. Verbatim lift is impossible without changing the signature to e.g. `restore_floor(modules, saved)`. Zero defs/uses in exp401–446. |
| `_p` | 14 (14 files, exp12–exp28 era) | 1 — `(s)` for all | 1 body ×14: `print(s, flush=True)` | **Already lifted.** `_common.log(msg)` with `_p = log` alias already exists (`experiments/_common.py:73-79`). Nothing to add. Zero defs in exp401–446. |

None of the four helpers is defined anywhere in exp401–446, so there were also no
callers in my ownership range to migrate.

**Recommended future lift (not done here, needs its own pass):** parameterized
`pin_floor(modules, floor)` / `restore_floor(modules, saved)` in `_common`, then a
per-file migration of the 17 pin/restore files. That changes signatures, so it is a
design decision for the maintainer, not a verbatim lift.

**`experiments/_common.py` diff this pass: none.**

## 2. Conversions (40 files)

Every file in range was inventoried first (its actual save block read, not assumed).
All 40 convertible files share one shape — a single
`json.dump(<obj>, f, indent=1, sort_keys=True)` writing `results/expNNN_*.json`
(via a `DEPOSIT` constant whose basename equals the script stem in all 40), with
**no `default=` kwarg anywhere in range** (so no `default=str` variant to preserve;
`write_result`'s `default=float` is a strict superset — payloads were already
JSON-native since the originals would have raised otherwise, matching the exp447
precedent). Conversion per file, scripted with exact-match assertions (abort on any
mismatch; backups in `/tmp/opencode/pre-conversion-401/`):

- added `from experiments._common import write_result` after the file's existing
  imports (after `sys.path.insert(0, ROOT)`); no `sys.path` changes;
- replaced the save block with `write_result("<stem>.json", <obj>)` at the same
  indentation, preserving all following prints, `assert os.path.exists(DEPOSIT)`,
  verdict assignments, and return values. The `DEPOSIT` constant is retained
  (still used by the asserts/prints). Computation, seeds, and verdict logic untouched.

Two mechanical patterns:

- **Atomic pattern (32 files):** `os.makedirs(…)` + `tmp = DEPOSIT + ".tmp"` +
  `with open(tmp)` + dump + `os.replace(tmp, DEPOSIT)` →
  `write_result("<stem>.json", <obj>)`.
  Files: exp401–408, exp410–414, exp416–420, exp422–429, exp432–436, plus
  exp415 (same pattern minus the makedirs line — the one variant in range).
- **Direct pattern (8 files):** `with open(DEPOSIT, "w")` + dump →
  `write_result("<stem>.json", <obj>)`, same indentation.
  Files: exp430, exp431, exp439, exp440, exp441 (indent 4), exp437, exp438, exp443
  (indent 8, at the end of each file's main `else:` computation branch — conversion
  in place preserves exactly when the write fires, same as exp447's `if not quick:`).

### Deliberate semantic notes (same trade-offs as the exp447–463 pass)

- `indent=1` + `sort_keys=True` are dropped: canonical `write_result` writes
  `indent=2`, insertion-ordered. Content keys/values unchanged; byte layout of
  future deposits differs (and gains the provenance envelope).
- The tmp-file + `os.replace` atomicity is dropped in the 32 atomic-pattern files:
  `write_result` writes directly. This is the one real robustness trade-off of the
  canonical pass; flagged here rather than hidden. (Envelope keys
  `exp/script/seeds/argv/git_commit` are added on future runs only; payload keys
  win on collision, per `_common.write_result`.)
- exp425/426/429 keep their pre-existing local `import os` line (now unused by the
  save block, still harmless).

## 3. Skipped files (6) — with reasons

| File | Reason |
|---|---|
| `experiments/exp409_zone_phase_door.py` | **Multiple writes:** 2 `json.dump` blocks to the same deposit — an early-exit INSTRUMENT-VOID branch (`if verdicts["G1"] == "REFUTE":`, indent 8) and the final deposit. Converting would mean touching two branch-specific payloads; skipped per instructions rather than contorted. |
| `experiments/exp421_union_stream_reconstruction.py` | **Multiple/non-uniform writes:** 3 `json.dump` blocks — a per-arm partial deposit to a derived `_partial_<arm>.json` path inside `if arm is not None:`, the main deposit, and an assembled-verdict deposit (the last without the usual makedirs line). |
| `experiments/exp442_wound_coupled_invariant.py` | Docstring-only pre-registration stub (38 lines, no code, no write). Nothing to convert. |
| `experiments/exp444_battery_variance_corpus.py` | Docstring-only stub (34 lines, no code, no write). |
| `experiments/exp445_local_wiring_instrument.py` | Docstring-only stub (31 lines, no code, no write). |
| `experiments/exp446_dose_coverage_instrument.py` | Docstring-only stub (31 lines, no code, no write). |

No file in 401–446 uses `dump_json`, `np.save`, binary writes, or a
return-dict-without-write pattern (the four stubs above are the only no-write files,
and they contain no code at all).

## 4. Verification

- **`py_compile` + AST parse: 46/46 files OK** (all 40 converted + 6 skipped).
  One defect was caught and fixed during verification: the automated import
  insertion initially landed inside parenthesized multi-line imports in
  exp439/440/441 (SyntaxError); moved below the complete import block in those
  three files, re-verified clean.
- **Sample runs (3 of the converted files, no `--quick` flag exists in this range;
  each run <120 s):**
  - `exp415_mae_decomposition.py` — exit 0, G1–G5 PASS, verdict
    `MODEL-SIDE-DOMINANT` reproduced; written deposit carries the envelope
    (`exp`, `script`, `seeds`, `argv`, `git_commit`).
  - `exp423_decode_bias_repair.py` — exit 0, verdict `BIAS-PARTIAL` (G3 REFUTE as
    computed by the unchanged logic).
  - `exp437_d02_wetlab_test.py` — exit 0, G1–G5 PASS, verdict `SPEC-DEPOSITED`
    (exercises the indent-8 direct-pattern conversion).
- **Fin
...[truncated 1109 chars]