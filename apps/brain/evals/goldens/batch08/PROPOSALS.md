# Batch 8 — per-position proposals (NOTHING LOCKED, NOTHING RULED)

2026-12-29; batch 8 per-position proposals; nothing locked; produced at HEAD bc4f264; guideline v0.68 as written; annotated blind to pipeline behaviour; reviewer rulings A1, A2, A3, B3, F1; no item, segment record or exclusion exists yet

These drafts are kept in this markdown file, not in `items/` or `segments/`, for the same reason batch 7 gave (`batch07/PROPOSALS.md:7-11`): scripts and tests glob `batch0*/items/*.json` as gold. No segment text is reproduced. Spans are given as `[span_char_start:span_char_end]` offsets into the draw entry's segment text, and quoted phrases are at most 8 words.

## Party index key (ruling A3)

`P<i>` is entry `i` (0-based) of the registry's `parties` list. `P<i>.a<j>` is alias `j` (0-based) of that entry's `aliases` list. The lock commit resolves these tokens to the alias strings.

| document | key path | parties | aliases per party |
| :--- | :--- | --: | :--- |
| C14 | `apps/brain/evals/registry/C14.json` → `parties` | 2 | 2, 2 |
| E07 | `apps/brain/evals/registry/E07.json` → `parties` | 2 | 1, 1 |
| C03 | `apps/brain/evals/registry/C03.json` → `parties` | 2 | 1, 1 |
| C17 | `apps/brain/evals/registry/C17.json` → `parties` | 4 | 1, 3, 1, 1 |
| C05 | `apps/brain/evals/registry/C05.json` → `parties` | 2 | 1, 1 |
| C11 | `apps/brain/evals/registry/C11.json` → `parties` | 2 | 1, 2 |
| C06 | `apps/brain/evals/registry/C06.json` → `parties` | 5 | 1, 0, 1, 1, 1 |

## Positions and fill rule

- **First 10 eligible positions:** 1 `C14-122`, 2 `C14-056`, 3 `E07-003`, 4 `C03-097`, 5 `C17-063`, 7 `C17-050`, 8 `C14-132`, 9 `C03-196`, 10 `C05-004`, 11 `C11-002`.
- **Reserves:** 12 `C06-087`, 13 `C14-149`, 14 `C06-071`. They are used only if one of the 10 is excluded, and in queue order.
- **F1:** a segment proposed for exclusion is not counted as walked. The walk continues in queue order to the next ELIGIBLE position until 10 annotated items exist.

## Summary

| pos | segment | doc | verdict | items | confidence | flags |
| --: | :--- | :--- | :--- | --: | :--- | :--- |
| 1 | `C14-122` | C14 | ANNOTATE | 1 | UNCERTAIN (action) | none |
| 2 | `C14-056` | C14 | ANNOTATE | 2 | CONFIDENT / UNCERTAIN | none |
| 3 | `E07-003` | E07 | EXCLUDE WHOLE (§2 cross-reference) | 0 | AMBIGUOUS | none |
| 4 | `C03-097` | C03 | ANNOTATE | 1 | AMBIGUOUS | none |
| 5 | `C17-063` | C17 | EXCLUDE WHOLE at zero clauses | 0 | CONFIDENT | none |
| 7 | `C17-050` | C17 | EXCLUDE WHOLE at zero clauses | 0 | CONFIDENT | none |
| 8 | `C14-132` | C14 | ANNOTATE | 1 | CONFIDENT | none |
| 9 | `C03-196` | C03 | ANNOTATE | 3 | AMBIGUOUS | §3.7 versus §8 tension (9a) |
| 10 | `C05-004` | C05 | EXCLUDE WHOLE (definition) | 0 | CONFIDENT | none |
| 11 | `C11-002` | C11 | EXCLUDE WHOLE (recital) | 0 | CONFIDENT | none |
| 12 | `C06-087` | C06 | EXCLUDE WHOLE on §2's 1–3 band | 0 | CONFIDENT | none |
| 13 | `C14-149` | C14 | ANNOTATE | 2 | AMBIGUOUS | F25; §3.7 versus §8 tension |
| 14 | `C06-071` | C06 | EXCLUDE WHOLE (§2.6 orphan fragment) | 0 | CONFIDENT | none |

**Yield if every recommendation is ruled as proposed:** 8 items from the first 10 positions. Positions 3, 5, 7, 10 and 11 are excluded, so F1 walks on to 12 (excluded, 0 items), 13 (2 items) and 14 (excluded, 0 items). That gives **10 items with reserves**.

**Concentration:** 6 of the 10 items come from C14 (positions 1, 2, 8, 13) and 4 from C03 (positions 4, 9). A downward ruling on positions 1, 2, 4, 8, 9 or 13 leaves the batch short after reserve 14. Walking on to position 15 (`C03-007`) needs a reviewer decision.

---

## STANDARD QUEUE

### Position 1 — `C14-122` (C14, 237 chars) — PROPOSE: ANNOTATE 1 ITEM

Dispositions (§2.7): the section number `[0:5]` is a heading (bulk). Sentence `[6:237]` is ANNOTATED. Obligation-bearing clauses: 1. The proviso inside the sentence states that the waiver will not be valid against a malicious actor. That is a future fact about the waiver (§3.2 "will" rule), not a duty, so it is content of the same item.

- **modality:** `MUST`
- **action:** `PROCURE`; **action_accept_set:** [`PROCURE`]. The real verb is "include" (in its policies a waiver clause).
- **object_class:** `waiver_of_subrogation_clause`; accept set [`waiver_of_subrogation_clause`, `subrogation_waiver`]
- **obligor:** P0.a0. **obligee:** P1.a1 (the party the waiver runs in favour of, in span)
- **conditions:** [] (the proviso narrows the waiver's reach, which is object scope under §3.8's removal test)
- **temporal:** `null`; **vague_temporal_phrase:** `null`
- **underspecified:** `false`; **missing_fields:** []
- **known_gaps:** [`action_not_in_taxonomy`]
- **span:** `[6:237]`
- **annotator_confidence:** `UNCERTAIN` (taxonomy encoding, §14.1)
- **rules_cited:** §3.2, §3.4, §3.5, §3.8, §8.8, §14.1
- **notes:** The verb "include" has no taxonomy member. PROCURE is the nearest (arranging cover through insurers). The waiver beneficiary is named in span, so obligee is P1.
- **ALTERNATIVE:** `ESTABLISH` as a defensibly mappable verb, with no tag. §8.8's mappability test decides between them.
- **ALTERNATIVE (obligee):** `ABSENT`, if the reviewer reads the beneficiary of the waiver as not owed the performance (§3.5).
- **FLAGS:** none

### Position 2 — `C14-056` (C14, 372 chars) — PROPOSE: ANNOTATE 2 ITEMS

Dispositions (§2.7):
- `[0:13]` is a section number plus heading (bulk).
- `[13:132]` is ANNOTATED (2a).
- `[133:270]` is ANNOTATED (2b).
- `[271:372]` is NOT_OBLIGATION_BEARING. It is an illustrative "may include" with a non-party subject (the measures), §3.5, and grants no party a permission.

Obligation-bearing clauses: 2.

**Item 2a [13:132]**
- **modality:** `MUST` ("will" as an undertaking, §3.2)
- **action:** `NOTIFY`; accept set [`NOTIFY`, `REPORT`]
- **object_class:** `delay_cause_and_extent`; accept set [`delay_cause_and_extent`, `delay_notice`]
- **obligor:** P1.a1. **obligee:** P0.a0
- **conditions:** []
- **temporal:** `RELATIVE_TO_TRIGGER(after, "learning of any possible delays")`; **vague_temporal_phrase:** "Immediately"
- **underspecified:** `true` (trigger, §3.9 item 3); **missing_fields:** [`temporal`]
- **known_gaps:** [`relative_trigger_preposition`] (the preposition is "upon", §8.9)
- **annotator_confidence:** `CONFIDENT`
- **rules_cited:** §3.2, §3.4, §3.7, §3.9, §8.9, §15.5
- **notes:** This is §15.5's "Immediately upon X" bullet exactly. The trigger decides the form, and the vague word is recorded in the non-scored field.

**Item 2b [133:270]**
- **modality:** `MUST` (an efforts qualifier does not change modality, §16.2)
- **action:** `CURE`; accept set [`CURE`]. The real verb is "minimize" (the delay).
- **object_class:** `delay_mitigation`; accept set [`delay_mitigation`, `delay`]
- **obligor:** P1.a1. **obligee:** `ABSENT` (the other party appears only in a cost phrase)
- **conditions:** []
- **temporal:** `null`; **vague_temporal_phrase:** "at once"
- **underspecified:** `true`; **missing_fields:** [`obligee`]
- **known_gaps:** [`action_not_in_taxonomy`]
- **annotator_confidence:** `UNCERTAIN` (taxonomy encoding)
- **rules_cited:** §3.4, §3.5, §8.8, §15.2, §16.2, §16.3
- **notes:** "minimize the possible delay" is mitigation, which is not the cure of a breach. The nearest member is CURE, so the item is tagged. The efforts standard has no IR field (§16.3, F29 observation, not a flag).
- **ALTERNATIVE:** `CURE` as defensibly mappable, like §8.8's "address and correct", with no tag.
- **ALTERNATIVE (obligee):** P0.a0, if the cost phrase "at no additional cost to P0" is read as naming the owed party.
- **FLAGS:** none

### Position 3 — `E07-003` (E07, 362 chars) — PROPOSE: EXCLUDE WHOLE on §2 cross-reference dependence

Dispositions:
- `[0:149]` is a running page header, a corpus artifact (§8.7, bulk). It sits before the clause, not inside a span.
- The "Remedial Support" label `[149:169]` is a heading. The candidate sentence is `[170:362]`.
- The one candidate sentence is "P0 shall respond as provided below", triggered on receipt of a notice from P1.

The candidate's operative content is the phrase "as provided below", which points outside the segment. What the obligor must do, and therefore `action` and `object_class`, cannot be determined without resolving it. That meets §2's scored-field dependence test (v0.28 row).

- **exclusions.json entry the reviewer would record:**
  - `doc_id` E07
  - `segment_id` `E07-003`
  - `exclusion_log_id` `E07-003`
  - `rule` §2 (cross-reference-dependent)
  - `scope` WHOLE
  - `reason` (one sentence)
  - `observations` (corpus header at the segment start, §8.7)
  - `logged_at`
  - `segment_text`
  - `span_char_start`, `span_char_end`, `span_text` for the candidate
- **ALTERNATIVE:** annotate 1 item: `MUST`, P0.a0 to P1.a0, the real verb "respond" (a genuine gap with nearest `PROVIDE`, tag `action_not_in_taxonomy`), and `RELATIVE_TO_TRIGGER(after, receipt of notice)` with `relative_trigger_preposition`. Its object would be under-determined, which is what §2's test asks about.
- **annotator_confidence:** `AMBIGUOUS`
- **FLAGS:** none

### Position 4 — `C03-097` (C03, 561 chars) — PROPOSE: ANNOTATE 1 ITEM

Dispositions (§2.7):
- `[0:3]` is a list marker (bulk).
- `[4:162]` is ANNOTATED.
- `[163:298]` is NOT_OBLIGATION_BEARING. It is a copular "be solely responsible for" with the complement head "costs", the ABSORB limb (a) of §8.8.4.
- `[299:561]` is NOT_OBLIGATION_BEARING for the same reason (ABSORB, head "costs"). Its subject is also a role description.

Obligation-bearing clauses: 1.

**Item 4 [4:162]**
- **modality:** `MUST`
- **action:** `PAY`; accept set [`PAY`]
- **object_class:** `audit_costs`; accept set [`audit_costs`, `audit_expenses`]
- **obligor:** P1.a0 (the agent of the passive "be paid by"). **obligee:** `ABSENT`
- **conditions:** ["Except as provided in Subsection (d)"]
- **temporal:** `null`; **vague_temporal_phrase:** `null`
- **underspecified:** `true`; **missing_fields:** [`obligee`]
- **known_gaps:** [`exception_unsupported`]
- **annotator_confidence:** `AMBIGUOUS`
- **rules_cited:** §2 (cross-reference inside a verbatim condition), §3.5, §3.8, §8.8.4 precondition, §8 (exception carve-out)
- **notes:** A passive with an agent is an active-verb-equivalent allocation, so §8.8.4's copular precondition does not reach it and it is annotated normally. The carve-out quotes a cross-reference verbatim, which §2 admits.
- **ALTERNATIVE:** the sentence is a cost allocation in substance ("whose pocket?"), like its two copular siblings. That would make it NOT_OBLIGATION_BEARING and exclude the segment at zero clauses. §8.8.4's precondition (copular only) decides, and as written it points to the primary.
- **ALTERNATIVE (gap):** a carve-out that branch 3 of §3.8.1 drops would give `conditions: []` and no tag.
- **FLAGS:** none

### Position 5 — `C17-063` (C17, 843 chars) — PROPOSE: EXCLUDE WHOLE at zero clauses

- **S1:** "each hereby waive ... trial by jury". This is a present-tense self-executing performative and not obligation-bearing (§3.2.1).
- **S2:** "each hereby agree and consent that". Again a performative. Its content clauses set the mode of trial for a future dispute, which is the forum-allocation class (§2.8). They also grant a "may file" permission whose stated purpose is evidencing the waiver.
- **exclusions.json entry:**
  - `doc_id` C17
  - `segment_id` `C17-063`
  - `exclusion_log_id` `C17-063`
  - `rule` §3.2.1 and §2.8
  - `scope` WHOLE
  - `reason`
  - `observations`
  - `logged_at`
  - `segment_text`
  - span fields for each sentence
- **ALTERNATIVE:** annotate 1 `MAY` item for the "may file" clause. Its obligor would be a collective reference to the parties, so `underspecified` is `true` (§3.9 item 1, §8.4.1). It is not the main predicate (it is the content of "agree and consent that"), the same filter §8.8.4 applies.
- **annotator_confidence:** `CONFIDENT`
- **FLAGS:** none

### Position 7 — `C17-050` (C17, 732 chars) — PROPOSE: EXCLUDE WHOLE at zero clauses

- **The heading** is "Exclusive Remedy".
- **The remedy clause:** the indemnities "shall be the sole and exclusive" remedy. This is a non-party subject stating a status (§3.5, §8.8).
- **The entitlement clause:** the parties "shall not be entitled to" rescission. This is negated entitlement in the copular status class (§8.8.1).
- **The trailing clause:** "all of which the Parties hereto hereby waive". This is a performative (§3.2.1).
- **exclusions.json entry:**
  - `doc_id` C17
  - `segment_id` `C17-050`
  - `exclusion_log_id` `C17-050`
  - `rule` §8.8.1 and §3.2.1
  - `scope` WHOLE
  - `reason`
  - `observations`
  - `logged_at`
  - `segment_text`
  - span fields
- **annotator_confidence:** `CONFIDENT`
- **FLAGS:** none

### Position 8 — `C14-132` (C14, 758 chars) — PROPOSE: ANNOTATE 1 ITEM

Dispositions (§2.7):
- `[0:7]` is a section number (bulk).
- `[8:614]` is NOT_OBLIGATION_BEARING. It is "P0 shall be entitled to receive ...", an affirmative entitlement in §8.8's copular status class (§8.8.1: the class covers a right regardless of negation). Its correlative duty is the next sentence, so §2's "right only" exclusion does not fire.
- `[615:758]` is ANNOTATED.

Obligation-bearing clauses: 1.

**Item 8 [615:758]**
- **modality:** `MUST`
- **action:** `RETURN`; accept set [`RETURN`, `DELIVER`]
- **object_class:** `termination_information`; accept set [`termination_information`, `information`]
- **obligor:** P1.a1. **obligee:** P0.a0
- **conditions:** [] ("notwithstanding the provisions of Section 10.6" is a precedence clause, not a circumstance the duty depends on, §3.8)
- **temporal:** `RELATIVE_TO_TRIGGER(after, "termination of this Agreement")`; **vague_temporal_phrase:** `null`
- **underspecified:** `true` (trigger); **missing_fields:** [`temporal`]
- **known_gaps:** [`relative_trigger_preposition`] ("upon", §8.9)
- **annotator_confidence:** `CONFIDENT`
- **rules_cited:** §2.6, §3.4, §3.7, §3.8, §8.8.1, §8.9
- **notes:** "such information" resolves inside the segment from the preceding sentence (§2.6). The cross-reference sits in a precedence phrase that no scored field depends on (§2 v0.28 test).
- **ALTERNATIVE:** read the entitlement sentence as a `MAY` item under §3.2's table row "is entitled to". §8.8.1's class statement decides, and as written it points to the primary.
- **FLAGS:** none

### Position 9 — `C03-196` (C03, 782 chars) — PROPOSE: ANNOTATE 3 ITEMS

Dispositions (§2.7):
- `[0:5]` is a list marker (bulk).
- `[6:484]` is ANNOTATED (9a).
- `[485:782]` is ANNOTATED twice (9b and 9c, §4.3: two performances with different objects).

Obligation-bearing clauses: 3, at the band ceiling and eligible.

**Item 9a [6:484]**
- **modality:** `MUST`
- **action:** `DELIVER`; accept set [`DELIVER`, `PROVIDE`]
- **object_class:** `account_data`; accept set [`account_data`, `data`]
- **obligor:** P0.a0. **obligee:** P1.a0
- **conditions:** []
- **temporal:** primary `null`. The span states three alternative timing elements: on request, at expiration or termination, and at an earlier no-longer-required date. §8.12's `temporal_composition` fires on two or more elements that constrain the duty differently.
- **vague_temporal_phrase:** "promptly"
- **underspecified:** `false`; **missing_fields:** []
- **known_gaps:** [`temporal_composition`]
- **annotator_confidence:** `AMBIGUOUS`
- **rules_cited:** §3.4, §3.7, §8.12, §15.2, §15.5
- **notes:** The three triggers are disjunctive alternatives, so one `temporal` slot cannot hold them. Format and media terms are object scope, not conditions.
- **ALTERNATIVE:** `RELATIVE_TO_TRIGGER(after, "the expiration or termination of this Agreement")` as the one element, with `relative_trigger_preposition` and `underspecified: true`. §8.12 against §3.7's "do not avoid" decides.
- **FLAGS:** §3.7 versus §8 tension (§3.7's null-only-when-no-timing sentence against a known-gap encoding)

**Item 9b [485:678]**
- **modality:** `MUST`
- **action:** `RETURN`; accept set [`RETURN`, `DELETE`]
- **object_class:** `account_data_copies`; accept set [`account_data_copies`, `data`]
- **obligor:** P0.a0. **obligee:** P1.a0 (the "as directed by P1" phrase names the directing party)
- **conditions:** []
- **temporal:** `WITHIN(10, bd, "Thereafter")`, the trigger being the completion of 9a's delivery
- **vague_temporal_phrase:** `null`
- **underspecified:** `true` (business-day duration, §3.9 item 4); **missing_fields:** [`temporal`]
- **known_gaps:** [`compound_action`, `within_parenthetical`]
- **annotator_confidence:** `UNCERTAIN` (temporal trigger encoding)
- **rules_cited:** §3.4, §3.9, §8.3, §8.6.1, §8.13
- **notes:** "return or destroy" is a disjunctive two-verb action on one object (§8.3). The window has a parenthetical numeral, and its trigger is the anaphor "Thereafter" rather than an "of" phrase.
- **ALTERNATIVE (temporal):** `null`, since the "within" phrase names no "of" trigger, which reads §8.6.1's test as putting null on what the IR cannot represent.
- **ALTERNATIVE (obligee):** `ABSENT`
- **FLAGS:** none

**Item 9c [485:782]**
- **modality:** `MUST`
- **action:** `DELIVER`; accept set [`DELIVER`, `PROVIDE`]
- **object_class:** `return_or_destruction_certificate`; accept set [`return_or_destruction_certificate`, `certification`]
- **obligor:** P0.a0 (the shared subject). **obligee:** P1.a0
- **conditions:** []
- **temporal:** `null` (whether the 10 business days reach the second verb is a scope question, recorded in notes)
- **vague_temporal_phrase:** `null`
- **underspecified:** `false`; **missing_fields:** []
- **known_gaps:** [`shared_subject_split`]
- **annotator_confidence:** `AMBIGUOUS`
- **rules_cited:** §4.3, §3.7, §14.3
- **notes:** The second verb has its own object, so it splits off. Its span runs from the shared subject to the sentence end, so it is not byte-identical to 9b.
- **ALTERNATIVE:** fold 9c into 9b as one compound item, which gives 2 items for the segment (§4.3 against §8.3).
- **FLAGS:** none

### Position 10 — `C05-004` (C05, 295 chars) — PROPOSE: EXCLUDE WHOLE (definition)

- One sentence of the form "X shall mean ...". This is a definition with no obligation-bearing sentence (§2 exclusion table, row 1).
- **exclusions.json entry:**
  - `doc_id` C05
  - `segment_id` `C05-004`
  - `exclusion_log_id` `C05-004`
  - `rule` §2 (definition)
  - `scope` WHOLE
  - `reason`
  - `observations`
  - `logged_at`
  - `segment_text`
  - span fields
- **annotator_confidence:** `CONFIDENT`
- **FLAGS:** none

### Position 11 — `C11-002` (C11, 946 chars) — PROPOSE: EXCLUDE WHOLE (recital)

- A lettered recital ("B."). It states a party's knowledge, a request and a representation. None commands or forbids conduct, so it falls in §2's recital row.
- The "represents that" clause is a statement of fact, not a future duty to `REPRESENT` (§3.2.1's present-tense reasoning).
- **exclusions.json entry:**
  - `doc_id` C11
  - `segment_id` `C11-002`
  - `exclusion_log_id` `C11-002`
  - `rule` §2 (recital)
  - `scope` WHOLE
  - `reason`
  - `observations`
  - `logged_at`
  - `segment_text`
  - span fields
- **annotator_confidence:** `CONFIDENT`
- **FLAGS:** none

## RESERVES

### Position 12 — `C06-087` (C06, 1,655 chars) — PROPOSE: EXCLUDE WHOLE on §2's 1–3 band

There are at least 4 party-subject obligation-bearing clauses:
- continue to maintain casualty coverage;
- deliver certificates;
- not change deductibles without consent;
- cancel coverage on disposition if requested.

Two further clauses have policy or proceeds subjects (§3.5 non-party subject), and one heading.

- **exclusions.json entry:**
  - `doc_id` C06
  - `segment_id` `C06-087`
  - `exclusion_log_id` `C06-087`
  - `rule` §2 (1–3 band)
  - `scope` WHOLE
  - `reason`
  - `observations` (the clause count)
  - `logged_at`
  - `segment_text`
  - span fields
- **annotator_confidence:** `CONFIDENT`
- **FLAGS:** none

### Position 13 — `C14-149` (C14, 555 chars) — PROPOSE: ANNOTATE 2 ITEMS

Dispositions (§2.7):
- `[0:7]` is a section number (bulk).
- `[106:342]` contains two coordinated duties, ANNOTATED as 13a and 13b.
- `[8:105]` (the clarifying frame) belongs to the 13a span context, and `[347:555]` is NOT_OBLIGATION_BEARING. It is "the existence of a Dispute shall not enable", a non-party subject stating a status (§3.5, §8.8).

Obligation-bearing clauses: 2.

**Item 13a [106:342]**
- **modality:** `MUST`
- **action:** `PROVIDE`; accept set [`PROVIDE`]
- **object_class:** `manufacturing_outsourcing_services`; accept set [`manufacturing_outsourcing_services`, `services`]
- **obligor:** P1.a1. **obligee:** `ABSENT`
- **conditions:** []
- **temporal:** primary `null`. The span's timing is an event-bounded interval ("during any litigation, mediation or legal proceedings"), and no v1 form holds a one-slot event interval.
- **vague_temporal_phrase:** `null`
- **underspecified:** `true`; **missing_fields:** [`obligee`]
- **known_gaps:** []
- **annotator_confidence:** `AMBIGUOUS`
- **rules_cited:** §3.5, §3.7, §8.6.1, §8.12, §14.3
- **notes:** "continue to provide" maps to PROVIDE. The clarifying frame ("it is clarified that") is read as introducing the duty, not as a non-main-predicate content clause.
- **ALTERNATIVE (temporal):** `DURING` annotated as the text reads, with the proceedings as the interval. It would carry no tag, since F25 minted none.
- **FLAGS:** F25 (event-bounded interval); §3.7 versus §8 tension

**Item 13b [185:342]**
- **modality:** `MUST`
- **action:** `COMPLY`; accept set [`COMPLY`]. The real verb is "perform" (its obligations).
- **object_class:** `contract_obligations`; accept set [`contract_obligations`, `obligations`]
- **obligor:** P0.a0. **obligee:** `ABSENT`
- **conditions:** []
- **temporal:** primary `null`, on the same ground as 13a
- **vague_temporal_phrase:** `null`
- **underspecified:** `true`; **missing_fields:** [`obligee`]
- **known_gaps:** [`action_not_in_taxonomy`]
- **annotator_confidence:** `AMBIGUOUS`
- **rules_cited:** §3.7, §8.8, §8.6.1, §14.3
- **notes:** §8.8's table lists "perform" as a genuine gap. COMPLY is the nearest member. The two duties have different obligors, so this is not §8.4's mutual class.
- **ALTERNATIVE:** exclude the segment on §8.8.4's filter 3, reading the two duties as content of "it is clarified that" and so not main predicates.
- **FLAGS:** F25; §3.7 versus §8 tension

### Position 14 — `C06-071` (C06, 332 chars) — PROPOSE: EXCLUDE WHOLE (§2.6 orphan list fragment)

- A list item `(ii)` ending "; and". Its governing stem (the conditions to a party's obligations at closing) is outside the segment.
- The first clause has a non-party subject (the representations). The second states a closing condition ("shall have performed"), not a forward duty.
- **exclusions.json entry:**
  - `doc_id` C06
  - `segment_id` `C06-071`
  - `exclusion_log_id` `C06-071`
  - `rule` §2.6
  - `scope` WHOLE
  - `reason`
  - `observations`
  - `logged_at`
  - `segment_text`
  - span fields
- **annotator_confidence:** `CONFIDENT`
- **FLAGS:** none

---

## Questions for the reviewer

1. **Position 1:** action (a) `PROCURE` with `action_not_in_taxonomy`, or (b) `ESTABLISH` as mappable. Obligee (a) P1.a1, or (b) `ABSENT`.
2. **Position 2 (2b):** action (a) `CURE` with `action_not_in_taxonomy`, or (b) `CURE` as mappable. Obligee (a) `ABSENT`, or (b) P0.a0.
3. **Position 3:** (a) exclude on §2 cross-reference, or (b) annotate 1 item.
4. **Position 4:** (a) annotate the passive-with-agent `PAY` item, or (b) treat it as a cost allocation and exclude at zero. Carve-out (a) a condition with `exception_unsupported`, or (b) dropped.
5. **Position 5:** (a) exclude, or (b) annotate the "may file" clause as 1 `MAY` item.
6. **Position 8:** entitlement sentence (a) NOT_OBLIGATION_BEARING under §8.8.1, or (b) a `MAY` item.
7. **Position 9:** 9a temporal (a) `null` with `temporal_composition`, or (b) a single trigger. 9b temporal (a) `WITHIN` 10 bd, or (b) `null`. 9c (a) a separate item, or (b) folded into 9b.
8. **Position 13:** temporal (a) `null`, or (b) `DURING` as written. The frame (a) annotate, or (b) exclude on the main-predicate filter.

## Count

- **First 10 positions:** 8 items (positions 1:1, 2:2, 4:1, 8:1, 9:3).
- **With reserves:** 10 items (adding position 13:2).
