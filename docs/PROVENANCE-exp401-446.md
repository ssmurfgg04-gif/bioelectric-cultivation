# Provenance sidecar — exp401–446 deposits

Generated 2026-12-14 from git history (first commit adding each deposit).
Companion to docs/REVIEW-phase1-tail.md (exp401–446 converted to
`experiments._common.write_result`; provenance envelope stamps on
future runs only). This sidecar exists so audits can trace every
deposit to its script + introducing commit **without regenerating**
any deposit (regeneration would break deposit fingerprints, stamp a
misleading current git_commit on old values, and invent seed values
that were never recorded — see recommendation below).

| deposit | exists | first commit | fingerprint | seed key | exp/script key |
|---|---|---|---|---|---|
| results/exp401_human_substrate.json | yes | cc37f55 2026-09-26 | no | yes | no |
| results/exp402_fidelity_eeg.json | yes | ddebd73 2026-09-26 | no | no | no |
| results/exp403_history_preconditioning.json | yes | 94bd2b6 2026-09-26 | no | yes | no |
| results/exp404_composition_combined.json | yes | 210ba36 2026-09-26 | no | yes | no |
| results/exp405_twochannel_autonomic.json | yes | cd9dcad 2026-09-26 | no | no | no |
| results/exp406_deadline_dosetiming.json | yes | 6672729 2026-09-26 | no | yes | no |
| results/exp407_invisibility_mechanism.json | yes | f9d9241 2026-09-26 | no | no | no |
| results/exp408_refinement_loop.json | yes | c5e76bb 2026-09-26 | no | no | no |
| results/exp409_zone_phase_door.json | yes | c8c960a 2026-09-26 | no | no | no |
| results/exp410_register_decomposition.json | yes | 56545bc 2026-09-27 | no | no | no |
| results/exp411_invisibility_dissolution.json | yes | a328a57 2026-09-27 | no | no | no |
| results/exp412_invisibility_human.json | yes | b514fc4 2026-09-27 | no | no | no |
| results/exp413_indexation_identity.json | yes | e7dfe3e 2026-09-27 | no | no | no |
| results/exp414_wiring_from_history.json | yes | e7dfe3e 2026-09-27 | no | no | no |
| results/exp415_mae_decomposition.json | yes | e0f325f 2026-09-27 | no | no | no |
| results/exp416_generator_wetlab_path.json | yes | 6215fd7 2026-09-27 | no | no | no |
| results/exp417_zone_phase_door2.json | yes | b1b3b0b 2026-09-27 | no | no | no |
| results/exp418_minimal_substrate.json | yes | b2a96ca 2026-09-27 | no | no | no |
| results/exp419_composition_determinant.json | yes | e7dfe3e 2026-09-27 | no | no | no |
| results/exp420_amputation_identity.json | yes | ad43501 2026-09-27 | no | no | no |
| results/exp421_union_stream_reconstruction.json | NO | - | - | - | - |
| results/exp422_refresh_below_gstar.json | yes | f1b0025 2026-09-27 | no | no | no |
| results/exp423_decode_bias_repair.json | yes | 5bd831a 2026-09-27 | no | no | no |
| results/exp424_protective_motif_n4.json | yes | be87e43 2026-09-27 | no | no | no |
| results/exp425_register_channel_split.json | NO | - | - | - | - |
| results/exp426_long_chain_stream.json | NO | - | - | - | - |
| results/exp427_protection_motif_census.json | yes | 5b5e4c0 2026-09-27 | no | no | no |
| results/exp428_two_key_bias.json | yes | 8b73367 2026-09-27 | no | no | no |
| results/exp429_wound_geometry_door.json | yes | 82e19cd 2026-09-27 | no | no | no |
| results/exp430_residual_grain.json | NO | - | - | - | - |
| results/exp431_triangle_independent.json | NO | - | - | - | - |
| results/exp432_read_face_decomposition.json | NO | - | - | - | - |
| results/exp433_recipe_on_connectome.json | NO | - | - | - | - |
| results/exp434_amputation_tightened.json | NO | - | - | - | - |
| results/exp435_commit_stream_content.json | NO | - | - | - | - |
| results/exp436_structural_residual.json | NO | - | - | - | - |
| results/exp437_d02_wetlab_test.json | NO | - | - | - | - |
| results/exp438_toolbox_extension.json | NO | - | - | - | - |
| results/exp439_conjunction_floor.json | NO | - | - | - | - |
| results/exp440_conjunction_forward.json | NO | - | - | - | - |
| results/exp441_composition_determinant.json | NO | - | - | - | - |
| results/exp442_wound_coupled_invariant.json | NO | - | - | - | - |
| results/exp443_substrate_calibrated_falsifier.json | NO | - | - | - | - |
| results/exp444_battery_variance_corpus.json | NO | - | - | - | - |
| results/exp445_local_wiring_instrument.json | NO | - | - | - | - |
| results/exp446_dose_coverage_instrument.json | NO | - | - | - | - |
| **total** | **26/46** | | | | |

## Recommendation: do NOT regenerate exp401–446 deposits for provenance

1. **Deposit integrity:** none of these 46 deposits carries a
   `deposit_fingerprint` (0/46 above), so there is no fingerprint to break
   in this range specifically — but in-place edits still destroy the
   deposits' status as untouched historical artifacts, and the corpus-wide
   D1 fingerprint discipline (exp288+) depends on deposits never being
   edited after the fact. Provenance belongs in this sidecar, not in-place.
2. **Misleading provenance:** `write_result` stamps *current* git_commit/argv.
   Stamping 2026-12-14 HEAD onto historical values misattributes them.
3. **Unknown seeds:** original seed banks were not all recorded in deposits;
   a regenerated envelope would fabricate `seeds` provenance.
4. **Cost/risk:** 40 experiments include human-substrate grids (exp401+) with
   runtime and data dependencies; values may drift with numpy/scipy versions,
   silently changing historical deposits. Only 26/46 stem-named deposits
   exist at all (others were never deposited under the script stem), and
   only 4/46 carry any seed key — regeneration cannot recover provenance
   that was never recorded.

Instead: traceability is provided by (a) this sidecar (deposit -> script ->
introducing commit), (b) `experiments._common.write_result` envelopes on all
future runs (exp447+ already, exp401–446 from their next run). Regenerate a deposit only
when its experiment is scientifically re-run, and then as a new deposit
version with its fingerprint computed by the experiment itself.
