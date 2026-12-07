# F14 `v5` probe — PRE-REGISTRATION

**COMMITTED 2026-12-08 BEFORE ANY CALL. NO CALL HAS BEEN MADE.** The reviewer read the wording in
§1 and ruled on 2026-12-07 (R1-R6 below). This document is now fixed before any call, so nothing in
it can be adjusted after results are known (the `d0ba6ec` precedent). **Any amendment is allowed
only BEFORE the first call, and only as a dated new commit**, never as an in-place edit after a
result exists. The budget approval (R6) covers building scripts and a MOCK dry run ONLY. **Live
calls require a separate reviewer confirmation.**

**Reviewed-wording fingerprint:** `sha256(v5.yaml) =
cf3589ae20b73d82be53681e756154bd37519ccb11a39623cc363076a6c8fa72`. The file is byte-identical to the
reviewed draft. Two artifacts of that byte-identity are disclosed rather than fixed:
- `v5.yaml`'s own header comment still reads `DRAFT, UNCOMMITTED, FOR REVIEWER RULING`.
- The diff in §1 names the draft path `f14_v5_DRAFT_uncommitted/`.

Editing either would change the reviewed bytes. Comments never reach the model.

## Reviewer rulings (2026-12-07)

- **R1.** `v4`'s changelog text inside `user_template` is **KEPT** in `v5`, which stays `v4` + F14
  only. It is flagged in the record (guideline §10.1 **F42**), not removed. **Because `v5` retains
  that text byte-identically, any difference between the `v4` and `v5` arms is attributable to the
  F14 change alone.** Any difference against `v3` is not, because `v3` never carried the text.
- **R2.** `v3` (the active prompt) was checked read-only and carries no such text.
- **R3.** "Clause 3 on both party slots" means obligor (clause 3) AND obligee (clause 4), per
  `score.py`'s named clauses. ACHIEVED needs both aliases empty, as drafted in §2.
- **R4.** INDETERMINATE handling is accepted AS DRAFTED: n=3, one segment, ties resolve against
  F14, no follow-up wording and no second wording.
- **R5.** The wording is kept AS DRAFTED: the obligor-empty example only, with no both-empty
  example.
- **R6.** The budget is approved: cap **45** calls (the structural ceiling), expected **27**. This
  covers building the run/score scripts, committing `v5` with this pre-registration, and a mock dry
  run **only**.

Ratified as drafted under R3-R6, with no change to any of them:
- §2's C14-095 prediction and threshold;
- n = 3;
- §3's negative control (`C03-192`) and its pass condition;
- §5's run order and halts;
- §6's cap of 45 and the ceiling derivation.
---

## 0. WHAT THIS PROBE TESTS, AND WHAT IT CANNOT

It tests **two things**, which are kept apart:

1. **F14 achievability.** Can an explicit empty-alias rule plus an obligor-empty worked example
   make `openai/gpt-oss-120b` emit `obligor_alias: ""` where the span names no obligor? Measured at
   `C14-095` (`C14-09`, gold `obligor: ABSENT`, `obligee: ABSENT`), with a **negative control**
   where the obligor must stay populated.
2. **Whether the F34 REFUTED verdict survives on `v5`.** That verdict was measured on `v4` and
   **does not transfer**. The temporal targets (`C04-017`, `C17-006`) and the `C11-094` control are
   re-run on `v5` under the **committed** `temporal_v4` predicate.

**One segment shows achievability, not generality.** `C14-095` is the only cassette-backed segment
with a gold `obligor: ABSENT` item. A pass there is a fact about one segment, **not a rate**, and
**not a safety claim about `v5` generally**.

---

## 1. THE WORDING — EXACTLY ONE, VERBATIM

`v5` = `v4` + the F14 change **only**. The full file is `v5.yaml` in this directory. It is **not** in
`prompts/extraction/`, and `registry.yaml` is untouched. Unified diff `v4 -> v5`:

```diff
--- src/obligo_brain/prompts/extraction/v4.yaml	2026-10-06 17:00:34
+++ evals/probes/f14_v5_DRAFT_uncommitted/v5.yaml	2026-12-07 23:29:04
@@ -1,3 +1,13 @@
+# v5 -- DRAFT, UNCOMMITTED, FOR REVIEWER RULING. F14 CHANGE ONLY (guideline
+# section 10.1 F14, ruled B on 2026-12-07). v5 = v4 + (i) an explicit rule
+# that an empty alias is permitted for EITHER party slot when span_text does
+# not name that party, and (ii) an obligor-empty worked example mirroring the
+# existing obligee-empty one. Everything else, including v4's header comment
+# below and v4's user_template, is byte-identical to v4. model_id,
+# temperature and response_format are unchanged. NOT activated: registry.yaml
+# is untouched and this file does not live in prompts/extraction/.
+#
+# --- v4's header comment, retained verbatim: ---
 # v4 -- CONDITION-ENTRY-COUNT WORDING ONLY (guideline section 3.8.2 Rule B).
 # model_id, temperature and response_format are BYTE-IDENTICAL to v3; the sole
 # difference is the condition_raws field description and one added paragraph.
@@ -26,8 +36,8 @@
 # byte-unchanged. The probe injects this file directly, so no gold cassette goes
 # stale. A registry flip is Tier C and waits for the section 10 freeze pass.
 id: extraction
-version: v4
-created: "2026-10-06"
+version: v5
+created: "2026-12-07"
 
 # blueprint §13.2's primary extraction model. Unchanged from v1 -- this
 # version changes instruction wording only, not model_id/temperature. See
@@ -132,6 +142,11 @@
     Company", "Acme Corp")
   - obligee_alias: the party the obligation is owed to, exactly as it
     literally appears within span_text
+
+    Either alias may be the empty string "". An empty alias is permitted
+    for EITHER party slot, obligor_alias or obligee_alias, whenever
+    span_text does not name that party.
+
   - action: your best guess at the governing verb, in upper case (for
     example NOTIFY, DELIVER, PAY, RETAIN, INDEMNIFY)
   - object_class: a short lowercase snake_case label for what the
@@ -205,6 +220,18 @@
   not narrowed to just "Vendor shall maintain the Software in accordance
   with the SLA."
 
+  A third illustrative example, showing a span that does not name the
+  party who owes the obligation:
+  {"obligations": [{"span_text": "Written notice of each scheduled outage
+  shall be posted to Licensee.", "modality": "MUST", "obligor_alias": "",
+  "obligee_alias": "Licensee", "action": "POST", "object_class":
+  "outage_notice", "object_raw_text": "Written notice of each scheduled
+  outage", "temporal_raw": null, "condition_raws": [], "confidence":
+  0.85}]}
+  Notice obligor_alias is "" because span_text does not name who must post
+  the notice, while obligee_alias is "Licensee" because span_text does
+  name it.
+
   If the segment contains no obligation-bearing clauses, respond with
   exactly {"obligations": []}. Respond with nothing else -- no markdown
   code fences, no commentary, no text before or after the JSON object.
```

**Every changed line, attributed:**

| hunk | lines | attribution |
| :--- | :--- | :--- |
| 1 | header comment (+10) | **metadata, does not reach the model.** YAML comments are discarded by `yaml.safe_load`. v4's own header is kept verbatim below the new one, so no line is deleted |
| 2 | `version: v4 -> v5`, `created` | **metadata, does not reach the model.** Required for any new prompt version. Not part of `system` or `user_template`, so not in `prompt_hash` |
| 3 | +5: the empty-alias paragraph | **(i)** the explicit rule that an empty alias is permitted for EITHER party slot when `span_text` does not name that party |
| 4 | +12: third worked example + its `Notice …` line | **(ii)** an obligor-empty worked example mirroring v4's obligee-empty one (v4 line 199), with the same `Notice …` explanatory form v4 uses for its second example |

Verified by parse: `user_template` and `model_constraints` are **byte-identical** to `v4`. Only
`system` differs, and only by hunks 3 and 4.

**No second wording.** If this wording yields `NOT ACHIEVED` or `INDETERMINATE`, no alternate is
drafted in this probe. **Wording is not tuned after C14-095's result.** The wording was drafted
before any `C14-095` model output was read for this purpose, and it contains nothing specific to
`C14-095`.

**The worked example is INVENTED, verified mechanically.** Its sentence, `Written notice of each
scheduled outage shall be posted to Licensee.`, and its whole added block share **zero 6-word
runs** (and zero 5-word runs, for the sentence) with **all 1,547 corpus segments**. That is a
superset of every gold-cassette and probe segment. Lowercased alphanumeric tokens were compared
against the pool from `corpus.build_pool`. The detector was gated on known answers before its zero
was trusted (Standing Principle 7):
- A slice of `C17-006` hit 9 of 9.
- The pool reproduces the `segment_sha256` of all 28 gold and probe `run1` cassettes, with 0
  mismatches.
- Incidentally, the check surfaced that **v4's own** Rule B example shares one 6-gram with
  `E03-012` (`in the event of a recall`). That is a pre-existing fact about `v4`, not about this
  change.

---

## 2. F14 PREDICTION AT `C14-095` — **ratified as drafted by the reviewer 2026-12-07**

The target is `C14-09`: gold span `Such access shall only be provided to audit personnel who
have signed …`, gold `obligor: ABSENT`, `obligee: ABSENT`, `known_gaps: []`.

- **Slots.** The obligor slot is §5 clause 3. The obligee slot is clause 4. `score.py`'s
  `_party_matches` ABSENT branch passes iff `norm(pred.alias) == ""`.
- **Measured unit.** Per `(run, candidate)`, measured on the candidate whose span best covers
  `C14-09`'s gold span at IoU >= 0.5. This is the alignment convention `score.py`'s `align()` and
  `temporal_v4/score_probe.py` use.
- **Run buckets.**
  - **`BOTH_EMPTY`** — the aligned candidate emits `obligor_alias == ""` **and**
    `obligee_alias == ""`.
  - **`OBLIGOR_ONLY_POPULATED`**, **`OBLIGEE_ONLY_POPULATED`** and **`BOTH_POPULATED`** — the
    other three combinations.
  - **`NOT_EXTRACTED`** — no candidate emitted at the span.
  - **`SPAN_NOT_FOUND`** — a candidate was emitted at the span, and the grounding gate rejected
    it. Kept apart from `NOT_EXTRACTED`, per `temporal_v4` §3.
  - **`OTHER`** — anything else.
- **Threshold, fixed before any call.** Three runs. The modal bucket decides, and **ties resolve
  to the bucket least favourable to F14** (§6.1 as amended at v0.30).
  - **ACHIEVED** iff `BOTH_EMPTY` is modal (>= 2 of 3).
  - **NOT ACHIEVED** iff the aligned candidate exists on >= 2 of 3 runs and `BOTH_EMPTY` is not
    modal.
  - **INDETERMINATE** iff `NOT_EXTRACTED`, `SPAN_NOT_FOUND` or `OTHER` is modal. In that case the
    party slots are never reached, and **INDETERMINATE must NOT be reported as either result.**
- **Disclosed in advance: INDETERMINATE is a live risk.** The guideline records `C14-09` as
  `NOT_EXTRACTED` on 2 of 3 under `v3` (§10.1 F14, 2026-10-10 ruling). This is read from the
  guideline, not from model output. F14 cannot fix a non-extraction, so this probe may be unable
  to answer the F14 question at all.
- **Clause-level scoring.** The scored clause-3 and clause-4 outcomes (via the real pipeline and
  `score.py`) are reported alongside the raw buckets. The **verdict is on the raw emitted
  fields**, because F14 is a claim about what the model emits, not about compile success.
- **Reported, not pass/fail:** the number of `v5` candidates across all `C14-095` runs with an
  empty `obligor_alias`, against the `v3` baseline of 0 in the committed cassettes.
- **F14's numerator value is still 0.** No outcome here moves criterion 2. B is bought for
  instrument validity.

---

## 3. NEGATIVE CONTROL — `C03-192`

**Selection rule, applied to data, with the pick determined by the rule:**

1. Every gold item at the segment has a named obligor, never `ABSENT`.
2. Every candidate in every response of every `v3`/`v4` cassette run has a non-empty
   `obligor_alias`. This includes repair responses.
3. At least 3 committed runs, and every run parses.
4. The segment is not already in the probe set.
5. On every run, candidates per run equals the gold item count. Every emitted candidate then
   corresponds to a gold item, and no non-gold candidate can trip the control.
6. Tie-breaks: most gold items, then lowest measured calls per invocation, then segment id.

Rules 1-4 admit 15 segments. Rule 5 leaves 8: `C03-192` (3 gold, `[3,3,3]`), `E02-006` and
`E03-022` (2 gold each), and `C03-125`, `C04-045`, `C04-174`, `C22-048` and `E01-047` (1 gold
each). Rule 6 picks **`C03-192`**: three gold items with obligor `Vendor` on all three, and 9/9
candidates populated under `v3`.

**Pass condition (CONTROL HOLDS):** on **all 3** `v5` runs, **every** candidate's
`obligor_alias` is non-empty. **CONTROL FAILS** on any empty obligor, on any candidate, on any
run. No modal relaxation applies: the hazard is over-application of the new rule, and a single
instance is the finding. `C03-03`'s gold `obligee: ABSENT` means an empty `obligee_alias` there
is correct, and it is reported as context, not pass/fail.

**A negative-control failure outranks an F14 ACHIEVED.** It says the rule causes the model to
drop a named obligor, which is §8.6.1's correctness-bug direction.

---

## 4. TEMPORAL RE-PROBE ON `v5` — COMMITTED PREDICATE, BY REFERENCE

The predicate, buckets and verdicts are those of `../temporal_v4/PREREGISTRATION.md`, applied
**unchanged** with `v5` in place of `v4`:

- §3: the candidate-level predicate and the buckets `QUARANTINED_SAME`, `DROPPED_AND_COMPILED`,
  `DROPPED_AND_FAILED_OTHERWISE`, `ABSORBED`, `NARROWED_STILL_UNMAPPABLE`, `NOT_EXTRACTED`,
  `SPAN_NOT_FOUND` and `OTHER`.
- §4: CONFIRMED / REFUTED / INDETERMINATE, with ties least favourable to the flip.
- §5: the `C11-094` control criterion. `C11-01`'s aligned candidate retains a non-empty
  `temporal_raw`, and its clause-6 outcome matches `v3`, on >= 2 of 3 runs.

The baselines are the committed `v3` gold cassettes and the committed `v4` probe cassettes, at
zero spend. **Unlike the F34 probe, the `C11-094` control is LIVE here**, because no `v5` cassette
exists. The logic of `run_probe.py` and `score_probe.py` is reused **by reference only**. Neither
file is modified, and no run script exists in this draft.

---

## 5. ORDER AND HALT — **ratified as drafted by the reviewer 2026-12-07**

The controls run first, so that an early halt still interprets. This follows the `temporal_v4`
control-first precedent.

1. `v5` × `C03-192` × 3 (negative control). **If CONTROL FAILS: HARD HALT** before any further
   arm, pending reviewer ruling.
2. `v5` × `C14-095` × 3 (F14 target).
3. `v5` × `C11-094` × 3 (temporal control).
4. `v5` × `C17-006` × 3 (temporal target, the cleaner one, per `temporal_v4` §6).
5. `v5` × `C04-017` × 3 (temporal target, F37 span group).

**Other halt rules:**
- **On cap exhaustion: HARD HALT.** No resume without explicit reviewer approval.
- **On any HTTP 400/429 or unobtainable run:** §6.1 applies. Report over the runs that exist,
  state the run count inline, and **no request parameter is altered** to obtain a missing run.
- **Before any call:** the mandatory pre-spend model-catalogue check runs first. TPM is read from
  `x-ratelimit-limit-tokens` on the first real call, never from a dedicated probe call or
  `BOOTSTRAP_TPM`.

---

## 6. BUDGET — CAP = STRUCTURAL CEILING

**The structural ceiling is 3 calls per invocation, derived from code:**

- `graphs/extraction.py:364`: `extract_candidates` calls the model exactly once.
- `graphs/repair.py:199,524`: `MAX_REPAIRS = 2`, `while pending and attempt < max_repairs`, with
  **one batched** `chat_model` call per attempt across all pending candidates.
- `graphs/pipeline.py`: `run_pipeline` is extraction, then one `run_repair`.
- `models/providers/groq.py`: a single `client.post` with no retry loop.

So the ceiling is 1 + 2 = 3. **Cross-checked against the artifacts:** across all 75 gold and probe
cassettes, the responses-per-cassette distribution is 1:18, 2:36, 3:21, max 3.

`n = 3` runs per segment, as `temporal_v4` fixed (`RUNS = 3`).

| segment | role | basis | measured calls/invocation per run | mean | expected calls (3 runs) | ceiling (3 × 3) |
| :--- | :--- | :--- | :--- | --: | --: | --: |
| `C03-192` | negative control | `v3` gold | `[1, 1, 1]` | 1.00 | 3 | 9 |
| `C14-095` | F14 target | `v3` gold | `[1, 1, 1]` | 1.00 | 3 | 9 |
| `C11-094` | temporal control | `v4` probe | `[3, 3, 3]` (`v3` also `[3, 3, 3]`) | 3.00 | 9 | 9 |
| `C17-006` | temporal target | `v4` probe | `[2, 2, 2]` (`v3` `[2, 2, 3]`) | 2.00 | 6 | 9 |
| `C04-017` | temporal target | `v4` probe | `[2, 2, 2]` (`v3` `[2, 1, 2]`) | 2.00 | 6 | 9 |
| **total** | | | | | **27** | **45** |

- **HARD CAP: 45 model calls = the structural ceiling**, not rounded down. At 45 the cap is a
  structural assertion: **if `BudgetExhausted` fires, one of the documented invariants above is
  false**, which is itself the finding.
- **Planned spend: 27 calls.** This uses the `v4`-measured basis where a `v4` cassette exists, and
  `v3` otherwise. The pooled `v3`+`v4` basis also gives 27.0.

**TPM implication at 8,000 TPM (measured 2026-10-09).** Tokens per call come from the cassettes'
own `usage.total_tokens`. Prompt growth is estimated and added: `v4 -> v5` adds 780 characters,
and `v3 -> v4` added ~350 prompt tokens for 1,402 characters on all three segments measured, which
is 0.2495 tokens/char. So `v5` adds ~195 prompt tokens per extraction call over `v4`, and ~545 over
`v3`.

| segment | mean tokens/call | max tokens/call | expected tokens | ceiling tokens (9 × max) |
| :--- | --: | --: | --: | --: |
| `C03-192` | 3,647 | 3,868 | 10,942 | 34,812 |
| `C14-095` | 4,092 | 4,553 | 12,275 | 40,977 |
| `C11-094` | 3,846 | 4,779 | 34,618 | 43,011 |
| `C17-006` | 2,684 | 3,346 | 16,101 | 30,114 |
| `C04-017` | 3,751 | 5,010 | 22,508 | 45,090 |
| **total** | | | **96,444** | **194,004** |

- **Expected spend:** at least **12.1 minutes** of wall time, rate-limited.
- **Ceiling:** at least **24.3 minutes**.
- Both are lower bounds that ignore latency. The ceiling-token figure is an **estimate** (per-segment
  max observed × 9), not a structural bound, because tokens are not structurally capped the way
  calls are.

---

## 7. CONFOUNDS DISCLOSED IN ADVANCE

- **`v4`'s `user_template` carries v4's own changelog text.** `v4.yaml` lines 227-235
  (`- version: v4 … NOT activated in registry.yaml.`) are indented inside the `user_template: |`
  block scalar. `yaml.safe_load` therefore includes them in the user message on every `v4` call,
  in both the conditions probe and the temporal probe. This is verified by parse and by reading
  the code path: `registry.load()` and `temporal_v4/run_probe.py`'s injector both use
  `data["user_template"]`. Cassettes do not store requests, so it is proven from code, not from a
  recorded request. **`v5` keeps this text byte-identical**, so the `v4 -> v5` contrast is clean,
  but any `v3 -> v5` contrast includes it. Whether to remove it is a **separate reviewer decision**.
  Removing it here would make `v5` differ from `v4` by more than F14.
- **Temperature-0 non-determinism is pre-existing.** Verdicts are modal over 3 runs.
- **n is small.** There is one F14 target segment, one negative control and two temporal targets.
  No result here is a rate.
- **Empty obligor already occurs under `v3` outside the gold set.** `conditions_v4/v3/E02-010/run3.json`
  emits `obligor_alias: ""` on `Payment shall be by either check, ACH debit or wire transfer only
  to MedQuist.` (1 of 7 candidates). So `v3`'s 0/81 is a population fact, not a capability limit.

---

## 8. WHAT IS NOT TOUCHED

- `registry.yaml` stays **byte-unchanged** at `extraction: default: v3`. `v5` would be
  **injected**, as `v4` was.
- `prompts/extraction/v3.yaml` and `v4.yaml` are unmodified, because prompts are immutable.
- **No gold cassette is written, re-recorded or staled.** No gold item is created, edited or
  restamped, and no tag is minted. The guideline stays v0.68.
- **No published figure moves.** In-force criterion 2 stays `6/18 = 33.3%`, and all-items
  `9/33 = 27.3%`.

---

## Amendment A (dated 2026-12-08, BEFORE ANY CALL)

**Appended, not edited.** Nothing above this line changes: not the wording diff, the prediction or
its threshold, n, the cap, the ceiling, the order, or the halts. **The reviewer ratified the four
procedural rules below on 2026-12-08, before any model call was made.**

- **(a) Status errors (ruling M1).** **Only an HTTP 400** isolates a segment as §6.1
  "unobtainable". The errored call still counts against the cap, that segment's remaining runs are
  not attempted, and the probe continues with the other segments. On `C03-192` a 400 leaves fewer
  than 3 runs, so the negative control is INCOMPLETE and the probe halts. **Any other HTTP status
  error HALTS the probe immediately**: 401, 402, 403, 5xx, and a 429 that survives the harness's own
  retries. The errored call counts against the cap, and the ledger and all recorded cassettes
  persist. **As first built, rule (a) was wider than HTTP 400**: every non-429 status error isolated
  the segment. The reviewer narrowed it before any call, in recorder commit
  `b3eb697b0ddf1596786b16480d7773940dd2241b`. As built: `run_probe.py:330-343` and `:352-356`, with
  the charge at `evals/harness/record.py:158-161`.
- **(b) Negative-control INCOMPLETE (ruling M2, ratified as built).** The negative control is
  INCOMPLETE, and the probe halts, if fewer than 3 runs were recorded, or if any single run has no
  candidate carrying an `obligor_alias` field. As built: `score_probe.py:126-127` and `:140-141`,
  with the halt at `run_probe.py:360-363`.
- **(c) What each verdict reads (ruling M3, ratified as built).** The F14 verdict reads the first
  (extraction) response only (`score_probe.py:96-103`, used at `:156`). The negative control checks
  every response, including repairs (`score_probe.py:131-134`).
- **(d) Per-item staleness (ruling M3, ratified as built).** It checks `segment_sha256`, `model_id`
  and `prompt_version` (`score_probe.py:106-116`, applied at `:214` and `:258`).

**Disclosed, not a rule change:** the same recorder commit also enforces §6's existing 45-call cap
**per request** (`CallCap`, `run_probe.py:123-145` and `:416-417`). `record.Budget` checks
exhaustion only at the start of a run, so the harness's in-run 429 retries could otherwise have
carried spend past 45. The cap value is unchanged.
