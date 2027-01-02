# Gold after-change recording pass: pre-registration

Written 2027-01-01 at `789dc93`, before this pass's recorder exists. It re-records the 26 gold segments affected by the O3b change under the opt-in compile policy `unmapped_temporal_policy="flag"` (commits `9330345`, `f195b87`). Its template is `../batch08_after/PREREGISTRATION.md`. Nothing in this file authorises a live call; see §10.

## Rulings

- **Pass id:** `gold-after-change`. It has its own pre-registration (this file), ledger, cap, cassette root, policy marker and approval token.
- **Policy:** `"flag"`, passed explicitly by the recorder to `run_pipeline` and by the caller to the scorer. The gold root `apps/brain/evals/cassettes/gold` is unchanged and keeps replaying under the legacy default `"quarantine"`.
- **Ordering, pre-committed whatever the outcome:** the batch 8 after-fix pass (`../batch08_after/`) runs first, and this pass follows whatever that pass shows. There is no outcome-conditioned stopping rule, no extension and no early stop for either pass.
- **Re-recording is mandatory** for all 26 affected segments, all 3 runs each, whether or not a run was affected. A verifying-but-stale cassette is never accepted for an affected segment.
- **Guideline** stays v0.68 and unchanged. No gold item, tag, registry or existing cassette is edited.

## 1. Scope: 26 segments × 3 runs = 78 runs

`C02-045`, `C02-047`, `C04-017`, `C04-045`, `C04-063`, `C04-072`, `C04-087`, `C04-117`, `C05-027`, `C06-018`, `C10-025`, `C11-094`, `C13-017`, `C13-041`, `C14-040`, `C14-044`, `C14-076`, `C14-080`, `C17-006`, `C17-021`, `C20-005`, `C22-022`, `E02-006`, `E03-005`, `E03-022`, `E07-010`.

- Affected segment-runs under the legacy replay: 64. The count is 1 for `C02-045`, `C04-117`, `C06-018`, `C14-076`, `C17-021` and `C20-005`; 2 for `C04-017` and `E07-010`; 3 for the rest.
- All 78 runs are recorded regardless. `C17-021` has no run 3 in the gold root; this pass records it.
- The recorder refuses any other segment set or run count.

## 2. Sessions and cap

Following the cu12 precedent, there is one session per item stamp. Each segment is recorded at the stamp of its existing gold cassettes, so the same items verify against it. The four mixed-stamp segments carry exemptions: `C04-117` at v0.48, `C11-094` at v0.28, `C14-076` at v0.28, `E02-006` at v0.64.

| # | stamp | segments | runs | sub-cap |
|---|---|---|---|---|
| 1 | v0.28 | `C04-087`, `C11-094`, `C14-076`, `C17-021`, `E03-005`, `E07-010` | 18 | 54 |
| 2 | v0.38 | `C22-022` | 3 | 9 |
| 3 | v0.41 | `C02-045`, `C05-027`, `C13-017`, `C13-041`, `C14-044` | 15 | 45 |
| 4 | v0.48 | `C04-117` | 3 | 9 |
| 5 | v0.62 | `C02-047`, `C04-072` | 6 | 18 |
| 6 | v0.64 | `E02-006` | 3 | 9 |
| 7 | v0.65 | `C10-025`, `E03-022` | 6 | 18 |
| 8 | v0.68 | `C04-017`, `C04-045`, `C04-063`, `C06-018`, `C14-040`, `C14-080`, `C17-006`, `C20-005` | 24 | 72 |

- **Pass cap 234** (78 runs × 3). The sub-caps sum to 234.
- **Effective cap** per invocation is `min(sub_cap − this session's earlier spend, 234 − total spent)`, identical to the batch 8 after-fix rule. The sub-cap is not refreshed.
- **Overshoot:** the budget is checked only at the start of a run, and a run can charge up to 9 calls (`MAX_ATTEMPTS_PER_RUN` 3 × up to 3 calls each). So one invocation can exceed its effective cap by at most 8 calls, and the worst case is 242 charged calls.
- **Call-rate reasoning, from recorded rates only:** gold 2.028 calls per run, cu12 1.889, the lever-A segments 2.286, with an allowed maximum of 9 per run. 78 × 2.286 ≈ 178, inside 234.

## 3. Ledger, root and marker

- **Ledger:** `apps/brain/evals/recordings/gold_after/_spend_gold_after.json`, pass `gold-after-change`, `pass_cap` 234. A ledger with any other `pass` or `pass_cap` is refused.
- **Cassette root:** `apps/brain/evals/cassettes/gold_after/<segment_id>/run<N>.json`. It is never `gold`, `batch08_baseline` or `batch08_after`.
- **Policy marker:** `apps/brain/evals/cassettes/gold_after/_policy_marker.json`, holding `{"pass": "gold-after-change", "unmapped_temporal_policy": "flag"}`. It is written before the first call. The cassette loader ignores it.
- The scorer refuses to replay this root under any policy other than the marker's.

## 4. Byte-copy of the unaffected segments

- The 22 gold segments NOT in §1 are byte-copied from the gold root into this pass's root by a separate offline subcommand of the recorder. It makes no model call and imports no corpus code. The reviewer runs it; it is not run when it is built.
- At `789dc93` that is 64 cassettes. Missing runs stay missing: `C04-144` has run 1 only, and runs 2 and 3 are not filled. Nothing is recorded outside §1.
- **Refusals:** the copy refuses to overwrite any existing file. It also refuses if a copied file differs byte-for-byte from its source afterwards, or if a cassette header's `segment_id`, `run`, `model_id`, `prompt_version` or `segment_sha256` disagrees with the committed items.
- **Disclosure, not refusal:** `guideline_version` is checked against the segment's item stamps and reported by count (matches all items, some, or none). The scorer already handles a guideline-only mismatch per item (F16). Measured at `789dc93` over the 64: 55 all, 3 some, 6 none.

## 5. Fixed settings and guards

- `MODEL_ID` `openai/gpt-oss-120b`, `PROMPT_VERSION` `v3`, `RUNS` 3, `EXPECTED_TPM` 8000. `MAX_FATAL_SEGMENTS` 5 (about 2 of 6, as in the template, scaled to 26). `KNOWN_FATAL` is empty.
- **Guards** carried from the batch 8 after-fix recorder:
  - foreign cassettes in scope refuse a live start;
  - no resume: a root cassette for a scope segment, or any ledger invocation or spend, refuses;
  - the gold, `batch08_baseline` and `batch08_after` roots are refused as this pass's root;
  - a mock cassette in the gold root or in this root refuses a live start;
  - a marker for another policy or pass, or any stray file, refuses;
  - the PENDING refusal and the exactly-one-token-line gate;
  - the TPM gate;
  - fixed scope.
- **Stray files:** the root may hold only this pass's marker, scope cassettes and the byte-copied cassettes of the 22 unaffected segments.
- A halted pass is not resumed; a top-up is its own pass.

## 6. Sampling caveat

Every re-recorded cassette is a fresh model sample. Differences from the gold root therefore mix the code effect of `"flag"` with sampling variation, and this pass cannot separate the two. Every report of this pass states that.

## 7. Scoring and reporting

- Scoring call: `run_published(cassette_root=apps/brain/evals/cassettes/gold_after, unmapped_temporal_policy="flag", ...)`.
- It is reported as a separate line under this root's own name (`gold_after`), with the sampling caveat. It is never pooled with the published criterion-2 figures.
- The published figures stay defined on the gold root and never move: in force 11/35, all-items 15/70, cassette-unscoreable 9, over 79 items and 48 segments.
- **Open item:** this root may change which items are cassette-unscoreable, while the published figures stay defined on the gold root.

## 8. Post-recording verification and pins (later tasks)

- Replaying the byte-copied segments under `"flag"` must equal their legacy replay. A mismatch is a STOP.
- The cassettes, the ledger and the marker are hash-pinned in their own commit after recording.

## 9. CI forecast rule

As in the template: the last green CI figure plus tests added minus tests removed, with the skip count, written before dispatch.

## 10. Live gate and approval token

- The recorder defaults to a plan-only dry run. It reaches the live path only with `--live` and an `--approval-token` equal to the single token line of this committed file. A token equal to `PENDING` is refused.
- **This file carries zero approval-token lines.** A later approval commit adds the token, once the reviewer approves. Approving the live run also approves the provider reachability request inside the live path (`catalogue_check`).

## Reviewer rulings 2027-01-01

- **Ruling 1: settings accepted as pre-registered.** `MAX_FATAL_SEGMENTS` 5; the mixed-stamp exemptions at each segment's existing gold stamp (`C04-117` v0.48, `C11-094` v0.28, `C14-076` v0.28, `E02-006` v0.64); 8 sessions by stamp (cu12 precedent); cap 234.
- **Ruling 2: offline copy step.** Of the 64 byte-copied cassettes, 9 have a guideline stamp that matches only some items (3) or no item (6). These 9 are COPIED AND DISCLOSED under the F16 rule: not refused and not re-recorded. The gold scope stays the 26 segments in §1.
- No approval token exists for this pass; it gets its own token in a later approval commit.

## Clarification (2027-01-02): no-resume is per session

- For this 8-session pass, no-resume applies PER SESSION. A live start of session N is refused if session N's own segments already hold cassettes in `cassettes/gold_after`, or if the ledger already has a `sessionN-*` entry or spend for session N. Other sessions' cassettes and ledger spend do not refuse it.
- The pass-wide cap arithmetic is unchanged: the effective cap is the minimum of session N's sub-cap remaining and the pass cap (234) remaining.
- The change (`guard_no_resume` in `run_recording.py`) was made before any live call of this pass.
- The reviewer's plan and mock runs (plan, session 1, session 8) were clean and are unaffected; the mock path does not reach this guard.

## Approval (2027-01-02)

- **Pass:** `gold-after-change`; 8 sessions by stamp; 26 segments x 3 runs = 78 runs; policy `"flag"`; pass cap 234 calls, worst case 242 charged calls.
- **Execution:** by the reviewer in his own terminal, one session at a time, with a paste-back check between sessions. The offline copy step (`--copy-unaffected`) is run by the reviewer before session 1.
- **No resume** (per session, see the 2027-01-02 clarification above): a halted session is not re-run under this token. No outcome-conditioned stopping.
- **Scope:** this approval covers this pass only. The token below is fresh; `B8-BASELINE-20261231` and `B8-AFTER-20270101` are consumed and never reused. It is not a secret; it only makes an accidental live start impossible.

APPROVAL_TOKEN: G-AFTER-20270102

## Amendment (2027-01-02): make-up sessions 9 and 10

- **Why.** Sessions 1-8 were recorded live by the reviewer. 8 of the 78 pre-registered runs are missing:
  - Session 1: `C17-021` has no runs. The provider returned HTTP 400 on its run 1, and the segment was isolated in the session 1 ledger entry.
  - Session 8: the session crashed on a database connection fault before its ledger entry was written. Run 3 is missing for `C06-018`, `C14-040`, `C14-080`, `C17-006` and `C20-005`; runs 1 and 2 exist for all five, and `C04-063` has runs 1-3.
- **Scope, selected by absence only (never by any result):**
  - Session 9: stamp `v0.28`, `C17-021` runs 1, 2 and 3, sub-cap 9.
  - Session 10: stamp `v0.68`, `C06-018`, `C14-040`, `C14-080`, `C17-006` and `C20-005`, run 3 only, sub-cap 15.
  - Make-up cap 24 (9 + 15). These 8 runs are inside the 78 pre-registered runs, so the pass cap stays 234 and the effective-cap rule is unchanged.
- **Preconditions (refused otherwise):**
  - Session 9: no `C17-021` directory in the root.
  - Session 10: run1 and run2 present and run3 absent for each of its five segments.
- **No resume, per session.** A make-up session is refused if any of its own (segment, run) cassettes exists, or if the ledger has an entry or spend under its own `sessionN-` prefix.
- **No outcome-conditioned stopping.** The reviewer runs the make-up sessions in his own terminal, one at a time, with a paste-back check between them.
- **Approval.** Given later, under a separate `MAKEUP_TOKEN` line with its own fresh value, in a later commit. The main pass's single `APPROVAL_TOKEN` line is not valid for sessions 9 and 10, and the make-up line is not valid for sessions 1-8.
- **Ledger kept as written.** `_spend_gold_after.json` stays byte-unchanged, as the recorder wrote it, and is hash-pinned later. It shows `pass_calls_used` 88 and has no session 8 entry. The actual session 8 figures are recorded here instead:
  - 19 runs recorded.
  - The crash came at the start of `C06-018` run 3, before any model call.
  - About 34 calls by per-run counts; 35 agent-run rows were removed at teardown.
  - The true pass spend is about 122-123 of 234, against 88 in the ledger.
- **Recorder change made for these sessions:** a session that raises while live now still writes its ledger entry, with `halted` set to the exception class name only, and then re-raises.
- **Unrecorded segments.** An item whose segment stays unrecorded in this root after the make-up sessions is cassette-unscoreable in this root.

## Make-up approval (2027-01-02)

- **Scope:** make-up sessions 9 and 10 only (see the 2027-01-02 amendment above): 8 runs, make-up cap 24, inside pass cap 234.
- **Execution:** by the reviewer in his own terminal, one session at a time, with a paste-back check between them.
- **No resume** (per session); no outcome-conditioned stopping.
- **Coverage:** this approval covers these two sessions only. The token below is fresh; `B8-BASELINE-20261231`, `B8-AFTER-20270101` and `G-AFTER-20270102` are never reused. It is not a secret; it only makes an accidental live start impossible.

MAKEUP_TOKEN: G-MAKEUP-20270102

## Session 8-10 outcome annotations (2027-01-02)

Append-only. No earlier text is changed.

- **Session 8 (stamp `v0.68`):**
  - Stopped on a database connection fault (`OperationalError`, then `ProgrammingError`) at the start of `C06-018` run 3, before any model call.
  - 19 runs recorded: runs 1 and 2 of the 8 segments, plus run 3 of `C04-017`, `C04-045` and `C04-063`. About 34 calls by per-run counts.
  - No ledger entry was written. The ledger file is kept byte-unchanged by ruling, so its `pass_calls_used` (107) understates the real spend.
- **Session 9 (make-up, stamp `v0.28`):** `C17-021` runs 1 to 3 recorded, 4 calls, no HTTP 400 this time. This closes the session 1 isolation (HTTP 400 on `C17-021` run 1).
- **Session 10 (make-up, stamp `v0.68`, sub-cap 15):**
  - Run 3 of `C06-018` and `C17-006` recorded (calls 2 and 1).
  - Run 3 of `C14-040` and of `C14-080` FAILED after 3 attempts each.
  - HARD HALT at 15/15 calls, so run 3 of `C20-005` was never attempted.
  - Ledger entry: `recording_calls` 15, `invocations` 2, `isolated` empty, `halted` set to the budget message.
- **Read-only code diagnosis (2027-01-02):**
  - A FAILED line can only come from 3 consecutive HTTP 429 refusals: `apps/brain/evals/harness/record.py` has `MAX_ATTEMPTS_PER_RUN` at line 45, the attempt loop at lines 199-216 and FAILED at lines 204-207. So the 7 discarded attempts (3 + 3 + 1) were 429s.
  - Discarded attempts' calls are charged (`record.py:157-161`). The printed `calls=` on a FAILED line is 0 by default (`record.py:110, 205`). 12 of the 15 calls went on discarded attempts.
  - Which limit was hit, and the retry-after values, are not recoverable because they are not stored.
  - The `"flag"` policy cannot produce a FAILED line; it can only add repair calls.
- **Spend (approximate):** the real pass spend is about 141 to 142 of the 234 cap (ledger 107 plus session 8's unledgered 34 or 35). The cap was not exceeded.
- **RULING (reviewer, 2027-01-02):**
  - The three remaining gaps are accepted and disclosed. There is no top-up pass, and no further live session is approved.
  - The gold after-change root holds 75 of the 78 target runs. Run 3 of `C14-040`, `C14-080` and `C20-005` is absent, so those three segments score on 2 runs.
  - The separate, existing `C04-144` gap (run 1 only, from the old gold root) stands as recorded in §4 and is not repeated here.
