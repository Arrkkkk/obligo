2026-12-28; read-only brief; produced at HEAD f096827; facts labelled MEASURED, REUSED or INFERRED; no ruling is made in this file; the rulings are recorded in docs/TECH_DEBT.md

# Criterion-2 gap: options brief, levers A/B/C (read-only, 2026-12-28, HEAD f096827)

Labels: M = MEASURED (file or pipeline output this session), R = REUSED (folder named), I = INFERRED.
No alternative rule was run against any gold item or cassette; no counterfactual pass count appears here.

## 0. Reproduction
- M: replay `run_scoring.run()` (placeholder key, OPENAI unset): in force 11/35, all-items 15/70, cassette-unscoreable 9.
- M: the per-run attribution table regenerated this session (`gap/attr_rerun/per_run.csv`) is byte-identical to `attr/per_run.csv`.
- M: per-run stage outputs (first response, typechecked, quarantined, rejected) for 20 items are in `gap/detail.json`.

## A. Temporal quarantine (8 items: C04-03, C04-15, C05-01, C10-03, C13-01, C14-10, C14-11, C17-03)
Where it is decided:
- M: `compiler/ir_compile.py:_classify_temporal` (:197). It is called only from `_build_dsl` (:242), and a `None` result returns `CompileFailure(UNMAPPABLE_TEMPORAL)` for the whole candidate (:243-247).
- M: the forms it maps: `within N unit of <trigger>` (:100; the trigger is required); `every N unit` (:112); `during YYYY-MM-DD .. YYYY-MM-DD` (:120; ISO dates only); `before|after <x>` (:123); `by <x>` (:124). Anything else is unmapped.
- M: the module comment at :113-119 says `during <alias>` deliberately falls through.
- M: the temporal check runs before the grammar ever sees the action (:242 precedes the parse).
- M, why repair makes no progress: `graphs/repair.py:derive_hints` (:247) gives an UNMAPPABLE_TEMPORAL candidate only a temporal_raw hint. The hint asks for a SHORTER verbatim substring and says "Do not rewrite it into one of those shapes".
- M: the docstring at :109-121 says no verbatim substring can repair a phrase whose wording lacks the keyword.
- M: a no-change attempt stops the loop as REPAIR_MADE_NO_PROGRESS (:160, :664-667).
- M: replies like "during the pendency" (C10-03), "upon request" (C13-01) and "Warranty Period" (C14-11) still match no form.
- M: an UNMAPPABLE_TEMPORAL candidate never receives an action hint, so its first-response verb is never repaired (KEEP, DISLOSE, PURCHASE, SUPPLY, WARRANT stay as emitted in the quarantine records).

Per item (temporal_raw ≤8 words; gold temporal; known_gaps), all M:

| item | runs quarantined | model temporal_raw | gold temporal | gold known_gaps | family (I) |
|---|---|---|---|---|---|
| C04-03 | 3/3 | "on the Delivery Date" | BY alias "the Delivery Date" | corpus_artifact_in_span | defined-date term, `on` |
| C04-15 | 2/3 (run 2 NOT_EXTRACTED) | "During the Term of this Agreement" | null | none | term-relative period |
| C05-01 | 3/3 | "during the Term" | null | none | term-relative period |
| C10-03 | 3/3 | "during the pendency of such challenge" | null | none | event-bounded interval |
| C13-01 | 3/3 | "upon request" | null | none | request-triggered |
| C14-10 | 3/3 | "for the Quarter immediately following the time at" | null | none | `for` + period |
| C14-11 | 3/3 | "for the Warranty Period" | null | none | `for` + defined-term period |
| C17-03 | 3/3 | "During the applicable Term of any Service" | null | none | term-relative period |

- M: 7 of the 8 have gold `temporal: null` while the model emits a timing phrase. Only C04-03 carries a non-null gold temporal (BY).

Spec and guideline per family:
- M, SPEC.md §3: the DURING form's own example is "...during the Term." The classifier and the v3 prompt's worked example ("During the Term") disagree with that example's mapping in practice.
- R `cls`, via TECH_DEBT 2026-12-23: the grammar also rejects one-slot DURING, so the classifier is not the only gate.
- M, guideline §3.7: `temporal = null` "only when the obligation genuinely carries no timing phrase"; vague phrases are null with a note; known-gap forms are annotated normally. §8.6/§8.6.1 cover the WITHIN preposition, §8.9 the RELATIVE preposition, §8.12 multi-element temporals as a slot gap.
- R `tnull`: C04-15, C17-03, C10-03, C14-11 are class (d) (gold null, specific phrase, no timing tag); C05-01, C14-10 are class (e) (the phrase attaches to another noun or is ambiguous). §8.6.1 (v0.52) governs the (d) nulls, and §3.7 is byte-identical from v0.41 to HEAD.
- R `cls`, via TECH_DEBT 2026-12-23: by type, PERIOD_DURING_OR_FOR_THE is in force for C04-15, C14-10, C14-11, C17-03, and DEFINED_DATE_TERM_NOT_BY for C04-03. The binding constraint for C04-15 under relaxation is the action taxonomy (SUPPLY/PURCHASE).
- M, PROJECT_HISTORY 2026-08-26 deferral: classifier hardening was deferred. Its stated evidence is that the recoverable widenings compile without matching gold, including C04-03 (gold BY, widening yields AFTER). The naive `_RELATIVE_RE` widening was found unsafe. The INVERSION CONDITION says the priority swaps if criterion 1b becomes the gate.

What a change touches:
- M: `cassette.verify` (`cassette.py:88-117`) stamps validity on the segment sha256, `model_id`, `prompt_version` and `guideline_version` only. No code is hashed.
- M: `StrictPlayer` raises CassetteOverflow on extra calls (:159-165), and `assert_fully_consumed` raises CassetteUnderflow on unused responses (:173-180).
- I: a classifier-only change that compiles a candidate which used to be quarantined skips its recorded temporal repair call, so that run would underflow under strict replay. Measuring it would need a re-record even with no stamp change. R `cls` states the same.
- M: SPEC §10 says adding a temporal form is a breaking `2.0.0`-class grammar change. I: a regex widening inside an existing form is code only, and a gold re-annotation (for example the 7 nulls) is a guideline rule change that would restamp items and stale their cassettes on `guideline_version`.
- M, tests touching the classifier: tests/compiler/test_ir_compile.py, tests/graphs/test_repair.py, tests/evals/test_harness_gap_kinds.py, test_harness_temporal_composition.py, test_harness_within_parenthetical.py, test_quarantine_investigation.py.
- M, affected cassette segments: C04-087, C04-017, C05-027, C10-025, C13-017, C14-040, C14-080, C17-006 = 8 segments, 24 runs; 23 of those runs carry a quarantine.

## B. Action vocabulary (13 in-force items emit an off-taxonomy first-response verb in at least one run)
Where it lives and what happens:
- M: `compiler/ast.py:32` ACTIONS has 34 verbs. Prompt v3 (`prompts/extraction/v3.yaml:128-129`) says "your best guess at the governing verb, in upper case (for example NOTIFY, DELIVER, PAY, RETAIN, INDEMNIFY)". The list is NOT shown and NOT presented as closed.
- M: `ir_compile.py` does not check the action. The grammar rejects it as PARSE_ERROR, and `repair.derive_hints` (:287-294) sends the full 34-verb legal list as a hint. So an off-taxonomy verb is repaired by a model re-choice, not passed through and not quarantined directly.
- M: an off-taxonomy verb on an UNMAPPABLE_TEMPORAL candidate is never hinted (see A).

Per item (first-response verbs per run; gold action; scored/terminal), all M. All 13 gold actions are in ACTIONS.

| item | first-resp verb at gold span r1/r2/r3 | after repair / terminal | gold action | modal | failed clauses |
|---|---|---|---|---|---|
| C02-02 | ADVISE / ADVISE / ADVISE | r1 all rejected at grounding; r2-3 NOTIFY | NOTIFY | FULLY_CORRECT | — |
| C02-03 | — / INVOICE / INVOICE | r2-3 PROVIDE | PROVIDE | FULLY_CORRECT | — |
| E03-02 | CAUSE / GUARANTEE / GUARANTEE | ENSURE ×3 | ENSURE | FULLY_CORRECT | — (r3 object_class) |
| C04-12 | DELIVER / BEBOUND / REQUEST | COMPLY, PAY, NOTIFY (varies) | TRANSFER | MISSED | action; obligee; object_class; conditions; underspecified |
| C04-13 | PAY / REMAIN / PAY | PAY | PAY | PARTIAL | object_class; conditions |
| C04-15 | SUPPLY (+PURCHASE) | quarantined (A) | PROCURE | MISSED | — |
| C04-20 | OBLIGATE ×3 | ENSURE | ENSURE | PARTIAL | object_class |
| C05-01 | KEEP ×3 | quarantined (A) | DISCLOSE | MISSED | — |
| C10-03 | DISLOSE ×3 | quarantined (A) | DISCLOSE | MISSED | — |
| C14-10 | PURCHASE ×3 | quarantined (A) | PROCURE | MISSED | — |
| C14-11 | WARRANT ×3 | quarantined (A) | REPRESENT | MISSED | — |
| C22-01 | GIVE ×3 | PROVIDE | NOTIFY | MISSED | conditions |
| E08-03 | DISPUTE ×3 (62-char span) | REPORT | PROVIDE | MISSED (IoU 0.29) | — |

- M: in the 3 fully-correct items, the scored candidate is the same candidate that carried the off-taxonomy first-response verb. Repair changed it to the gold verb.
- M: for the 8 non-quarantined items above, the failed clauses are mostly not `action`. Only C04-12 fails on action.
- M: `DISLOSE` is emitted verbatim on all 3 runs of C10-03.

Spec and guideline:
- M, SPEC §12: the closed taxonomy is an open item; the schema validates action only by shape `^[A-Z][A-Z_]*$`.
- M, guideline §8.8 (v0.24, reviewer-ruled): ACTIONS is a closed 34-verb list. Contract verbs with no defensible member get the gold `action_not_in_taxonomy` known gap, applied case by case. §8.3 covers compound actions, §8.3.2 near-synonym chains whose alternatives are all off-taxonomy (cumulative tags), and §3.4 action exact-match against an accept-set.
- M: the tag is a property of the CONTRACT verb in gold and removes the item from the in-force denominator (`in_force_scope`). The emitted verb is model output. None of the 13 carries the tag (R `attr`, analysis.txt:56; consistent with this session's gold dump).
- I: I did not find a spec or guideline section on whether a deterministic post-extraction normalisation may hide a model error. Guideline :3810 distinguishes "normalizing a quotation" from "normalizing a label", but I did not read it as ruling on this.

Levers that exist, and what each touches (no choice made):
1. Prompt wording (for example showing the list).
   - M: a new prompt file bumps `prompt_version`.
   - M: every gold cassette is stamped `v3`, so all 141 runs across 48 segments go stale.
   - M: there are 286 recorded calls on disk, 2.028 per run on average; cu12 measured 68/36 = 1.89 per run.
   - Arithmetic: 141 × 1.9 to 2.2 = 268 to 310 charged calls. The guideline version is not changed by a prompt change (I).
2. Taxonomy extension.
   - M: it touches `ast.ACTIONS`, the grammar terminal and the §8.8 rules.
   - I: a guideline bump would restamp the items whose accept-sets or tags change, staling their cassettes on `guideline_version`. SPEC §10 does not name adding an action as a breaking change (M: it names temporal form, modality, exception).
3. Post-extraction normalisation (deterministic verb map).
   - I: code only, with no stamp change. But it would skip the PARSE_ERROR repair call on the runs it changes, so those runs underflow under strict replay, the same mechanism as A.
- M, tests pinning taxonomy or prompt: tests/compiler/test_action_taxonomy.py, tests/compiler/strategies.py, tests/verifier/test_actions.py, tests/graphs/test_repair.py, tests/prompts/test_repair_prompt.py, tests/evals/test_gold_accept_set_rules.py, test_harness_annotator_agreement.py; prompt_version pins in test_harness_cassette.py, test_harness_run_scoring.py, test_recording_batch07.py, test_probe_conditions_v4.py, test_probe_f14_v5.py.

## C. Span matching and extraction misses
- M: `align.align` (`evals/harness/align.py:49`) does greedy one-to-one pairing by descending IoU, with threshold 0.5 (:55) and deterministic tie-break (gold id, prediction start). Guideline §4.1/§4.2 match.
- M, miss kinds (`run_scoring.score_segment_run`, :281-360). `best_iou` is computed over ALL typechecked predictions, including ones already paired to another gold item.
  - If no typechecked prediction overlaps the gold span, it is EXTRACTED_THEN_QUARANTINED when a quarantined span overlaps, otherwise NOT_EXTRACTED.
  - If a typechecked prediction overlaps but the gold item is left unpaired, it is BELOW_IOU_THRESHOLD.

Per item, all M:
- **C04-05** (gold [4:207], 203 chars): resolved.
  - C04-05 and C04-04 have byte-identical gold spans [4:207]. Each run has exactly one typechecked prediction, [0:207] USE.
  - Greedy pairing gives it to C04-04 (gold USE); C04-05 (gold ENSURE) is left unpaired and labelled BELOW_IOU_THRESHOLD with best_iou 0.981, which is the IoU of the prediction paired elsewhere.
  - No stage changes the span: the first-response span [0:207] equals the typechecked span. It is the §4.2 byte-identical-span case, with one prediction for two gold items.
- **C14-12** (gold [705:749], 44 chars):
  - r1: prediction [322:788], 466 chars, IoU 0.094.
  - r2-3: prediction [632:750], 118 chars, IoU 0.373.
  - Same verb (NOTIFY); the predictions are wider than gold.
- **C14-05** (gold [509:607], 98 chars): NOT_EXTRACTED ×3. No first-response candidate starts in or overlaps [509:607]. Candidates sit at [38:200] and [377:508], the latter quarantined UNMAPPABLE_TEMPORAL and belonging to sibling C14-04.
- **C04-10** (gold [4:604], 600 chars): 1 run. The scorer's short_run_reason: "runs 2-3 unobtainable -- openai/gpt-oss-120b returns HTTP 400 json_validate_failed with an empty failed_generation on this segment, reproduced on run 2 across two sessions; run 3 not attempted (§6.1)". In run 1 the single first-response candidate (594 chars, NEGOTIATE) is not a verbatim substring of the segment, so it was rejected at grounding and the item is NOT_EXTRACTED.
- **C02-02 / C02-03 / E03-02**: see B. The scored candidate is the one whose first-response verb was off-taxonomy, repaired to the gold verb.
- **E08-03** (gold [81:295], 214 chars; known gap shared_subject_split):
  - The first-response DISPUTE candidate is [81:143], 62 chars, repaired to REPORT; IoU 62/214 = 0.29.
  - The first-response PROVIDE candidate (158 chars) is not verbatim and was rejected at grounding on all 3 runs.
  - E08-03 is in force (`in_force_scope` admits shared_subject_split).
  - Sibling E08-04 has gold [81:144].

What each change touches:
- I: a change to the scorer (threshold, many-to-one pairing for byte-identical spans) is code only. It stales no cassette (scoring is downstream of replay) but changes what FULLY_CORRECT means and touches §4.1/§4.2.
- I: a span-rule change is a guideline bump and a restamp, staling cassettes on guideline_version.
- I: a prompt change for granularity is the same as B.1 (all 141 runs).
- M, tests: tests/evals/test_harness_score.py, test_harness_run_scoring.py, test_harness_gap_agreement.py, test_harness_annotator_agreement.py.

## Cross-lever table
| | A temporal | B action | C span/extraction |
|---|---|---|---|
| items with label (M) | 8 | 13 in force with off-taxonomy first-resp verb (10 of the 24 non-FC; 3 FC) | 4 (C04-05, C14-12 BELOW_IOU; C14-05, C04-10 NOT_EXTRACTED) |
| artifacts touched | classifier code; grammar (one-slot DURING, R `cls`); SPEC §10 if a new form; guideline §3.7/§8.x if gold nulls revisited; gold items | prompt (new version); `ast.ACTIONS` plus grammar; guideline §8.8; or a new normalisation code layer | scorer `align`/§4.1-4.2; guideline span rules; prompt |
| stamps/cassettes (M arithmetic) | code: no stamp, but 8 segments / 24 runs replay-diverge (I); gold rule: restamp of affected items | prompt: all 141 runs / 48 segments stale (prompt_version v3 on all) | scorer: none; rule or prompt: as A or B |
| re-record cost (arithmetic only) | 24 runs × 1.9-2.2 = 46-53 calls | 141 × 1.9-2.2 = 268-310 calls | scorer: 0; prompt: 268-310 |
| tests | see A | see B | see C |
| integrity risks (I) | tuned on the diagnosis set (holdout 0 items); 7 of 8 gold nulls mean a compile may still score wrong (2026-08-26 coupling) | normalising could hide model error; prompt change confounds all levers at once; repair already rescues verbs | relaxing matching changes what FULLY_CORRECT means; byte-identical case is a scorer-design issue, not model error |
| dependencies (M) | C04-15, C05-01, C10-03, C14-10, C14-11 carry both A and B: their verbs are never repaired while A quarantines them | same 5 | C14-05's neighbour C14-04 is A-quarantined; E08-03 depends on grounding |

Ceiling already measured: union of A and B labels = 13, so at most 24/35. Nothing beyond that is stated.

## Rulings the reviewer would have to make (questions only)
1. Is the in-force gold `temporal: null` on 7 of the 8 A items the intended annotation, given §3.7's "genuinely carries no timing phrase"?
2. Should one-slot `during <defined term>` (SPEC §3's own example) be mappable, which would be a grammar or semantic change, or stay unmappable?
3. Should UNMAPPABLE_TEMPORAL candidates receive an action hint too, or be demoted to immediate quarantine as repair.py's docstring suggests if success is near zero?
4. Should prompt v3's open "best guess" verb instruction become a closed list? That means a prompt bump and staling all 141 runs.
5. Is a deterministic verb-normalisation layer permitted, and if so, must its rewrites be reported separately from model output?
6. Should byte-identical gold spans (C04-04/C04-05) admit many-to-one pairing, or is one prediction for two gold items a correct MISSED?
7. Is span width (C14-12, E08-03) to be addressed in the prompt, the guideline, or not at all?
8. Since the holdout has 0 items, what out-of-sample check would a fix be judged on?
9. Does the 2026-08-26 inversion condition (criterion 1b as the gate) apply now?

## Not established
- Whether any spec or guideline section rules on normalisation hiding model error (none found).
- Per-run underflow for A or B changes is inferred from player code, not executed (that would mean running an alternative rule, which is out of scope).
- The guideline version bump that a taxonomy extension would require is not stated anywhere I read.
