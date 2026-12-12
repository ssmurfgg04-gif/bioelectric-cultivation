# REVIEW — Organization & reproducibility hygiene (2026-12-12, read-only audit)

Scope: structure, duplication, dead code, result traceability, dependency/test/CI
hygiene, and a phased reorganization **plan**. Nothing was moved, renamed, or
edited by this audit except this file and `docs/REPO_INDEX.md` (both new).
Evidence base: 1,109 tracked files at HEAD `2026-11-17`; import/reference greps
over all `.py/.md/.yml`; file-hash and size census. Companion index:
[REPO_INDEX.md](REPO_INDEX.md).

## Top problems (ranked by pain ÷ benefit)

| # | Problem | Pain | Fix cost |
|---|---|---|---|
| 1 | **Results policy is self-contradictory.** `.gitignore` ignores `results/` (except a `.gitkeep` that does not exist), `*.zip`, `*.ckpt` — yet 440 results (55 MB), 2 ZIPs, 4 `.ckpt`, and 28 `research/search_tmp_s2/` files are tracked. New results are silently ignored unless force-added; CI's stage2-nightly then fights the ignore by auto-committing 2 named JSONs. | High — newcomers cannot tell what is a deposit vs junk; `git status` lies. | Low (one policy decision + `git rm --cached` list) |
| 2 | **No single canonical status doc.** Truth is split across the README banner (2026-11-16, de facto canonical), `CLAIMS_AUDIT.md`, 12 primaries files (PRIMARIES + PRIMARY_RESULTS, rounds 1–6), the 4,143-line/845 KB `FALSIFICATION.md` ledger, `HISTORY.md`, `NIGHT_LOG.md`, `RESEARCH_MAP.md` — while retired banners (`PROJECT_COMPLETE.md` "101% PASSED" era, `SYNTHESIS_FINAL.md`, `CODE_REVIEW_FINAL.md`) still sit in `docs/` titled FINAL/COMPLETE, and `.github/copilot-instructions.md` still points at README "M-number milestone sections" and a `zai-runner-wiring` branch workflow that no longer match the README. | High — a reader cannot tell current claims from superseded ones without tribal knowledge. | Low (one `docs/STATUS.md` + archive banners) |
| 3 | **Experiments are one coupled organism.** 285 of 367 `exp*.py` import another experiment module (`experiments/INDEX.md` admits scripts "stay in place because many import one another"). Shared helpers (`run_arm` ×17 files, `pin_floor`/`restore_floor` ×16, `_p` ×14) are copy-pasted per experiment instead of living in the library; `experiments/viz.py` already provides `dump_json/setup` but only 27 files use it, while 345 files hand-roll `sys.path.insert` and ~352 hand-roll `json.dump`. | High — any "cleanup" risks breaking the exploratory record; bugs propagate by copy-paste. | Medium (extract to one `_common`, grandfather old imports) |
| 4 | **Test harness silently skips 5 of 11 test files.** `tests/run_tests.py` wires only units/fidelity/d3/survival/vmem (+ falsification under `--full`). `test_deposits_and_safety`, `test_exp23_alloc`, `test_exp24_potentiate`, `test_exp26_equilibrium`, `test_gene_layer` are never run by CI — and 3 of those have no `main()` (pytest-style `def test_*` only), but CI never invokes pytest and `pyproject.toml` has no pytest config. They are dead in practice. | Medium-high — false confidence from a green CI that runs a subset. | Low (wire all 11 into the harness) |
| 5 | **Result↔script traceability is name-based and leaky.** Only 326/440 results match an experiment stem exactly; 114 do not (41 shard files, 3 `.smoke.json`, 5 `_exp*_replay_*`, 2 pilots, 7 bare `expNNN.json`, batch ZIPs). 41 experiment scripts have no exact-stem result (some intentional — sweeps/shards — some not). `results/exp107_geometry_probe.json` has **no script anywhere** (orphaned deposit; mentions survive only in HISTORY/FALSIFICATION/exp108). Inside the JSONs, provenance is thin: of 408 top-level result JSONs, only 15 carry a `seed` key, 3 a `script` key, 2 a `commit` key. 55/440 result basenames are referenced nowhere outside `results/`. | Medium-high — "which script+seed made this number?" is often unanswerable. | Medium (manifest + provenance envelope for new runs) |
| 6 | **Broken/orphaned one-off code with hardcoded paths.** `scripts/dispatch_batch.py` crashes (`urllib.request` never imported) and extracts a token from the git remote URL. 11 files hardcode `/home/z/my-project/…` (scripts ×3 incl. the figure generator, tools/ai_scientist ×3, experiments ×4, scripts_dev ×1) and fail on any other machine. 13 `scripts_dev/` probes and 4 `scripts/` files have zero references. `cultivation/inverse/mlp.py` is referenced by nothing except its own re-export in `inverse/__init__.py`. `experiments/scaffold_chinese_targets.py` is an explicitly-not-runnable stub living in the runnable namespace. | Medium | Low |
| 7 | **CI environment ≠ claimed bit-exact environment.** `requirements-lock.txt` pins exact versions (numpy 2.5.3, pandas 3.0.5, tested on Python 3.13) and warns bit-exactness needs the pinned env — but every workflow installs loose `requirements.txt` on Python 3.12. `pandas` is declared in all three dependency files yet imported by **zero** files; sklearn by 1, networkx by 2. | Medium | Low |
| 8 | **Naming/numbering drift.** Gaps: 30 (script missing; continuation in `scripts_dev/exp30_continuation.py`), 107 (result without script), 164, and the never-assigned block 308–400 (93 numbers). Duplicate numbers: exp8 (`exp8_fidelity` + `exp8_sweep`), exp53/53b/53c. Bare duplicates: `results/exp248.json` is byte-identical to `exp248_conflict_grid.json` (same for exp249). Stem drift: script `exp118_corpus_full_mine.py` → result `exp118_corpus_full.json`. | Low-medium | Low (registry doc; do **not** renumber) |

### Biggest quick win

**Decide the results policy and make `.gitignore` tell the truth (Problem 1), and
wire the 5 skipped tests into `run_tests` (Problem 4).** Both are afternoon-sized,
zero-risk changes that remove the two most misleading signals in the repo
("is this file tracked?" and "CI green = tested?"). Details in Phase 0 below.

## Findings in detail

### What each top-level directory is for (see REPO_INDEX for the full map)

- `cultivation/` (36 files) — the library. Heavily used core: `bioelectric/collective.py`
  (185 dotted inbound refs), `compiler/anatomy.py` (106), `substrate/graph.py` (132).
  Long tail: `coding/*` (1–2 refs each, but re-exported via `coding/__init__.py`),
  `information/phi.py`, `neural/*`, `inverse/ga.py` (1 ref), `inverse/mlp.py` (**0**).
  Package-init style is inconsistent: `coding/bioelectric/inverse/neural/information`
  re-export symbols; `cognitive/compiler/substrate/validation/__init__.py` are 0-byte.
- `experiments/` (374) — 367 numbered scripts + `INDEX.md` (covers only exp447–460
  primaries/diagnostics + foundational exp1–6; everything else is one paragraph)
  + helpers `aggregate.py`, `aggregate_fidelity.py` (CI-only, 0 importers),
  `viz.py` (27 importers), `planform_mining.py` (20 importers), `scaffold_*` (stub).
- `results/` (440) — 415 JSON, 23 PNG (3.3 MB), 2 ZIP (7.9 MB); flat (409 top-level)
  plus `figures/` (22) and `batches/` (9: b10-deep-carriage, b10-union, b11b).
- `research/` (107, 20 MB) — literature intake. `research/data/` alone is 18.8 MB
  (rosettastone `.txt.gz` 11 MB, fincher annotation 3.5 MB, smed AHRD `.tsv` 2.7 MB,
  plus connectome/gene-mining JSONs). Dated notes `2026-09-20_*` ×6 and `NIGHT_*`
  research/synthesis/verification sets overlap thematically with `docs/HISTORY.md`
  and `docs/NIGHT_LOG.md`. `research/search_tmp_s2/` (28 files) is tracked despite
  the `.gitignore` pattern `research/search_tmp*/`.
- `docs/` (36) — status/audit/ledger layer; see Problem 2. `docs/figures/` holds
  4 publication PNGs (fig91/92/97/100) generated by the hardcoded-path
  `scripts/fig_batch2.py`.
- `scripts/` (10) vs `scripts_dev/` (53) vs `tools/` (7) — three overlapping "ops"
  buckets with no stated rule:
  - `scripts/` = batch *operations*: `dispatch_batch.py` (broken, above),
    `merge_b16_fleets.py` + `matrix_b16_*.json` + `matrix_b10*.json` (fleet matrices
    consumed via the broken dispatcher), `exp211/215_*.mjs` (Node W5 source sweeps
    paired with `experiments/exp211/215_*.py`; sweep2↔sweep3 similarity 0.55,
    py-pair similarity 0.50 — near-duplicate families, not identical),
    `fig_batch2.py`, `probe_exp288.py` (both hardcode `/home/z/…`).
  - `scripts_dev/` = personal dev scratch: 13 zero-reference probes/debug scripts,
    `exp*_state.json` + 4 `.ckpt` checkpoints (tracked despite `*.ckpt` in
    `.gitignore`), `sweep_artifacts/` (24 cell JSONs + aggregate), and exactly one
    load-bearing file: `verify_m26_bitexact.py` (named in copilot instructions).
  - `tools/` = `codegraph.py` (used by CI) + `ai_scientist/` toolkit (5 files,
    3 hardcoding `/home/z/…`); paired historically with
    `research/ai_scientist_trial/` (446 KB `aider_chat.txt` transcript).
- `helix-analysis/` (12) — **not fully orphaned, but mostly a snapshot of another
  repo.** `STRUCTURE.md` describes the sibling `helix-codec` repo (434 TS files —
  not in this repo); `ADAPTATION.md` maps it onto `cultivation/coding/`; `b1–b5_*.json`
  are its benchmark outputs with zero inbound references. One file is live payload:
  `helix-stress.yml` copies `stress_harness.ts` into a fresh helix-codec clone.
  `stress-escalating.ts` is a **byte-identical duplicate** of `stress_harness.ts`
  (the CI step renames on copy, which explains the duplicate's existence).
- `human/` (2) — **not orphaned**: `substrate.py` is imported by 12 experiments
  (exp401–433 family), is listed in `pyproject.toml` packages, and has a charter
  (`docs/HUMAN_EXTENSION.md`) and tracked data (`data/human_*.npy`). It is simply
  **absent from the README "What's here" map** (README also omits `scripts/`,
  `scripts_dev/`, `tools/`, `research/`, `data/`, `helix-analysis/`, `tests/`).
- `data/` (3) — tracked inputs (human FC/parcellation `.npy`, PlanformDB `.edb`).
  `data/physionet/` is gitignored and absent, yet `human/__init__.py` describes it
  as REAL DATA — a fresh clone cannot reproduce any physionet-dependent path.
- `paper/` (1) — draft preprint; duplicates the P1 claim narrative also carried by
  README + PRIMARY_RESULTS (acceptable, but it is a third telling to keep in sync).

### Reproducibility hygiene

- Dependencies: `pyproject.toml` dependencies == `requirements.txt` (same 6 loose
  pins). `requirements-lock.txt` pins exact versions under different majors
  (numpy 2.5 vs `>=1.26`, pandas 3.0.5 vs `>=2.0`) — so "install the lock" and
  "install requirements" give materially different envs, and **CI uses the loose
  one** (Problem 7). `pandas`: 0 importers. Suggested: drop pandas or document the
  one-off need; move sklearn/networkx to an `[project.optional-dependencies]`
  `analysis` extra if deemed non-core (they are used by `mutual_info.py`, `phi.py`,
  `ctrnn.py` — library modules, so keep-or-extra is a maintainer call).
- Canonical commands: README's `pip install -r requirements-lock.txt && python3 -m
  tests.run_tests` + `python3 -m experiments.exp448_…` is clear and *is* the one
  canonical path — good. But `tests.run_tests` without `--full` runs a subset
  (Problem 4), and there is no `pytest` entry point despite `test_*.py` filenames.
- CI (`.github/workflows/`, 6 files): only `ci.yml` runs on push/PR, and it does
  run tests (unit job `run_tests`, then a falsification job `run_tests --full` —
  which re-runs the unit subset; wasteful but harmless). It also writes
  `results/codegraph.json` into the gitignored-yet-tracked `results/`.
  `experiments.yml`, `fidelity-sweep.yml`, `sharded-sweep.yml`, `helix-stress.yml`
  are manual-dispatch only; `stage2-nightly.yml` (nightly + on-push) re-runs
  exp32/exp33 and **auto-commits regenerated results to main** — the only workflow
  that treats `results/` as tracked truth, contradicting `.gitignore`.
- `.gitignore` also ignores `scripts/exp401_W_smoke.npy` (single-file entry for a
  file that does not exist in the tree) — evidence of ad-hoc ignore accretion.

### docs/research sprawl verdict

There *is* a de facto canonical status (README banner, 2026-11-16: stands /
withdrawn / narrowed / post-hoc, plus per-round P-verdicts), but it lives in the
README, not in `docs/`. The rounds-1–6 primaries/results pairs (12 files) are
individually fine as frozen records — the problem is discoverability and the
un-archived FINAL/COMPLETE-era docs that contradict the banner's "earlier status
banners are retired" note (the files were never actually retired/archived).
`docs/FALSIFICATION.md` (845 KB, L1–L293+) is the ledger of record and is imported
by 11 other docs — keep it, but it should be framed as ledger, not status.

## Phased reorganization PLAN (for human approval — do not execute blindly)

**Hard constraints:** do not renumber experiments (285 inter-imports, ledger
L-numbers in docstrings, workflow matrices and FALSIFICATION refs all key on
`expNNN`); do not move any `experiments/exp*.py` without a same-named shim
(they are invoked as `python -m experiments.expNNN_…` by workflows and matrices);
do not untrack `results/` wholesale (the primaries/foundational deposits *are*
the claim evidence).

### Phase 0 — truth-telling quick wins (no moves, ~half a day)

1. **Results policy decision.** Recommended: *tracked curated deposits, untracked
   regenerable bulk.* Edit `.gitignore` to:
   ```
   results/*.smoke.json
   results/_*_replay_*.json
   results/*_pilot.json
   results/batches/**/*.zip
   results/codegraph.*
   research/search_tmp*/
   scripts_dev/*_state.json
   scripts_dev/*.ckpt
   scripts_dev/sweep_artifacts/
   research/ai_scientist_trial/aider_chat.txt
   ```
   and **remove** the blanket `results/` + `!results/.gitkeep` lines (or add the
   `.gitkeep` and mean it) and the stale `scripts/exp401_W_smoke.npy` line.
   Then `git rm --cached` the newly-ignored tracked files (keep working copies).
2. **Wire the tests.** Add the 5 missing modules to `tests/run_tests.py`
   (give `main()` wrappers to `test_deposits_and_safety`, `test_exp26_equilibrium`,
   `test_gene_layer`), and add `[tool.pytest.ini_options] testpaths=["tests"]` to
   `pyproject.toml` so `pytest` also works for newcomers. CI: single
   `run_tests --full` job (drop the duplicate unit-only pass).
3. **Pin CI to the lock** (`pip install -r requirements-lock.txt`, Python 3.13 to
   match the lock header — or re-pin the lock to 3.12; pick one and say so in
   `requirements-lock.txt`). Decide pandas: remove from all three dep files or
   add the notebook/script that needs it.
4. **`docs/STATUS.md`** (new, ~1 page): current banner distilled from README +
   scoreboard table P1–P10 → verdict → results file → script, linking
   CLAIMS_AUDIT/PRIMARIES/FALSIFICATION. README "What's here" gains the missing
   dirs (`human/`, `data/`, `research/`, `scripts*`, `tools/`, `helix-analysis/`).
   Refresh `.github/copilot-instructions.md` (drop M-number/branch references;
   point at STATUS + REPO_INDEX).
5. **Fix or retire `scripts/dispatch_batch.py`:** add `import urllib.request`;
   replace remote-URL token scraping with `os.environ["GITHUB_TOKEN"]` /
   `gh auth token` (per repo credential policy). If unused, delete in Phase 2.

### Phase 1 — extract the shared experiment boilerplate (back-compat first)

1. Grow `experiments/viz.py` into `experiments/_common.py`: `dump_json` (existing),
   plus a provenance-enveloping writer
   `write_result(stem, obj, seeds=…)` that stamps
   `{exp, script, seeds, argv, git_commit (best-effort), created_by}` into every
   new result JSON; `SEEDS` conventions; and the premium-family helpers
   (`run_arm`, `pin_floor`, `restore_floor`, `_p`) lifted verbatim from their
   highest-traffic definition site. Keep `experiments/viz.py` as a shim:
   `from ._common import *` (its 27 importers keep working).
2. Convert code **incrementally, newest-first** (exp447–460, then 401–446):
   replace per-file `sys.path.insert` + hand-rolled dump with `_common` imports.
   Do not mass-edit exp1–306; grandfather their inter-experiment imports.
   Rule for new work: no new `from experiments.expNNN import …` — import from
   `cultivation/` or `experiments._common` instead.
3. Fix the four hardcoded-ROOT experiments (`exp129`, `exp211`, `exp215`,
   `scaffold_chinese_targets`) and `scripts/fig_batch2.py` to repo-relative
   paths (`Path(__file__).resolve().parents[1]`), as `verify_m26_bitexact.py`
   already does correctly.

### Phase 2 — moves & archive (exact paths; each row independently approvable)

| Old | New | Notes |
|---|---|---|
| `helix-analysis/stress_harness.ts` | `tools/helix_stress/stress_harness.ts` | Update the `cp` line in `.github/workflows/helix-stress.yml` in the same commit. |
| `helix-analysis/stress-escalating.ts` | *(delete)* | Byte-identical duplicate of the harness; CI creates this name in the target repo. |
| `helix-analysis/{STRUCTURE,ADAPTATION,STRESS_REPORT}.md`, `b1–b5_*.json`, `diag-constraints.ts`, `stress_local.json` | `research/helix_codec_snapshot/` | Snapshot of a sibling repo; keep together, label as external snapshot with date + upstream commit if known. |
| `scripts/exp211_w5_sources_sweep2.mjs`, `scripts/exp215_w5_sources_sweep3.mjs`, `scripts/matrix_b10a.json`, `matrix_b10b.json`, `matrix_b16_*.json` | `experiments/w5_sweeps/` | Co-locate Node sweeps + fleet matrices with their exp211/215/241/242 Python drivers. |
| `scripts/{fig_batch2,probe_exp288,merge_b16_fleets}.py` | `archive/oneoffs_2026/` (after Phase-1.3 path fix if kept) | Zero references; `merge_b16_fleets` also scrapes tokens from remotes. |
| `scripts/dispatch_batch.py` | `tools/dispatch_batch.py` *(fixed)* or delete | Only if Phase 0.5 chooses "fix". Update any matrix-dispatch docs. |
| `scripts_dev/debug_*.py`, `calib_hproc.py`, `ceiling_probe.py`, `timing_probe.py`, `test_ifc_fix.py` (13 files) | `archive/scripts_dev_probes_2026/` | Zero-reference one-offs. Keep names; archive dir is the tombstone. |
| `scripts_dev/exp*_state.json`, `exp*.ckpt` (4), `sweep_artifacts/` | *(untrack; gitignore — Phase 0.1)* | Regenerable checkpoints/cells. Document regen command in `scripts_dev/README` (new, 5 lines). |
| `scripts_dev/verify_m26_bitexact.py`, `golden_exp23/24_prereg.py`, `exp30_continuation.py`, `build_smesg_bridge.py`, `search_rewrite_protocols.py`, `fetch_sweep.py`, `make_tower_figure.py` | stay in `scripts_dev/` | Load-bearing or referenced; `exp30_continuation.py` is the missing exp30's home — note it in the number registry. |
| `tools/ai_scientist/*.py` (3 hardcoded) | stay, path-fixed (Phase 1.3 pattern) | Toolkit is intentional; brokenness is only the `/home/z/` roots. |
| `experiments/scaffold_chinese_targets.py` | `experiments/_scaffold_chinese_targets.py` | Leading underscore = not a runnable/discoverable experiment; update its docstring pointer. |
| `cultivation/inverse/mlp.py` | stay, deprecate | Remove `MLP` from `inverse/__init__.py` re-exports + deprecation docstring (grep confirms only `mlp.py` + `__init__` mention `MLP`). Do not delete the module in the same release. |
| `results/exp248.json`, `results/exp249.json` | *(delete — untrack)* | Byte-identical duplicates of `exp248_conflict_grid.json` / `exp249_gene_range_repair.json`. Grep for bare-name loaders first; `_common` loader should fall back to suffixed name during transition. |
| `results/exp251.json` … `exp255.json` (bare) | `results/exp251_population_theta_term.json` … (match script stems) | Rename via `git mv`; update loaders in the same commit (grep `exp25[1-5].json`). This also fixes 5 of the 41 stem mismatches. |
| `results/*.smoke.json` (3), `results/_exp*_replay_*.json` (5), `results/exp118_corpus_full_pilot.json` | `results/archive/regenerable/` or untrack per Phase 0.1 | Smoke/replay/pilot outputs; keep regen commands in `results/archive/README`. |
| `results/batches/b10-deep-carriage/*.zip` (7.9 MB) | untrack → GitHub Release/Zenodo | `.gitignore` already intends `*.zip` external. Keep the extracted JSONs tracked. |
| `research/search_tmp_s2/` (28 files) | untrack (gitignore already matches) | Search-session scratch; archive as one zip externally if wanted. |
| `research/data/gene_mapping/rosettastone_2020.txt.gz`, `research/data/fincher/fincher_annotation.txt`, `research/data/psca/gene_mining/smed_AHRD_2020.tsv` | externalize (Release/Zenodo) + `research/data/FETCH.md` | 17.3 MB of the repo's non-results weight. Only if maintainers confirm no *runtime* path needs them in-clone (bridge builder reads external planosphere sources + curated JSONs). Human/Planform `.npy/.edb` in `data/` stay tracked. |
| `docs/{PRIMARIES,PRIMARY_RESULTS}{,_ROUND2..6}.md` (12 files) | `docs/primaries/` (same filenames) | Pure `git mv`; update links from README/STATUS/INDEX in same commit. Frozen-record contents untouched. |
| `docs/{PROJECT_COMPLETE,SYNTHESIS_FINAL,CODE_REVIEW_FINAL}.md` | `docs/archive/` + banner line "Superseded — see docs/STATUS.md & CLAIMS_AUDIT.md (2026-11-16)" | Retires the FINAL/COMPLETE-era claims the README already disowns. |
| `cultivation/{cognitive,compiler,substrate,validation}/__init__.py` | add one-line docstring each (or re-export like siblings) | Consistency only; no behaviour change. Optional. |

### Phase 3 — traceability manifest (new tooling, no moves)

1. `tools/manifest.py` (new): scans `results/*.json` (+ shards/smoke), emits
   `results/MANIFEST.json` mapping each result → best-effort script (stem match,
   then inter-import graph), seed keys present, and "orphan" flags
   (exp107-style). CI job fails if a *primary* (exp448–460) result is missing
   or the manifest is stale. This converts §3's greps into a permanent check.
2. Adopt the Phase-1 provenance envelope for all *new* results; backfill is
   explicitly out of scope (frozen deposits stay frozen).

### Phase 4 — number registry

`docs/EXP_NUMBER_REGISTRY.md` (new): record 30 = continuation-only
(`scripts_dev/exp30_continuation.py`), 107 = result-only (script lost; see
HISTORY/FALSIFICATION mentions), 164 = unassigned, 308–400 = reserved/unassigned
block, 8_sweep and 53b/53c as sanctioned suffix conventions. Prevents future
"is exp107 deleted?" archaeology.

## Verification checklist (run after each phase)

```bash
python3 -m tests.run_tests --full
python3 scripts_dev/verify_m26_bitexact.py
python3 -m experiments.exp448_p1_target_memory   # P1 spot-reproduction
git status --porcelain                            # only intended paths
grep -rn "helix-analysis/stress_harness" .github/ # Phase 2 path updates landed
```

## Decisions needed from the maintainer

1. Results policy: tracked-curated (recommended above) vs fully-ignored with
   Zenodo/Releases deposits (the `.gitignore` comments hint this was once intended).
2. Externalize the three large `research/data/` corpora (Phase 2) — yes/no.
3. Archive in-repo (`archive/…`) vs tag-and-delete for one-off scripts.
4. CI Python: re-pin lock to 3.12 or move CI to 3.13.

*Generated from grep/hash/size evidence on 2026-12-12; counts will drift as the
tree changes — regenerate REPO_INDEX.md alongside any Phase-2 commit.*
