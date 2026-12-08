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

---

## 2026-12-08 — session 2 (stamp v0.62)

Authorized by ruling S4 (session 2 only; sub-cap 39; effective cap
`min(39 - 0, 92 - 31) = 39`). Plan-only dry run before the launch: 15 runs,
calls 15/31/45 (min/mean/max, drawing on all gold cassettes including session
1's), effective cap 39, spent so far 31.

### Run

| | |
|---|---|
| segments | `C02-047`, `C04-051`, `C04-072`, `E01-042`, `E03-057` |
| runs | **15/15** (3 per segment), 0 skipped, 0 failed, no halt, nothing isolated |
| recording calls | **31 of the effective cap 39** |
| calls per run | `C02-047` 2/2/2; `C04-051` 2/2/2; `C04-072` 2/3/3; `E01-042` 2/1/2; `E03-057` 2/2/2 |
| catalogue check | 11 models, `openai/gpt-oss-120b` present |
| TPM | 8,000, measured from response headers |
| responses | all HTTP 200 |
| cassettes | 15, each v0.62 / v3 / `openai/gpt-oss-120b` |
| ledger | `_spend.json` session 2 = 31 == the sum of responses across the 15 cassettes |
| pass spend | **62/92** |

**Completion-token ceiling reached (fact).** Four responses ended with
`finish_reason` `length` at `completion_tokens` 3072, the provider default F40
names: `C04-051` run 2, `E01-042` run 2 (its only call) and run 3, and
`E03-057` run 3. Each of those runs still completed and was written, so no
segment ended with fewer than 3 runs and §4's short-run path was not taken. No
request setting was changed and nothing was retried.

### Figures (real `run_scoring.run()` on replayed cassettes, as measured)

| | after session 1 | after session 2 |
|---|---|---|
| criterion 2, in force | 6/22 | **8/25 = 32.0%** |
| all items (NOT the criterion) | 9/40 | **11/49 = 22.4%** |
| cassette-unscoreable | 39/79 | **30/79** |

**Denominator movement against the pre-registration.** §7 does not give a
per-session table; applied to session 2's 9 items, its mechanics give +9
scoreable (39/79 → 30/79), all-items +9 (40 → 49), and in force +3 (22 → 25)
for the three listed in-force items on these segments (`C02-05`, `E01-03`,
`E03-02`). Observed: exactly that. **Both numerators moved by +2**: `C02-05`
(`FULLY_CORRECT` 3/3) and `E03-02` (modal `FULLY_CORRECT`, runs FC/FC/PARTIAL;
its `shared_subject_split` is `ANNOTATION_CONVENTION`, which stays in force).
Neither figure is a criterion-2 verdict.

### The 9 items

| item | segment | outcome, runs 1/2/3 | failed clauses | known gaps |
|---|---|---|---|---|
| `C02-05` | `C02-047` | FULLY_CORRECT ×3 | none | none |
| `C02-06` | `C02-047` | MISSED ×3 | none | `redacted_value`, `mutual_obligation` |
| `C02-07` | `C02-047` | MISSED ×3 | none | `action_not_in_taxonomy`, `relative_trigger_preposition`, `temporal_composition` |
| `C04-07` | `C04-051` | MISSED ×3 | none | `compound_action` |
| `C04-08` | `C04-072` | MISSED ×3 | none | `redacted_value`, `temporal_composition` |
| `E01-02` | `E01-042` | PARTIAL ×3 | object_class, conditions (every run) | `mutual_obligation` |
| `E01-03` | `E01-042` | PARTIAL / MISSED / PARTIAL (unstable) | runs 1, 3: obligee, conditions | none |
| `E03-02` | `E03-057` | FC / FC / PARTIAL (unstable) | run 3: object_class | `shared_subject_split` |
| `E03-03` | `E03-057` | MISSED ×3 | none | `action_not_in_taxonomy` |

### Quarantines and rejections

- `UNMAPPABLE_TEMPORAL`, 3 of 3 runs: `C02-047` `[306:672]` and `[673:965]`
  (exactly `C02-06`'s and `C02-07`'s gold spans); `C04-072` `[24:612]` (`C04-08`'s
  gold is `[37:612]`), plus `[613:701]` on run 2 only.
- `C04-051`: no quarantine; one grounding rejection on run 1
  (`NESTED_FIELD_NOT_IN_SPAN`) and one on run 2 (`SPAN_NOT_FOUND`). Its
  typechecked candidates end at 445/446 (run 1 also `[447:585]`), short of or
  barely into `C04-07`'s gold `[471:1006]`, so nothing reached IoU 0.5.
- `E01-042`, `E03-057`: none. `E03-03` (gold `[136:254]`) is `MISSED`: the
  candidate `[136:378]` aligns to `E03-02` (`[136:378]`), and its IoU with
  `E03-03` is 118/242 = 0.49, under the 0.5 threshold.

### Hazard readings, against the pre-registration's own words

- **`C04-051`.** Pre-registered (§6): *"1826 chars, the **98.0th percentile** of
  pool length. That is above F40's 97.4th-percentile segment (`C04-144`, 1,787
  chars). It carries the highest short-run risk of the 13 by length. No
  likelihood is computed."* Observed: 3 runs obtained; one response (run 2)
  hit the 3072 ceiling and the run still completed. Responses also hit the
  ceiling on `E01-042` (1486 chars, 2 runs) and `E03-057` (647 chars, 1 run),
  segments the pre-registration did not name for this hazard.
- **Documents with prior quarantines.** Pre-registered (§6): *"C04: 11
  candidates; C14: 1; E03: 4"* and *"C02, C22 and E01 had none in their
  recorded runs."* Observed: `C04-072` quarantined (C04, as listed); `E03-057`
  none; `E01-042` none; **`C02-047` quarantined two candidates on every run**,
  on a document the pre-registration records as having none before.

### Facts the pre-registration did not name (FACT, NOT RULING)

- `C02-06`, `C02-07` and `C04-08` have the by-design-zero shape: `MISSED`,
  empty failed-clause list, whole candidate quarantined `UNMAPPABLE_TEMPORAL`
  at (or, for `C04-08`, overlapping 575/588 of) the gold span, on 3 of 3 runs.
  The quarantined `temporal_raw` values were "(promptly) but no later than [***]
  of receipt of such information" (`C02-06`), "until a decision by AMAG has been
  made whether a Recall or some other …" (`C02-07`), and "within [...***...]
  days of the Effective Date[, and thereafter …]" (`C04-08`).
- No reinterpretation is made, the pre-registration is not edited, and no
  numerator is forecast.

### Calls per run

Session 2: 31 / 15 = **2.07**. Cumulative: 62 / 27 = **2.30**. The remaining 12
runs (sessions 3-5: 3 + 6 + 3) have **30** calls left under the pass cap
(92 − 62):

- at the cumulative 2.30: 12 × 62/27 = **27.56** calls, within 30 (2.44 to spare);
- at session 2's 2.07: 12 × 31/15 = **24.8** calls, within 30 (5.2 to spare).

This is arithmetic on observed means, not a forecast. Sub-caps also bind
per session (10 / 17 / 10).
