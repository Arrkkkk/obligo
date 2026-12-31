# Batch 8 baseline pass: results

Pre-registration: `apps/brain/evals/recordings/batch08/PREREGISTRATION.md` (token `B8-BASELINE-20261231`). Cassettes and ledger were committed at `91e9b06`; CI run 53017329081 (§5).

## 1. Pass status: COMPLETE

The pre-registration §8 defines a complete pass as all 18 runs recorded with no halt. This pass meets that definition.

| counter | value |
|---|---|
| recorded | 18 |
| skipped | 0 |
| failed | 0 |
| halted | no |
| calls (ledger `pass_calls_used`) | 38 / 54 |
| TPM measured from headers | 8000 |
| sleep | 1695 s |
| teardown removed | `compile_quarantine` 24, `agent_runs` 38, `segments` 6, `sources` 2, `parties` 4, `users` 2, `organizations` 2 |

- **Ledger:** `_spend_baseline.json`, pass `batch08-baseline`, `pass_cap` 54, 1 invocation.
- **Cassette root:** `apps/brain/evals/cassettes/batch08_baseline/`.
  - 6 segment folders × `run1`-`run3` = 18 files.
  - All 18 verify at `openai/gpt-oss-120b`, prompt `v3` and v0.68 against each item's segment sha256.
- **Gold root** `apps/brain/evals/cassettes/gold`: unchanged.

## 2. Calls

| segment | run1 | run2 | run3 | total |
|---|---|---|---|---|
| `C03-097` | 2 | 2 | 2 | 6 |
| `C03-196` | 2 | 2 | 2 | 6 |
| `C14-056` | 2 | 3 | 2 | 7 |
| `C14-122` | 2 | 2 | 2 | 6 |
| `C14-132` | 2 | 2 | 2 | 6 |
| `C14-149` | 3 | 2 | 2 | 7 |
| **total** | | | | **38** |

- 16 runs took 2 calls and 2 runs took 3.
- That is 38 / 18 = **2.11 calls per run**, inside the pre-registered expectation of 37 to 41 calls (cap 54).

## 3. Figures

Scored by replay with `run(model_id="openai/gpt-oss-120b", only_batches={"batch08"}, cassette_root=apps/brain/evals/cassettes/batch08_baseline)`.

- **Population:** 10 items over 6 segments; 10 scoreable; cassette-unscoreable 0.
- **All-items (the out-of-sample figure): 0 / 10.**
- **In force: 0 / 2** (`C03-08`, `C14-17`).
- **Per-run tallies over 30 item-runs:** `PARTIAL` 6, `MISSED` 24.
- **Reporting rule:** all 10 items are the out-of-sample figure, with the in-force 2 beside it, and both denominators are stated. This result is not pooled with the 35 in-force items.
- **Published figures unchanged:**
  - `run_published()`: in force 11/35, all-items 15/70, cassette-unscoreable 9, gold 79 items over 48 segments.
  - Default `run()`: 11/35, 15/70, cassette-unscoreable 19, gold 89 over 54.

## 4. Modal outcome per item (3 runs each)

Every modal outcome is stable across its 3 runs.

| item | segment | in force | modal outcome |
|---|---|---|---|
| `C03-05` | `C03-097` | no | `PARTIAL` |
| `C03-06` | `C03-196` | no | `MISSED` |
| `C03-07` | `C03-196` | no | `MISSED` |
| `C03-08` | `C03-196` | yes | `MISSED` |
| `C14-13` | `C14-122` | no | `PARTIAL` |
| `C14-14` | `C14-056` | no | `MISSED` |
| `C14-15` | `C14-056` | no | `MISSED` |
| `C14-16` | `C14-132` | no | `MISSED` |
| `C14-17` | `C14-149` | yes | `MISSED` |
| `C14-18` | `C14-149` | no | `MISSED` |

## 5. Freeze and fix status

- **No fix has been applied** (ruling R2): no classifier, repair, grammar, spec or gold change.
- Batch 8 is frozen at the hash pins of `b309152` (20 files), plus these 18 cassettes and the ledger at `91e9b06`.
- `tests/evals/test_recording_batch08.py::test_every_segment_stamp_matches_and_baseline_root_is_unrecorded` now expects exactly the 18 recorded files.
- CI run 53017329081 at `91e9b06`: see `docs/TECH_DEBT.md`.

## 6. Open (nothing decided)

- The after-fix pass needs its own pre-registration, ledger, cap, token and cassette root.
- Whether to hash-pin the 18 baseline cassettes.
- The wording of two halt messages in `run_recording.py` (lines 317 and 393), which still say "resume only on explicit reviewer approval". The approval section and `guard_no_resume` supersede it.
