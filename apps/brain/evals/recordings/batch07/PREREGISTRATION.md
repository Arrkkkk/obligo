# Recording pass for the 13 never-recorded segments: pre-registration

**Written 2026-12-08, before any result exists and before any code change for this pass.**

**THIS DOCUMENT AUTHORIZES NO SPEND.** It authorizes no provider request of any kind, including the model catalogue check (§11). Spend approval will be a separate reviewer message.

**Location.** It follows the established pattern for pre-registrations (`evals/probes/temporal_v4/PREREGISTRATION.md`, `evals/probes/f14_v5/PREREGISTRATION.md`). It also follows the 2026-10-09 recording precedent, *"Pre-registration (tiers, reading rule, expected failures) was committed in **`162fe22`**, **before any live call**"* (`evals/recordings/batch0506/RESULTS.md:7-9`). `162fe22` recorded it in `CLAUDE.md`. Debt-style records now go in `docs/TECH_DEBT.md`, so this pass uses its own file.

**Reviewer rulings this records (2026-12-08):**
- **S1.** Each segment is recorded at its own items' guideline stamp. No restamp and no backdating. There is one session per stamp, five in all. Precedent: `E02-006` was recorded at **v0.64** on reviewer ruling (`batch0506/RESULTS.md:3-5`: *"`E02-006` recorded at **v0.64**, so `E02-02` fails F16's per-item check **by design** and is **not restamped**"*).
- **S2.** Overall cap **92** calls, with five sub-caps. This is the figure to pre-register; it is not yet approval to spend.
- **S3.** Record on prompt **v3** now.
- The scope is fixed by the earlier ruling R3 (`docs/TECH_DEBT.md`, 2026-12-08).

## 1. The 13 segments

| segment | doc | stratum | chars | items | stamp | registry |
|---|---|---|---|---|---|---|
| `C04-055` | C04 | hard | 377 | `C04-17` | v0.68 | yes |
| `C04-063` | C04 | hard | 1213 | `C04-18`, `C04-19`, `C04-20` | v0.68 | yes |
| `C14-040` | C14 | standard | 349 | `C14-10` | v0.68 | yes |
| `C14-080` | C14 | standard | 788 | `C14-11`, `C14-12` | v0.68 | yes |
| `C02-047` | C02 | standard | 965 | `C02-05`, `C02-06`, `C02-07` | v0.62 | yes |
| `C04-051` | C04 | hard | 1826 | `C04-07` | v0.62 | yes |
| `C04-072` | C04 | hard | 1099 | `C04-08` | v0.62 | yes |
| `E01-042` | E01 | hard | 1486 | `E01-02`, `E01-03` | v0.62 | yes |
| `E03-057` | E03 | hard | 647 | `E03-02`, `E03-03` | v0.62 | yes |
| `C04-139` | C04 | hard | 207 | `C04-04`, `C04-05` | v0.48 | yes |
| `C02-045` | C02 | standard | 242 | `C02-04` | v0.41 | yes |
| `C14-044` | C14 | standard | 607 | `C14-04`, `C14-05` | v0.41 | yes |
| `C22-022` | C22 | hard | 737 | `C22-02` | v0.38 | yes |

- 22 items. Each segment's items carry exactly one stamp, so every cassette is valid for every item on its segment.
- None of the 13 has a cassette today.
- Measured by `/private/tmp/claude-501/s/192213289759/scratchpad/sizing.py` against the committed items, registries and the 1,547-segment pool.

## 2. Sessions, caps and the effective-cap rule

Sessions run in this order. Each is one process at one `guideline_version`.

| # | stamp | segments | runs | calls at 1/2/3 per run | sub-cap |
|---|---|---|---|---|---|
| 1 | v0.68 | `C04-055`, `C04-063`, `C14-040`, `C14-080` | 12 | 12 / 24 / 36 | **32** |
| 2 | v0.62 | `C02-047`, `C04-051`, `C04-072`, `E01-042`, `E03-057` | 15 | 15 / 30 / 45 | **39** |
| 3 | v0.48 | `C04-139` | 3 | 3 / 6 / 9 | **10** |
| 4 | v0.41 | `C02-045`, `C14-044` | 6 | 6 / 12 / 18 | **17** |
| 5 | v0.38 | `C22-022` | 3 | 3 / 6 / 9 | **10** |
| | | **13** | **39** | **39 / 78 / 117** | sum **108** |

- **The overall cap of 92 binds.** The sub-caps sum to 108, as 38/38/12 summed to 88 against 80 on 2026-10-09.
- **Effective cap per session invocation**, as the 2026-10-09 code enforces it (`batch0506/run_recording.py:287-289`):
  ```
  remaining_sub = sub_cap - prior
  effective = min(remaining_sub, PASS_CAP - spent)
  ```
  For this pass that is **`min(sub_cap − this session's earlier spend, 92 − total spent)`**.
- The pass keeps its **own fresh ledger**. The 2026-10-09 pass's 63 calls and its cap of 80 are not carried over.
- **A resumed session's sub-cap is not refreshed** (`batch0506/run_recording.py:235-238`): *"a resumed session's sub-cap is NOT refreshed … Without this, `min(sub_cap, PASS_CAP - spent)` would have granted a full fresh 38 on resume, so the sub-cap would have been per-ATTEMPT rather than per-SESSION"*.
- **The order matters under the cap.** If sessions 1 and 2 each spend their full sub-caps (71), session 3 gets min(10, 21) = 10 and session 4 gets min(17, 11) = 11. Session 5 then gets 0 and halts with no call.
- **Basis for the range:** 66 gold run files on 23 segments. Calls per run: min 1, median 2, mean 2.0000, max 3, distribution {1: 18, 2: 30, 3: 18}.

## 3. Runs and fixed settings

**3 runs per segment.** These settings are recorded and must not change during the pass:
- model `openai/gpt-oss-120b`;
- prompt `extraction` **v3**, the committed default, not injected; `registry.yaml` stays byte-unchanged;
- temperature as `run_pipeline` sends it;
- no `max_tokens`, so the provider default applies, as in every existing gold cassette;
- the stamp per session as in §2.

**§6.1 (guideline):**
> *"Do not change the completion cap, temperature, prompt, or any other request parameter to obtain the missing run.** A cassette recorded under different parameters is not comparable with the rest of the set"*

And:
> *"report the segment on the runs that exist and say so inline — never silently average over two, and never alter the request to force a third."*

## 4. Retries, short runs and failed runs

These follow the project's text and the recorder already in use:

- **429 (rate limited).** Retried up to `MAX_ATTEMPTS_PER_RUN = 3` (`harness/record.py:45`) with backoff. *"Guarantee 3: the partial recording is DISCARDED, not resumed"* (`record.py`). Every attempted call is charged, *"Charged even on failure: a 429'd call still consumed budget"*.
- **Any other HTTP error is fatal for that segment and isolated, not fatal for the session.** From `batch0506/run_recording.py`:
  > *"REVIEWER RULING: isolate the segment, do not stop the session"*

  The session halts once `MAX_FATAL_SEGMENTS = 3` segments have failed (*"halt only if three segments fail"*). That threshold is **carried from the 2026-10-09 ruling. It is re-stated here and must be confirmed in the spend approval.**
- **No segment is pre-declared fatal** (`KNOWN_FATAL` is empty for this pass). `C04-144` is not in scope.
- **Short runs (F40).** The measured mechanism, guideline §10.1 F40:
  > *"`completion_tokens` **3072** — the PROVIDER DEFAULT, since `groq.complete()` sends no `max_tokens` at all — of which `reasoning_tokens` **2749 = 89.5%**, leaving **323 for content, a 10.5% margin**. Run 2's reasoning trace consumed the whole budget, which is what an empty `failed_generation` reports."*

  A segment that ends with fewer than 3 runs is reported on the runs it has, with the run count and reason inline (§6.1). An n = 1 item is F40's open observation and is not resolved here. No request setting is changed.
- **Resume only on explicit reviewer approval** (`batch0506/run_recording.py:296`, `:432`):
  > *"Resume only on explicit reviewer approval."*

  A resume skips any run whose cassette exists and verifies (`record.py` `_already_good`).
- **Mock and catalogue guards.** A dry-run cassette in the gold root refuses a live start (`guard_gold_root_clean`). The TPM gate halts if no `x-ratelimit-limit-tokens` header is observed, or if it is not 8,000 (`assert_tpm_or_halt`).

## 5. Prompt v3 and the staling caveats

- **The F34 bundling does not block this pass (S3).** F34 (§10.4.5):
  > *"**The `v4` flip is NOT scheduled.** … **F14 and `v4` bundle into ONE candidate and ONE re-record**, so a Tier C staling event is spent once."*
- **Stated cost:** a later F14 or `v4` flip stales these cassettes too. Today a flip stales the 66 gold run files on 23 segments. If this pass completes, it would stale up to **105 run files on 36 segments**.
- **F42 is a `v4` caveat only and does not apply to `v3`.** F42 (§10.1):
  > *"`v1`-`v3` and both repair prompts are clean"*

  And, in its scope column:
  > *"no gold cassette is involved (all gold cassettes are `v3`, which is clean)"*

## 6. Known hazards (evidence from the sizing brief)

### `C14-11` (`C14-080`)
- *"for the Warranty Period"* is an untagged named period with `temporal: null`. It is **the only such item among the 22**, by a screen validated on `C04-15`, `C17-03` and `C14-11` (flagged) and `C14-10` (not flagged).
- The F39 append discloses the cost: `C04-15` and `C17-03` *"are `MISSED` on 3/3 with an **EMPTY failed-clause list** … `UNMAPPABLE_TEMPORAL` rejects the WHOLE candidate, so nothing aligns"* — *"so `C14-11` may join that class when it is eventually recorded."*
- **Pre-registered reading:** `C14-11` `MISSED` with an empty failed-clause list and an `UNMAPPABLE_TEMPORAL` quarantine at the segment is that class. It is not news.

### `C04-139`: F37's forcing function
- `C04-04` (`USE`, accept `[USE, COMPLY]`) and `C04-05` (`ENSURE`, accept `[ENSURE, PROCURE]`) have byte-identical spans `[4:207]`.
- `align()` sorts on `(-iou, gold_id, pred_start)` (`harness/align.py:74`) at threshold 0.5 (`:55`). So a single aligned candidate always pairs with **`C04-04`**, the lexicographically first id, regardless of content.
- F37's forcing function:
  > *"the first recorded segment where a candidate actually ALIGNS to one item of a byte-identical gold group"*
- **Exactly what will be reported, per run:**
  - **Exercised:** at least one typechecked candidate aligns (IoU ≥ 0.5) to `[4:207]`.
  - **Exercised harmfully:** the candidate paired to `C04-04` has an action in `C04-05`'s accept set and not in `C04-04`'s (`ENSURE` or `PROCURE`). `C04-04` then fails on the pairing and `C04-05` is reported `MISSED`. This is the consequence F37 names.
  - **Exercised benignly:** every candidate paired to `C04-04` has `USE` or `COMPLY`, so the IoU pairing happens to be content-correct.
  - **Two aligned candidates:** the higher IoU, then the earlier `pred_start`, goes to `C04-04`. Whether each pairing is content-correct is reported the same way.
  - **Not exercised:** no candidate reaches `align()` at the segment, through a quarantine, a grounding rejection or no extraction, or none reaches IoU 0.5.
- Recording this changes no code. F37 stays case-law only, and its ruling is not reopened by this pass.

### `C04-051`
1826 chars, the **98.0th percentile** of pool length. That is above F40's 97.4th-percentile segment (`C04-144`, 1,787 chars). It carries the highest short-run risk of the 13 by length. No likelihood is computed.

### Documents with prior quarantines
A real replay of the 60 scorer-path runs found only `UNMAPPABLE_TEMPORAL`:
- C04: 11 candidates;
- C14: 1;
- E03: 4.

The 13 include five C04, three C14 and one E03 segment. C02, C22 and E01 had none in their recorded runs.

## 7. Mechanical effect on the figures: denominators only

If every segment reaches 3 runs at its own stamp:

| | today | after |
|---|---|---|
| items made cassette-scoreable | — | **+22** |
| cassette-unscoreable | **46/79** | **24/79** |
| in-force denominator (`in_force_scope`, `harness/gap_kinds.py:255`) | **18** | **28** |
| all-items denominator | **33** | **55** |

- The +10 in-force items are `C02-05`, `C04-04`, `C04-05`, `C04-20`, `C14-05`, `C14-10`, `C14-11`, `C14-12`, `E01-03` and `E03-02`.
- **No numerator is forecast.** Criterion 2 (in force) and the all-items figure will be reported **as measured, whatever they are**, by a real `run_scoring.run()`.
- Neither figure is a criterion-2 verdict: the set remains a fraction of the intended 100.
- A segment with fewer than 3 runs is scored on its runs with the reason inline.
- No currently scored item sits on any of the 13 segments, so recording stales no scored item.

## 8. Complete, partial and failed

- **Complete session:** every segment in it has 3 runs whose cassettes exist and verify at the session's stamp, and the session did not halt.
- **Partial session:** at least one cassette was written, but some runs were not obtained. Causes:
  - a cap halt;
  - an isolated fatal segment;
  - a halt at `MAX_FATAL_SEGMENTS`.

  The cassettes written are complete and are kept. The missing runs are reported per §6.1.
- **Failed session:** no cassette was written. Causes:
  - a catalogue halt;
  - the mock guard;
  - an effective cap ≤ 0;
  - a TPM halt before any run was kept;
  - every attempted run failing.
- **A cap hit mid-segment finishes the run in progress and then halts.** `harness/record.py`, `Budget.charge`:
  > *"Records spend. DELIBERATELY DOES NOT RAISE. … Exhaustion is now checked at the START of the next run instead: finish and keep what has been paid for, then stop."*

  And `record_run`:
  > *"call budget exhausted: … Cassettes already written are complete and will be skipped on resume."*

  So a run can overshoot the effective cap by at most the calls of that one run: up to 2 extra calls beyond the cap, since a run takes at most 3.
- **No partial cassette is ever written.** A cassette is written only after its run completes (*"Guarantee 2: written now"*).

## 9. CI forecast rule

Before each push, the expected CI result is stated as the last green baseline plus tests added minus tests removed, with the skip count. The full local `tests/evals` is run first. A run counts only when its `headSha` equals the pushed HEAD, the pytest summary line is read from the log, and failing steps are counted via the jobs API. This follows the record's practice (`docs/TECH_DEBT.md`, for example *"forecast before the run from a collected-ID diff … then confirmed"*).

A recording commit adds cassettes. It changes the scorer figures, which tests pin, so its forecast must name every pin that moves before the push.

## 10. Live gate and approval token

The batch-07 recorder defaults to a dry run. It reaches the live path only with `--live` and `--approval-token` equal to the value below, read from this committed file. The token is **not a secret**. It exists so that a live run cannot start by accident. **Recording it here does not approve spend.** Its use requires the reviewer's separate spend approval.

APPROVAL_TOKEN: rec13-s1s2s3-cap92-2026-12-08

## 11. Preconditions still unmet when this was written

- **Reviewer spend approval** for cap 92 and the sub-caps above: unmet.
- **`MAX_FATAL_SEGMENTS = 3`** confirmed for this pass: unmet (§4).
- **The model catalogue check**, `PROJECT_HISTORY.md:319` precondition 4:
  > *"confirm `openai/gpt-oss-120b` is still in the account's catalogue BEFORE budgeting anything — a zero-token `GET /v1/models`"*

  Unmet. It is a provider request (`GET https://api.groq.com/openai/v1/models` with the provider key) and runs inside the live path before any recording call. **Approving the live run approves that request.**
