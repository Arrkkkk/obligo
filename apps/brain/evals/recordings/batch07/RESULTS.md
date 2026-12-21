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

---

## 2026-12-09 — gate on session 2's token-ceiling responses (read-only, no call)

Four session-2 responses ended with `finish_reason` `length` at 3072. Before
session 3 they were checked against the pre-registration's own words and the
code:

- **Text.** §4 (`PREREGISTRATION.md:87-90`) handles short runs as *"A segment
  that ends with fewer than 3 runs is reported on the runs it has"*. A short
  run is therefore a run not obtained. §8 (`:158`) reads: *"Complete session:
  every segment in it has 3 runs whose cassettes exist and verify at the
  session's stamp, and the session did not halt."* No sentence names a
  length-terminated HTTP-200 response as short, partial or failed.
- **Code.** Nothing reads `finish_reason`:
  - `models/providers/groq.py` calls `raise_for_status()` and reads only the
    message content;
  - `graphs/extraction.py` rejects only invalid JSON or a missing
    `obligations` array;
  - `harness/record.py` marks a run FAILED only after 3 rate-limited attempts;
  - the recorder isolates a segment only on an HTTP error.
- **Result.** Session 2 is complete under §8: all 15 cassettes pass
  `cassette.verify` at v0.62 / v3 / model. The pre-registration was not
  broken.
- **The four responses.** Each is call 1, the extraction call. Each is HTTP 200
  and a complete, parseable `obligations` array:

  | run | obligations | reasoning tokens | what followed |
  |---|---|---|---|
  | `C04-051` run 2 | 2 | 2674 | 1 rejected `SPAN_NOT_FOUND`, then 1 repair call |
  | `E01-042` run 2 | 1 | 2858 | the run's only call; it ended with 1 typechecked obligation, `[29:263]` |
  | `E01-042` run 3 | 3 | 2647 | 1 repair call |
  | `E03-057` run 3 | 3 | 2688 | 1 repair call |

- **What this does and does not show (fact, not ruling).**
  - `E01-03` is `MISSED` only on run 2, the run whose single response lacks a
    candidate at its span.
  - `E03-02`'s run-3 `PARTIAL` is also on a truncated response.
  - In both cases the cassette shows co-occurrence only. Each JSON is complete,
    so the cassette does not show that the ceiling removed anything.
  - `C04-07` is `MISSED` on all three runs, including the two runs that were
    not truncated.
- **Session 1.** All 31 responses ended `stop`, with a maximum of 2712
  completion tokens. None reached 3072.

---

## 2026-12-09 — session 3 (stamp v0.48)

Authorized by ruling S5: session 3 only, sub-cap 10, effective cap
`min(10 - 0, 92 - 62) = 10`. The plan-only dry run showed 3 runs, calls 3/6/9
(min/mean/max) and 62 already spent.

### Run

| | |
|---|---|
| segment | `C04-139` |
| runs | **3/3**, 0 skipped, 0 failed, no halt |
| recording calls | **3 of the effective cap 10**, 1 per run: each run's single extraction compiled without a repair |
| responses | all HTTP 200, `finish_reason` `stop`; `completion_tokens` 578, 575 and 752, none at 3072 |
| catalogue check | 11 models, `openai/gpt-oss-120b` present |
| TPM | 8,000 |
| cassettes | 3, each v0.48 / v3 / `openai/gpt-oss-120b` |
| ledger | session 3 = 3 == the cassettes |
| pass spend | **65/92** |

No quarantine and no rejection. On every run the single typechecked candidate
was `[0:207]`, `MUST USE`.

### Figures (real `run_scoring.run()`, as measured)

| | after session 2 | after session 3 |
|---|---|---|
| criterion 2, in force | 8/25 | **9/27 = 33.3%** |
| all items (NOT the criterion) | 11/49 | **12/51 = 23.5%** |
| cassette-unscoreable | 30/79 | **28/79** |

**Denominators.** §7 lists `C04-04` and `C04-05` among the in-force items.
Its mechanics give +2 in force, +2 all items and −2 unscoreable for this
segment, and that is what was observed. **The numerator moved +1**, from
`C04-04`.

| item | outcome, runs 1/2/3 | failed clauses | known gaps |
|---|---|---|---|
| `C04-04` | FULLY_CORRECT ×3 | none | none |
| `C04-05` | MISSED ×3 | none (left unaligned by the pairing) | none |

### F37's forcing function, classified by the pre-registration's own terms

Definitions (`PREREGISTRATION.md:121-125`):

- *Exercised:* "at least one typechecked candidate aligns (IoU ≥ 0.5) to `[4:207]`."
- *Exercised harmfully:* "the candidate paired to `C04-04` has an action in
  `C04-05`'s accept set and not in `C04-04`'s (`ENSURE` or `PROCURE`). `C04-04`
  then fails on the pairing and `C04-05` is reported `MISSED`."
- *Exercised benignly:* "every candidate paired to `C04-04` has `USE` or
  `COMPLY`, so the IoU pairing happens to be content-correct."
- *Not exercised:* "no candidate reaches `align()` at the segment … or none
  reaches IoU 0.5."

This was observed with an in-memory wrapper around `align()`; no repo code was
changed. On each of runs 1, 2 and 3:

- one candidate reached `align()`: `[0:207]`, action `USE`;
- its IoU is 0.9807 against both `C04-04` and `C04-05`;
- the pairing went to `C04-04` (the tie broken on `gold_id`);
- `C04-05` was left unaligned and is `MISSED`.

**Classification: EXERCISED BENIGNLY on 3 of 3 runs.** `C04-05` is still
`MISSED` on every run: one candidate can pair with only one item of the
byte-identical group. Facts only; F37 is not ruled on here, and no row is
edited.

### Calls per run

- Session 3: 3 / 3 = **1.00** calls per run.
- Cumulative: 65 / 30 = **2.17** calls per run.

The remaining 9 runs (sessions 4-5: 6 + 3) have **27** calls left
(92 − 65):

- at the cumulative 2.17: 9 × 65/30 = **19.5** calls, within 27 (7.5 to spare);
- at session 3's 1.00: **9** calls, within 27.

This is arithmetic on observed means, not a forecast. Sub-caps also bind:
17 for session 4 and 10 for session 5.

## 2026-12-21 — session 4 incident (2026-12-08) and ledger reconciliation (no call)

### Incident (FACT)

- Session 4 (stamp `v0.41`, segments `C02-045`, `C14-044`, 6 runs) started live at
  **2026-12-08T20:45:26Z**.
- Five runs were written. Each cassette passes `cassette.verify` at `v0.41` / `v3` /
  `openai/gpt-oss-120b`. Every response is HTTP 200 with `finish_reason` `stop`, and
  none is at 3072 completion tokens.

  | cassette | recorded_at (UTC) | calls | completion tokens |
  | :-- | :-- | --: | :-- |
  | `C02-045` run1 | 2026-12-08T20:46:08Z | 2 | 889, 327 |
  | `C14-044` run1 | 2026-12-08T20:48:46Z | 3 | 1679, 1011, 1116 |
  | `C02-045` run2 | 2026-12-08T20:49:46Z | 1 | 1224 |
  | `C14-044` run2 | 2026-12-08T20:52:45Z | 3 | 1648, 991, 506 |
  | `C02-045` run3 | 2026-12-08T20:53:21Z | 1 | 1145 |

- The disk then filled. The recorder died with **`OSError: [Errno 28]`** while
  saving `C14-044` run 3, after that run's model calls and before its cassette or
  the ledger were written. The live log of that session no longer exists.
- **UNCOUNTED SPEND: the crashed run's model calls, 1 to 3** (upper bound 3: the
  pass's observed per-run maximum and the segment-level repair bound,
  `MAX_REPAIRS = 2`). They are not in `_spend.json`. The bound assumes no 429
  retry occurred in that run; with the log gone, this cannot be checked.
- No earlier hash of the five written cassettes survives. Their integrity rests
  on the checks above, which were made on 2026-12-21.
- Between the crash and this entry (13 days), no setting was changed and nothing
  was retried.

### Rulings (reviewer, 2026-12-21)

- **D1.** Resume `C14-044` run 3 only, at the pre-registered settings. The five
  written runs are kept and not re-recorded. The resumed run is a fresh run.
- **D2.** The ledger is reconciled to the cassettes that exist. The crashed run's
  calls are recorded here as uncounted spend. The 92 cap is checked against the
  upper bound: ledger + 3.
- **D3.** Session 5 runs in the same prompt only if session 4 completes cleanly.
- **D4.** `db8421b` stays unpushed until the pass is complete.

### Ledger

`session4-attempt1` was written with the recorder's own `save_spend()`, called
from an offline script; no recorder code was edited. It holds
`recording_calls = 10`, the sum over the five written cassettes. `halted` names
the crash.

- Ledger total: 65 → **75**. The ledger and the pass's cassettes both sum to 75 calls.
- True pass spend: **76-78**. The upper bound is **78** (75 + 3).
- Upper-bound cap arithmetic before any live call: 78, plus the resume run
  (budget 7 = min(17 − 10, 92 − 75); 3 calls at the repair bound) → 81, plus
  session 5 (3 runs × 3) → 90 ≤ 92.

## 2026-12-21 — session 4 resumed (D1) and session 5 (stamp v0.38) recorded

### Session 4 resume

- The plan-only table prints `runs 6`, because it multiplies segments by 3.
  Calling the recorder's own `_already_good` gave 5 SKIP and 1 RECORD
  (`C14-044` run 3), and the live log shows the same.
- Effective cap **7** = min(17 − 10, 92 − 75); the sub-cap is not refreshed on
  resume (§8). Catalogue check: `openai/gpt-oss-120b` PRESENT.
- `C14-044` run 3 was recorded at 2026-12-21T15:52:02Z: 3 calls, completion tokens
  1475 / 787 / 548, all `stop`.
- Ledger `session4-attempt2`: 3 calls. **Session 4 = 13 calls** over 6 runs,
  equal to the cassettes. The session is complete (6/6). One
  `compile_quarantine` row was torn down.

### Session 5 (`C22-022`)

- Effective cap **10** = min(10 − 0, 92 − 78). Upper bound before start:
  78 + 3 uncounted + 10 = 91 ≤ 92. Catalogue check: PRESENT.
- 3/3 runs, **8 calls**, all `stop`, none at 3072:

  | run | recorded_at (UTC) | calls | completion tokens |
  | :-- | :-- | --: | :-- |
  | 1 | 2026-12-21T15:54:08Z | 3 | 1198, 364, 270 |
  | 2 | 2026-12-21T15:55:20Z | 2 | 894, 459 |
  | 3 | 2026-12-21T15:57:31Z | 3 | 1259, 479, 477 |

- 3 `compile_quarantine` rows were torn down.

### Figures (real `run_scoring.run()`, as measured)

| | after session 3 | after the pass |
|---|---|---|
| criterion 2, in force | 9/27 | **9/28 = 32.1%** |
| all items (NOT the criterion) | 12/51 | **12/55 = 21.8%** |
| cassette-unscoreable | 28/79 | **24/79** |

§7's mechanics give in-force 28, all-items 55 and unscoreable 24/79. **That is
what was observed.** In force, the +1 is `C14-05`. The numerators did not move.

| item | segment | outcome, runs 1/2/3 | failed clauses | known gaps | miss kind |
|---|---|---|---|---|---|
| `C02-04` | `C02-045` | MISSED / PARTIAL / PARTIAL (modal PARTIAL, unstable) | `conditions` | `exception_unsupported` | run1 extracted then quarantined, IoU 0.983 |
| `C14-04` | `C14-044` | MISSED ×3 | none | `action_not_in_taxonomy` | extracted then quarantined ×3, IoU 1.000 |
| `C14-05` | `C14-044` | MISSED ×3 | none | none | not extracted ×3 |
| `C22-02` | `C22-022` | MISSED ×3 | none | `relative_trigger_preposition` | extracted then quarantined ×3, IoU 0.942 |

### Hazard readings against the pre-registration's own words (FACT, NOT RULING)

- *Documents with prior quarantines:* the pre-registration says "C02, C22 and E01
  had none in their recorded runs". **C02 and C22 now have quarantines:**
  `C02-04` on run 1, and `C22-02` on 3/3. `C14-04` was quarantined on 3/3 (C14
  had 1 before). The quarantine reasons were not read in this replay.
- Ceiling responses: none at 3072 in session 4 or session 5.
- No by-design-zero shape applies to these segments.

### Whole pass

- 13 segments × 3 runs = **39 runs**, all written and verified.
- Ledger calls: 86 = 31 + 31 + 3 + 13 + 8, equal to the pass's cassette calls.
  With the uncounted 1-3, true spend is **87-89 of 92**.
- Calls per run: 86/39 = **2.21** (2.23-2.28 counting the uncounted spend).

The 24 cassette-unscoreable items, by cause (by script):

- **16**: no scoring registry committed for the document (C05 2, C06 3, C10 3,
  C13 3, C20 1, E08 4);
- **8**: a cassette stamped at a different guideline version from its item
  (F16's per-item check: v0.28 ×5, v0.48 ×2, v0.64 ×1).

The drop from 28 to 24 is the four items on these three segments.
