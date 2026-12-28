# cu12 catch-up recording pass: results (2026-12-27)

The authority on scope, caps and stop conditions is `PREREGISTRATION.md` in this directory. Every figure here was measured on replay with a real `run_scoring.run()`, never hand-computed. Attribution facts are labelled **MEASURED** (read from a file, the pipeline's own output or the scorer's own output) or **INFERRED** (my reading). No causal claim is made beyond what the attribution established.

## 1. Pass summary

- 12 segments, 16 items, 36 runs, 5 sessions.
- **68 of 156 charged calls.** By session: 24, 6, 6, 8, 24, against sub-caps 65, 13, 13, 13, 52.
- No 429, no retry, no halt and no isolated segment in any session.
- One exemption was exercised: S-C10016 on `C10-016`, recorded at v0.48. `C10-02` (v0.44) stays stale by ruling.
- Commit chain:
  - `18f34d6` six registries
  - `b7b12b8` pre-registration
  - `051d4c3` recorder
  - `6bd61fc` TECH_DEBT entry
  - `b2d9e79` approval token
  - `582915c` session 1
  - `e751312` session 2
  - `00ae57a` sessions 3 and 4
  - `600c03d` session 5

## 2. Figure history

| Point | In force | All items (not the criterion) | Cassette-unscoreable |
|---|---|---|---|
| Before the pass | 9/28 = 32.1% | 12/55 = 21.8% | 24 |
| After session 1 | 10/32 = 31.3% | 14/61 = 23.0% | 18 |
| After session 2 | 10/32 = 31.3% | 14/62 = 22.6% | 17 |
| After sessions 3 and 4 | 11/35 = 31.4% | 15/66 = 22.7% | 13 |
| After session 5 | **11/35 = 31.4%** | **15/70 = 21.4%** | **9** |

The 9 unscoreable items are `C04-01`, `C04-06`, `C10-02`, `C11-02`, `C11-03`, `C14-06`, `C17-02`, `E01-01` and `E02-02`. All 9 are stale-stamped: each has a cassette whose guideline stamp differs from the item's own. No item lacks a cassette.

## 3. The 16 cu12 items

| Item | In force | Modal outcome | Failed clauses (per item) |
|---|---|---|---|
| `C05-01` | yes | MISSED | — |
| `C05-02` | no | PARTIAL | action |
| `C06-01` | yes | PARTIAL | obligor, object_class, conditions |
| `C06-02` | no | PARTIAL | action, object_class |
| `C06-03` | no | PARTIAL (runs P/M/P) | action, object_class, conditions |
| `C10-01` | no | PARTIAL | object_class |
| `C10-02` | no | not scored (stale by ruling S-C10016) | — |
| `C10-03` | yes | MISSED | — |
| `C13-01` | yes | MISSED | — |
| `C13-02` | no | FULLY_CORRECT | — |
| `C13-03` | no | MISSED | — |
| `C20-01` | no | MISSED (runs F/M/P: a three-way tie resolved by the worst-outcome rule) | conditions |
| `E08-01` | yes | FULLY_CORRECT | — |
| `E08-02` | yes | FULLY_CORRECT | — |
| `E08-03` | yes | MISSED | — |
| `E08-04` | no | PARTIAL | action, object_class |

## 4. Attribution (read-only)

Everything in this section is **MEASURED** unless it is marked otherwise.

### 4.1 The 24 in-force items that are not fully correct

- **Quarantined in at least one run: 8**, and **7 in every run**: `C04-03`, `C04-15`, `C05-01`, `C10-03`, `C13-01`, `C14-10`, `C14-11`, `C17-03`.
  - Every quarantine on a gold span is `UNMAPPABLE_TEMPORAL`, with cause `REPAIR_MADE_NO_PROGRESS` (25 run-candidates).
- **First-response action outside the action taxonomy** (`compiler/ast.py` `ACTIONS`): 10 items in at least one run, 7 in every run. [clarified 2026-12-28, see section 9: first-response verbs; repair usually fixes them]
- **`temporal_raw` present in at least one run: 9.** In 8 of them, a run carrying `temporal_raw` was quarantined. `C11-01` is the exception.
- **Modal PARTIAL: 7.** Failed clauses, counted once per item: conditions 5, object_class 3, obligee 3, obligor 2, underspecified 1.
- **Run-to-run variation: 7** (`C04-02`, `C04-12`, `C04-13`, `C14-09`, `C22-01`, `E01-03`, `E01-05`).
- **No label: 4.**
  - `C04-05` and `C14-12` are below the span-overlap threshold in every run.
  - `C14-05` and `C04-10` were not extracted.

Label combinations over the 24 items:

| Labels | Items |
|---|---|
| off-taxonomy + quarantined + `temporal_raw` | 5 |
| quarantined + `temporal_raw` | 3 |
| variation only | 2 |
| off-taxonomy + variation | 2 |
| PARTIAL + variation | 2 |
| PARTIAL only | 2 |
| off-taxonomy only | 1 |
| off-taxonomy + PARTIAL | 1 |
| off-taxonomy + PARTIAL + variation | 1 |
| `temporal_raw` + PARTIAL | 1 |
| none | 4 |

### 4.2 All 35 in-force items: emitted verb against modal outcome

| | FULLY_CORRECT | PARTIAL | MISSED |
|---|---|---|---|
| Off-taxonomy verb emitted in any run (13 items) | 3 | 2 | 8 |
| No off-taxonomy verb emitted (22 items) | 8 | 5 | 9 |

The 13 items are `C02-02`, `C02-03`, `C04-12`, `C04-13`, `C04-15`, `C04-20`, `C05-01`, `C10-03`, `C14-10`, `C14-11`, `C22-01`, `E03-02` and `E08-03`.

**The gold known-gap tag `action_not_in_taxonomy` and the verb the model emitted are different things.** The tag records that the gold item's action has no taxonomy verb. The emitted verb is what the model wrote in a given run. None of the 13 in-force items with an emitted off-taxonomy verb carries that tag.

### 4.3 The 16 cu12 items (15 scored)

| Label | Items |
|---|---|
| Off-taxonomy emitted verb | 8 |
| Quarantined | 6 (4 in every run) |
| `temporal_raw` present | 6 |
| Modal PARTIAL | 6 |
| Run-to-run variation | 2 |

### 4.4 What is inferred, and where the data lives

- **INFERRED:** which first-response candidate belongs to a gold item was matched by span overlap. The per-run action and `temporal_raw` columns therefore inherit that matching.
- The per-run table (100 rows) is in a scratchpad file. It is **not committed**.

### 4.5 Arithmetic, not a forecast

- The in-force numerator is 11, and 28 of 35 is needed for 80%.
- The union of in-force items labelled off-taxonomy or temporal-quarantined is 13.
- Even if every one of those 13 became fully correct, the figure would be 24/35.

## 5. Open items

These are unexplained. Only measured facts are recorded, and none was investigated further, by ruling (2).

- `C04-10` is scored on 1 run. The reason was not printed.
- `C04-05` is MISSED as below the span-overlap threshold in every run, although its first-response candidate overlaps gold at IoU 0.98. The cause is not established.
- Three fully-correct items (`C02-02`, `C02-03`, `E03-02`) show an off-taxonomy verb in a matched candidate of some run.
- The `C06-02` `MISSING_FIELDS DISAGREEMENT` is printed by the registry self-check and is non-blocking.
- The registry notes still say "uncommitted draft".
- Freeze-pass items, still queued:
  - Rule A extent;
  - `C04-01`'s conform at the `C04-117` re-record;
  - `E01-03`'s interpolated adverb;
  - the six stale segments, which are not to be re-recorded;
  - F41's five-item tag question;
  - F38 and the other §10.1 rows;
  - the `temporal_v4` `modal()` nondeterminism;
  - the §8.6.1 versus §3.7 text question.

## 6. Rulings (reviewer, 2026-12-27)

1. **The criterion-2 target stays at ≥80%.** The gap is recorded. The work to close it (temporal quarantine, verb vocabulary, span matching) is to be scoped later as a separately approved step; nothing is decided about how.
2. **The three loose ends in the attribution are recorded as open, unexplained observations** with only their measured facts (§5). No extra investigation now.

**Target statement:** the criterion-2 target of ≥80% is unchanged. The measured figure is 11/35 = 31.4%. No scoring rule or denominator was changed.

## 7. Correction

The reviewer-side expectation was that items with an off-taxonomy emitted verb would sit outside the in-force set. It did not hold: 13 in-force items emit such a verb. The emitted verb and the gold tag are separate.

## 8. CI close-out (2026-12-27)

- Run 52040245144 (`ci-brain`, `workflow_dispatch`, `evals/batch02-gold-set`) at headSha `63bde752530c3878e65af5bad8e95bf5cbb374d4`: `success`, `774 passed, 16 skipped, 1 warning`, 717s, 1 job, 0 FAILED/ERROR lines.
- The written forecast (`774 passed, 16 skipped, 1 warning`, no pin moved) was met exactly. Baseline: run 50845458301 at `a47bbda`.
- No test or workflow file changed between `a47bbda` and `63bde75`. The cu12 data commits are covered by this run.
- The CI-verified terminus is `63bde75`; the close-out commit and later docs-only commits are not dispatched.

## 9. Gap-closure brief and rulings (2026-12-28)

- **Briefs:** `GAP_BRIEF.md` (levers A, B, C) and `ADJUDICATION_BRIEF.md` (the seven gold-null items), both read-only. A replay reproduces in force `11/35`, all-items `15/70`, cassette-unscoreable 9.
- **Lever A, temporal (MEASURED):**
  - `_classify_temporal` maps five forms. The SPEC §3 DURING example and prompt v3's worked example ("During the Term") are rejected.
  - 7 of the 8 quarantined items have gold temporal null.
  - Repair only asks for a shorter substring, so quarantined candidates never get an action hint.
- **Lever B, action (MEASURED):**
  - The repair loop sends all 34 verbs and usually lands on a taxonomy verb. All 13 gold actions are in the taxonomy.
  - `C02-02`, `C02-03` and `E03-02` were repaired to the gold verb.
  - Of the 5 off-taxonomy items that are neither quarantined nor fully correct, only `C04-12` fails on action.
- **Lever C, span (MEASURED):**
  - `C04-05` is a pairing artifact of byte-identical gold spans [4:207] shared with `C04-04`.
  - `C04-10` is scored on 1 run because the model returns HTTP 400 json_validate_failed on that segment.
  - `C14-12` and `E08-03` are span-width misses. `C14-05` has no overlapping candidate.
- **Adjudication (MEASURED):** all seven items are APPROVED, with gold temporal null and empty known gaps. They fall into three families:
  - single-period: `C04-15`, `C17-03`, `C14-11`;
  - event-bounded: `C10-03`;
  - modifier or condition: `C05-01`, `C14-10`, `C13-01`.

  Three item notes (`C04-15`, `C10-03`, `C14-11`) cite §8.6.1, a WITHIN rule, for null. In-force denominator, as scope arithmetic only: 35 if null is kept; 34 for each item tagged; 28 if all seven are tagged. The numerator is unchanged at 11.
- **Re-record arithmetic:**
  - On disk: 141 runs on 48 segments, 286 recorded calls, 2.03 per run.
  - A prompt change: 268 to 310 calls.
  - A lever-A code-only change: 24 runs on 8 segments, 46 to 53 calls (INFERRED: replay underflow).
  - A seven-segment restamp: 21 runs, 40 to 46 calls at 1.9 to 2.2 per run, or 48 at the measured 2.29.
- **Rulings (reviewer, 2026-12-28):**
  - R1: batch 8 (10 standard-stratum items, not yet drawn) is annotated and frozen first as the out-of-sample check.
  - R2: no lever-A change is applied before batch 8 is frozen.
  - R3: the `C04-04`/`C04-05` duplicate span is an open defect for the freeze pass.
  - R4: lever B is deprioritised.
  - R5: `C04-15`, `C17-03` and `C14-11` stay as annotated. The §3.7 versus §8-table tension and the three §8.6.1 citations are queued.
  - R6: `C05-01`, `C14-10` and `C13-01` stay null; their misses are a pipeline question.
  - R7: `C10-03` stays null, untagged and in force under F25 NARROW.
- **Open questions:**
  - Should a one-slot `during <defined term>` map?
  - Should UNMAPPABLE_TEMPORAL candidates also get an action hint, or be quarantined immediately?
  - Is a deterministic verb-normalisation layer allowed, with its rewrites reported separately?
  - Should span width (`C14-12`, `E08-03`) be addressed in the prompt, the guideline, or not at all?
  - Does the 2026-08-26 inversion condition apply now?
  - What out-of-sample check applies if batch 8 cannot be annotated?
- **Correction:** clarified 2026-12-28: the attribution in section 4 counted a first-response verb outside the taxonomy; the repair loop usually fixes it, so that count is not a count of verbs that persist into scoring.
