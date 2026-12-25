# Catch-up recording pass for the 12 no-cassette segments (`cu12`): pre-registration

**PRE-REGISTERED, written 2026-12-24/25, before any result exists. Not approved for spend. Not runnable:** this file holds no approval-token line, and the recorder refuses unless it finds exactly one (§10).

## Rulings (reviewer, 2026-12-24 and 2026-12-25)

- **S-split.** This pass is the 12-segment catch-up only. Batch 8 is a later, separate pass, with its own draw, annotation, pre-registration, ledger, cap and token.
- **S-segments and stamps.** Each segment is recorded under the session stamp of the items it serves, so a cassette is never stamped differently from its items (F16). The stamp is a label, not a different prompt (§6). There are five sessions, one per stamp, in ascending stamp order (§2).
- **S-C10016 (exemption, ruled here rather than left as a silent code change).** `C10-016` holds `C10-01` (v0.48) and `C10-02` (v0.44). It is recorded at **v0.48**. The recorder exempts it from the single-stamp check and nothing else. The exemption asserts that exactly `C10-01` (v0.48) and `C10-02` (v0.44) are the items on it. **`C10-02` stays stale and unscoreable by ruling.** Any other segment with mixed stamps still refuses, as in batch07 (`MIXED_STAMP_EXEMPTIONS` in `run_recording.py`).
- **S-cap.** The pass cap is **156** calls, which is 13 charged calls per segment × 12 segments. The sub-caps (§2) sum to 156. The pass id is **`cu12`**.
- **S-token.** This document contains no approval-token line. The reviewer supplies the token at approval, and it is added in a separate small commit. The recorder's token check is not changed.
- **S-fatal (2026-12-25).** `MAX_FATAL_SEGMENTS = 3` is kept for this pass.
- **Registries.** The six registries committed in `18f34d6` are the scoring registries for these items (C05, C06, C10, C13, C20, E08).

## 1. The 12 segments

The table is computed from the committed items and registries as plain files. `sha256` is the digest of the items' `segment_text`; every item on a segment carries the same text.

| session stamp | segment | doc | stratum | chars | segment_text sha256 (16) | items (item stamp; in force) | registry | registry sha256 (16) |
|---|---|---|---|---|---|---|---|---|
| v0.41 | `C05-027` | C05 | standard | 250 | 6f854c001b6b3727 | `C05-01` (v0.41; yes) | `evals/registry/C05.json` | 998fce06cb149b66 |
| v0.41 | `C06-016` | C06 | standard | 262 | 871a71a8954b8de2 | `C06-01` (v0.41; yes) | `evals/registry/C06.json` | 65846fbb1950a3ab |
| v0.41 | `C13-017` | C13 | standard | 1666 | 8fd3978b565a7634 | `C13-01` (v0.41; yes), `C13-02` (v0.41; no) | `evals/registry/C13.json` | 159237bb8df0bfaa |
| v0.41 | `C13-041` | C13 | standard | 362 | b940f5d55b11acd8 | `C13-03` (v0.41; no) | `evals/registry/C13.json` | 159237bb8df0bfaa |
| v0.41 | `E08-005` | E08 | standard | 212 | 880dc9f402858f3e | `E08-01` (v0.41; yes) | `evals/registry/E08.json` | 6bba6b09f74c53b6 |
| v0.48 | `C10-016` | C10 | hard | 665 | 84b4f8dd681b31f7 | `C10-01` (v0.48; no), `C10-02` (**v0.44**; no) | `evals/registry/C10.json` | c098730433b5841e |
| v0.62 | `E08-016` | E08 | standard | 495 | b32775731e51910a | `E08-02` (v0.62; yes), `E08-03` (v0.62; yes), `E08-04` (v0.62; no) | `evals/registry/E08.json` | 6bba6b09f74c53b6 |
| v0.65 | `C10-025` | C10 | hard | 333 | ddb713fb0ff59fe9 | `C10-03` (v0.65; yes) | `evals/registry/C10.json` | c098730433b5841e |
| v0.68 | `C05-032` | C05 | standard | 315 | ac0da742a3adc037 | `C05-02` (v0.68; no) | `evals/registry/C05.json` | 998fce06cb149b66 |
| v0.68 | `C06-018` | C06 | standard | 274 | bf9d0df2a77dbd39 | `C06-03` (v0.68; no) | `evals/registry/C06.json` | 65846fbb1950a3ab |
| v0.68 | `C06-051` | C06 | standard | 648 | d47a114e58720b51 | `C06-02` (v0.68; no) | `evals/registry/C06.json` | 65846fbb1950a3ab |
| v0.68 | `C20-005` | C20 | hard | 236 | e0b5118a2bc9f63e | `C20-01` (v0.68; no) | `evals/registry/C20.json` | d250740f665128de |

- There are 16 items on 12 segments, and none of the segments has a cassette today. Stratum is `xref_pct >= 20` in `docs/eval/corpus_manifest.json`.
- Every registry file was committed in `18f34d6`.

## 2. Sessions, caps and the effective-cap rule

| # | stamp | segments | runs | sub-cap |
|---|---|---|---|---|
| 1 | v0.41 | 5 | 15 | 65 |
| 2 | v0.48 | 1 | 3 | 13 |
| 3 | v0.62 | 1 | 3 | 13 |
| 4 | v0.65 | 1 | 3 | 13 |
| 5 | v0.68 | 4 | 12 | 52 |
| | | **12** | **36** | **156** |

- **Pass cap 156 binds.** The sub-caps sum exactly to the pass cap.
- **Rationale (S-cap).** The structural per-run maximum is **9 charged calls** (3 attempts × 3 calls). The `rec13` pass charged 86 calls with no 429 retries recorded in its ledger: 39 runs at a mean of 2.21 calls per run and 6.6 per segment. So 13 per segment is about twice the central estimate. **The cap is a ceiling, not a purchase.** If retries are heavy, a cap-halt is still possible, and continuing would then need a ruled extension.
- **Recorded responses per run: at most 3.** That is 1 extraction plus up to 2 repairs, from `graphs/repair.py:11`: *"max_repairs = 2, i.e. 3 total compile attempts"*.
- **Charged calls per run: at most 9.**
  - `MAX_ATTEMPTS_PER_RUN = 3` (`harness/record.py:45`); a 429 is retried (`:199-210`).
  - *"Charged even on failure: a 429'd call still consumed budget"* (`:158-162`).
  - A 429'd attempt's partial recording is discarded (*"Guarantee 3"*, `:202`).
- **Effective cap per session invocation** is `min(sub_cap − this session's earlier spend, 156 − total spent)`. This is unchanged from `rec13` (`run_recording.py`, `effective_cap`). A resumed session's sub-cap is not refreshed.
- **Overshoot bound, derived from the code.**
  - The budget is checked only at the start of a run (`record.py:189-193`). `Budget.charge` deliberately does not raise (`record.py:85-95`).
  - So a run that starts with one call of budget left can charge up to 9 calls. **A session invocation can therefore exceed its effective cap by at most 8 calls.**
  - The next invocation's effective cap is then ≤ 0, and it halts with no call. So **the whole pass can exceed 156 by at most 8 (≤ 164 charged calls).**
  - An invocation that overshoots its sub-cap but not the pass cap uses up pass budget; it does not exceed the pass cap.
  - The catalogue check is a provider request, but the ledger records it as `catalogue_calls_charged: 0`.

- **Correction to batch07.** `batch07/PREREGISTRATION.md` §8 states that a run can overshoot its effective cap by at most 2 calls. That is wrong once 429 retries are counted; the bound is 8 (above). The batch07 file is not modified; the correction is a dated entry in `docs/TECH_DEBT.md` (2026-12-25).

## 3. Runs and fixed settings

**3 runs per segment.** These settings are recorded and must not change during the pass. They were verified against the current files on 2026-12-25:
- model `openai/gpt-oss-120b` (`MODEL_ID`);
- prompt `extraction` **v3** (`PROMPT_VERSION`), the committed default, not injected:
  - `prompts/extraction/v3.yaml` sha256 `7f6850da51124a020e2b59a5ce62c51c9a693146f883915f1f2509bd2365a34c`;
  - `prompts/registry.yaml` sha256 `9fc7a528d16553253917d238a97148e2631a5b34cb1ac0909ecfae6ecfae8e12`, which stays byte-unchanged;
- temperature **0.0** (`v3.yaml`, `model_constraints.temperature: 0.0`), sent as `run_pipeline` sends it, with no seed;
- no `max_tokens`, so the provider default applies, as in every existing gold cassette;
- the stamp per session as in §2.

Guideline §6.1 applies unchanged: *"Do not change the completion cap, temperature, prompt, or any other request parameter to obtain the missing run."*

## 4. Retries, short runs and failed runs

- **429 (rate limited).** Retried up to `MAX_ATTEMPTS_PER_RUN = 3` with backoff. **Every attempted call is charged**, including the calls of a 429'd attempt. The partial recording of a 429'd attempt is discarded, not resumed.
- **Any other HTTP error is fatal for that segment, which is isolated; it is not fatal for the session.** The session halts once `MAX_FATAL_SEGMENTS = 3` segments have failed. That threshold is carried from the 2026-10-09 ruling and kept for this pass by ruling S-fatal.
- **No segment is pre-declared fatal** (`KNOWN_FATAL` is empty).
- **Short runs (F40).** A segment that ends with fewer than 3 runs is reported on the runs it has, with the run count and reason inline (§6.1). No request setting is changed.
- **Resume only on explicit reviewer approval.** A resume skips any run whose cassette exists and verifies (`record.py` `_already_good`).
- **Guards.**
  - A dry-run cassette in the gold root refuses a live start (`guard_gold_root_clean`).
  - A foreign cassette in scope refuses a live start (`guard_foreign_cassettes`).
  - The TPM gate halts if no rate-limit header is observed, or if it is not 8,000 (`assert_tpm_or_halt`).

## 5. Prompt v3 and the staling caveats

- **v3 is clean.** F42 says `v1`-`v3` and both repair prompts are clean; F42 is a `v4` caveat only.
- **Stated cost.** A later F14 or `v4` flip would stale these cassettes too. Today 105 gold run files sit on 36 segments; if this pass completes, a flip would stale up to 141 run files on 48 segments.

## 6. Known hazards

- **The stamp is a label.** No guideline text is sent to the model; `src/` never reads the guideline. The v3 prompt is sent identically in every session, and the per-session stamp only labels the cassette for F16's per-item check.
- **`C10-02` stays stale by ruling (S-C10016).** Its v0.44 stamp cannot match a v0.48 cassette, so it remains cassette-unscoreable. This is reported, not fixed.
- **Registries are not hashed into cassettes.** `cassette.verify` checks only `segment_sha256`, `model_id`, `prompt_version` and `guideline_version`. A later registry change therefore does not stale a cassette, but it can change scoring.
- **`C06-02`** has a non-blocking R5 `MISSING_FIELDS DISAGREEMENT` (`Merchant` resolves, but the item lists `obligor` in `missing_fields`). It is report-only by ruling.
- **Corpus loading.** The live and mock paths call `batch0506`'s `pool_segments()`, which loads `evals/corpus.py`. The plan-only mode does not.
- **Privacy and secrets.**
  - `.env` is sourced only inside the launching subshell, with `OPENAI_API_KEY` unset. No key, `.env` content or variable value is printed, echoed or logged.
  - Logs and transcripts are scanned for the key prefix, `Authorization`/`Bearer`, database URLs and passwords before any report, each with a positive control.
  - Replay scoring uses `GROQ_API_KEY=replay-placeholder-not-a-key`.
  - The privacy plugin's refusal of `corpus.py` loads outside the recorder is not worked around.

## 7. Mechanical effect on the figures: denominators only

This section is computed from the committed items, `gap_kinds.in_force_scope` and the F16 rule (an item counts only if its stamp equals its cassette's). It assumes every segment reaches 3 runs at its session stamp.

| | today | after |
|---|---|---|
| items made cassette-scoreable | — | **+15** (`C10-02` stays stale) |
| cassette-unscoreable | **24/79** | **9/79** |
| in-force denominator | **28** | **35** (+7) |
| all-items denominator | **55** | **70** (+15) |

- **+7 in force:** `C05-01`, `C06-01`, `C10-03`, `C13-01`, `E08-01`, `E08-02`, `E08-03`.
- **+8 out of force:** `C05-02`, `C06-02`, `C06-03`, `C10-01`, `C13-02`, `C13-03`, `C20-01`, `E08-04`.
- **No numerator is forecast.** Both figures will be reported as measured by a real `run_scoring.run()`.
- The remaining 9 unscoreable are the 8 stale-stamp items plus `C10-02`.
- No currently scored item sits on any of the 12 segments, so recording stales no scored item.

## 8. Complete, partial and failed

- **Complete session:** every segment in it has 3 runs whose cassettes exist and verify at the session's stamp, and the session did not halt.
- **Partial session:** at least one cassette was written, but some runs were not obtained. Causes are a cap halt, an isolated fatal segment, or a halt at `MAX_FATAL_SEGMENTS`. The cassettes written are kept, and the missing runs are reported per §6.1.
- **Failed session:** no cassette was written. Causes are a catalogue halt, the mock or foreign-cassette guard, an effective cap ≤ 0, a TPM halt before any run was kept, or every attempted run failing.
- **A cap hit mid-segment finishes the run in progress and then halts.** The overshoot is bounded by §2: at most 8 calls, because a run can charge up to 9 including 429 retries.
- **No partial cassette is ever written** (*"Guarantee 2: written now"*).

## 9. CI forecast rule

Before each push, the expected CI result is stated as the last green baseline plus tests added minus tests removed, with the skip count. The full local `tests/evals` suite is run first. A run counts only when its `headSha` equals the pushed HEAD, the pytest summary line is read from the log, and failing steps are counted via the jobs API.

A recording commit adds cassettes. That changes the scorer figures, which tests may pin, so its forecast must name every pin that moves before the push.

## 10. Live gate and approval token

The recorder defaults to a plan-only dry run. It reaches the live path only with `--live` and an `--approval-token` equal to the single token line of this committed file. The token is not a secret, and recording it does not approve spend.

**No live run may start until the reviewer supplies the approval-token line. It is added in a separate small commit after approval.** This draft deliberately contains none. With zero such lines, `read_approval_token` raises *"REFUSING: expected exactly one APPROVAL_TOKEN line"* before any client is constructed.

Approved by the reviewer on 2026-12-25 for cap 156 and the sub-caps in section 2; session 1 only is approved to run first, and each later session needs its own approval. The approval token line follows.

APPROVAL_TOKEN: cu12-s1s5-cap156-2026-12-25

## 11. Preconditions still unmet when this was written

- **Reviewer spend approval** for cap 156 and the sub-caps in §2: unmet.
- **The approval-token line** (§10): absent by ruling (S-token).
- **`MAX_FATAL_SEGMENTS = 3`** kept for this pass by ruling S-fatal (2026-12-25): met.
- **The model catalogue check** (`GET /openai/v1/models`, a provider request inside the live path): unmet. Approving the live run approves that request.
- **This file, then the recorder copy, committed** to `apps/brain/evals/recordings/cu12/`, in that order (the recorder's docstring requires the pre-registration to be committed first); the approval token is part of neither commit.
