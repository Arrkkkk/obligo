2026-12-28; read-only brief; produced at HEAD 5d38464; facts labelled MEASURED, REUSED, INFERRED or NOT ESTABLISHED; no ruling is made in this file; rulings B1-B4 are recorded in docs/TECH_DEBT.md.

Correction 2026-12-28 (reviewer ran the draw tool's --help): --overdraw is a flag whose help text reads 'draw: queue length as a multiple of the target', so --overdraw 5 with --count 10 means a queue of about 50, not 5 spare segments; --dest exists but its help text is not specific to draw and it is not used for the draw; the brief's NOT ESTABLISHED lines on these two flags are superseded by this line and left in place below.

# Batch 8 preparation brief (read-only, 2026-12-29, HEAD 5d38464)

Labels: M = MEASURED this session or last attempt from plain files; R = REUSED (source named); I = INFERRED; NE = NOT ESTABLISHED.
- `apps/brain/evals/corpus.py` was not opened, read, grepped or imported (ruling a).
- No model call. No draw run.

## 1. Pool
Provenance (M, last attempt): distinct segment ids that appear in the committed `draw.json` queues, per document, minus the gold segments per document. Per ruling (b), this is an UNCONFIRMED LOWER BOUND: the gold-in-queue check was refused and is not retried.

| doc | stratum | queue-seen | gold segments | free (lower bound) |
|---|---|---|---|---|
| C02 | standard | 18 | 3 | 15 |
| C03 | standard | 29 | 2 | 27 |
| C05 | standard | 14 | 2 | 12 |
| C06 | standard | 17 | 3 | 14 |
| C11 | standard | 24 | 1 | 23 |
| C13 | standard | 8 | 2 | 6 |
| C14 | standard | 26 | 5 | 21 |
| C17 | standard | 12 | 3 | 9 |
| E07 | standard | 4 | 1 | 3 |
| E08 | standard | 11 | 2 | 9 |
| total | | 163 | 24 | 139 |

- M (last attempt): gold is 79 items, 48 segments, 17 documents. Hard documents: C04, C10, C20, C22, E01, E02, E03 (24 segments).
- M: `docs/eval/corpus_manifest.json` has per-document `modal_sentences` but no segment counts.
- R (`apps/brain/evals/goldens/batch07/PROPOSALS.md:19-20`, not re-verified): the pool is 1,547 segments, 408 hard and 1,139 standard. Stratum is `xref_pct ≥ 20` from the manifest, read by `build_pool()`.
- R (`docs/PROJECT_HISTORY.md:291`, not re-verified): "the gold-set draw pool has no cross-batch dedup". The draw filters only by stratum and does not exclude earlier batches' segments.
- R (`batch07/PROPOSALS.md:27-29`, not re-verified): batch 6's rule is that a queue position whose segment is already in any earlier batch (item, segment record or exclusion) is skipped and not counted as walked.
- I: the free-pool figure from `build_pool()` would be the 1,139 standard segments minus used ones, but per-document segment counts are NE without the tool.
- Reviewer's check: in the draw output, look for any segment already in the gold set or any earlier `exclusions.json`, and any segment outside the 10 documents. Overdraw is the real check (see §2).

## 2. Draw command
- R (`apps/brain/evals/goldens/batch07/PROPOSALS.md:15-16`, run from `apps/brain`, not re-verified): `uv run python evals/corpus.py draw --seed 8122026 --count 10 --hard 5 --write evals/goldens/batch07/draw.json`.
- R (`batch07/PROPOSALS.md:22-23`): "With `--overdraw 5` the tool emits 25-segment ordered queues per stratum". It is NE whether `--overdraw` is a flag or the default; it is absent from the recorded command.
- R (`docs/TECH_DEBT.md:548`): `--seed` is `type=int`, so leading zeros are stripped.
- NE: a `--dest` option. No repo doc I found names it.
- Batch 8 form, with the seed left to the reviewer: `uv run python evals/corpus.py draw --seed <REVIEWER_SEED> --count 10 --hard 0 --write evals/goldens/batch08/draw.json` (adding `--overdraw <N>` only if `--help` confirms the flag).
- Verification command for the reviewer to run themselves: `! cd apps/brain && uv run python evals/corpus.py draw --help`.
- Output (R, batch07 precedent): one `draw.json` with `seed`, `count`, `hard`, `queues` (per stratum, ordered segment records). The reviewer checks that no queued segment is already gold, that all are from the 10 standard documents, and that the queue is long enough after skips.
- Seeds already used (M, last attempt), all to be avoided:

  | draw | seed |
  |---|---|
  | batch01 | 20260817 (also the E07 selection seed in the manifest) |
  | batch02 | 108325 |
  | batch03 | 80720 |
  | batch04 | 20260919 |
  | batch06 | 6102026 |
  | batch07 | 8122026 |
  | holdout | 29082026 |

  batch05 has no `draw.json`.
- OPEN QUESTION: 20260919 is batch04's `draw.json` seed, while F31 describes it as batch 5's hard-queue seed.

## 3. Arithmetic (measured rates only)
- Items per segment: M 79 / 48 = 1.65, so 10 items need about 10 / 1.65 = 6.1, i.e. 6 to 7 segments (I; segments may yield 0 or several items).
- Runs per segment: 3 (M `cu12/run_recording.py:66` `RUNS = 3`; `cu12/PREREGISTRATION.md` §3). 6 to 7 segments = 18 to 21 runs.
- Calls per run (R, cu12 `RESULTS.md`): 1.89 overall, 2.29 on the seven lever-A segments.
  - 18 × 1.89 = 34.0; 21 × 2.29 = 48.1. Expected range: 34 to 49 charged calls.
  - Per-run ceiling (M `harness/record.py:45` `MAX_ATTEMPTS_PER_RUN = 3`; R: at most 9 charged calls per run): 21 × 9 = 189 absolute.
  - The budget is checked at invocation start, so one invocation can overshoot by at most 8 (R).
- A cap range from these rates is 34 to 49 calls, plus at most 8 overshoot per invocation (I: arithmetic, not a ruling; cu12 set 156 against 36 runs).
- Mechanics to reuse (M, `apps/brain/evals/recordings/cu12/run_recording.py`):
  - `PASS_CAP` :67, with ledger check :114-116;
  - `MAX_FATAL_SEGMENTS = 3` :70, enforced :345;
  - `MIXED_STAMP_EXEMPTIONS` :83, applied :183-184;
  - `_TOKEN_LINE = ^APPROVAL_TOKEN: (\S+)` :141, exactly one line required :145;
  - `live_gate` :152-161;
  - the per-session effective cap printed :292-294.

  Pre-registration: §2 (sessions, caps, effective-cap rule), §10 (live gate and token).

## 4. Freeze definition
- Frozen would cover (I):
  - `goldens/batch08/items/*.json` and `segments/*.json` (bytes);
  - `draw.json` and `exclusions.json`;
  - the registries `evals/registry/<doc>.json` for the batch's documents;
  - the guideline version (v0.68) stamped on each item;
  - each cassette's `segment_sha256`, `model_id`, `prompt_version` and `guideline_version`.
- Enforced today (M):
  - `harness/cassette.py:83-117` raises StaleCassette on a changed segment text sha256, model_id, prompt_version or guideline_version.
  - `run_scoring.py:46-53` (F16): per-item stamp versus cassette stamp.
  - StrictPlayer overflow and underflow (`cassette.py:159-180`).
  - Tests: `tests/evals/test_harness_cassette.py` (e.g. `test_stale_on_changed_segment_text`, `test_stale_on_changed_model_id`, `test_under_consumption_raises`).
- Gap (M): `goldens/holdout/cold_manifest.json` (`sealed_at`, `rolling_sha256`, `files`) is referenced by no test and no harness module (grep of `apps/brain/tests` and `apps/brain/evals/harness` found none).
- Gap (I): nothing found pins gold item or registry bytes. A gold edit after freezing is caught only if the item is restamped; an unstamped edit to item fields or a registry is not caught by any check found.
- QUESTION: record batch 8 at the current pipeline first (baseline), then re-record after the fix? Or record once after the fix?
  - Twice: about 2 × 34 to 49 = 68 to 98 calls (I).
  - Once: 34 to 49 calls, but no pre-fix baseline exists.
  - Replay of a pre-fix cassette under a fixed pipeline may underflow (R `gap/BRIEF.md`), so the baseline cassettes cannot be reused to score the fix.

## 5. Annotation preconditions (guideline stays v0.68; none resolved)
- Open rules by id (M row headings, `docs/eval/GOLD_SET_GUIDELINE.md` §10.1):
  - F25 :6551 (event-bounded DURING; ruled NARROW :7099);
  - F31 :6557 (draw and seed; (4) seed and stratum are the reviewer's);
  - F34 :6560 and :7102 (prompt v4 activation, not scheduled);
  - F37 :6563 (§4.2 content tie-break);
  - F39 :6565 (orphan quality-warranty sub-shape);
  - F40 :6566 and :7103 (§6.1 run count at n = 1);
  - F41 :6567 (C04-03 BY and five untagged items);
  - F42 :6568 (v4 changelog leak).
- Freeze-pass items (R `cu12/RESULTS.md` §9, `docs/TECH_DEBT.md` 2026-12-28 entry):
  - the §3.7 versus §8-table tension;
  - the three §8.6.1 citations;
  - F25 defined-term DURING sizing;
  - F41's five-item tag question;
  - the C04-04/C04-05 duplicate span (relates to F37 and §4.2).
- Could change an annotation's meaning mid-batch (I): the §3.7 versus §8 tension (null versus annotated DURING), F41 (tagging untagged temporal items), F37 and the duplicate-span defect (byte-identical spans), and F39 (if a drawn segment is that sub-shape). F34 and F42 affect prompts, not annotation.

## 6. Pre-registration outline (mirrors `cu12/PREREGISTRATION.md`; fields only)
- Rulings block (cu12 §"Rulings"): dates and ruling ids.
- §1 Segments: segment ids, doc ids, item ids, stamps (from the frozen batch).
- §2 Sessions, caps, effective-cap rule: pass id, PASS_CAP, per-session sub-caps.
- §3 Runs and fixed settings: RUNS, model_id, prompt_version, temperature.
- §4 Retries, short runs, failed runs: MAX_FATAL_SEGMENTS, the short-run rule (§6.1/F40).
- §5 Prompt and staling caveats.
- §6 Known hazards (for example the C04-144 HTTP 400 class).
- §7 Mechanical effect on figures (denominators; batch 8 reported separately from the 35).
- §8 Complete, partial, failed.
- §9 CI forecast rule.
- §10 Live gate and approval token (token value is the reviewer's).
- §11 Unmet preconditions.

Reviewer must decide first: the seed; the draw output and skips; the annotated items; the freeze commit; the record-before-or-after-fix question; the cap; the token; whether batch 8 scores join or stay separate from the 35.

## 7. Questions for the reviewer
1. Seed: a new seed not in the list above (yes / pick another)?
2. Seed record: is 20260919 batch04's or batch05's (correct F31's text by dated annotation / correct the draw file record / leave as is)?
3. Draw flags: run `--help` before the draw (yes / rely on the batch07 precedent)?
4. Overdraw size: 5 (batch07 precedent) or larger, given 6 to 7 segments needed?
5. Recording: baseline now and again after the fix / once after the fix / no recording until a fix is scoped?
6. Freeze enforcement: add a hash-pinning test for batch 8 items and registries (yes, in a separate commit / no, rely on stamps)?
7. Reporting: batch 8 scored separately from the 35 / combined / both?
8. Open rules that could move mid-batch (§3.7 versus §8, F41, F37): rule before annotating / annotate and flag / exclude affected segments?
9. If batch 8 cannot be annotated, what out-of-sample check applies (already open)?
