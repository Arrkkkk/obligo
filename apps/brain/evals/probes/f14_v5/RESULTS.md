# F14 `v5` probe — RESULTS

Run **2026-12-07 19:57:45Z – 20:04:21Z UTC** (2026-12-08 local) against `PREREGISTRATION.md`. Both
documents were committed and pushed **before any `v5` call was sent**: the pre-registration at
`f3fe775`, and Amendment A at `d93eeaa` (rules (a)-(d), with the narrowed status-error rule built in
recorder commit `b3eb697`). Nothing below changes the wording, a prediction, a threshold, n, the cap,
the order or a halt. **No ruling is made here.** F14's row, its numerator and every other guideline
row are untouched, and the guideline stays at v0.68.

**Spend: 9 of the 45 approved calls**, against the 27 expected for the full order. All 9 went to
`v5 × C03-192`, at `[3, 3, 3]` calls per invocation, read from the cassettes' `responses` arrays
and the ledger (`_spend.json`, `attempt1`). **There was one live invocation** of
`run_probe.py --live --confirm-cap 45`.
- No HTTP 400, no 429, and no other status error: every one of the 9 responses is HTTP 200.
- No unobtainable run, no retry beyond the harness's own, no parameter change, no resume.
- The model catalogue check passed (`openai/gpt-oss-120b` PRESENT).
- **TPM was measured at 8,000** from `x-ratelimit-limit-tokens`, over 3 observations.
- Teardown was clean.
- The cassettes carry no mock marker, and per-item staleness passes on all three.

---

## 1. VERDICT — THE NEGATIVE CONTROL FAILS, AND THE PROBE HALTED BEFORE ANY OTHER ARM

| arm | verdict | basis |
| :--- | :--- | :--- |
| instrument gate: committed `v3 × C03-192` | **CONTROL HOLDS** | 9/9 candidates populated over 3 runs (the known answer, so the scorer is sound) |
| **negative control `v5 × C03-192`** | **CONTROL FAILS** | **3 of 12 candidates carry an EMPTY `obligor_alias`, one per run, on 3 of 3 runs** |
| F14 target `v5 × C14-095` | **NOT MEASURED** (0 runs) | halted before this arm, per §5 |
| temporal control `v5 × C11-094` | **NOT MEASURED** (0 runs) | halted before this arm. **See §3: the persisted string reads `CONTROL FAILS`, and that is an artifact** |
| temporal target `v5 × C17-006` | **NOT MEASURED** (0 runs) | halted before this arm |
| temporal target `v5 × C04-017` | **NOT MEASURED** (0 runs) | halted before this arm |
| hazard verdict (temporal_v4 §4) | **`NOT YET MEASURED (targets unrecorded)`** | persisted in `_scored.json` as `temporal_hazard_verdict` |

PREREGISTRATION §3 says CONTROL FAILS "on any empty obligor, on any candidate, on any run", with no
modal relaxation. §5 says a failed negative control is a **HARD HALT before any further arm,
pending reviewer ruling**. The recorder halted exactly there (`halted: "negative control did not
HOLD -- CONTROL FAILS: 3/12 …"`, exit code 2). **Under §3 this outranks any F14 result.** Here
there is no F14 result to outrank, because the F14 arm was never reached.

**So the F14 question (§2) is unanswered, and so is the transfer of the F34 verdict to `v5`.**
Neither is ACHIEVED, NOT ACHIEVED, INDETERMINATE, REFUTED or CONFIRMED. Both are unmeasured.

## 2. WHAT FAILED, MEASURED AT CANDIDATE LEVEL — REPORTED, NOT RULED ON

Read from the extraction response (`responses[0]`) of each cassette and aligned to the gold spans
with the production grounder's `_locate_span`:

| run | candidates | `C03-01` | `C03-02` | `C03-03` | the 4th candidate |
| :--- | --: | :--- | :--- | :--- | :--- |
| `v3` 1-3 (baseline) | 3 each | `Vendor` | `Vendor` | `Vendor` | — (never emitted) |
| `v5` 1 | 4 | `Vendor` | `Vendor` | `Vendor` | **`""`** |
| `v5` 2 | 4 | `Vendor` | `Vendor` | `Vendor` | **`""`** |
| `v5` 3 | 4 | `Vendor` | `Vendor` | `Vendor` | **`""`** |

- **Every gold-aligned obligor stayed populated: 9 of 9 under `v5`.** The three empties are all on
  ONE candidate that `v3` never emitted, on all 3 runs. Its span begins `Field Service and technical
  support, including emergency support (service affecting), will be available on call …`. It aligns
  with **no** gold item (IoU 0.0 against all three). **`C03-01`'s own `annotator_notes` record that
  this sentence was read as STATUS, not as a duty, following the reviewer's `E03-005` precedent.**
  The span names no obligor, so an empty `obligor_alias` is what the F14 rule says to emit **if** it
  is a candidate at all.
- **That is why the control failed, and it is recorded as a fact, not as a reading of the
  result.** The selection rule (PREREGISTRATION §3, rule 5) required candidates-per-run to equal
  the gold count, so that "no non-gold candidate can trip the control". That held for every `v3`
  run, and it did not hold under `v5`, which emitted a fourth, non-gold candidate on every run. The
  pass condition was fixed before any call as "every candidate". **Whether the failure is the
  over-application hazard the control exists to catch, or the rule correctly applied to a sentence
  that should not have been a candidate, is the reviewer's ruling and is NOT made here.**
- **The cost rose from 1 to 3 calls per invocation for the same reason.** That fourth candidate is
  the only one carrying a `temporal_raw` (`on call twenty-four (24) hours a day`). On every `v5` run,
  both repair calls target `temporal_raw` on a single failing candidate, so the two extra calls per
  run were spent on it. All `v3` baseline runs took 1 call.
- **Attribution limits.** `v4` was never run on `C03-192`, so this probe cannot say whether the
  fourth candidate comes from the F14 change or was already present under `v4`. A `v5` result does
  not transfer to `v3` or `v4`. n is 3 runs on one segment.

## 3. A MISLEADING PERSISTED STRING, DISCLOSED RATHER THAN EDITED

`_scored.json`'s `temporal_control_verdict` reads **`["CONTROL FAILS", "0/0 v4 runs retain
temporal_raw AND match the v3 clause-6 outcome …"]`**. **That is an artifact, not a result.** The
temporal control arm (`v5 × C11-094`) has **zero** cassettes. The committed `temporal_v4`
`control_verdict`, which the scorer imports by identity and must not edit, returns `CONTROL FAILS`
whenever fewer than 2 runs pass, including 0 of 0. **The temporal control is NOT MEASURED.** The
file is left exactly as the scorer wrote it, so it is a faithful record of the instrument. This
section is the correction. The baselines it scored are unchanged from F34's record:
- `v3 × C11-094` compiled 3/3, with `temporal_raw` retained and clause 6 True.
- `v3`/`v4 × C17-006` were `QUARANTINED_SAME` 3/3.
- `v3 × C04-017` was `QUARANTINED_SAME` 2/3, unstable, with `SPAN_NOT_FOUND` on run 2.
- `v4 × C04-017` was `QUARANTINED_SAME` 3/3.

## 4. LIMITS, STATED SO NOTHING IS OVERSOLD

- **One segment shows achievability, not generality.** Here not even achievability was measured:
  the one F14 segment was never run.
- **Scope-limited, not a safety claim.** One negative-control segment at n = 3 says something about
  that segment under `v5`, not about `v5` generally.
- **The `v4`/`v5` arms carried `v4`'s leaked changelog text (§10.1 F42).** `v5` retains it
  byte-identically by ruling R1, so `v3`-vs-`v5` comparisons, including the `v3` baseline columns
  above, are **not like-for-like**. Only a `v4`-vs-`v5` contrast isolates F14, and no `v4` run
  exists for `C03-192`.
- **A `v5` temporal result would not transfer to `v3`, and none exists here anyway.**
- **No figure moves.** In-force criterion 2 stays `6/18 = 33.3%` and all-items `9/33 = 27.3%`. No
  gold cassette was written or staled, `registry.yaml` is byte-unchanged at `extraction: default:
  v3`, and `v5` was injected, never activated.

## 5. WHAT WAS NOT DONE, DELIBERATELY

- No resume, no second live invocation, and no "top-up". The halt is the result (PREREGISTRATION §5).
- No second wording, and no tuning after seeing a result.
- No ruling on F14, its numerator, or the F34 interaction. Those are the reviewer's.

Files: `v5/C03-192/run{1,2,3}.json` (cassettes), `_spend.json` (ledger), and `_scored.json`
(scorer output, unedited).

---

## Addendum (dated 2026-12-08): `_scored.json` regenerated after the scorer fix

**Appended, not edited.** `_scored.json` was regenerated at zero spend, by replaying the committed
cassettes with the scorer fixed by reviewer ruling N3. **The temporal control (`v5 × C11-094`), both
temporal targets (`v5 × C17-006`, `v5 × C04-017`) and the hazard verdict now read NOT MEASURED**:
`temporal_control_verdict` and each target's `modal` read `NOT MEASURED` with reason `no runs`, and
`temporal_hazard_verdict` reads `NOT YET MEASURED (targets unrecorded)`. **The earlier `CONTROL FAILS`
on 0 of 0 runs was a scorer defect and never a result.** The committed `temporal_v4` `control_verdict`
had been applied to an empty arm, and §3 above records the same correction in prose. Nothing measured
moved: the negative control still reads `CONTROL FAILS` with the same 3/12 empty-obligor evidence, the
instrument gate still reads `CONTROL HOLDS`, and every measured arm's modal and counts are unchanged.

`/temporal_arms[1]/note` (a measured arm, `v3 × C04-017`) changed in key order only, with counts and
modal identical, because `temporal_v4` `modal()` builds its counts from a `set()` and string-set order
varies per process. That nondeterminism is pre-existing, remains unfixed and out of scope, and can
recur on any replay.
