2026-12-28; read-only brief; produced at HEAD f096827; facts labelled MEASURED, REUSED or INFERRED; no ruling is made in this file; the rulings are recorded in docs/TECH_DEBT.md

# Adjudication brief: seven in-force gold-null temporal items (read-only, 2026-12-29, HEAD f096827)

Labels: M = MEASURED (read from a file this session), R = REUSED (folder named), I = INFERRED.
- No scoring was re-run. Model temporal_raw values are R `gap/attr_rerun/per_run.csv` (a replay from the previous session).
- No alternative classifier, grammar, prompt or annotation was run. No outcome under any option is stated.
- Party names appear as <obligor> and <obligee>.

## Shared facts
- M, guideline §3.7 (line 2964), operative sentence: "`temporal = null` **only** when the obligation genuinely carries no timing phrase." The same section continues: "Known-gap forms (§8) are annotated normally. Do not avoid them."
- M, the guideline §8 known-gap table (about line 4128) is introduced by "Annotate what the document says; if v1 cannot compile it, that is a measurement". It has a row `during the Term` → `UNMAPPABLE_TEMPORAL — _DURING_RE needs two ISO dates` (line 4136).
- M, the §8.12 table row `during the Term of this Agreement` → `None` (line 5926). Line 5982 classes `during the Term` as a narrowing bound with direction OVERSTATING.
- M, §8.6.1 (v0.52) is the WITHIN-preposition rule: annotate the WITHIN form verbatim and keep `within_preposition`. It names no DURING case. The item notes for C04-15, C10-03 and C14-11 cite "Section 8.6.1's test" as putting null on what the IR cannot represent.
- M, F25 (line 6551) concerns the EVENT-BOUNDED INTERVAL class (C10-03), with cost notes naming C04-15 and C17-03 as untagged, unrepresentable DURING-family items. The F25 ruling (line 7099) reads "NARROW — no tag minted. The defined-term `DURING` class is queued for zero-spend sizing at the freeze pass". The F25 sizing row (line 6871) gives "16 sentences / 16 segments / 11 documents".
- M, F41 (line 6567) is about C04-03's BY annotation against §8.9's `on` row. It continues: "Five of the eight carry no temporal gap tag: `C02-06`, `C04-18`, `C14-04`, `C14-10`, `C14-11`." It says "Only `C14-10` and `C14-11` are in §9.1's in-force denominator", and "Whether to tag the five is a QUESTION QUEUED FOR THE FREEZE PASS".
- M, existing known-gap tags (`gap_kinds.py:72-105`):
  - REPRESENTATIONAL: exception_unsupported, unless_unsupported, compound_action, mutual_obligation, action_not_in_taxonomy, lead_time_unrepresentable, temporal_composition.
  - REACHABILITY: within_preposition, within_parenthetical, relative_trigger_preposition.
  - CORPUS_DEFECT: corpus_artifact_in_span. ANNOTATION_CONVENTION: shared_subject_split. WITHHELD_VALUE: redacted_value.
  - The kinds that exclude an item from the in-force denominator are REPRESENTATIONAL, REACHABILITY and WITHHELD_VALUE (:218-221). There is no tag for a single-slot or defined-term DURING or for an event-bounded interval (M; consistent with F25's "no tag minted").
- M, SPEC.md §3: DURING is `{ interval: { start: DateRef, end: DateRef } }`, with example "...during the Term.". RELATIVE_TO_TRIGGER requires BEFORE or AFTER. WITHIN needs a duration and a trigger. BY takes one DateRef. There is no form with one bound and no duration.
  - R `cls` (TECH_DEBT 2026-12-23): a one-slot `DURING "the Term"` is rejected by the grammar. `DURING "X".."Y"` with two aliases parses, and the same alias twice also parses.
- M, stamp rule: `cassette.verify` checks guideline_version. `run_scoring` (:46-53, F16) checks it per ITEM against the segment's cassette. A guideline_version mismatch makes that item cassette-unscoreable, and a cassette carries one guideline_version for all items on the segment (§22.3).
- M, run cost on these 7 segments: 48 recorded calls over 21 runs = 2.29 per run (cassette files). The task's 1.9–2.2 range is used below for the arithmetic.

## Per item
### C04-15
- M: document C04, segment C04-017, batch06, stamp v0.68, annotated 2026-10-07, APPROVED. Gold temporal null; known_gaps []; conditions ["solely for the Permitted Use"]; rules_cited include 8.6.1.
- M, notes: "TEMPORAL -- `null`, untagged, on the identical ruling C04-14 carries". The notes add "a single-slot `DURING "the Term"` is REJECTED", "NOT F25 instance two -- F25 is scoped to EVENT-BOUNDED intervals", and "F25 is unminted, so no tag is available".
- M, phrase: "During the Term of this Agreement, and subject to the terms and conditions hereof" (span start).
- R gap: model temporal_raw r1 "During the Term of this Agreement", r2 not extracted, r3 same as r1.
- I, spec: a single named period, so DURING by meaning. No one-slot form exists, and two bounds are not stated in the text.
- M: the sibling C04-14 (v0.68, compound_action) shares the cassette.

### C05-01
- M: document C05, segment C05-027, batch03, stamp v0.41, annotated 2026-08-27, APPROVED. Gold temporal null; known_gaps []; conditions []; rules include 3.7.
- M, notes: "'during the Term' modifies 'made'". The notes say it "scopes WHICH discoveries/developments are covered", "not the timing of the ongoing 'shall keep informed' duty", and give "temporal=null, no vague_temporal_phrase".
- M, phrase: "any inventions) made by <obligor> during the Term related to the Assay or Tests."
- R gap: temporal_raw "during the Term" on all 3 runs.
- R `tnull`: class (e), the phrase attaches to another noun.
- I, spec: on the notes' reading the phrase is an object-scope modifier, not the duty's temporal. On a duty-timing reading it is the same DURING arity question as C04-15.
- M: the segment has no sibling.

### C10-03
- M: document C10, segment C10-025, batch05, stamp v0.65, annotated 2026-09-24, APPROVED. Gold temporal null; known_gaps []; conditions ["If such party elects to challenge the disclosure"]; underspecified true (obligor, obligee); rules include 3.7, 8.6.1, 8.12.
- M, notes: "TEMPORAL NULL -- AND THE LOSS IS REAL, UNTAGGED, AND QUEUED AS SECTION 10.1 F25". They call it "an EVENT-BOUNDED INTERVAL" and "A REPRESENTATIONAL GAP, NOT A REACHABILITY ONE", say it is "NOT temporal_composition", and give "Section 8.6.1's test therefore puts temporal: null".
- M, phrase: "no confidential information shall be disclosed during the pendency of such challenge."
- R gap: temporal_raw "during the pendency of such challenge" on all 3 runs.
- I, spec: an interval bounded by an event, not by dates. DateRef bounds would need aliases for the challenge's start and end, which the text does not name.
- M: the segment has no sibling.

### C13-01
- M: document C13, segment C13-017, batch03, stamp v0.41, annotated 2026-08-27, APPROVED. Gold temporal null; known_gaps []; conditions ["upon request"] (with a conditions_accept_set); rules include 3.7, 3.8.2, 3.8.4.
- M, notes: "'upon request' has no such anchor anywhere else in the segment ... so it alone is the genuine condition". Guideline §3.8.2 (lines 3393-3404) uses this segment as its motivating case.
- M, phrase: "will make available to <obligee>, upon request, all ... pertinent records".
- R gap: temporal_raw "upon request" on all 3 runs. The r2 repair reply is also "upon request".
- I, spec: gold places the phrase in conditions, not temporal. No temporal form starts with "upon".
- M: the sibling C13-02 (v0.41, exception_unsupported) shares the cassette.

### C14-10
- M: document C14, segment C14-040, batch07, stamp v0.68, annotated 2026-12-08, APPROVED. Gold temporal null; known_gaps []; conditions []; rules_cited do NOT include 3.7.
- M: the notes contain no sentence on temporal (searched for temporal, Quarter, Forecast, null).
- M, phrase: "according to the Forecast for the Quarter immediately following the time at which such inventory is reviewed".
- R gap: temporal_raw "for the Quarter immediately following the time at" on all 3 runs.
- R `tnull`: class (e), the phrase attaches to another noun (the Forecast).
- M, F41: one of the five untagged items, in force, with its tag question queued for the freeze pass.
- I, spec: read as a modifier of the Forecast, not the duty's timing. Read as timing, it is a one-bound period with no form.
- M: the segment has no sibling.

### C14-11
- M: document C14, segment C14-080, batch07, stamp v0.68, annotated 2026-12-08, APPROVED. Gold temporal null; known_gaps []; rules include 3.7, 8.6.1.
- M, notes: "TEMPORAL -- AMENDMENT B1: temporal is null with NO tag, on the locked C04-14 / C04-15 / C17-03 precedent". They add "'for the Warranty Period' is a SINGLE named period" and "the same name as both bounds is refused as knowingly unfaithful".
- M, phrase: "be free from defects in workmanship or material for the Warranty Period."
- R gap: temporal_raw "for the Warranty Period" on all 3 runs.
- M, F41: one of the five untagged items, in force.
- I, spec: the same single-period DURING arity question as C04-15.
- M: the sibling C14-12 (v0.68, no tags, in force) shares the cassette.

### C17-03
- M: document C17, segment C17-006, batch06, stamp v0.68, annotated 2026-10-08, APPROVED. Gold temporal null; known_gaps []; underspecified true (obligor).
- M, notes: the phrase "returns None through the production `_classify_temporal()`" and is "unrepresentable on SLOT ARITY". The notes say "NOT filed as F25 instance two or three in F25's own CLASS sense" and "`temporal: null`, untagged".
- M, phrase: "(b) During the applicable Term of any Service, and in accordance with".
- R gap: temporal_raw "During the applicable Term of any Service" on all 3 runs.
- I, spec: the same as C04-15.
- M: the segment has no sibling.

## Options per item (no choice made)
- (a) Keep null.
  - I: the item stays in force under the §3.7 reading recorded in its notes.
  - M: the scorer compares the predicted temporal against null.
  - M: production quarantines any candidate that carries the phrase (UNMAPPABLE_TEMPORAL).
  - I: what stays unfixable is a candidate quoting the phrase, which cannot compile under the current classifier and grammar.
  - Denominator: 35.
- (b) Amend the gold temporal.
  - I: for the single-period items (C04-15, C14-11, C17-03 and, on a timing reading, C05-01 and C14-10), the grammar allows only a two-bound DURING. A faithful value needs two named bounds, which the text does not supply. The notes call a same-name pair "knowingly unfaithful".
  - I: for C10-03 there is no DateRef pair naming the pendency's bounds.
  - I: for C13-01 the gold already holds the phrase as a condition, and no form starts with "upon".
  - Mechanics (M + I): an amendment is a guideline change and a restamp. The item's stamp then differs from its segment's cassette, so the item is cassette-unscoreable until the segment is re-recorded (F16).
  - Denominator: 34 for that item until re-record, 35 after. This is arithmetic about scope only.
- (c) Tag an existing gap.
  - M: no existing tag names a single-slot DURING, an event-bounded interval, or a request condition. The REPRESENTATIONAL tags that exist are listed above.
  - M: F25 ruled that no tag is minted.
  - If an existing excluding-kind tag were applied: in force becomes 35 − 1 = 34 per item, and the item leaves the in-force set.
  - All seven tagged: 35 − 7 = 28.
- The options interact only through the denominator.

## Cross-item
| family (I) | items | shared ruling? |
|---|---|---|
| term-relative period (duty timing) | C04-15, C17-03 | yes: one single-period DURING ruling |
| for + named period | C14-11 | shares that ruling (its notes cite the same precedent) |
| term or period as object or noun modifier | C05-01, C14-10 | item-specific: is the phrase the duty's timing at all |
| event-bounded interval | C10-03 | F25's own class, item-specific |
| request-triggered | C13-01 | item-specific; gold already treats it as a condition (§3.8.2) |
| defined-date term (context) | C04-03 | F41, non-null BY |

- M: restamp exposure under (b): C04-017 (C04-15 and C04-14), C05-027, C10-025, C13-017 (C13-01 and C13-02), C14-040, C14-080 (C14-11 and C14-12), C17-006. That is 7 segments and 21 runs.
- I: restamping one item on a shared segment leaves its sibling at the old stamp. After a re-record at the new stamp, the sibling becomes stale too (§22.3), unless it is restamped as well.
- Arithmetic only:
  - all seven: 21 runs × 1.9–2.2 = 40–46 charged calls (at the measured 2.29 per run on these segments, 48);
  - one segment: 3 × 1.9–2.2 = 5.7–6.6 calls.

## Reviewer questions
- C04-15: does "During the Term of this Agreement" carry a timing phrase under §3.7, and if so, is null with no tag still conforming?
- C05-01: does "during the Term" time the duty or scope the object, as the notes say?
- C10-03: does the event-bounded interval stay null and untagged, as F25 NARROW currently leaves it?
- C13-01: is "upon request" a condition only (§3.8.2) and never a temporal?
- C14-10: does the Quarter phrase time the duty or modify the Forecast? And F41: should it be tagged?
- C14-11: does the single named Warranty Period follow the C04-15 and C17-03 ruling? And F41: should it be tagged?
- C17-03: the same question as C04-15.
- Single-period DURING family: should the freeze-pass sizing that F25 queued come before any ruling here?
- Modifier family: is there a guideline test for "phrase attaches to another noun" that applies to both C05-01 and C14-10?
- Event-bounded family: does F25 NARROW stay as ruled?
- Request family: is §3.8.2's condition treatment final?

## Not established
- Why C14-10's rules_cited omit 3.7 and its notes say nothing on temporal: there is no text to read.
- The guideline version number any amendment would take: not stated anywhere I read.
- Whether §8's "Annotate what the document says" row for `during the Term` and the null-on-unrepresentable reading in the item notes are reconciled in a section I did not read. I found no reconciling text in §3.7, §8, §8.6.1 or F25.
