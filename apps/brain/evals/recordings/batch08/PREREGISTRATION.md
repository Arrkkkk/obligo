# Batch 8 baseline recording pass: pre-registration

Written 2026-12-31 at `179a360`, before any recorder for this pass exists. This is the BASELINE pass for batch 8. It records the six batch 8 segments at the current pipeline, before any fix. Nothing in this file authorises a live call; see §10.

## Rulings

- **B1 (2026-12-29).** Batch 8 is recorded at the current pipeline as a baseline before any fix, and again after the fix. Each pass has its own pre-registration, ledger, cap and token. This file is the baseline pass.
- **B2.** Batch 8 is scored separately from the 35 in-force items. The mechanism is commit `8f9a299`: `run(only_batches={"batch08"})`, and `run_published()` excludes `batch08`. The published criterion-2 figure (in force 11/35, all-items 15/70, cassette-unscoreable 9) does not move.
- **Reporting.** All 10 items are reported as the out-of-sample figure, with the in-force 2 (`C03-08`, `C14-17`) beside it. Both denominators are stated. There is no extension and no outcome-conditioned stopping.
- **Cap (2026-12-31).**
  - The pass cap is 54 calls (18 runs × 3).
  - Expected spend is 37 to 41 calls.
  - An invocation can overshoot a cap by up to 8 calls: the true maximum charged per run is 9 (`MAX_ATTEMPTS_PER_RUN` 3 × up to 3 calls each), minus 1.
  - Calls per run, measured: all gold cassettes 141 runs / 286 calls = 2.028; cu12 36 / 68 = 1.889; the seven lever-A segments 21 / 48 = 2.286.
- **Recorder (2026-12-31).** A copy-and-edit of `apps/brain/evals/recordings/cu12/run_recording.py` into `apps/brain/evals/recordings/batch08/`, written in a later task. Its settings:
  - one session at guideline v0.68 over the six segments in §1;
  - `MODEL_ID` `openai/gpt-oss-120b`, `PROMPT_VERSION` `v3`, `RUNS` 3, `EXPECTED_TPM` 8000;
  - `MAX_FATAL_SEGMENTS` 2 (RULED 2026-12-31: 2 of 6);
  - `KNOWN_FATAL` empty, `MIXED_STAMP_EXEMPTIONS` empty.
- **Partial pass (RULED 2026-12-31).** Score what exists, and list the items of any unrecorded segment as cassette-unscoreable. Any top-up or completion is its own pass, with its own pre-registration, ledger, cap and token. A pass is never continued under the same token.
- **Freeze.** Batch 8 is frozen by the hash pins in commit `b309152` (20 files, `apps/brain/tests/evals/test_gold_batch08_pins.py`). No item, segment, registry, draw or exclusions edit is made during or between passes without a ruling and a pin update.

## 1. The six segments

All items are stamped v0.68.

| segment | doc | items | in force | excluding tags |
|---|---|---|---|---|
| `C14-122` | C14 | `C14-13` | no | `C14-13`: `action_not_in_taxonomy` (REPRESENTATIONAL) |
| `C14-056` | C14 | `C14-14`, `C14-15` | no | `C14-14`: `relative_trigger_preposition` (REACHABILITY); `C14-15`: `action_not_in_taxonomy` (REPRESENTATIONAL) |
| `C03-097` | C03 | `C03-05` | no | `C03-05`: `exception_unsupported` (REPRESENTATIONAL) |
| `C14-132` | C14 | `C14-16` | no | `C14-16`: `relative_trigger_preposition` (REACHABILITY) |
| `C03-196` | C03 | `C03-06`, `C03-07`, `C03-08` | `C03-08` only | `C03-06`: `temporal_composition` (REPRESENTATIONAL); `C03-07`: `compound_action` (REPRESENTATIONAL), `within_parenthetical` (REACHABILITY) |
| `C14-149` | C14 | `C14-17`, `C14-18` | `C14-17` only | `C14-18`: `action_not_in_taxonomy` (REPRESENTATIONAL) |

- **Totals:** 6 segments, 10 items, 2 in force, 8 excluded.
- `C03-08` carries `shared_subject_split` (ANNOTATION_CONVENTION). That kind does not exclude, so `C03-08` stays in force. `C14-17` has no tags.

## 2. Sessions, cap and the effective-cap rule

| # | stamp | segments | runs | cap |
|---|---|---|---|---|
| 1 | v0.68 | 6 | 18 | 54 |

- **One session; the session cap equals the pass cap, 54.**
- **Effective cap per invocation** is `min(sub_cap − this session's earlier spend, 54 − total spent)`. This is the same rule as cu12 (`cu12/run_recording.py:102`, `effective_cap`). The sub-cap is not refreshed on resume.
- **Overshoot.** The budget is checked only at the start of a run (`harness/record.py:189-193`), and a run can charge up to 9 calls. So one invocation can exceed its effective cap by at most 8 calls.
- **Worst-case spend** for the pass is 54 + 8 = 62 charged calls.
- **Ledger:**
  - file `apps/brain/evals/recordings/batch08/_spend_baseline.json`;
  - pass name `batch08-baseline`, `pass_cap` 54;
  - created on first save with `pass_calls_used` 0 and empty `sessions`, as cu12's `load_ledger` does (`cu12/run_recording.py:112-122`).
- **Ledger check.** The recorder refuses a ledger whose `pass` or `pass_cap` differ from its own, the same check as cu12's `load_ledger`. The file is named for this pass, so a later after-fix pass in the same folder needs a ledger file of its own.

## 3. Runs and fixed settings

- `RUNS` 3, `MODEL_ID` `openai/gpt-oss-120b`, `PROMPT_VERSION` `v3`, `EXPECTED_TPM` 8000, guideline stamp v0.68.
- **Run order** is as in cu12's `record_session`: run 1 over all six segments, then run 2, then run 3.
- **Cassette destination:** `apps/brain/evals/cassettes/gold/<segment_id>/run<N>.json`, keyed by segment id, not by batch. None of the six folders exists at `179a360`.
- **Cassette header:** `segment_id`, `run`, `recorded_at`, `model_id`, `prompt_version`, `segment_sha256`, `guideline_version`, `responses`. `segment_sha256` is sha256 of the segment text (`harness/record.py:172`); model, prompt and guideline come from the `RecordingSession` arguments.

## 4. Retries, short runs and failed runs

- **429 (rate limited).** Retried up to `MAX_ATTEMPTS_PER_RUN = 3` (`harness/record.py:45`). Every attempted call is charged, including those of a 429'd attempt. A 429'd attempt's partial recording is discarded.
- **Any other HTTP error is fatal for that segment, which is isolated; it is not fatal for the session.** The session halts once `MAX_FATAL_SEGMENTS = 2` segments have failed (2 of 6, by ruling).
- **No segment is pre-declared fatal** (`KNOWN_FATAL` is empty).
- **Short runs (F40).** A segment that ends with fewer than 3 runs is reported on the runs it has, with the run count and reason inline. No request setting is changed.
- **No resume within this pass.** By the partial-pass ruling, a halted pass is not continued under this token. A top-up is its own pass (§8).
- **Guards**, carried over from cu12:
  - a dry-run cassette in the gold root refuses a live start (`guard_gold_root_clean`);
  - a foreign cassette in scope refuses a live start (`guard_foreign_cassettes`, `cu12/run_recording.py:248`);
  - the TPM gate halts if no rate-limit header is observed, or if it is not 8,000 (`assert_tpm_or_halt`).

## 5. Prompt v3 and the staling caveats

See `apps/brain/evals/recordings/cu12/PREREGISTRATION.md` §5. It is not restated here.

## 6. Known hazards

- **F37 tie-break.** `C03-07` and `C03-08` share start offset 485 in `C03-196`, so the alignment tie-break may be exercised.
- **Large segments.** `C03-196` and `C14-132` are the two largest segments and may run nearer the lever-A rate of 2.286 calls per run.
- **Small in-force n.** 8 of 10 items are tagged, so the in-force figure has n = 2 and is not stable on its own.
- **Documents.** C14 has 5 recorded segments and C03 has 2, none of them among batch 8's six.
- **Stamps.** Existing cassettes are mixed across 8 guideline stamps; batch 8 has one (v0.68).
- **Other recorders.** The recorders that glob `batch0*` (`batch07`, `batch0506`, `cu12`) now load batch 8 items, but their `SESSIONS` lists do not target batch 8.
- **Selfcheck.** The one non-blocking note is on `C06-02`, an existing item, not batch 8.
- **After-fix pass (B1), recorded here for that pass's own pre-registration.**
  - A resume skips any run whose cassette exists and verifies against the same model, prompt and guideline (`harness/record.py:178-186`, `_already_good`).
  - So an after-fix pass that keeps `openai/gpt-oss-120b`, `v3` and v0.68 and writes to the same gold root would skip every baseline run and record nothing.
  - That pass needs its own cassette root, or a changed version that stales the baseline. Replacing the baseline cassettes in place relies on git history to keep the baseline.

## 7. Mechanical effect on the figures

- **`run_published()`:** nothing moves. In force 11/35, all-items 15/70, cassette-unscoreable 9, gold 79 items over 48 segments.
- **Default `run()`:**
  - gold stays 89 items over 54 segments;
  - cassette-unscoreable falls from 19 by the number of batch 8 items whose segment gets cassettes (by 10 if all six are recorded).
- **`run(only_batches={"batch08"})`** yields:
  - all-items over 10;
  - in force over 2;
  - cassette-unscoreable;
  - the modal outcome per item over 3 runs; where there is no unique mode, the worst outcome is taken.
- **Tests pinning a cassette count, segment-folder count, run count or unscoreable count over the real gold cassettes: none.** Read-only, by reading `apps/brain/tests/evals`:
  - `test_probe_conditions_v4.py:108` and `:170` read only `C04-117` and `C11-094`;
  - `test_probe_conditions_v4.py:354` pins the probe cassette count (9), not the gold root;
  - `test_harness_report.py:142` and the unscoreable checks in `test_harness_run_scoring.py` use synthetic fixtures;
  - `test_harness_batch_filter.py:41` pins the segments derived from items (48), not cassettes.
  - None of these moves when batch 8 cassettes are committed.

## 8. Complete, partial and failed

These are defined from the recorder's own counters, as in cu12 §8: cassettes written and verified, `halted`, the isolated-segment map `dead`, and `budget.used`.

- **Complete:** all 18 runs (6 segments × 3) have cassettes that exist and verify at v0.68, and the session did not halt.
- **Partial:** at least one cassette was written, but some runs were not obtained. Causes:
  - a cap halt (`BudgetExhausted`);
  - an isolated fatal segment;
  - a halt at `MAX_FATAL_SEGMENTS = 2`.
- **Failed:** no cassette was written. Causes:
  - a catalogue halt;
  - the mock or foreign-cassette guard;
  - an effective cap ≤ 0;
  - a TPM halt before any run was kept;
  - every attempted run failing.
- **Mid-run cap hit.** A cap hit mid-segment finishes the run in progress and then halts. The overshoot is bounded by §2 at 8 calls.
- **No partial cassette is written**: a cassette is written only when its run is complete.
- **Partial or failed pass (ruling).** Score what exists, and list the items of unrecorded segments as cassette-unscoreable. Any top-up or completion is its own pass with its own pre-registration, ledger, cap and token.

## 9. CI forecast rule

Before each push, the expected CI result is stated as the last green baseline plus tests added minus tests removed, with the skip count. The full local `tests/evals` suite is run first.

A cassettes commit adds data files and +0 tests unless a pinned count moves. §7 lists none, so the forecast for a batch 8 cassettes commit is 785 passed and 16 skipped (baseline: run 52990389208 at `b309152`). It is written before dispatch.

## 10. Live gate and approval token

- **Default mode.** The recorder defaults to a plan-only dry run. It reaches the live path only with `--live` and an `--approval-token` equal to the single token line of this committed file.
- **Gate checks** (`cu12/run_recording.py`):
  - regex `^APPROVAL_TOKEN: (\S+)\s*$` (`:141`), multiline;
  - exactly one matching line, else refuse (`:144-149`);
  - token equality (`:152-163`).
- **No approval yet.** The token is not invented here. Live recording needs the reviewer's separate approval in a later session, which replaces `PENDING` in a later commit.
- **The literal `PENDING` passes the gate. Verified from the code; this is a hazard.**
  - `live_gate` has no special case for `PENDING`: it compares the argument to the line's value.
  - The batch 8 recorder must therefore refuse a token equal to `PENDING` before comparing. That is one added check beyond the copied constants.
  - Until then, no `--live` invocation may be made.

The approval-token line is added in the approval commit, not before.

## 11. Preconditions still unmet when this was written

- **The recorder file** `apps/brain/evals/recordings/batch08/run_recording.py`: not written. It carries the settings in the Rulings, the ledger in §2, and the `PENDING` refusal in §10.
- **The reviewer's live approval** and the token line replacing `PENDING` (§10): unmet.
- **The provider reachability check** (`catalogue_check`, `GET /openai/v1/models`, a provider request inside the live path): unmet. Approving the live run approves that request.
- **Segment pool membership.** UNVERIFIED: that the six batch 8 segments are in the pool that `record_session` loads through `batch0506/run_recording.py:107-115` (pool gate 1547), and that their pool text equals each item's `segment_text`. The recorder asserts this at start. It was not checked here, because checking it would mean opening the corpus module this task forbids.
- **Database fixtures.** UNVERIFIED: that the live path's document fixtures (`fixtures.document_fixtures`) are reachable for C14 and C03. They need the database, which this task did not use.
- **Registries.** `C14.json` and `C03.json` exist, which `verify_stamps` requires: met.

## Amendment 2026-12-31

- **(i) Token line.** This file carries zero approval-token lines until the reviewer approves a live session. The gate (`cu12/run_recording.py:141-163`) accepts any value equal to the line, including the literal `PENDING`, so a placeholder line is itself a usable token. With zero lines, `read_approval_token` refuses (`:144-149`), which makes zero lines the safe default. This follows the cu12 precedent. A later commit adds the real token at approval.
- **(ii) Cassette root.** Each pass has its own cassette root.
  - Baseline root: `apps/brain/evals/cassettes/batch08_baseline/<segment_id>/run<N>.json`.
  - The gold root `apps/brain/evals/cassettes/gold` stays byte-unchanged.
  - Scoring call for this pass: `run(only_batches={"batch08"}, cassette_root=<baseline root>, ...)`.
  - This SUPERSEDES the §3 cassette destination and the §7 statement about the default `run()` for this pass.
- **(iii) After-fix pass.** It writes to a different root, named in its own pre-registration. So the resume rule at `harness/record.py:178-186`, which skips any cassette that already verifies, cannot skip baseline runs.
- **(iv) Figures.** Under this amendment the default `run()` is unchanged: cassette-unscoreable stays 19, and gold stays 89 items over 54 segments. Under `run_published()` the figures stay 11/35, 15/70 and 9.
- **(v) §11 gains three recorder preconditions:**
  - the recorder writes only under the baseline root;
  - it refuses to run live when this file has zero token lines;
  - it refuses a token equal to `PENDING` (belt and braces).

## Approval 2026-12-31

- **Approved:** ONE live baseline session for batch 8, by the reviewer on 2026-12-31. The reviewer runs it in their own terminal, once.
- **Terms:**
  - 6 segments × 3 runs = 18 runs;
  - `openai/gpt-oss-120b`, prompt `v3`, guideline v0.68;
  - expected 37 to 41 provider calls;
  - hard cap 54, with an overshoot margin of 8, so a worst case of 62 charged calls.
- **Cassette root:** `apps/brain/evals/cassettes/batch08_baseline/<segment_id>/run<N>.json` only. The gold root stays byte-unchanged.
- **No resume.** A halted or partial pass is not resumed under this token; the recorder's no-resume guard (`guard_no_resume`) enforces this. Any top-up is its own pass, with its own pre-registration, ledger, cap and token. This sentence and the guard supersede the "resume only on explicit reviewer approval" wording in two halt messages of `run_recording.py` (lines 317 and 393).
- **Mock-pipeline run (2026-12-31):** 18 recorded, 18/54 mock calls, teardown clean, working tree clean. It closed the two UNVERIFIED items in §11: pool membership and text equality, and C14 and C03 fixtures reachable.
- **Scoring afterwards:** `run(only_batches={"batch08"}, cassette_root=apps/brain/evals/cassettes/batch08_baseline, ...)`. The published figures under `run_published()` are unchanged: 11/35, 15/70, 9.
- **The token.** The token below is not a secret and not an approval by itself. It only makes an accidental live start impossible.

APPROVAL_TOKEN: B8-BASELINE-20261231
