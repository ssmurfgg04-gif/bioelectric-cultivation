# exp467 — Codec bake-off under fidelity mortality (C3): true RS vs BP vs local vs FidelityCodec

**Status:** PRE-REGISTERED before any exp467 run. Concept C3 from
`docs/REVIEW-new-concepts.md` (Rank 3), read with C1 context. Belief-propagation
objective-factor ambiguity from `docs/REVIEW-math-fixes.md` §4 noted below.
No result in this file may be used to revise the gates after running.

**Pre-main-run amendment (before the 65-run execution; gates unchanged):**
a 1-seed code smoke test (seed 2101, not deposited, no gate evaluated)
exposed two arm-definition flaws:
(1) BP writing its own flagged estimate into flagged-wrong clusters is
anti-repair by construction (it rewrites the error that triggered the
flag; smoke median 53.0 vs none 79.2). BP arm corrected to
CultivationCodec semantics: BP drives detection/verification, writes
use snapped archive cluster means.
(2) RS at levels=16 verified only 3 of 3294 alive individual-cycles in
the smoke (analog theta drift <5 mV quantizes to a different symbol at
4 mV spacing, so healthy clusters read as symbol errors and bounded
probing always exhausts). Primary RS quantization changed to
**levels=7 — the Vmem band alphabet fidelity mortality is defined on**
(jumps are level flips = symbol errors; senescence = erasures), with
an rs4 levels=16 control arm retained. Parity sweep, budget, gates,
and verdict mapping are unchanged.
(3) RS probing bound corrected to the repo decoder's own strategy:
`ClusterRSCodec.decode` probes single errors then pairs. The initial
single-probe-only bound (my invention) refused ~75% of smoke attempts
even at levels=7 and truncated the decoder C3 specifies. RS arm now
probes singles then all live-position pairs (≤66 pair attempts for 12
data clusters; parity positions archive-side are never probed), every
`rs_erase_decode` attempt counted in ops. Gates unchanged.

## Question (C3)

exp6's "codec ≈ local" verdict was explained by its mortality model ignoring
written-value correctness. exp8 then crowned a *non-RS* codec (`FidelityCodec`:
two-read consensus verification + per-cell genomic-archive writes) under
fidelity mortality, where correctness can pay. The actual RS erasure decoder
(`ClusterRSCodec.decode` / `rs_erase_decode`, `cultivation/coding/reed_solomon.py`)
has still never run as maintenance under fidelity mortality, and Gaussian BP
(`bp_smooth`, `cultivation/coding/belief_prop.py`) has **0 direct experiments**
as a standalone maintenance read (it only runs inside `CultivationCodec`/local mode).

exp467 is the matched-budget bake-off on the only mortality model where the
answer is not predetermined:

- **local** — consensus-only maintenance, no archive (exp8 `local` arm, native).
- **bp** — BP-smoothed read (`bp_smooth` standalone) → archive verification → write.
- **rs{2,4,6}** — true RS erasure maintenance, parity sweep `n−k ∈ {2,4,6}`
  (exact mapping below), parity cliff predicted.
- **fidelity** — exp8 incumbent `FidelityCodec(mode="codec")` as-is.
- **none** — no-maintenance baseline.

Predicted RS signature: a **parity cliff** — gain ≈ 0 at low parity and a jump
once correctable burden `s + 2e ≤ n−k` (erasures s, errors e) is routinely
satisfiable. Neither BP smoothing nor local consensus can produce that shape.

## RS information contract (the confound-prone part, fixed here)

Parity is **archive-side**: stored symbols derived once from the genomic
archive `theta0`. The tissue carries the 12 physical data clusters only.
This avoids the documented negative of storing parity as tissue setpoints
(`cultivation_codec.py` header: smoothing erodes engineered parity clusters).

Exact RS construction (per run, target fixed):

- Archive cluster means `m[0..11]` = means of `theta0` over the 12 clusters
  (5 cells each). Data symbols `d = ClusterRSCodec(N, 12, levels=L).quantize(m)`
  with `N = 12 + nsym`, `k = 12` data symbols, `nsym = N−k ∈ {2,4,6}`.
  *Deviation from the C3 sketch's "n=12, k∈{6,8,10}": there the 12 physical
  clusters would have to be data+parity tissue clusters (the failed
  tissue-parity design). Here n−k takes the same values {2,4,6} with k=12
  fixed and parity archive-only, so the parity sweep is comparable and the
  tissue-parity confound is removed. Declared here, before running.*
- Codeword `cw = rs_encode(d, nsym)` (length N), digest `crc16(d)`.
  Archive retained for maintenance: **parity symbols `cw[12:]` (nsym symbols)
  + digest (1 value)**. Encode-time access to `d` happens once at setup;
  per-cycle RS archive access is parity+digest only. RS never compares a
  read against archive data symbols to find wrong clusters — that is
  exactly the incumbent's advantage being tested.
- Per cycle, per alive individual: observed codeword = quantized consensus
  read symbols at the 12 data positions + archived parity symbols.
  Erasures = data clusters that are senesced-majority (>50% senesced cells)
  **or** unreadable in both reads (dropout). Decode = `rs_erase_decode`
  (erasure-only) + CRC16(digest) verification. If that fails, bounded
  error probing as in `ClusterRSCodec.decode`: convert each live data
  cluster in turn to an erasure and retry (≤12 decodes), then bounded
  pair probes over live data positions (≤66 decodes), accept first
  CRC-valid repair. Every attempt counted in ops. If no CRC-valid repair: **refuse** — no writes for
  that individual this cycle (no silent writes, per RS design).
- Decoded symbols → values via `dequantize`, then **snapped to the fidelity
  7-level grid** (centres −70,−60,…,−10 mV) as the actuator model: writes
  place discrete Vmem band values, the same bands `FidelityCodec` writes
  (mostly exactly, since `theta0` sits on that grid). Primary RS
  quantization is levels=7 (the fidelity band alphabet; see amendment
  above); an rs4 levels=16 control arm is retained as the
  quantization-artefact check.
- RS write values are **cluster-constant** (snapped decoded centre +
  per-cluster actuation noise), as are BP-arm writes (below). FidelityCodec
  writes per-cell archive values — that granularity advantage is part of
  the incumbent *as designed* (exp13 ablation) and is bundled into the
  "beats incumbent" comparison. The clean decoder-only comparison is
  local vs bp vs rs (all cluster-constant writes); fidelity is the
  bundled incumbent reference. Declared, not hidden.

## Arm definitions (all through the same cohort harness)

Cohort: `FidelityAgingCohort`, exp8 isolated-fidelity regime imported from
`experiments/exp8_fidelity.py` (`REGIME`, `fidelity_target()`), K=150
(halved from exp8's 300 for compute; C3 risk note permits this if stated),
years=130, dt=0.25, default `jump_rate=0.005`, `f_crit=0.62`, levels=7.
Seeds: 5 fresh seeds {2101,2102,2103,2104,2105}, paired across arms
(same cohort seed per arm).

Schedule (all maintenance arms): every 5 yr from age 30 (exp8 hand schedule),
channel preset by age (`age_preset` from exp8), degraded cell multiplies the
preset by ×2.5 (`degrade` from exp8).

Common read (local/bp/fidelity/rs): two independent noisy cluster reads
(`obs_a`, `obs_b`, dropout masks) exactly as `FidelityCodec.maintain` draws
them, plus one per-cluster actuation-noise draw (0.5× read noise). Consensus
read = mean where both readable, single where one, 0-fill where none.
This makes read operations identical in *offer* across maintenance arms;
actual counts are counted in code (below).

- **none**: no maintenance.
- **local**: `FidelityCodec.maintain(mode="local")` native code path
  (BP-smoothed consensus writes into senesced cells of dead clusters,
  cluster-mean values, no archive, no refusal gate).
- **bp**: same reads/gates/write allocation as FidelityCodec codec mode,
  except detection uses `bp_smooth(consensus, A_cluster, readable,
  noise_var=meas_noise², iters=20)` standalone: a readable cluster is
  flagged wrong when `|bp_estimate − archive_cluster_mean| > 0.5·span7`
  (5 mV, same tolerance as incumbent). Refusal: incumbent's two-read
  consistency gate (<0.70) and actuation gate (actuation noise > 0.35·span7).
  Writes: snapped archive cluster means (7-grid snap) + actuation noise,
  cells in dead-or-flagged clusters, budget-capped (below). (Amended
  pre-main-run: BP drives detection only; writing the flagged BP
  estimate into flagged clusters is anti-repair — see amendment.)
  *Objective-factor note (`REVIEW-math-fixes.md` §4): `bp_smooth`'s
  docstring objective differentiates to a system with 2–4× the smoothing
  weight the code actually solves (code = coefficient-1 system, verified).
  We use the code as-is, no re-tuning. The result is bound to the code
  convention; stronger (docstring) smoothing would smear jumps further
  into neighbours and is expected to worsen BP detection, not rescue it.*
- **fidelity**: `FidelityCodec.maintain(mode="codec")` native (budget 6,
  levels 7): two-read consistency verification, archive detection of wrong
  domains, per-cell archive writes to senesced-or-verified-wrong clusters.
- **rs2 / rs4 / rs6**: RS contract above, `levels=7` (primary; see
  amendment), nsym ∈ {2,4,6}.
  Refusal: CRC/syndrome failure after bounded probing, or the common
  actuation gate. Writable clusters: erased clusters (dead or unreadable)
  and live clusters whose symbol was corrected by probing. Write cells:
  all cells in writable clusters (codec-mode rule), budget-capped.
- **rs4_lvl16**: rs4 with `levels=16` (quantization control, primary regime only).

Cells: primary = isolated-fidelity regime × {none, local, bp, fidelity,
rs2, rs4, rs6, rs4_lvl16} × 5 seeds = 40 runs. Secondary degraded cell
(channel ×2.5) × {none, local, bp, fidelity, rs4} × 5 seeds = 25 runs.
Total 65 runs at K=150; expected <10 min wall with process parallelism
(wall time reported in prose only, never in JSON).

## Budget accounting (pre-registered; counted in code, deposited as op counts)

Primary accounting = **repair operations offered equally**, exp8-style:

1. **Write budget (the equalized quantity):** BUDGET = 6 cells per alive
   individual per cycle, identical cap for every maintenance arm, allocated
   in cluster order (first 6 eligible cells), as in `FidelityCodec`.
   Parity/cluster symbols are not tissue cells and cost no writes.
2. **Read budget:** 2 cluster reads × 12 clusters per alive individual per
   cycle offered to every maintenance arm (none: 0).
3. **Reported, not equalized (secondary accounting):**
   - actual cell writes (`ops_writes`), actual reads (`ops_reads` =
     2×12×alive-individual-cycles), cycles, verified/refused individuals;
   - decoder ops: RS `rs_erase_decode` calls (`ops_rs_decode_calls`,
     every erasure/probe attempt counted), BP iterations
     (`ops_bp_iterations` = `bp_smooth` calls × iters; local mode's internal
     BP counted the same way via its delta is *not* separable — local BP
     ops reported as bp calls per cycle × 20 iters, declared);
   - stored archive symbols consulted per write cycle: fidelity =
     per-cell archive (60 values), bp = archive cluster means (12 values),
     local = 0, rs = nsym parity + 1 digest (+ within-run setup
     encode access, once). Storage is reported as an efficiency secondary;
     winning on storage alone does not pass any gate. RS storage is far
     smaller — if RS loses on lifespan at equal write budget, the storage
     saving does not rescue the founding claim (pre-declared).

Actual write counts will differ across arms (refusals, flagging). That is
part of each policy's behaviour at equal offered budget; counts are
deposited so any reader can re-normalize lifespan per 1,000 writes.

## Primary metric and gates (fixed before running)

**Primary metric:** lifespan — pooled mean across the 5 seeds of the
cohort KM median lifespan (`median_lifespan_km`); if any run's KM median
is inf (>half survive 130 yr), that arm's pooled quantity falls back to
the legacy `median_lifespan` for ratio purposes (declared fallback).
Secondary (reported, same tables): legacy median, restricted mean
lifespan to 130 yr, survival at ages 60/80/100, alive-mean fidelity at
snapshot ages 50/60, and all op counts. Ratios are vs named rivals on the
primary metric, primary regime unless stated.

- **G467a — RS pays at all:** best-parity RS (levels=7 primary, by pooled primary
  median) ≥ 1.06 × none **and** ≥ 1.03 × local.
- **G467b — RS beats the rivals:** best-parity RS ≥ 1.03 × bp **and**
  ≥ 1.03 × fidelity (pooled primary medians). Per-seed paired wins
  (RS > rival in ≥3/5 seeds) reported as supporting evidence.
- **G467c — parity cliff:** rs medians non-decreasing in parity
  (2 ≤ 4 ≤ 6, pooled) with at least one consecutive ratio ≥ 1.05 and
  rs6/rs2 ≥ 1.05.
- **G467d — degraded channel (secondary):** in the ×2.5 cell, rs4 ≥ bp
  (ratio ≥ 1.00 pooled). Reported; not required for PASS (C3's G3c analogue).

**Verdict mapping (fixed):**
- **PASS** (founding RS claim real): G467a ∧ G467b ∧ G467c.
- **PARTIAL:** G467a passes but G467b or G467c fails — RS maintenance pays
  under fidelity mortality, but BP/local/fidelity matching it, or a flat
  parity curve, makes the RS/parity framing ornamental.
- **FAIL:** G467a fails — true RS erasure maintenance does not pay even
  vs local at matched write budget, on the mortality model built for it.

Quantization qualifier (amended pre-main-run): the primary parity curve
is levels=7; rs4_lvl16 is reported as a control only. If levels=7 RS
passes G467a but rs4_lvl16 does not, that is reported as confirmation
that the levels=16 smoke failure was a quantization artefact — PASS
still requires the primary levels=7 arms; no post-hoc arm switching.

## Outputs

- `experiments/exp467_codec_bakeoff.py` (this experiment only; no edits to
  `cultivation/`, `_common.py`, or existing experiments).
- `results/exp467_codec_bakeoff.json` — per-run medians/survival/fidelity +
  op counts, pooled ratios, parity curve, gate outcomes, verdict.
  **No wall-clock/runtime/elapsed/duration keys** (op counts only).
- This file appended with a Results section after running.

## Results (65 runs, K=150, 5 seeds; wall 121 s in prose only)

Primary metric = pooled mean KM median lifespan. Offered budget identical
(cap 6 cell-writes + 2×12 cluster reads per alive individual per trigger);
actual ops counted per run in the JSON.

| arm | pooled median | per-seed range | RMST130 | surv@80 | fid@60 alive | writes (5 seeds) | verified/refused ind-cycles |
|---|---|---|---|---|---|---|---|
| none | 76.2 | 72.0–80.0 | 78.4 | 0.463 | 0.689 | 0 | — |
| local | 76.1 | 71.8–84.5 | 78.8 | 0.465 | 0.690 | 955 | — (no gate) |
| bp | 84.8 | 79.8–89.5 | 83.6 | 0.541 | 0.710 | 78,192 | 13,032 / 3,873 |
| rs2 | 107.1 | 96.2–115.0 | 95.7 | 0.704 | 0.788 | 27,271 | 8,481 / 12,072 |
| rs4 | 109.2 | 103.5–114.5 | 96.6 | 0.715 | 0.789 | 30,435 | 9,037 / 11,773 |
| rs6 | 109.3 | 103.5–114.5 | 96.5 | 0.716 | 0.789 | 30,538 | 9,055 / 11,718 |
| fidelity | **124.3** | 111.0–129.8 | 110.4 | 0.856 | 0.911 | 49,479 | 15,834 / 9,134 |
| rs4_lvl16 | 74.7 | 71.8–81.0 | 77.3 | 0.467 | 0.691 | 735 | 130 / 14,900 |

Parity curve (pooled): 107.1 → 109.2 → 109.3 (rs2→rs4 ×1.020, rs4→rs6
×1.001, rs6/rs2 ×1.021) — flat, no cliff. RS decoder cost: ~540k
`rs_erase_decode` calls per parity arm over 5 seeds vs the incumbent's
zero decode calls and BP's 4,100 batched BP iterations (20 iters/call).

Degraded channel (×2.5, pooled): none 76.2, local 76.1, bp 82.5,
rs4 80.8, fidelity 109.3. rs4 verified only 1,559 vs 14,695 refused
individual-cycles (412k decode calls): ×2.5 read noise destroys
symbol-quantized decoding long before parity capacity binds.

Gates: **G467a PASS** (best RS rs6: ×1.433 vs none, ×1.436 vs local,
5/5 paired seeds vs each). **G467b FAIL** (rs6 ×1.289 vs bp, 5/5 seeds,
but ×0.879 vs fidelity, 1/5 seeds — the incumbent beats RS by ~1.14×).
**G467c FAIL** (flat parity curve, no ≥1.05 jump, rs6/rs2 = 1.021).
**G467d FAIL** (secondary: degraded rs4/bp = 0.979). Quantization
artefact confirmed as amended: rs4_lvl16 ≈ none (×0.980) with 130
verified of 15,030 attempts.

**Verdict: PARTIAL.** True RS erasure maintenance pays under fidelity
mortality — the regime exp6 said correctness-blind mortality made
unwinnable — beating local/none by ~1.43× and BP by ~1.29× at matched
offered budget, storing only nsym parity symbols + digest per cycle.
But the founding RS *superiority/cliff* framing is not supported: the
exp8 incumbent dominates RS on lifespan, survival, and fidelity-at-age
despite (or because of) its bundled advantages (per-cell archive
writes; archive-direct wrong-domain detection with no 2e+s≤n−k refusal
constraint; analog consensus reads that tolerate the channel noise
which breaks RS symbol quantization), and parity 2→6 buys ~2%, not a
cliff — refusals are channel-noise-bound, not parity-bound. Note also
local ≈ none here (955 writes total): diffuse per-cell senescence
rarely forms >50%-senesced clusters, so the local baseline is nearly
inert in this regime and rs/none is the cleaner ratio.
