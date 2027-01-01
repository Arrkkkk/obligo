# Batch 8 after-fix pass: results

Scored once on 2027-01-01 at `1ecab07` (data commit `2e203ed`) with `run(only_batches={"batch08"}, cassette_root=apps/brain/evals/cassettes/batch08_after, unmapped_temporal_policy="flag", model_id="openai/gpt-oss-120b")`. This is a separate line under the root's own name, `batch08_after`. It is never pooled with the baseline line or with the published criterion-2 figures.

## Figures (pre-registration §6: both denominators)

| line | all-items fully correct | in force fully correct | cassette-unscoreable |
|---|---|---|---|
| `batch08_after` (policy `"flag"`) | 1/10 | 1/2 | 0 |
| `batch08_baseline` (given by the reviewer, not pooled) | 0/10 | 0/2 | — |

## Per-item outcomes (modal over 3 runs; the worst outcome is taken when there is no unique mode)

| item | in force | runs 1/2/3 | modal | failed clauses |
|---|---|---|---|---|
| `C03-05` | no | PARTIAL / PARTIAL / PARTIAL | PARTIAL | object_class, conditions |
| `C03-06` | no | PARTIAL / MISSED / FULLY_CORRECT | MISSED | object_class, conditions |
| `C03-07` | no | PARTIAL / MISSED / PARTIAL | PARTIAL | object_class, temporal, conditions, underspecified |
| `C03-08` | yes | FULLY_CORRECT / MISSED / FULLY_CORRECT | FULLY_CORRECT | — |
| `C14-13` | no | PARTIAL / PARTIAL / PARTIAL | PARTIAL | action, obligee, conditions, underspecified |
| `C14-14` | no | PARTIAL / PARTIAL / PARTIAL | PARTIAL | object_class, temporal, underspecified |
| `C14-15` | no | PARTIAL / PARTIAL / PARTIAL | PARTIAL | action, obligee, object_class, underspecified |
| `C14-16` | no | PARTIAL / PARTIAL / PARTIAL | PARTIAL | temporal, underspecified |
| `C14-17` | yes | MISSED / FULLY_CORRECT / PARTIAL | MISSED | obligee, underspecified |
| `C14-18` | no | FULLY_CORRECT / MISSED / PARTIAL | MISSED | object_class |

- **Items failing each clause** (count of items whose failed-clause list names it; non-summable): object_class 6, underspecified 6, conditions 4, temporal 3, obligee 3, action 2. modality, obligor: 0.
- **MISSED runs by kind:** NOT_EXTRACTED 3 (`C03-06`, `C03-07`, `C03-08`, all on run 2); BELOW_IOU_THRESHOLD 2 (`C14-17` run 1, `C14-18` run 2).

## Pipeline counts

- Predictions carrying `unmapped_temporal_raw`: 20 (run 1: 6, run 2: 5, run 3: 9). Items carrying a vague temporal: 3.
- Over the 18 runs: 37 typechecked, 1 quarantined, 5 rejected at grounding; compiled over grounded 37/38. This is not criterion 1b.
- Quarantine by cause: `REPAIR_MADE_NO_PROGRESS` / `PARSE_ERROR` 1.
- Unaligned (UNEXPECTED) predicted candidates: 12.
- Calls: 34 over 18 runs = 1.889 per run (ledger `_spend_after.json`, pass cap 54). The recorder reported 1 `compile_quarantine` row removed at teardown.

## Verification

- 18 cassettes over 6 segments, all replayed. No cassette was stale: `segment_sha256`, model, prompt and guideline all verified on every run.
- 30 item-runs were counted, 0 skipped on guideline stamp. Guideline stamp scored: v0.68.

## Caveats

- **Sampling:** every after-fix cassette is a fresh model sample. The difference from the baseline mixes the code effect of `"flag"` with sampling variation, and this pass cannot separate the two.
- n is small: 10 items, 2 in force.
- The published figures did not move: `run_published()` gives in force 11/35, all-items 15/70, cassette-unscoreable 9, over 79 items and 48 segments, before and after this scoring.
