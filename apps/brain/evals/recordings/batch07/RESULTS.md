# Recording pass for the 13 never-recorded segments: results

Pre-registered in `PREREGISTRATION.md` (this directory, committed in `17a1014`,
before any live call). That document is the authority on scope, caps and
reading rules and is not restated here, so this file cannot drift from it.
Authoritative ledger: `_spend.json`. Pass cap **92** (ruling C1, 2026-12-08: no
raise; any raise is decided after session 2's report).

---

## 2026-12-08 — session 1 (stamp v0.68)

### Run

| | |
|---|---|
| segments | `C04-055`, `C04-063`, `C14-040`, `C14-080` |
| runs | **12/12** (3 per segment), 0 skipped, 0 failed, no halt, nothing isolated |
| recording calls | **31 of the effective cap 32** (sub-cap 32; pass cap 92) |
| calls per run | `C04-055` 2/2/2; `C04-063` 3/3/3; `C14-040` 3/2/2; `C14-080` 3/3/3 |
| catalogue check | `GET /openai/v1/models`, zero tokens: 11 models, `openai/gpt-oss-120b` present |
| TPM | 8,000, measured from response headers |
| truncation | none: every response HTTP 200, max `completion_tokens` 2712, none at 3072 (F40's ceiling) |
| cassettes | 12, each `guideline_version` v0.68, `prompt_version` v3, `model_id` `openai/gpt-oss-120b` |
| ledger | reconciled: `_spend.json` 31 == the sum of responses across the 12 cassettes (the method was first checked on a known answer, the 2026-10-09 session 1: 29 == 29) |
| pass spend | **31/92** |

### Figures (real `run_scoring.run()` on replayed cassettes, as measured)

| | before | after session 1 |
|---|---|---|
| criterion 2, in force | 6/18 | **6/22 = 27.3%** |
| all items (NOT the criterion) | 9/33 | **9/40 = 22.5%** |
| cassette-unscoreable | 46/79 | **39/79** |

The denominators moved exactly as the pre-registration's mechanics imply for
session 1's 7 items (§7: 4 of its listed in-force items, `C04-20`, `C14-10`,
`C14-11`, `C14-12`, are on these segments). **No numerator moved:** none of the
7 items was `FULLY_CORRECT` on any run. Neither figure is a criterion-2 verdict.

### The 7 items

| item | segment | outcome, runs 1/2/3 | failed clauses | known gaps |
|---|---|---|---|---|
| `C04-17` | `C04-055` | PARTIAL ×3 | action, conditions (every run) | `action_not_in_taxonomy` |
| `C04-18` | `C04-063` | MISSED ×3 | none | `mutual_obligation` |
| `C04-19` | `C04-063` | PARTIAL ×3 | run 1 temporal; runs 2-3 object_class, temporal | `mutual_obligation` |
| `C04-20` | `C04-063` | PARTIAL ×3 | object_class (every run) | none |
| `C14-10` | `C14-040` | MISSED ×3 | none | none |
| `C14-11` | `C14-080` | MISSED ×3 | none | none |
| `C14-12` | `C14-080` | MISSED ×3 | none | none |

No item is unstable across its three runs.

### Quarantines and rejections

Every quarantine is `UNMAPPABLE_TEMPORAL`, on 3 of 3 runs, and each covers the
whole candidate at an item's gold span:

- `C04-063` `[47:815]` (`C04-18`'s span), `temporal_raw` "promptly";
- `C14-040` `[0:284]` (`C14-10`'s span), `temporal_raw` "for the Quarter immediately following …";
- `C14-080` `[23:321]` (`C14-11`'s span), `temporal_raw` "for the Warranty Period".

`C04-055` had none. No rejected candidate. `C14-12` (gold `[705:749]`) is
`MISSED` because no typechecked candidate reached IoU 0.5.

### Hazard readings, against the pre-registration's own words

- **`C14-11`.** Pre-registered (§6): *"`C14-11` `MISSED` with an empty
  failed-clause list and an `UNMAPPABLE_TEMPORAL` quarantine at the segment is
  that class. It is not news."* Observed: exactly that, on 3 of 3 runs. It is
  the pre-registered class.
- **Documents with prior quarantines** (§6: *"C04: 11 candidates; C14: 1; E03:
  4"*). The pre-registration states this at document level only. Observed: the
  C04 and C14 segments above, as listed.

### Facts the pre-registration did not name (FACT, NOT RULING)

- `C04-18` and `C14-10` have the same shape as the by-design-zero class:
  `MISSED`, empty failed-clause list, whole candidate quarantined
  `UNMAPPABLE_TEMPORAL`, on 3 of 3 runs. The pre-registration named this shape
  only for `C14-11`.
- The sizing screen did not flag `C14-10` because its period phrase ("for the
  Quarter immediately following …") did not match the screen's pattern. The
  pre-registration records `C14-10` as validated "not flagged".
- No reinterpretation is made here, the pre-registration is not edited, and
  no numerator is forecast.

### Calls per run

Observed: 31 calls / 12 runs = **2.58 calls per run**, against **2.0**
planned (the plan's mean before this session). The remaining 27 runs
(sessions 2-5: 15 + 3 + 6 + 3) have **61** calls left under the pass cap
(92 − 31):

- at 2.0 per run: 27 × 2.0 = **54** calls, within 61 (7 to spare);
- at 2.58 per run: 27 × 31/12 = **69.75** calls, about **8.75 over** 61. At that
  rate 61 calls cover about 23.6 runs.

This is arithmetic on one session's mean, not a forecast.
