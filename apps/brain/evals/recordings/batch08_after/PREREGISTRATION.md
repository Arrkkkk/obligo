# Batch 8 after-fix recording pass: pre-registration

Written 2027-01-01 at `e41a462`, before this pass's recorder exists. This is the AFTER-FIX pass for batch 8 (ruling B1 in `../batch08/PREREGISTRATION.md`). It records the same six batch 8 segments again, this time under the opt-in compile policy `unmapped_temporal_policy="flag"` (commits `9330345`, `f195b87`). Nothing in this file authorises a live call; see §9.

## Rulings

- **Pass id:** `batch08-after-fix`. It is a separate pass from `batch08-baseline`, with its own pre-registration (this file), ledger, cap, cassette root, policy marker and approval token.
- **Policy:** `"flag"`, passed explicitly to `run_pipeline` by the recorder and to the scorer. The gold cassette root and the baseline root keep replaying under the legacy default `"quarantine"`.
- **Scope:** the six segments `C14-122`, `C14-056`, `C03-097`, `C14-132`, `C03-196`, `C14-149` × 3 runs = 18 runs, at guideline v0.68. The recorder refuses any other segment set or run count. For items and tags, see `../batch08/PREREGISTRATION.md` §1; they are not restated here.
- **Both after-change passes are pre-committed, whatever the outcome.** This pass runs first. The gold after-change pass follows whatever this pass shows: 26 segments, 78 runs, cap 234, with its own root, ledger, token and pre-registration, in a later task. There is no outcome-conditioned stopping rule, no extension and no early stop for either pass.
- **Guideline** stays v0.68 and unchanged. No gold item, tag, registry or cassette is edited. The batch 8 freeze pins (`b309152`) stand.

## 1. Cap and call-rate reasoning

- **Pass cap 54** (18 runs × 3). One session, with the session cap equal to the pass cap.
- **Reasoning, from the template's own pre-result text only** (`../batch08/PREREGISTRATION.md` line 14): calls per run measured 2.028 over all gold cassettes (141 runs / 286 calls), 1.889 on cu12 (36 / 68), and 2.286 on the seven lever-A segments (21 / 48).
- Under `"flag"`, a candidate whose only fault is an unmappable temporal compiles on the first attempt and makes no repair call. So the per-run rate is not expected to exceed the lever-A rate. 18 × 2.286 ≈ 41, inside 54.
- **Effective cap** per invocation is `min(sub_cap − this session's earlier spend, 54 − total spent)`, the same rule as the template. **Overshoot:** at most 8 calls, as in the template's §2, so the worst case is 62 charged calls.

## 2. Ledger, cassette root and policy marker

- **Ledger:** `apps/brain/evals/recordings/batch08_after/_spend_after.json`, pass `batch08-after-fix`, `pass_cap` 54. Its name cannot collide with `_spend_baseline.json`. The recorder refuses a ledger whose `pass` or `pass_cap` differs.
- **Cassette root:** `apps/brain/evals/cassettes/batch08_after/<segment_id>/run<N>.json`. It is never the gold root and never `batch08_baseline`.
- **Policy marker:** `apps/brain/evals/cassettes/batch08_after/_policy_marker.json`, holding `{"pass": "batch08-after-fix", "unmapped_temporal_policy": "flag"}`. The recorder writes it before the first call. The cassette loader reads only `<segment_id>/run<N>.json`, so it ignores the marker.
- The scorer (`evals/harness/run_scoring.py`) refuses to replay a root whose marker names a different policy from the one requested. A root without a marker behaves exactly as today.
- **Pinning:** the cassettes, the ledger and the marker are hash-pinned in their own commit after recording, not before.

## 3. Fixed settings

`MODEL_ID` `openai/gpt-oss-120b`, `PROMPT_VERSION` `v3`, `RUNS` 3, `EXPECTED_TPM` 8000, guideline v0.68, `MAX_FATAL_SEGMENTS` 2 (2 of 6), `KNOWN_FATAL` and `MIXED_STAMP_EXEMPTIONS` empty. Run order is run 1 over all six segments, then run 2, then run 3.

## 4. Guards (carried from the template, plus this pass's own)

- foreign cassettes in scope refuse a live start;
- no resume: a live start refuses if the root holds any cassette for a scope segment, or the ledger records any invocation or spend;
- the baseline root and the gold root are refused as this pass's root;
- a dry-run (mock) cassette in the gold root or in this pass's root refuses a live start;
- the PENDING refusal and the exactly-one-token-line gate;
- `MAX_FATAL_SEGMENTS` 2 halts the session;
- the TPM gate halts if no rate-limit header is observed, or if it is not 8,000;
- a marker naming a different policy or pass, or any file at the root that is neither this pass's marker nor a scope cassette, refuses a live start;
- a segment set other than the six above, or a run count other than 3, is refused.
- **Halt messages:** the template's two halt messages (its lines 317 and 393) still say to resume only on reviewer approval. That is stale under the no-resume ruling. This pass's copy says instead that a halted pass is not resumed and a top-up is its own pass. The baseline recorder is unchanged.

## 5. Sampling caveat

Every after-fix cassette is a fresh model sample. Differences from the baseline therefore mix the code effect of `"flag"` with sampling variation, and this pass cannot separate the two. Every report of this pass states that.

## 6. Scoring and reporting

- Scoring call: `run(only_batches={"batch08"}, cassette_root=apps/brain/evals/cassettes/batch08_after, unmapped_temporal_policy="flag", ...)`.
- It is reported as a separate line under this root's own name (`batch08_after`), beside the baseline line and never pooled with it. It is never pooled with the published criterion-2 figure.
- Both denominators are stated, as in the template.
- `run_published()` is unchanged: in force 11/35, all-items 15/70, cassette-unscoreable 9, over 79 items and 48 segments.

## 7. Complete, partial and failed

As defined in the template's §8, applied to this root. A partial or failed pass is scored on what exists. Any top-up is its own pass, with its own pre-registration, ledger, cap and token.

## 8. CI forecast rule

As in the template's §9: the last green CI figure plus tests added minus tests removed, with the skip count, written before dispatch. A cassettes commit adds +0 tests unless a pin moves.

## 9. Live gate and approval token

- The recorder defaults to a plan-only dry run. It reaches the live path only with `--live` and an `--approval-token` equal to the single token line of this committed file. A token equal to `PENDING` is refused.
- **This file carries zero approval-token lines.** The gate accepts any value equal to the line, including `PENDING`, so no placeholder is written. A later approval commit adds the token, once the reviewer approves a live session.
- Approving the live run also approves the provider reachability request made inside the live path (`catalogue_check`).

## 10. Preconditions still unmet

- the recorder `apps/brain/evals/recordings/batch08_after/run_recording.py` (a later commit);
- the reviewer's mock-pipeline run in their own terminal;
- the reviewer's live approval and the token line.

## Approval 2027-01-01

- **Approved:** ONE live session for this pass, session 1 of `recordings/batch08_after`: 6 segments × 3 runs = 18 runs, policy `"flag"`, cap 54, worst case 62 charged calls, at `openai/gpt-oss-120b`, prompt `v3`, guideline v0.68.
- Approved by the reviewer; the live run is executed by the reviewer in his own terminal; approval covers this pass only. The gold after-change pass needs its own approval and token.
- **Cassette root:** `apps/brain/evals/cassettes/batch08_after/` only. No resume: a halted or partial pass is not continued under this token.
- **The token** below is fresh. The baseline token is consumed and never reused. It is not a secret; it only makes an accidental live start impossible.

APPROVAL_TOKEN: B8-AFTER-20270101
