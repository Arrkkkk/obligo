# Obligo Tier-2 Gold Set — Annotation Guideline

**Version:** v0.68 (DRAFT — not yet frozen; all 16 v0.28 proposals are ruled and adopted into live rule sections — see §20's status line and §20.4's adjudication log. **v0.29 added §6.1**, the two-run exception; **v0.30 reconciled §6.1's tie rule with `report.py`'s G2**; **v0.31 amends §8.3.1** — its v0.23 default is unreachable by the pipeline — and opens **§22**, the conforming blocker, **decided at v0.32 as a deliberate deferral**. **v0.33 puts §9's dual denominator IN FORCE** on two independent grounds, adds §5 clause 5's number rule, §3.4's bounded freeze-pass exception, and the forward authoring rules §3.6 / §3.8.2 / §3.5.1 — **no annotation rule changed, no item restamped, no cassette stale**. **v0.34 records two MEASUREMENT corrections and changes no rule either** — §8.9's `on`/`until` rows and §15.3's loud-versus-silent class placement, both falsified by real model output from the compile-stage bottleneck investigation. **v0.35 adds §4.3.2** — a third splitting shape distinct from both existing §4.3 worked examples, reviewer-ruled at batch 3's `C04-139`: self-performance vs. a duty to bind/control a third party's conduct splits into two items even when the two verbs share an object phrase and a sentence subject, because the two performances do not share an actor. **v0.36 amends §4.2** — the resulting byte-identical spans (`C04-139`'s shared trailing object leaves neither item's minimal span shorter than the other's) break IoU's ability to discriminate between the two gold items, so a content-based tie-break on `action_accept_set` membership is added, falling through to ascending `item_id` when the tie-break itself is inconclusive. **v0.37 adds a **v0.61 ADDS NO ITEM, the set stays at 36, and NO PUBLISHED FIGURE MOVES: §10.1 F19 is ruled (§8.11), `E03-01` gains a SECOND known gap `lead_time_unrepresentable` (`REPRESENTATIONAL` / `INCOMPLETENESS`), and in-force criterion 2 holds at `3/10 = 30.0%`, all-items at `5/15 = 33.3%`, `K` at `14/32` — confirmed by a real `run_scoring.run()` before and after.** The annotator's *conclusion* survives (the temporal fails even unredacted — both the phrase as emitted on 3 of 3 runs and a plausible unredacted one return `UNMAPPABLE_TEMPORAL` through the production `compile_candidate()`); the *mechanism* does not. **It is NOT a §7 composition gap**: no v1 form pairs a `duration` with a `direction`, so granting free composition of all five forms would not rescue the clause — the gap is **single-form expressiveness**, and the nearest composable approximation (`WITHIN 30d OF X` ∧ `BEFORE X`) denotes the **complement** of *"at least 30 days before X"*. **NOT RESTAMPED, with the alternative MEASURED rather than argued**: restamping would stale `E03-005`'s cassettes and move all-items `5/15 = 33.3%` → `5/14 = 35.7%` purely by dropping a `PARTIAL` item out of the denominator. **THE TWO ANNOTATORS' AGREEMENT ON `redacted_value` IS NOT CORROBORATION** — cold explicitly declined the composed reading and named a *different* composed element, so set equality on `known_gaps` is agreement about a tag and never about the mechanism behind it. **§8's `EVERY`+`DURING` ROW IS CORRECTED**: it stated the grammar path where the extraction path is `UNMAPPABLE_TEMPORAL` — the **fourth** tracked instance of a grammar-layer guarantee the extraction path bypasses, and the first that had **propagated**, having been cited by an annotator as a reason not to tag. **F17 is UNMOVED** (kind-scoped band holds at `(17, 19)`; `redacted_value` already excluded the item on both sides) **but `G` moves `6/31 → 7/31`** — and, on the CONFORMING-scoped `G`, `4/26 → 5/26`, which **crosses that instrument's `REDESIGN` anchor**, so F19 is **not** verdict-neutral and this ruling's own first pricing said it was (corrected before landing; `G_swing` and the `(15,15)` scoreability point are unaffected). Pricing it surfaced a real defect in `G`'s reproduction, **closed here**: it read `known_gaps` live against a transcribed population, four items have drifted since the seal, and the published `G = 6/31` had been surviving by **coincidence** — two drifts cancelling — while `G_swing` and the band had already moved. Population is now derived from the sealed `comparison.json` and a `PRE_TAG` map restores a genuine historical reproduction, mirroring K's own v0.53 fix. **One new entry opened rather than folded in, F20** (should a future §7 run seal `known_gaps` into its artifact, so override maps become unnecessary?). **v0.62 EXECUTES §10.1 F1 — THE FIRST QUEUE ENTRY SINCE F9 TO MOVE A PUBLISHED FIGURE, AND THE FIRST SINCE THE FREEZE-PASS QUEUE OPENED TO MOVE ONE *UPWARD*: in-force criterion 2 `3/10 = 30.0%` → `5/10 = 50.0%`, all-items `5/15` → `7/15 = 46.7%`, confirmed by a real `run_scoring.run()` before and after.** All three queued accept-set widenings land as ONE atomic event, the sequencing F5 made binding: `C02-01` gains *"Antares or its Subcontractor"*, `C02-03` gains `invoice_costs`, `C11-01` gains `principal_interest`. **NO ITEM ADDED (the set stays at 36), NO ITEM RESTAMPED, NO CASSETTE STALED, NO MEMBER REMOVED** — and scoreability is unchanged at 15 scored / 21 cassette-unscoreable, so nothing is bought by dropping an item. **The v0.58 sizing was RECONFIRMED, not carried forward** — it was stated on a `/9` denominator v0.59's kind-scoping has since moved to `/10` — and the `+2` reproduces exactly, movers `C02-01` and `C02-03`. **`C11-01` is worth ZERO as predicted** (modal stays `PARTIAL`; one of three failing clauses removed). **The widen-and-restamp alternative was MEASURED and refused at `3/7 = 42.9%`** — both movers leave the denominator, the numerator does not move, and the figure improves purely by shrinking. **A second-instrument effect the sizing never priced is disclosed rather than found later (§3.6.1's dual-predicate rule): `K` unmoved at `14/32`, in-force `A` unmoved at `7/27`, but the published LEGACY per-clause profile would have drifted `5_object` 6 → 5 via `C11-01`** — held by the `PRE_RESTAMP` mechanism F11/F13 already use, so the dated run still reproduces exactly. **A LATENT DEFECT IN THAT MECHANISM IS FIXED: `PRE_RESTAMP` held `C10-01` twice, so F19's v0.61 entry silently overwrote F11's v0.44 slot correction** — inert (the item fails `5_object` either way, so no published figure was ever wrong) but the guard was dead for two rulings; merged, with an AST duplicate-key test verified RED against the reintroduced defect. **v0.64 ADDS NO ITEM — the set stays at 48 — AND NO PUBLISHED FIGURE MOVES: §10.1 F22 is ruled at §8.8.5. §8.8's SUB-CHOICE (single-verb `action_accept_set`, no widening) is CONFIRMED and its *"v0.24 default, pending confirmation"* flag is DISCHARGED; in-force criterion 2 holds at `5/10 = 50.0%`, all-items at `7/15 = 46.7%`, `K` at `14/32`, `A` at `7/27` — confirmed by a real `run_scoring.run()` before and after, not hand-computed.** **THE §8.8-vs-§14.3 TENSION IS A ROUTING ERROR AT §14.1, NOT A CLASH OF TWO LIVE RULES**: §14.3's precondition is *sentence* ambiguity (*"`AMBIGUOUS` is a property of the text"*), a genuine gap is *encoding* uncertainty — §14.1's `UNCERTAIN`, routed to §14.4 — and **all three logged items in fact took §14.4**, every one carrying `adjudicated_by: reviewer`. **A second ground is stated because `C10-02`'s case is genuinely arguable and saying so is cheaper than defeating it**: §14.3's remedy presupposes each competing reading is REPRESENTABLE, so a widening here records indecision among known-wrong answers, which is §14.2's prohibition applied to clause 2 instead of clause 8. The principle is promoted from §14.2 rather than authored — **`action_accept_set` records what the SENTENCE admits, never what the TAXONOMY forces the annotator to settle for** — in the shape §8.6.1 took. **THE NARROW FIX IS REJECTED ON A MEASUREMENT, NOT A PREFERENCE: across 4 of 4 items that recorded a runner-up it admits NOTHING** — the runner-up is always a *competitor* to the nearest verb (`GRANT` against `ESTABLISH`, `DELIVER` against `PROCESS`) rather than a synonym of it, and where genuine synonyms exist (`E03-03`'s `GUARANTEE`/`WARRANT`/`ASSURE`) they are OFF-TAXONOMY, which is what made the item a gap; its second reading is §8.8.2's mappability test, which returns NO for the whole class by construction; and it has no mechanical test, §8.3.2's own sustained objection. **THE EMPTY-SET ALTERNATIVE IS RE-PRICED AGAINST THIS RULING'S OWN CONCLUSION and still rejected**: v0.59's kind-scoping has since removed every item in the class from §9.1's in-force denominator, so §8.8's decisive v0.24 cost (*"a guaranteed failure for roughly one item in four"*) now lands only on the all-items figure — it is far cheaper than when deferred, and is refused on the narrower ground that both figures are recoverable from the committed data either way. **THE CLASS IS EIGHT ITEMS, NOT THREE** (16.7% of 48, inside §8.8's sampled 23% CI [11%, 42%], which is deliberately NOT restated per §8.8.2's own rule) — all eight already carry a singleton, so the three logged instances are only where the collision was noticed. **`E08-04`'s PROVISIONAL DISPOSITION IS DISCHARGED, NOT CHANGED**: not one field moves and it is NOT restamped (`C11-02`/`C04-06`'s v0.54 precedent — a rule that confirms rather than changes earns no restamp, and the fact that its segment has no cassette makes it *free*, which is not a reason). **A CONFIRMATION MUST NOT BANK THE SECTION'S OWN COMPLAINT**, so a reporting rule is added: clause 2 on an `action_not_in_taxonomy` item is disclosed wherever criterion-2 figures appear as a **forced-choice agreement check, not an action-identification measurement** (`report.py` G9) — the honest half of the empty-set alternative without its data change. **COST IS MEASURED ON FOUR INDEPENDENT GROUNDS, each verified by execution, and the load-bearing half is that a WIDENING COULD NOT HAVE MOVED A FIGURE EITHER** — so the ruling could not have been reached for to protect a number: the tag is `REPRESENTATIONAL` so §9.1 excludes it; all eight items are cassette-unscoreable today; `C10-02` and `C14-04` are `NON_CONFORMING` under §5.1's A1 gate so they sit outside both sides of `A` and `G`; and **no LEGAL widening can flip the legacy published `K`'s `2_action`**, since cold's paired slots are off-taxonomy and §3.4 admits only taxonomy verbs into a gold accept-set. **A first draft of the cassette row was WRONG** — `E01-01` and `C04-06` *are* cassette-backed — corrected by reading the run's own G8 list rather than the cassette directory. **`annotator_confidence` is deliberately NOT corrected on the four `AMBIGUOUS` items**: the field is read by no code under `apps/brain` (verified) and `C10-02`'s reading is arguable. **v0.66 ADDS NO ITEM — the set stays at 60 — AND NO PUBLISHED FIGURE MOVES: §10.1 F31's consolidation pass is executed at §10.3 and its stratum-artifact verdict is `NOT MEASURABLE FROM THIS SET`**, on two independent grounds — F31(e)'s pre-fixed `> 10` threshold fires under both defensible readings of its own attribution criterion (14 of 32 and 22 of 32 unattributable), and the two readings disagree on the SIGN of the batches-1–4 deviation (`+0.248` against `−0.452`, both outside the band). The confound is that **the explicit `OPENED BY <segment>` convention began with batch 5**, so the stratum cannot be separated from the era. F25/F28/F29 are sized separately and never summed (16/16/11; 5 segments/4 documents; 71/66/16), **F29's forcing function turns out ALREADY MET by four locked items carrying a legible efforts standard**, **F27's splitter defect is measured suppressing F28's own founding instance from a sentence-scoped sweep**, and one row is opened (**F33**) — whose first framing was wrong and is corrected in §10.3.4 as new text: §8.9 already rules the `until` class, so F33 files only the narrower question of whether its `before` reading stays faithful for a CONTINUING duty. No new batch is drawn; F31(4) stands. **v0.67 ADDS NO ITEM — the set stays at 60 — AND NO PUBLISHED FIGURE MOVES: the Tier-B `v4` conditions probe HAS RUN (§10.1 F31(1)), 21 of 36 approved calls, no halt.** **RULE B IS VALIDATED at 3/3 on every pair** — `C11-094` pair 1 `MERGED` 2/3 → `CONFORM` 3/3, pair 2 `DROPPED` 2/3 → `CONFORM` 3/3, and the **hold-out** `E02-010` `MERGED` 2/3 → `CONFORM` 3/3 — **with the hold-out's own `v3` baseline FAILING, which is what makes its pass mean anything**, and `C11-02`'s single-condition negative control staying one entry. **RULE A NEEDED NO CALL AND ITS QUESTION WAS MIS-SCOPED**: the model already emits Rule A's convention 3/3 byte-identically, so it is **gold** (`C04-01`, locked at v0.28) that does not conform, and the fix is gold-side conforming rather than a prompt change — which §3.8.2 had already rejected for this case. §3.8.2's *"neither rule is validated"* paragraph is corrected there as new text. **`v4` IS NOT ACTIVATED**: `registry.yaml` is byte-unchanged, the probe injected `v4` directly, and no gold cassette went stale. **A PASS DOES NOT LICENSE THE FLIP, now for a second and MEASURED reason (F34): `v4` is not side-effect-free** — span selection is byte-identical across arms but `temporal_raw` nulls rise 1/14 → 4/15 by **two different mechanisms** (an outright drop at `E02-010`, an absorption into `conditions` at `C11-094`), touching **no** target candidate and with attribution **suggestive, not established** at that n. One row opened (**F34**). **v0.68 ADDS NO ITEM — the set stays at 60 — AND NO PUBLISHED FIGURE MOVES: §2.8 is ruled (REVIEWER-RULED at batch 6's `C04-172`, the first forum-selection clause the gold set has reached), and `C04-172` is EXCLUDED WHOLE.** In-force criterion 2 holds at `5/10 = 50.0%`, all-items at `7/15 = 46.7%`, `K` at `14/32`, `A` at `7/27`, 60 items over 35 segments — confirmed by a real `run_scoring.run()` after the ruling (15 scored, 45 cassette-unscoreable, teardown clean); the run was made ONCE, after, and the pre-ruling figures are the published ones the committed suite already reproduces. **THE GROUND IS THAT A FORUM ALLOCATION OWES NO COUNTERPARTY PERFORMANCE** — it fixes the legal position of a dispute that may never arise rather than requiring either party to render anything to the other in the course of performing the agreement, so there is no deliverable, no deadline and no correlative party owed a performance. **TWO NEARER-LOOKING GROUNDS ARE SET ASIDE AS NON-DECIDING AND SAID TO BE SO**: not the thing-subject ground, which is UNAVAILABLE because `C04-03` and `C14-05` are locked thing-subject agentless passives; and **not the taxonomy gap** — no `ACTIONS` member denotes *bringing an action in a named court*, and that observation is real but does not decide, since §8.8 exists so a genuine gap is TAGGED rather than excluded and §3.7 forbids avoiding known-gap forms. **Not §2.5 either**, whose operative trigger is unreviewable discretion — the distance §8.8.4 already corrected a disposition for stretching. **The counter-reading is recorded rather than defeated** (`shall` + a performance verb + an observable breach; it would have been the second both-`ABSENT` item after `C14-06`), and the cost is **figure-neutral under BOTH dispositions**, which is the honest half: an annotated item would have carried `action_not_in_taxonomy` and `corpus_artifact_in_span`, both `REPRESENTATIONAL`, so §9.1 excludes it from the in-force denominator either way — **neither disposition could have moved the headline figure, so the ruling could not have been reached for to protect one.** **FORWARD GUIDANCE: the class is 9 instances across 9 documents**, measured by a screen gated on `C04-172` before any count was read off it and **publishing its own 64% override rate (16 of 25 raw flags hand-rejected)**, preserved at `holdout/forum_allocation/screen.py`. A neighbouring party-subject `MAY` shape (`C04-171`, `C13-046`, `C14-148`) is deliberately left unruled. One row opened (**F35**, OPENED BY `C04-172`): does the ground reach an arbitration SEAT carrying an ancillary performance?
recommended `object_class` naming convention to §4.3.2** — `self_` / `third_party_` prefixes over
a shared root, so future flow-down splits land on visibly parallel labels rather than an
unrelated pair invented fresh each time. **v0.38 adds §3.2.1** — present-tense self-executing
performatives (`hereby grants`/`assigns`/`appoints`/`releases`/`waives`) are excluded as not
obligation-bearing under IR v1, on the identical non-obligation principle §3.2's own
"will"-future-fact rule already states one tense later: nothing is left to monitor once a
performative act takes effect at execution, whether that happens in the present or the future.
Reviewer-ruled at batch 3's `C22-022`, where a hereby-clause sits coordinated with a genuine
future undertaking. **v0.39 adds §2.5** — clarifying, not replacing, §2's own "party's right, no
correlative duty" exclusion row: a `MAY`-shaped clause excludes only when it lacks monitorable
stakes (no correlative party, no deadline, no gating condition), the identical underlying
principle §3.2.1 already applies to present-tense performatives, reached from a different
surface pattern. Reviewer-ruled at batch 3's `C04-026`, a broad "reserves the right to
manufacture/sell/export/... in any manner and for any purpose whatsoever" boilerplate clause.
**v0.40 adds a marker-equivalence ruling to §3.8.1's branch 3** — confirms, for the first time
in practice rather than in the abstract, that a non-`unless` carve-out marker (`except to the
extent`, reviewer-ruled at batch 3's `C10-016`) routes through branch 3 exactly like `unless`
does, tagged `exception_unsupported`; names a small citable set of equivalent markers (`unless`,
`except to the extent`, `save where`, `other than in cases where`); and notes, without editing
it, that §8.2's own "Rule" paragraph still names the pre-rename tag `unless_unsupported` —
superseded at the original consolidation pass (§20.4 decision 5, 2026-08-22) but never
corrected in §8.2's own prose.)
**v0.41 change:** Four additions from batch 3's first three standard-queue candidates,
`C11-046`, `C11-101`, and `C06-016` — three forward rule extensions, one MEASUREMENT
CORRECTION. Neither
restamps a locked item nor stales a cassette. **(1) §2.5 gains a generalizing note (§2.5.1)**:
its "no monitorable stakes" test is confirmed to reach beyond `MAY`-shaped rights-reservations
to `shall`-shaped clauses carrying the identical unreviewable-discretion character. `C11-046`'s
*"The allocation of the Advertising Contribution between international, national, regional, and
local expenditures shall be made by BKC in its sole business judgment"* is excluded not on
grammar (`shall`, not `may`) but because *"in its sole business judgment"* leaves no standard
BKC could be held to and no way the clause could ever be breached — the identical absence of
monitorable stakes §2.5 already named for `C04-026`'s rights-reservation. Reviewer-ruled; cited
as the confirming instance. **(2) §2.4's "6 segments, contained" claim is CORRECTED, not merely
supplemented.** `C11-046`'s own corruption (`uncle` for `under`) matched neither of §2.4's two
catalogued signatures, which is what motivated a dedicated re-sweep of document C11 — same
rigor as the original detection pass, and validated against the six known instances before
trusting any new output (Standing Principle 7's own discipline) — rather than logging a
seventh isolated instance and moving on. **Corrected finding: the corruption class reaches 14
of C11's 128 pool segments (10.9%), not 6**, and two of the original six (`C11-006`,
`C11-063`) each carry a **second**, previously unrecorded corruption instance the original
pass never logged. Full corrected table and methodology in §2.4. **(3) §8.8 gains a
clarifying note (§8.8.1)**: its own copular "not an obligation clause at all" class
(*"shall not be liable/entitled"*) is confirmed to cover the **negated-entitlement** form
too — *"shall have no right of X"* / *"shall have any right of X...unless"* states a legal
status, not commanded conduct, exactly like its affirmative counterpart; negation does not
change which test applies. `C11-101`'s *"No Principal shall have any right of subrogation,
repayment, reimbursement or indemnity whatsoever, unless and until the Obligations are paid or
performed in full"* is the confirming instance; its trailing *"...and all debts owed by the
Franchisee to any Principal are hereby subordinated to the Obligations"* independently
excludes under the existing §3.2.1 hereby-performative class, no extension needed there.
**(4) §3.8 gains a new subsection, §3.8.3**: a "belt-and-suspenders redundant condition
restatement" — the same real-world circumstance stated twice, non-adjacently, sandwiching an
obligation's verb and object — collapses to **one** `conditions` entry, chosen by a **hard
positional tiebreak** (the occurrence structurally closest to the governing modal verb, never
by "completeness" — the applicability gate that admits this section in the first place already
requires every candidate occurrence to be informationally identical, so there is nothing left
to compare on but position), with every non-winning occurrence recorded in `annotator_notes`
rather than dropped. Introduces a new, optional field, `conditions_accept_set` (parallel
list-of-lists indexed to `conditions`), so clause 7 accepts any non-winning occurrence's
verbatim phrasing too — the first accept-set-shaped mechanism `conditions` has ever needed.
Confirming instance: `C06-016`'s *"...shall be required, **if requested by the applicable
counterparty**, to provide adequate assurance of future performance with respect to such Lease
or Contract **if the applicable counterparty so requests**"*. §1's field table is updated to
list the new field. `C06-016` is locked as `C06-01`, batch 3's sixth item. **(5) §2 gains an
observational note, recorded not resolved**: a second batch-3 instance (`C14-139`, after
`C17-077`) of a segment exceeding the 1-3 clause band without being a chained-single-sentence
case — flagged so a third instance is recognized as a pattern rather than rediscovered, not
acted on from two data points. `C14-139` is excluded rather than annotated, mechanically, on
the identical band ground as `C17-077`; its two live judgment calls (§8.8.1 does not extend to
genuine liability-retention/"remain responsible" language, which stays a real `MUST`; and a
"comply with A, and also comply with B" sentence over two independently-breachable requirement
sets splits into two items under §4.3, the `"notify and remedy"` shape not the
`"deliver...and keep current"` one) are preserved as forward guidance in the exclusion's own
log entry rather than cashed in on this segment, since eligibility is decided before content is
adjudicated and the reviewer explicitly declined to let prior analysis on an item bias its own
eligibility call. **(6) §2 gains §2.6**: self-containment is checked at sentence granularity,
not segment granularity — a segment containing an orphan list fragment (`C04-024`/`C22-025`'s
shape) is not disqualified wholesale merely because part of it lacks a subject/modal or depends
on external content; it is annotated where a self-contained sentence is embedded inside the
fragment-heavy enumeration, excluded only where the specific sentence itself fails the test.
Confirming instance: `C13-017`, an orphan `(a)`–`(j)` enumeration wrapping two fully
self-contained sentences inside item (h)'s text. Does not reopen `C04-024`/`C22-025` — a
segment that is *only* orphan fragments is still excluded whole. **(7) §3.8 gains §3.8.4**: a
third condition-counting shape, distinct from both §3.8.2 Rule B (independent conditions) and
§3.8.3 (the identical fact restated as two condition-shaped phrases) — a phrase that passes the
bare removal test in isolation but only restates scope a **non-condition-shaped** anchor
elsewhere in the segment (a heading, a list-item label) already fixes is anaphoric scene-setting,
not an independent gate, and is not entered as a second `conditions` entry. Confirming
instance: `C13-01`'s span, where `"In such a situation"` restates item (h)'s own heading and
`"upon request"` alone is the genuine, unanchored condition — caught on reviewer challenge
after an initial draft entered both as separate conditions. **(8) §2.6 gains §2.6.1**: the
1-3 clause-band over-count question, deferred at two prior instances, is answered with
corpus-wide measurement rather than deferred a third time after `C14-028` became the third
batch-3 instance. A proxy count (modal-bearing sentences per pool segment, the identical
`_MODAL_RE` `enumerate_pool()` already uses) over all 1,547 pool segments finds a **12.6%
corpus-wide baseline**, document-concentrated (0% to 25%+, `C14` at 18.3%/`n=153`, `C04` at
16.0%/`n=181`, both meaningfully above the mean on real sample sizes). Batch 3's standard queue
drew `C14` three times out of twelve candidates (25.0%) — disproportionate to its actual 9.9%
corpus share by segment count (153/1,547 pool segments; 3.6% by document count) — which is
sufficient on its own to explain two of the three over-band exclusions as document
composition, not a segmenter or band defect. **Conclusion, evidence-backed rather than a
guess: the 1-3 band is intentionally conservative and this rate is the accepted, expected cost
of it** — not a case for segmenter tuning (no cutting defect found) or band narrowing (would
trade this failure mode for more truncated segments, not an obvious improvement). `C04`/`C14`
are named as documents expected to run a higher over-band rate than average going forward, so
a future batch hitting the same pattern cites this section rather than re-investigating.
**(9) §3.5 gains §3.5.4**: `obligee` assignment is modality-independent — §3.5's ordinary
positional test governs `obligee` the same way for `MAY`/`SHOULD` as for `MUST`; `ABSENT` is
reserved for a genuine absence of any named counterparty, not applied by default whenever
modality isn't `MUST`. Confirming instance: `C13-041` (`C13-03`), the gold set's first
`MAY`-modality item — *"Either party shall have the right to terminate this Agreement...upon
written notice **to the other party**..."* — where `"the other party"` is named in-span and
annotated as `obligee` on the identical positional ground §3.5.3 already uses to promote an
in-span party for agentless passives. **(10) §3.5 gains a clarifying note (no new numbered
subsection)**: an in-segment anaphoric antecedent from a non-adjacent sentence does **not**
satisfy §3.5's in-span requirement for `obligor`/`obligee`, even where the real-world agent is
contextually unambiguous — tested and held at `C14-044`'s S4 (`C14-05`), where *"such
rescheduling"* unambiguously refers back to `NICE`'s discretion two sentences earlier, and
`obligor` is annotated `ABSENT` rather than `NICE`. Deliberately a narrower boundary than
§2.6/§3.8.4's segment-scoped extensions, since this feeds §5 clause 3's scored predicate
directly; the strong contextual reading is recorded in `annotator_notes`, not acted on. Also
records the first instance of a `MAY` clause's exercise-mechanism sitting in a **non-adjacent**
sentence (`C14-044`'s S1/S4) rather than the same sentence (`C13-041`'s shape) — §3.1's
contiguity rule means the mechanism cannot be folded into the `MAY` clause's own span, so it
stands as its own item (`C14-05`) regardless of the `MAY` clause's own disposition, distinguished
by citation from `C13-041`'s single-item case. *(Note, added at change (12) below: S1 itself was
retracted under §2.5.1 — no monitorable stakes — after being briefly locked as `C14-03`, so this
segment ends up with only the mechanism half, `C14-05`, standing as a locked item. The
non-adjacency/contiguity principle stated here is unaffected by that retraction — it governs
what happens when a `MAY`-plus-mechanism pair is split across sentences at all, independent of
whether the `MAY` half itself clears §2.5.1.)* **(11) §3.8.1's
marker-equivalence note is clarified**: the enumerated marker list is citation convenience for
recognizing branch 3's test quickly, not an exhaustive whitelist requiring its own fresh
reviewer ruling per new preposition — made explicit after `except where` became a **fifth**
confirmed marker at `C02-045` (*"Except where AMAG is required by Applicable Law to account for
any VAT..., Antares shall be solely responsible for..."*) without needing separate
re-litigation; membership is decided by branch 3's own test (does the phrase narrow/remove the
duty under a stated circumstance?), not by matching an entry already on the list. **(12)
`C14-03` RETRACTED at batch verification, and §2.5.1 gains a negative worked example
documenting it.** `C14-044`'s S1 was briefly locked as `C14-03` on the reasoning that its
restricted scope ("already-issued POs only") supplied §2.5.1's required monitorable stakes —
re-checked and found wrong: scope restriction is not monitorable stakes, and *"without any
implication"* is at least as direct a no-stakes signal as `C11-046`'s "sole business judgment."
`C14-03` is excluded under §2.5.1, the identical disposition as `C04-026`/`C11-046`; `C14-04`
and `C14-05` (S3/S4 of the same segment) are confirmed independent of the retraction — neither
item's own field values were ever derived from `C14-03` remaining locked — and the segment's
clause count settles at 2, still comfortably within §2's 1-3 band. Two numeric errors in
change (8)/§2.6.1 above are also corrected here, found during the same verification pass:
`C14`'s corpus share was asserted as "~1.4%" without being checked and is actually **9.9%** by
segment count (153/1,547), and `C14-028` was drawn as the **twelfth** standard-queue candidate,
not the eleventh as originally written — both fixed in place per this document's own
corrections-are-new-text discipline, not silently edited.
**Created:** 2026-08-17

**v0.63 ADDS NO ITEM — the set stays at 48 — AND NO PUBLISHED FIGURE MOVES: §10.1's two logged `temporal-composition` instances are ruled at §8.12. A new tag `temporal_composition` is added (kind `REPRESENTATIONAL`), three items gain it (`E03-01`, `C02-07`, `C04-08`), and in-force criterion 2 holds at `5/10 = 50.0%`, all-items at `7/15 = 46.7%`, `K` at `14/32` — confirmed by a real `run_scoring.run()` before and after, not hand-computed.** The gap is a **SLOT** gap, not a form gap: each element is separately classifiable but `ast.Obligation` holds ONE `temporal`, so the sibling is `compound_action` (§8.3) and not §8.11's single-form `lead_time_unrepresentable`. **BOTH LOGGED NOTES ARE CORRECTED ON THEIR CENTRAL CLAIM** — *"each element has a v1 form on its own"* is false as written (one of three for instance one, two of three for instance two; `during the Term` and `until <event>` both classify to `None`), so instance one is a **mixed** case and the §8.11 distinction survives on instance two alone. **THE SCOPE IS THE SLOT LIMIT, NOT THE GREEDY `(.+)$` SWALLOW**, which is a symptom confined to surplus sitting inside the quoted phrase — so `C02-047`'s logged near-miss is IN scope and `C02-07` is tagged, while the instance count behind the amendment stays at **two** (what counts as an INSTANCE is not what falls in the TAG'S SCOPE), and `E03-01` is swept in from §8.11's own *"the note omits `during the Term` entirely"*. **DIRECTION IS DEFERRED BY RULING, AND THE NOTES' OWN GROUND FOR DEFERRING IT IS THE WRONG ONE**: they reason from the pipeline's swallowed trigger string where §8.10.1's test is whether GOLD departs from the document, and gold never swallows. The real ground is that direction **varies by instance and within one item** — a dropped narrowing bound is OVERSTATING-shaped, a dropped additive deadline INCOMPLETENESS-shaped, and `C04-08` drops one of each. **An OVERSTATING assignment was drafted and REJECTED** despite being attested 2 of 2. So axis 2 gains a third state, `DIRECTION_DEFERRED`, spelled explicitly rather than as a missing map entry, and **F21 is opened** to ask whether direction belongs to the tag or to the item. **Exclusion-neutral** — all three items were already outside §9.1's in-force denominator — **no item restamped, no cassette staled**. **A SIXTH INSTANCE of §10's close-out drift is corrected in passing**: the Status line read *"36 items locked"* after batch 4 locked the set at 48, batch 4 having touched no guideline file.

**v0.65 ADDS TWO ITEMS — the set moves 48 → 50 — AND NO PUBLISHED FIGURE MOVES: in-force criterion 2 holds at `5/10 = 50.0%`, all-items at `7/15 = 46.7%`, `K` at `14/32` and `A` at `7/27`, confirmed by a real `run_scoring.run()` BEFORE AND AFTER rather than hand-computed.** Batch 5 opens at seed `20260919`'s hard queue position 6 (`E02-006`) and yields `E02-01` and `E02-02`, the gold set's first items from document E02. **THREE THINGS ARE RULED OR CORRECTED, and two of them are corrections to claims this document has carried for a long time.** **(1) §8.13 MINTS `within_parenthetical`, kind `REACHABILITY`, no direction, excluded from §9.1's in-force denominator on the structurally-guaranteed-compile-failure ground — identical treatment to `within_preposition`.** §11 decision 1 has named that tag in the imperative since **v0.8** and it was a **PAPER TAG**: absent from `gap_kinds.GAP_KIND`, absent from `annotator_agreement.SECTION_8_TAGS`, carried by zero of 48 items, so §8.10's forcing function would have failed the first item that used it. **§11's instruction and §8.6's "two gaps, one tag" practice CONTRADICTED each other — the same shape as F13's original conflict — and are RECONCILED explicitly rather than silently merged**: both survive, because a phrase files the tag for its own least-repairable obstacle and exactly one tag, so `C11-03` keeps `within_preposition` alone and **is not restamped**. §10 re-check logged and gated on a known answer: of four locked spans carrying a `WITHIN`, exposure is **one item, the new one** — `C11-02` is a screen false positive **adjudicated rather than reported** (its phrase sits in its `if`-clause and its own `temporal` is `null`), which matters because it is one of the ten items in the in-force denominator. **(2) THE CALENDAR-DAYS UNIT GAP IS DELIBERATELY NOT MINTED (§10.1 F23)**, on a measurement: 8 instances across 6 documents and **ZERO occur without the numeral gap**, so a separate tag could never fire alone — §22.1's a-kind-is-not-ruled-on-a-sample-of-one, and a test pins its absence from both vocabularies. The 179-deadline decomposition behind both rulings is preserved at `holdout/within_parenthetical/screen.py`, double-gated (six known answers **and** exact reconciliation with `corpus.py`'s own `20/159`); **its first draft failed that second gate in the instructive direction, returning a clean ZERO for the unit class by reproducing `corpus.py`'s conflation instead of measuring it**, and that failure is kept in the file. A related defect is **reported and not fixed**: `corpus.py`'s `classify_within()` inflates the published `within_parenthetical` statistic by 8/159 (5.0%), and §11's open widening decision is made against that number. **(3) §21 R1's CITED EVIDENCE IS CORRECTED IN PLACE — the rule stands, the measurement does not.** All three collisions it names (`Client` in E02/E07; `Provider`/`Recipient` in C17/E01) were checked and **none reproduces**: E02 defines no bare `Client` (only `Client Facility`, an unnamed third party R3 excludes) and E01 defines `Service Provider`/`Service Recipient`, never the bare terms. Its stated consequence was tested by execution — a merged registry resolves all three aliases **uniquely**, so `E07-01` and `C17-01` would not flip. Per-document registries remain correct on the surviving near-miss ground; the same correction is applied to `registry.py`'s duplicate docstring claim and to CLAUDE.md. **`registry/E02.json` is authored to §21 R1–R3** (the two preamble parties; `Client Facility` deliberately excluded), which is what lets `E02-01`'s `underspecified: false` be **proven against a committed fixture rather than asserted** — the first item in the set where a missing registry was load-bearing on a scored clause. **No item restamped, no cassette staled, no annotation rule changed.**

**v0.66 ADDS NO ITEM — the set stays at 60 — AND NO PUBLISHED FIGURE MOVES: §10.1 F31's CONSOLIDATION PASS IS EXECUTED AT §10.3, and its stratum-artifact verdict is `NOT MEASURABLE FROM THIS SET`.** In-force criterion 2 holds at `5/10 = 50.0%`, all-items at `7/15 = 46.7%`, `K` at `14/32`, `A` at `7/27`, confirmed by a real `run_scoring.run()` before and after rather than hand-computed; no item is restamped, no cassette staled, no annotation rule changed. **F31's denominators and H₀ shares REPRODUCE EXACTLY and are the gate rather than an output** (33h/40s = 73, `0.452`; 42/40 = 82, `0.512`), with stratum read as a document property and cross-checked against all 200 draw-queue entries at zero disagreements, and F32's five composite ids gated two-sided. **THE VERDICT RESTS ON TWO INDEPENDENT GROUNDS, AND THE SECOND IS THE STRONGER.** (i) F31(e)'s pre-fixed threshold fires under BOTH defensible readings of its own attribution criterion — **14 of 32 unattributable** by item/segment locus, **22 of 32** by the stricter *opened-by-drafting-work* test, where `> 10` is `NOT MEASURABLE` by a rule set before the count was known. (ii) **The two readings disagree on the DIRECTION of the batches-1–4 deviation** — hard share `7/10 = 0.700` (`+0.248`) against `0/3 = 0.000` (`−0.452`), both outside the ≤0.20 band in OPPOSITE directions. **THE FINDING UNDERNEATH BOTH: THE EXPLICIT `OPENED BY <segment>` CONVENTION BEGAN WITH BATCH 5.** Every row from F24 on carries it and not one of F1–F23 does, so *"was this opened by a hard segment?"* cannot be separated from *"was this opened by annotation work at all?"* — and the one stratum whose batch was pure annotation is the one under test. That is a property of the record, not of the strata, and no re-reading can remove it; what would fix it is the convention applied prospectively to both strata, which is forward record-keeping and **does not licence a draw** (F31(4) stands, and this pass supplies no ratio to inherit). **TWO ARITHMETIC CORRECTIONS TO F31'S OWN TEXT, counted from the table rather than inherited: the queue holds 32 live rows, not 34** (33 physical, including one struck-through superseded F9; 31 when F31 was authored), and **F31(3)'s "7" disagrees with F31(d)'s "F24–F31"**, which is 8 and includes a reviewer sequencing decision no segment opened — (3) is correct and is what the pass gates on. **F25, F28 AND F29 ARE SIZED SEPARATELY (F31(2)), NEVER SUMMED, and the classes are disclosed as NOT disjoint** (`C17-040` carries both an F25 interval and an F29 standard): **F25 16 sentences / 16 segments / 11 documents** (raw 17, a 5.9% published override rate), **F28 5 segments / 4 documents** (raw 11 at 6/11), **F29 71 sentences / 66 segments / 16 documents**. **A METHOD FINDING CONSTRAINS ANY FUTURE F25 KIND RULING: `_DURING_RE` accepts only `during <ISO>..<ISO>`, so NO natural-language `during` matches it** — event-bounded and date-bounded alike — and `_classify_temporal() is None` therefore cannot discriminate F25's representational gap from a reachability one; F25's classification rests correctly on the AST's date-pair shape, and an event-bounded `during` in fact trips both gaps at once. §8's `during the Term` row is correct as written and is NOT amended. **TWO QUEUE ROWS INTERACT, AND NEITHER ANTICIPATED IT: F27's splitter defect makes F28's OWN FOUNDING INSTANCE INVISIBLE to a sentence-scoped sweep** — `split_sentences()` breaks `C04-144` at its `[...***...]` redaction, the fragment carrying `shall at its option` has no disjunction and the fragment carrying *"either … negotiate … or modify"* has NO MODAL and is discarded before any detector sees it. Systematic in `C04`, the largest hard-stratum document, so every sentence-scoped figure here is a LOWER BOUND; gated in both directions so a future F27 fix forces a re-read. **F29'S FORCING FUNCTION IS ALREADY MET, FOUR TIMES OVER, BY ITEMS LOCKED BEFORE THE ROW WAS FILED — stated against interest.** It asked for a LEGIBLE rather than redacted instance; 7 locked items sit on a segment carrying a qualified efforts standard and **4 carry one inside their own span** (`C11-03` `best efforts`, `C14-04` `reasonable commercial efforts`, `C17-01`/`C17-02` `commercially reasonable efforts`), none tagged, and `C11-03` was locked at v0.55 three weeks before F29 opened — its own notes apply §16.3 and record no missing field, which is F29's point from the other side. So the distinction F29 turns on is settled (the gap is the missing FIELD TYPE, not the redaction); whether the class earns a tag is not, and stays F29's. **A SEQUENCING CONSEQUENCE, MEASURED AND NOT ACTED ON: F29 is the one of the three that is not cost-free** — three of its four in-span items are locked and untagged, so minting the class as `REPRESENTATIONAL` would REMOVE items from §9.1's in-force denominator, the direction §3.6's monotone-widening hazard watches. **ONE NEW ROW, F33 — AND ITS FIRST DRAFT WAS WRONG, WHICH §10.3.4 RECORDS AS NEW TEXT RATHER THAN QUIETLY FIXING.** That draft filed the `until <terminus>` class as an end-only `DuringTemporal` gap and a sibling of F25; the governing slot is in fact `RelativeToTriggerTemporal`, **§8.9 already rules the class** (`RELATIVE_TO_TRIGGER(before, X)` + `relative_trigger_preposition`) and measured it at v0.34, so it is a REACHABILITY sibling of §8.6/§8.9/§8.13 — the opposite of the first framing. **The error was caught by checking a claim the draft asserted as checked**: *"no locked item carries one"* is falsified by `C04-06`, which annotates exactly that construction §8.9's way. **What F33 actually files is narrower: §8.9 rules the DIRECTION, not the FIDELITY** — `until` marks the terminus of a continuing state and `before` marks a deadline, which coincide for a terminus duty (`C04-06`) and come apart for a continuing one. The sweep's segment figure **independently reproduces §8.9's own v0.34 correction at 73 segments / 4.7% against its 72 / 4.7%**, off by one with an identical percentage, and the delta is disclosed rather than chased. **A SEVENTH INSTANCE OF §10's OWN CLOSE-OUT DRIFT is corrected in passing** — the Status line still read *"50 items locked"* after batch 5 finished at 60 — the ordinal arrived at by counting §19.3's running tally, not by incrementing the last claim.

**Status (LIVE, 2026-12-08, later): 79 items locked over 48 segments — BATCH 7 IS CLOSED AT TEN ITEMS, THE DRAW TARGET MET (8 + 2).** `C14-080`, held at the batch-7 lock (escalation 2 of 2), is released on the reviewer's F39 ruling as CASE-LAW ONLY and locks as `C14-11` (the warranty, `MUST`/`REPRESENT`, `temporal` `null` untagged on the `C04-14`/`C04-15`/`C17-03` precedent) and `C14-12` (the parenthetical `NOTIFY`, `conditions` `[]` per §3.8). Escalations stay at 2 of 2; this resolves escalation 2. **No rule changed**: §2 is not amended, no row is opened, and the version stays v0.68 (see F39's dated 2026-12-08 text). No cassette: both items are cassette-unscoreable (44/77 → 46/79) and both criterion-2 figures hold at `6/18` and `9/33`.

**Status (LIVE, 2026-12-08): 77 items locked over 47 segments — BATCH 7 IS CLOSED AT EIGHT ITEMS AGAINST A TEN-ITEM DRAW, A RECORDED SHORTFALL, NOT WALKED OFF.** Seed `08122026` (passed as `8122026`), 5 hard / 5 standard, walked to the 13-position ceiling. **Locked (8):** `C04-17` (`C04-055`), `C04-18`, `C04-19`, `C04-20` (`C04-063`), `C20-01` (`C20-005`), `C14-10` (`C14-040`), `C05-02` (`C05-032`) and `C06-03` (`C06-018`). **Excluded whole (6):** `C04-098`, `C04-047` and `C11-024` (over the band), `E03-052` and `C05-053` (zero clauses), and `E01-001` (a recital). **HELD, not locked: `C14-080`, pending §10.1 F39** (the warranting-stem class). Completing the batch at 9 after F39 is a possibility only the reviewer may open. **`E03-052` was excluded at zero clauses WITHOUT ruling F38's main-predicate question, which stays undecided; no row was opened.** Escalations 2 of 2. **NO PUBLISHED FIGURE MOVES:** in-force criterion 2 stays `6/18 = 33.3%` and all-items `9/33 = 27.3%`, both from a real `run_scoring.run()` before and after; `K` `14/32`, `A` and `G` `7/31` are untouched, because the new items sit outside the sealed cold population. **All eight are cassette-unscoreable by ruling** (G8 `36/69` → `44/77`): no cassette was recorded, and the recording is deferred to the freeze-pass re-record. `C20`, `C05` and `C06` also have no scoring registry. No rule changed and no version bump: the guideline stays v0.68. Full record: `docs/TECH_DEBT.md`, `evals/goldens/batch07/`.

**Status (LIVE, 2026-10-09): 69 items locked over 41 segments, UNCHANGED — the batches 5-6 cassette recording pass has RUN, and BOTH criterion-2 figures MOVE for the first time since v0.62, both DOWNWARD: in-force criterion 2 is `6/18 = 33.3%` and all-items `9/33 = 27.3%`, measured by a real `run_scoring.run()`. Every `5/10 = 50.0%` and `7/15 = 46.7%` above is a DATED RECORD from here on and must not be quoted as the current criterion. NO rule changed, NO item added or restamped, and the version is deliberately NOT bumped** — `F40` was opened as an observation row, which is the same posture `F36`-`F39` took at v0.68: a bump would claim a rule moved when none did. **This line is NEW TEXT rather than an edit to the 2026-10-08 line below, which stays as written.** **WHAT MOVED AND WHY, stated so the drop is not misread as a regression:** 31 cassettes were recorded live over 11 registry-backed segments (63 of 80 approved calls; sub-caps 29/38, 24/38, 9/12; TPM independently MEASURED at 8,000 from real `x-ratelimit-limit-tokens` headers in all three sessions), taking scored items **15 -> 33** and cassette-unscoreable **54 -> 36**. `33 + 36 = 69`, and the `+18 / -18` is exactly the 19 registry-backed items **minus `E02-02`**. **The DENOMINATORS nearly doubled while the numerators rose by 1 and 2** — so the fall is admitted evidence, not degraded extraction, and it is the SAFE direction for §3.6's monotone-widening hazard. The in-force numerator is `C02-01`, `C02-02`, `C02-03`, `C03-01`, `C03-03`, `E02-01`. **THREE BY-DESIGN ZEROS, disclosed here rather than left to be found** — the three pre-registered Tier-1 items, all of which scored `MISSED` and contribute ZERO to the in-force numerator exactly as predicted before any call (pre-registration committed in `162fe22`): **`C04-15`** and **`C17-03`** are `MISSED` on 3/3 with an **EMPTY failed-clause list**, and that absence IS the predicted mechanism — `UNMAPPABLE_TEMPORAL` rejects the WHOLE candidate, so nothing aligns and there are no clause-level failures to report; both carry `known_gaps: []`, so both sit INSIDE the in-force denominator and contribute nothing to it, which is the cost F25's and F28's notes priced in advance and this pass has now realised. **`C14-09`** is `MISSED` modal with F14 confirmed on BOTH party slots as predicted, **plus a `conditions` failure that was NOT pre-registered — the pass's ONE genuine finding outside a named cause.** Under the committed reading rule, "REGRESSION" applies to NOTHING in this pass. **A FOURTH ZERO IS A DIFFERENT KIND AND IS NOT COUNTED AMONG THE THREE: `E02-02` has ZERO RUNS**, not a zero numerator — `E02-006` was recorded at **v0.64** on the reviewer's ruling to serve `E02-01`, so `E02-02` (v0.65) fails F16's per-item check BY DESIGN, is disclosed by id in G8 with §22.3's validity-transfer reason, and **is NOT restamped** (§22.1 forbids restamping to force one stamp). The trade paid: **`E02-01` is `FULLY_CORRECT` on 3/3 and is one of the six in-force numerator members**, so the version ruling added a numerator item directly. **INSTABILITY IS THE HEADLINE RISK, NOT THE FIGURES: 13 of 33 scored items are UNSTABLE across runs.** Among them `C02-01`, `C02-02` and `C02-03` share ONE segment and all three read `MISSED / FULLY_CORRECT / FULLY_CORRECT` — a single run-1 divergence moving three items at once. That is independent evidence that §6's 3x requirement is load-bearing rather than ceremonial, and it bears directly on how much weight any single figure above can carry. **`C04-144` is the second §6.1 instance and the FIRST structural one** (runs 2-3 unobtainable, run 3 not attempted, no request parameter changed); `C04-10`/`C04-11` are scored at n = 1 inside the in-force denominator with G5 disclosing both by id, and the n = 1 instability question is filed as **F40**, unanswered. `K` `14/32` and `A` `7/27` are UNMOVED.**

**Status (LIVE, 2026-10-08): 69 items locked over 41 segments — batch 6 has locked nine (`C04-14`, `C04-15`, `C04-16`, `C03-04`, `C17-03`, `C14-07`, `C14-08`, `C14-09`, `C06-02`) and excluded six whole (`C04-172`, `C22-039`, `C14-030`, `C02-079`, `C06-028`, `C03-131`). NO rule changed since v0.68 and the version is deliberately NOT bumped** — `F36`, `F37`, `F38` and now `F39` were all opened as queue rows at v0.68 without a bump, which is the right posture: a bump would claim a rule moved when none did. **This line is NEW TEXT rather than an edit to the v0.68 Status line below, which stays as written at *"60 items locked over 35 segments"* because that is what was true at v0.68.** It is also **the EIGHTH logged instance of §10's own close-out drift** — the ordinal arrived at by COUNTING this document's running tally rather than by incrementing the last claim: the header's *"no items have been annotated"* (1), the v0.15/v0.17 changelog pair (2), v0.28's header/changelog (3), the v0.29/v0.55 Status line (4), v0.56's Status line (5), v0.63's *"36 items"* (6), v0.66's *"50 items locked"* (7). **The mechanism is now named rather than just corrected again: §10's process note is only run when a session edits this document for a RULE reason, and an item-locking commit usually touches no rule — so the Status line goes stale by exactly the number of items a batch locks without a guideline edit.** v0.66 corrected this same line and the correction held; batch 6 staled it again, so this is a new drift event rather than an uncorrected old one.

**Status (v0.68): 60 items locked over 35 segments; §2.8 ruled at batch 6's `C04-172` — forum and dispute-forum allocations **owe no counterparty performance** and are excluded, the segment excluded WHOLE (its other three sentences fall to §3.2.1's performative class and §8.8/§3.5's copular-status class, leaving ZERO obligation-bearing clauses). The thing-subject ground and the taxonomy gap are both **set aside as non-deciding, and said to be**; §2.5 is distinguished on its discretion trigger. Counter-reading recorded, cost **figure-neutral under both dispositions**. Class sized at 9 instances / 9 documents with a published 64% screen override rate; one row opened (**F35**, OPENED BY `C04-172`). Batch 6 drawn at the reviewer's seed `06102026`, 4 hard / 6 standard — §2.2's floor is set-level and already exceeded at 30 of a required 25. In-force criterion 2 `5/10 = 50.0%`, all-items `7/15 = 46.7%`, `K` `14/32`, `A` `7/27` — no item added, restamped, or cassette staled.**

**Status (v0.67): 60 items locked; the Tier-B `v4` conditions probe HAS RUN (§10.1 F31(1), 21/36 calls, no halt) — **Rule B VALIDATED at 3/3 on every pair including a hold-out whose own `v3` baseline fails**, negative control intact; **Rule A answered at ZERO spend and found mis-scoped** (the model conforms 3/3; `C04-01` does not, so the fix is gold-side). §3.8.2's "neither rule is validated" paragraph corrected as new text. **`v4` NOT activated** — `registry.yaml` byte-unchanged, no gold cassette staled — and the flip is still Tier C with a new measured precondition (**F34**: `temporal_raw` nulls 1/14 → 4/15 by two mechanisms, no target candidate touched, attribution suggestive). F31(1)'s gate on conditions-heavy annotation is LIFTED; F31(4) still binds and no batch is drawn. In-force criterion 2 `5/10 = 50.0%`, all-items `7/15 = 46.7%`, `K` `14/32`, `A` `7/27` — no item added, restamped, or cassette staled.** *(Prior text follows, left as written per the corrections-are-new-text discipline.)*

**Status (v0.66): 60 items locked; §10.1 F31's consolidation pass executed at §10.3 — the stratum-artifact verdict is `NOT MEASURABLE FROM THIS SET` on two independent grounds (14/32 and 22/32 unattributable under two defensible readings, both over F31(e)'s pre-fixed threshold of 10; and the two readings disagree on the deviation's SIGN), with the `OPENED BY` convention's batch-5-only history named as the confound. F25/F28/F29 sized separately: 16/16/11, 5 segments/4 documents, 71/66/16. F29's forcing function is ALREADY MET by four locked items. F33 opened, narrowly: §8.9 already rules the `until` class and this pass's first framing of it was WRONG (corrected in §10.3.4 as new text), so what F33 files is whether §8.9's `before` reading stays faithful for a CONTINUING duty; the sweep reproduces §8.9's own v0.34 figure at 73 segments / 4.7% against 72 / 4.7%. No new batch drawn; F31(4) stands. In-force criterion 2 `5/10 = 50.0%`, all-items `7/15 = 46.7%`, `K` `14/32`, `A` `7/27` — no item added, restamped, or cassette staled.** *(Prior text follows, left as written per the corrections-are-new-text discipline.)*

**Status (v0.65): 50 items locked (batch 5 opens with E02-01/E02-02); §8.13 ruled — `within_parenthetical` MINTED (`REACHABILITY`, no direction, excludes), §11's paper tag finally implemented and reconciled with §8.6's two-gaps-one-tag practice; the calendar-days unit gap NOT minted (§10.1 F23); §21 R1's cited evidence corrected in place, the rule unchanged; `registry/E02.json` authored. In-force criterion 2 `5/10 = 50.0%`, all-items `7/15 = 46.7%`, `K` `14/32`, `A` `7/27` — no item restamped, no cassette staled.** *(Prior text follows, left as written per the corrections-are-new-text discipline.)*

**Status (v0.64): 48 items locked; §8.8.5 ruled (§10.1 F22) — §8.8's single-verb accept-set CONFIRMED and its *"pending confirmation"* flag discharged; in-force criterion 2 is `5/10 = 50.0%`, all-items `7/15 = 46.7%`, `K` `14/32`, `A` `7/27`; no tag added, no item added, restamped or re-authored, no cassette staled, one reporting disclosure added (G9).** *(Prior text follows, left as written per the corrections-are-new-text discipline.)*

**Status (v0.63): 48 items locked (batch 4 added 12); §8.12 ruled — in-force criterion 2 is `5/10 = 50.0%`, all-items `7/15 = 46.7%`, `K` `14/32`, `A` `7/27`; one tag added, three items tagged, no item added or restamped, no cassette staled.** *(Prior text follows, left as written per the corrections-are-new-text discipline. The line below read "36 items locked" from v0.62 until 2026-09-23 — true when written, false the moment batch 4 locked 12 more items in a commit that touched no guideline file. Counting §19.3's running tally rather than incrementing the last claim: the header's own "no items have been annotated" (1), the v0.15/v0.17 changelog pair (2), v0.28's header/changelog (3), v0.29's Status line (4), v0.56's Status line (5) — this is the **sixth**.)*

**Status (v0.62): 36 items locked; F1 EXECUTED — in-force criterion 2 is `5/10 = 50.0%`, all-items `7/15 = 46.7%`, `K` `14/32`, `A` `7/27`; no item added or restamped, no cassette staled.** *(Prior text follows, left as written per the corrections-are-new-text discipline.)* **32 items locked; ONE restamped at v0.52** (`C17-02`, §8.6.1/§10.1 F13 — `temporal` `null` → the `WITHIN` form; `C17-066`'s three cassettes are consequently **STALE**, re-record **deferred to §10's freeze pass** by reviewer ruling, so the item is known-stale and honestly labelled, the same footing §22.1 gives `C14-02`). **`C11-01`'s `annotator_notes` were corrected record-only at v0.52 with its stamp deliberately UNCHANGED** — the note contradicted the item's own §15.5-correct data, and restamping it would have staled three cassettes for nothing. ~~**TWO SPANS ARE NOW `PENDING_ANNOTATION` and are NOT yet items** — `C11-094` #3 and `C04-117` #1, ruled eligible by §10.2 (Decision 3); each owes its own §14.4 drafting session, with §8.8's taxonomy question flagged in its segment file.~~ **SUPERSEDED v0.53 — BOTH SPANS ARE NOW DRAFTED ITEMS, so the set stands at 34, not 32.** **SUPERSEDED AGAIN, v0.56 — THE SET STANDS AT 35.** `C11-03` was ruled at v0.55 (`C11-094`'s last escalated span) and this line was not updated then, which is the fourth logged instance of exactly the drift §10's own close-out process note exists to catch — corrected in place here, per that note's rule that live status statements are corrected rather than struck. **v0.56 adds no item**: §8.8.4 rules `C14-076` candidate 1 `NOT_OBLIGATION_BEARING`, so the set stays at 35 and no published figure moves. **SUPERSEDED v0.57 — THE SET STANDS AT 36.** `C14-076`'s band escalation is ruled: candidate 2 yields one item, `C14-06`, from verb 2 only; the segment reconciles at 3 clauses, at the band ceiling and eligible, and `C14-01`/`C14-02` stay locked. Still no published figure moves — `C14-06` is cassette-unscoreable at `v0.57`. **v0.58 ADDS NO ITEM and the set stays at 36** — §10.1 **F5** and **F12** are ruled together: §3.6.1's scope extends to the whole `action_accept_set` (§3.6.2, retroactive, widening-only, **zero cost — 35 of 36 items already conform**), `C22-01` is adjudicated explicitly under carve-out 1 with its cognate-object co-variance **accepted as irreducible**, and the breadth audit is **REDUCED to F1's three items** plus a forward head-only rule for batch 4 onward. **No item restamped, no cassette staled, no member removed, no published figure moved** — `3/9 = 33.3%`, `5/15`, `K` `14/32`, confirmed by a real run before and after. **F1's own value is now MEASURED rather than hand-computed — `3/9 → 5/9 = 55.6%`, movers `C02-01` and `C02-03`, with `C11-01` worth ZERO** — and its execution stays queued as one atomic freeze-pass event. **v0.59 ADDS NO ITEM and the set stays at 36, BUT — unlike v0.54 through v0.58 — IT MOVES A PUBLISHED FIGURE, and DOWNWARD: §10.1 F9 is ruled, §8 gains a `kind` axis (§8.10), and §9.1's in-force denominator is kind-scoped, so criterion 2 reads `3/10 = 30.0%`, NOT `3/9 = 33.3%`.** Whole set 17/36 → 20/36; movers `C04-01`, `C04-03` (`corpus_artifact_in_span`) and `C14-06` (`shared_subject_split`), of which only `C04-03` is cassette-scoreable today. **The numerator does not move, so the ruling can only lower the figure.** All-items `5/15` and `K` `14/32` are untouched; **no item added, restamped or re-authored, no cassette staled, no annotation rule changed** — measured by a real `run_scoring.run()` before and after. **F10 is resolved under the same axis** (its five tags carry no direction because gold is faithful for their kinds, not because a direction was finally assigned), and **two new entries are opened rather than hidden: F17** (the G7 band is still legacy-scoped, and kind-aware it moves `(15,15)` → `(16,17)` on the conforming pairs — the point estimate v0.48 called "the substantive result" stops being a point) **and F18** (`redacted_value`'s contested direction, which is why `WITHHELD_VALUE` is held excluded; admitting it would read `3/11 = 27.3%`). `C11-02` and `C04-06` — **both REVIEWER-APPROVED at v0.54** (`adjudicated_by: reviewer`; eligibility was `RULED_BY_REVIEWER` at v0.52, the field-level drafting approved as drafted, with the singleton accept-set kept, the sibling `object_class` divergence accepted as temporary, and `conditions: []` confirmed and generalised into §3.8). **Both keep `guideline_version: v0.53`** — the v0.54 rule confirms rather than changes their treatment, so restamping is refused per §22.1. §8.8's flagged taxonomy question is **ruled in §8.8.3, with the two verbs landing on opposite sides**: `purchase` → `PROCURE` is defensibly mappable (`C11-02` carries **no** tag and `known_gaps: []`), `defer` is a genuine gap (`C04-06` carries `action_not_in_taxonomy`). **v0.60 ADDS NO ITEM, the set stays at 36, and — unlike v0.59 — NO PUBLISHED FIGURE MOVES: §10.1 F18 is ruled (§8.10.1), `WITHHELD_VALUE`'s direction is `INCOMPLETENESS`, and the kind stays EXCLUDED — so criterion 2 holds at `3/10 = 30.0%`, all-items `5/15`, `K` `14/32`, confirmed by a real run before and after.** The kind is now excluded **by ruling** rather than **held** pending one; `DENOMINATOR_EXCLUDING_KINDS` is unchanged in content. **F18's filed premise is falsified by measurement** — the redaction removes the VALUE and leaves the CONSTRUCTION, which the pipeline reads (`E03-005`, 3 of 3 runs) — so gold's `null` discards a stated constraint rather than recording an absent one, and §8.1's own recoverability channel is invisible to §5's predicate. **AGAINST INTEREST: on this item the model's IR is MORE faithful than gold's**, which is an argument for revisiting §8.1's `null` rule and deliberately NOT for admitting the item. The direction axis is restated on the test that does the work — *direction is assignable wherever gold departs from the document* — and **one new entry is opened rather than folded in, F19** (does `E03-01` also owe an untagged `REPRESENTATIONAL` composition gap, masked by its redaction tag? exclusion-neutral, unverified). **v0.61 ADDS NO ITEM, the set stays at 36, and NO PUBLISHED FIGURE MOVES: F19 is RULED (§8.11) — `E03-01`'s notes are RIGHT that its temporal fails even unredacted and WRONG that it is a §7 composition gap.** `lead_time_unrepresentable` is added (`REPRESENTATIONAL` / `INCOMPLETENESS`): no v1 form pairs a `duration` with a `direction`, so it is a **single-form** expressiveness gap that free composition would not rescue. In-force criterion 2 holds at `3/10 = 30.0%`, all-items `5/15`, `K` `14/32` — confirmed by a real run before and after; the item is **not restamped**, and the alternative was measured at all-items `5/14 = 35.7%`, a figure improving for no improvement. §8's `EVERY`+`DURING` row is corrected (it stated the grammar path; the extraction path is `UNMAPPABLE_TEMPORAL`) as the **fourth** tracked grammar-bypass instance. **F17 is unmoved (band `(17, 19)`) but `G` moves `6/31 → 7/31`, and the conforming-scoped `G` crosses its `REDESIGN` anchor (`4/26 → 5/26`) — so F19 is NOT verdict-neutral, correcting this ruling's own first pricing**. `G`'s reproduction — which read tags live and had been matching its published figure by coincidence — is fixed; **F20 is opened** for whether a future §7 run should seal `known_gaps` into its artifact. **Both are cassette-unscoreable today** — stamped `v0.53` against `v0.28`/`v0.48` cassettes, disclosed by G8, backdating rejected per §22.1 — so **no published figure moves: in-force criterion 2 stays `3/9 = 33.3%`, all-items `5/15`, `K` `14/32`**, confirmed by a real run. `C11-02` queues the in-force denominator to go **9 → 10** at §10's freeze-pass re-record (§9.2.1). **§10.1 F16 RESOLVED 2026-09-16 (commit `94a2daa`, CI run 35087036051 green) — `run_scoring.run()` now executes end to end against the committed gold set; see the F16 table row for the fix and the real-run confirmation.** *(Superseded text, left as written: "BLOCKING: `run_scoring.run()` cannot execute against the committed gold set at any single `guideline_version` (§10.1 F16), so no figure below can currently be confirmed by a run.")* — no item restamped at v0.45 (§5.1 governs annotator comparison only and touches no annotation rule) — batch 1 complete (10), batch 2 at 8 of 10 with two
items still undrawn, **batch 3's draw target is FULLY MET: 10 of 10 segments locked**
(3 hard + 7 standard, per `draw.json`'s own `"count": 10, "hard": 3` — 14 items total, since
`C13-017` is this batch's only two-item segment; `C14-044` originally yielded three drafted
items but now stands at two after `C14-03`'s retraction, change (12) above) — `C04-04`/`C04-05`
(`C04-139`), `C22-02` (`C22-022`), `C10-01`/`C10-02` (`C10-016`), five items from three
hard-stratum segments; plus `C06-01` (`C06-016`), `C05-01` (`C05-027`), `C13-01`/`C13-02`
(`C13-017`), `C13-03` (`C13-041`, the gold set's **first `MAY`-modality item**), `C14-04`/
`C14-05` (`C14-044`, `C14-03` retracted — see change (12)), `C02-04` (`C02-045`), and
`E08-01` (`E08-005`), seven standard-queue segments, nine items. **Batch 3's own annotation
work is complete. §7 HAS NOW RUN, on 2026-08-29, in the amended one-sided form recorded at
§7.1 — the prospective 2-of-10 withhold it originally specified was never performed and is
established as unperformable under this project's reviewer-coupled cadence. Result:
`K = 14/32 = 43.8%` (Wilson₉₅ [28.2%, 60.7%]) against pre-registered bands, landing in
REDESIGN (≥6). Read §7.1 before quoting that number — it is a cold second-annotator check,
not a held-out one, and carries four disclosures.**
*(This line read "§7's held-out blinding/second-annotator process has not yet run" from
v0.41 until 2026-08-29, true when written.)* The
standard queue's first seventeen candidates run
`C11-046`/`C11-101`/`C06-016`/`C17-077`/`E08-046`/`C14-003`/`C17-038`/`C14-139`/`C05-027`/
`C06-022`/`C13-017`/`C14-028`/`C02-062`/`C13-041`/`C14-044`/`C02-045`/`E08-005` — seven
segments locked (`C06-016`→`C06-01`, `C05-027`→`C05-01`, `C13-017`→`C13-01`+`C13-02`,
`C13-041`→`C13-03`, `C14-044`→`C14-04`+`C14-05` (`C14-03` drafted, locked, then retracted —
change (12)), `C02-045`→`C02-04`, `E08-005`→`E08-01`, all genuinely reviewer-approved —
`C05-01` was briefly self-marked `APPROVED` without actual review, caught, reverted, then
properly reviewed and approved before being restored here), the other ten logged as §2
exclusions — see §2.6.1 for why three of those ten (`C17-077`, `C14-139`, `C14-028`) sharing
the 1-3-band exclusion is expected, measured, document-composition-driven, not a segmentation
concern). The consolidation pass (§19.4) is **complete** (§20): all 16 proposals
ruled, every approved rule written into a live rule section, and **all 18 locked items
conformed — every one now stamps `v0.28`**, verified by reading the items themselves.
**As of v0.31 that stamp is no longer current for one item:** §8.3.1's amendment changes
`C14-02`'s span, and it is deliberately **not** conformed. **That is now a settled decision,
not an open question** — §22.1 (v0.32) rejects both proposed fixes and defers the general
problem until a second, independent instance exists. The set is therefore conformed to
`v0.28` and carries **one known, deliberately-retained outstanding conformance**, not zero.

**Status (DATED 2026-10-10) — 69 items locked over 41 segments; the batches 5-6 recording pass has moved BOTH criterion-2 figures and both moved DOWN: in-force criterion 2 is `6/18 = 33.3%`, all-items `9/33 = 27.3%` (33 scored, 36 cassette-unscoreable), confirmed by a real `run_scoring.run()`. Every `5/10 = 50.0%` and `7/15 = 46.7%` above is a DATED FIGURE from here on.** **A CONSOLIDATION SENSITIVITY TABLE IS PUBLISHED AT §10.4 — dated readings, no version bump, NO TAG MINTED, no item added or restamped, no cassette staled.** Its rulings: **F25 NARROW** (the defined-term `DURING` class queued for zero-spend sizing at the freeze pass), **F28 an untagged cost note**, **F14 a prompt row with the caveat-exclusion NOT adopted**, **F34's `v4` flip NOT scheduled** until §10.4.4's temporal interaction is measured by a pre-registered, capped probe that halts for reviewer approval with no calls before it (F14 and `v4` bundling into ONE candidate and ONE re-record), and **F40/instability report-only with `modal_outcome` UNCHANGED**. **THE DISCLOSED STRICT READING, published here because it is the one lever that moves the figure DOWNWARD and the largest single mover: requiring `FULLY_CORRECT` on 3 of 3 runs rather than a modal majority reads `3/18 = 16.7%`** — the three members lost are `C02-01`/`C02-02`/`C02-03`, all `MISS/FULL/FULL` and all on ONE segment, so half the in-force numerator rests on one segment's run-2/run-3 agreement. It is a disclosed reading and **NOT the criterion**. **The structural bound on every clause-level lever is `10/18 = 55.6%`**: only 4 of the 12 non-numerator in-force items fail at clause level at all, the other 8 failing before a clause is scored. **Batch 7 is HELD.**

**UPDATED v0.48 — the sentence above is a dated record and this is the live count.** The first
§10.1 freeze-pass batch executed at v0.48 and **restamped five items to `v0.48`**: `C04-04`,
`C04-05` (F3), `C10-01` (F11), `E01-01` (F8) and `C04-02` (F7). Live stamp distribution across the
**32 locked items**: `v0.28` ×16, `v0.38` ×1, `v0.41` ×9, `v0.44` ×1, `v0.48` ×5. The set is
therefore **not** conformed to a single version and `run_scoring.guideline_version_from_items()`
raises by design — which is the pre-existing state, not something v0.48 created: the set has
carried multiple stamps since batch 3 opened at `v0.37`. `C14-02`'s deliberately-retained
non-conformance (§22.1) is **unchanged** and still the only *intended* outstanding conformance.
**Cassette consequence, stated exactly: 6 of 36 gold cassettes are now stale, in 2 of 12
segments** — `C04-117` ×3 and `E01-047` ×3, from F7's and F8's restamps. F3's and F11's items were
never recorded, so they staled nothing (see §10.1's cassette-backed table correction).
*(This line read "No items have been annotated against this document yet" from v0.1 through
v0.25 — false from 2026-08-19 onward, corrected at v0.26; see §19.3. It then read
"consolidation pass … in progress, not complete", "Items stamp guideline versions
v0.12–v0.25" and "the §10 conforming pass has not run" from v0.26 through v0.28 — all three
false once the pass completed, contradicted by v0.28's own changelog entry and by the items'
actual stamps. **This is the FOURTH false header claim this document has carried, and the
first one caught by §10's own close-out consistency check rather than by a later session** —
the check found it on its first application, which is the case for keeping it.)*
**v0.42 change:** **§7 ran for the first time and is AMENDED as a process, not corrected as
a typo — see the new §7.1.** Its prospective 2-of-10 withhold was never performed for any
batch and cannot be performed under this project's cadence: every locked item is
reviewer-signed-off item-by-item as it is drafted, so no unreviewed item exists to withhold,
and §14.4's own rule empties the holdout pool at 100% review coverage. The original §7 text
is **retained unedited** beneath a status banner as a dated record of the superseded design;
§7.1 is operative. What ran instead is **one-sided blinding** — a fresh cold annotator blind
to the drafts, a reviewer blind to nothing — over a **census** of all 32 items / 22 segments,
with bands re-derived for N=32 by preserving §7's evidential strength (PROCEED ≤2 / DIAGNOSE
3–5 / REDESIGN ≥6) and fixed before the comparison. **Result `K = 14/32` → REDESIGN.** Three
findings the K predicate could not see are recorded in §7.1 and in
`apps/brain/evals/goldens/holdout/RESULTS.md`, of which one is structural and outranks
everything else in the response: **`known_gaps` is not among §5's eight clauses, the two
annotators disagree on it for 19.4% of matched items, and that disagreement swings §9's
in-force criterion-2 denominator from 15 scoreable items to 17.** No K is trustworthy until
that is fixed, and whether the fix is a ninth §5 clause or a separately-thresholded agreement
rate is an open decision deliberately left untaken. **No annotation rule changed, no item
restamped, no cassette stale.**
**v0.43 change: item 0 of the REDESIGN response (the `known_gaps` agreement instrument, `G`/
`G_swing`) is IMPLEMENTED** — `evals/harness/gap_agreement.py`, wired into `report.py`'s
criterion-2 render per the mandatory display rule; see
`apps/brain/evals/goldens/holdout/GAP_AGREEMENT_DESIGN.md` for the design and
`tests/evals/test_harness_gap_agreement.py` for the real-data reproduction
(`G=6/31`, `G_swing=2/31` → BANDED, `D=15 [15–17]` → REDESIGN, matching v0.42's own figures
exactly). **Also closes item 4 of the same response — three already-tracked items marked
REINFORCED, not re-litigated** — see the confirming notes added to §3.4 and §22.1 below. **No
annotation rule changed, no item restamped, no cassette stale.**

**v0.2 change:** corpus rebuilt after a selection-bias audit — see §13.
**v0.3 change:** annotator-uncertainty protocol added — see §14. Two fields added to §1.
**v0.4 change:** vague-temporal-qualifier rule added — see §15. One non-scored field added to §1.
**v0.5 change:** efforts-qualifier rule added (§16); §3.2's contradictory "reasonable efforts" row corrected.
**v0.6 change:** internal-boolean condition rule added — see §17. §3.8 cross-referenced.
**v0.7 change:** corpus independently re-verified and the statistics made reproducible — see
§18. Three open questions decided: absent-obligee confirmed (§3.5), synthetic items confirmed
OUT (§11), held-out mechanism fixed (§7). Two stale internal numbers corrected (§9, §13).
**v0.8 change:** the last open question decided — parenthetical-numeral `WITHIN` items are
annotated honestly and criterion 1b is reported both ways (§11, §9). One field added to §1.
**v0.9 change:** a difficulty-correlated segment-enumeration defect found and fixed before
batch 1 was drawn — see §18.6. §18.3's re-measurement column updated to the corrected pool
and given a segment-size caveat. §11 retitled (all four questions are decided).
**v0.10 change:** two annotation rules added for classes found while walking batch 1's own
draw — redacted values (§8.1) and `UNLESS`-dependent clauses (§8.2), both as tagged
`known_gap` items rather than exclusions. One non-scored field added to §1
(`redacted_phrase`). E06 retired and replaced by E07 (§18.6); manifest v0.4.
**v0.11 change:** the four-step EDGAR sourcing rule made binding (§12.1) after an audit of
all six originally-sourced EDGAR documents. **E04 found defective — a whole Form 8-K, the
same defect as E06 — a 33% defect rate for the pre-step-3 method.**
**v0.12 change:** E04 retired and replaced by E08 under §12.1 (manifest v0.5); §12.1 step 3
tightened after its first version selected a GROUND LEASE. **No open questions remain.**
**v0.13 change:** redaction split into two tags — `redacted_value` and `redacted_clause`
(§3.7.1) — because "a deadline exists but its value is hidden" and "whether an obligation
exists at all is hidden" are different facts. Measured 155 embedded vs 85 whole-clause
occurrences. `redacted_clause` spans are unscoreable and leave both criteria's
denominators. **v0.14 change:** compound-action rule added (§8.3) — one item on the primary verb,
`known_gap: "compound_action"`, dropped verb recorded.
**v0.15 change:** §8.3 confirmed by the reviewer and given its named rule — shared
indivisible object stays one item, separate objects split. ~~v0.15 is the version batch 1 is
annotated under.~~ **SUPERSEDED v0.26 — false; batch 1 spans six versions. See §19.3.**
**v0.16 change:** mutual-obligation rule added (§8.4) — one item, `known_gap:
"mutual_obligation"`. PII redaction convention recorded (§2.3).
**v0.17 change:** `within_preposition` gap added (§8.6, 7 confirmed bare-numeral instances);
joint-obligor rule added (§3.5.1) as an accept-set, explicitly NOT a gap. ~~v0.17 is the
version batch 1 is annotated under.~~ **SUPERSEDED v0.26 — false, and it contradicted the
identical claim made for v0.15 two entries earlier. See §19.3.**
**v0.18 change:** `corpus_artifact_in_span` gap added (§8.7) — a running page header,
docket stamp or `Source:` footer spliced **mid-sentence**, inside a span §3.1 cannot
truncate around. Measured pool-wide before the rule was written: 76 of 1,547 segments
(4.9%) match, ~60 (3.9%) survive inspection, concentrated in C04 (22) and C06 (15).
Batch 2 is annotated under v0.18 from item `C04-01` onward; items annotated earlier in
the batch stamp their own version, per §10.
**v0.19 change:** §8.4's *"first-named party"* instruction scoped to spans that name the
parties individually, and the **collective-reference** sub-case carved out explicitly
(§8.4.1). Measured before the rule was written: the collective form is **7.4% of pool
segments (132 sentences / 114 segments, 42 hard-stratum)** — more than double the
named-conjunction form §8.4 was written for (3.2%).
**v0.20 change:** §2.4 added — OCR-damaged segments are excluded under §2's born-digital
requirement (reviewer-ruled). Measured: **6 segments, all in C11, zero in the other 27
documents**; batch 1's locked `C11-01` verified clean, so nothing retroactive.
**v0.21 change:** two obligee rules added. §3.5.2 — a **beneficiary-naming** purpose clause
supplies the obligee when no dative already does, with `on behalf of X` carved out as an
**obligor**-side marker. §3.5.3 — agentless passive clauses (reviewer-ruled at `C04-03`),
with the drafter's dissent recorded.
**v0.22 change:** `known_gap` (string | null) becomes **`known_gaps` (list)** — approved
after a dry-run migration over all 13 locked items (13/13 clean, 0 special-cased, 0
round-trip loss, idempotent). §9 gains the non-summable per-tag reporting sentence and
§3.7.1 gains a precedence note. Measured at the honest granularity: same-**sentence** gap
co-occurrence is **0.9% of sentences (38/4,289)**, not the 4.4% of *segments* first
reported — a 1.8× overstatement, corrected here.
**v0.23 change:** §8.3.1 added — the split-span case §8.3 deferred *"for whichever batch
first hits it"* arrived at `C14-076`. **Status: v0.23 default, pending confirmation.**
**v0.24 change:** §8.8 added — `action_not_in_taxonomy`, reviewer-ruled as case-by-case
tagging rather than an `ACTIONS` change. Measured item-level rate: **23% of annotatable
obligation clauses (6/26), 95% Wilson CI [11%, 42%]** — superseding an earlier
token-weighted 44%.
**v0.25 change:** §3.5.1.1 added — **disjunctive** obligors ("X *or* Y"), reviewer-confirmed
at `C02-021`. Accept-set, no gap tag, and non-registry-resolvable alternatives are admitted.
**v0.26 change:** **no annotation rule changed.** Recalibration only — §19 added, recording
the measured cost of batches 1–2 from session transcripts, the measured rule-discovery rate
and its trend test, three false claims in this document corrected (§19.3), and the
criterion-2 denominator problem stated (§9, §19.5). Batch 2 is **paused at 8 of 10** pending
the consolidation pass (§19.4). **The 100-item target is unchanged but is now explicitly a
working figure, not an analytically justified one (§19.5).**
**v0.27 change:** **no annotation rule changed.** Two corrections to v0.26's own §19, both
found while running the consolidation sweep: the conforming-debt count is **154 item × rule
pairs, not 127** (v0.26 counted version *bumps*, but v0.16, v0.17 and v0.21 each introduced
two rules), and the sweep's own result is recorded — **139 of the 154 clear mechanically, 15
need a reviewer look** (§19.7).
**v0.28 change:** ~~**no annotation rule changed.** Consolidation pass in progress; three merges
identified (M1/M2/M3); one probe run, which surfaced one new gap class and five defects in the
proposed amendments; no rule adopted yet. Every proposal is held unadopted in §20 and none has
been written into a rule section.~~ **SUPERSEDED — accurate only while the pass was in progress.**
The consolidation pass then COMPLETED: **all 16 items were ruled and every approved rule written
into its own live rule section** (§3.5.1 the merged party slot, §3.8.1 trailing-qualifier routing,
§8.9 the `RELATIVE_TO_TRIGGER` preposition gap, §4.3.1 restatements, §3.9's restated trigger,
§21's harness requirements, and the rest). Three probe passes were run, not one — `E05-019` twice
and `C06-113` once — producing three new gap classes and a defect rate of 5 → 0 → 0. All 18 locked
items were conformed. *(Struck rather than deleted, and the header corrected in place rather than
marked, per §19.3's own distinction: a changelog is a dated record, but a status line that
knowingly states the wrong status is a defect. This is the THIRD false header claim this document
has carried — see §19.3 for the first two.)* The probe is `apps/brain/evals/probes/E05-019.json`
(status `PROBE`, excluded from the 100 and from every reported number under §2.1).
**v0.29 change:** **no existing annotation rule changed.** §6.1 added: how to report a segment
whose third run is unobtainable because the provider reproducibly refuses the request. Created by
`C17-021` run 3 — three consecutive HTTP 400 `json_validate_failed` responses with an empty
`failed_generation` from `openai/gpt-oss-120b`, against a request byte-identical to runs 1 and 2,
which had both recorded cleanly. The rule forbids obtaining the missing run by changing any request
parameter, on comparability grounds. The stage-4 recording run that found it completed at **35 of 36
cassettes** (12 segments × 3 runs, less `C17-021`/run3), 41 of 80 approved calls.
**§10's close-out consistency check, added at the end of v0.28, fired for the first time and
caught a FOURTH false header claim** — the Status line's "consolidation pass in progress",
"items stamp v0.12–v0.25" and "§10 conforming pass has not run", all three contradicted by
v0.28's own changelog and by the items' actual stamps (all 18 read `v0.28`). Corrected in
place per §19.3; recorded in §19.3 as the fourth instance.
**v0.30 change:** **no existing annotation rule changed.** §6.1's n=2 tie clause reconciled
with `report.py`'s G2 rule: a two-run disagreement resolves to the **worst observed outcome**
and is counted unstable, rather than yielding "no modal outcome". §6.1 as written at v0.29
contradicted a rule already implemented in the reporter — caught while scoping the
scorer-wiring session, before any code depended on either reading. A defined conservative
status keeps the item inside criterion 2's denominator; an undefined one would have been
improvised downstream.
**v0.31 change:** **AN ANNOTATION RULE CHANGED** — the first such change since v0.25. §8.3.1's
v0.23 `DEFAULT, PENDING CONFIRMATION` rule is superseded: it chose the one branch of its own
trilemma that `ground_candidates()` forbids, having mis-classified "obligor outside span_text"
as a methodological cost when it is mechanically enforced as `NESTED_FIELD_NOT_IN_SPAN`. A
fourth option — contiguous from the shared subject through the end of the second verb phrase —
is adopted. Found by the first real scoring run, which put `C14-02` at `MISSED` on all three
runs for a duty the model had in fact extracted correctly. §22 records why the one affected
item is **not** yet conformed.
**v0.32 change:** **no annotation rule changed.** §22.1 added: the conforming blocker is
**decided**, not left open. Neither proposed fix is adopted — `guideline_version` stays a
cassette-staleness dimension and the scorer keeps refusing mixed stamps. `C14-02` remains
`MISSED` under the superseded v0.23 rule as a tracked conforming gap, on the ground that a
known wrong number with an honest label beats a harness in which fixing a broken rule costs
more than leaving it broken. Deferred until a **second, independent** instance exists — a
v0.32-or-later correction that also requires conforming — so the general question is designed
against more than one case rather than fitted to this one.

**v0.33 change:** **NO ANNOTATION RULE CHANGED — no item is restamped and no cassette goes
stale.** Five changes, all either reporting rules, comparison rules, or *forward* authoring
rules that explicitly do not reach locked items. (1) **§9's dual denominator is IN FORCE**,
superseding its v0.26 `RECOMMENDED, NOT YET APPROVED` status: `len(known_gaps) == 0` is now
**criterion 2**, all-items is reported alongside. Approved on **two independent grounds** —
the original *reachability* argument (contingent on the 38.9% gap rate) and a new *validity*
argument that is not: the all-items numerator already counts two knowingly-**incomplete** IRs
(`C03-02`, `C04-02`) and would count a knowingly-**overstated** one (`C14-01`) the moment
clause 5's number rule lands, which is precisely the outcome §8.2 promised would stay
"recoverable from the data rather than baked silently into a score." §9 also now requires
**inline gap disclosure at the numerator** (`report.py` G6). (2) **§5 clause 5 normalizes
grammatical number on both sides** — 7 of 37 aligned comparisons in the first scoring run were
number-only mismatches, and zero of the 18 accept-sets hedged on number, so the field was a
coin flip. Deliberately a narrow normaliser, never a stemmer. (3) **§3.4 gains one bounded,
named exception** permitting accept-set widening during §10's pre-scheduled freeze pass only —
recorded as an **amendment**, explicitly not as a reading of the existing categorical sentence,
so the softening is legible in the diff rather than absorbed into it. (4) **§3.6 and §3.5.1
gain required enumerations** (both nominal anchors; compounds of existing members; the whole
coordinated party phrase), forward from batch 3. (5) **§3.8.2 fixes the two conditions
conventions §3.8 never had** — where a qualifier quote starts, and when adjacent phrases are
separate entries — with `C04-01` recorded as a **symmetric** ambiguity in which gold's choice
was arbitrary rather than correct. `C02-03`, `C11-01` and `C02-01` are queued for the freeze
pass under (3) and **keep scoring as failures until then**.

**v0.34 change:** **NO ANNOTATION RULE CHANGED — no item is restamped and no cassette goes
stale.** Two corrections to *evidence*, both from the compile-stage bottleneck investigation
(CLAUDE.md), and both exposed by real recorded model output rather than by re-reading a pattern.
(1) **§8.9's preposition table has two wrong rows**: `on <trigger>` is recorded at **0 segments**
and measured at **5** — with the shape that actually occurs, `on the <Defined> Date`, at **12
(0.8%)** and invisible to the table's trigger-noun alternation — and `until` is **absent from the
table entirely** though the rule as written covers it, measured at **72 segments (4.7%)**. The
re-measurement is corroborated against the table's own `upon` (90 vs 92) and `after` (29 vs 29)
rows before its divergent ones are trusted. This is the **second** data correction to that one
table, on the identical ground as the first. (2) **§15.3's last paragraph is FALSIFIED** and
struck in place: it files the vague-temporal class on the *silent* side of its own
loud-versus-silent taxonomy, and the class in fact fails **loudly** — `UNMAPPABLE_TEMPORAL`
rejecting the whole candidate, scoring `MISSED` rather than `PARTIAL` — measured 5 times.
**§15.2's rule is unaffected**; only the class placement was wrong, and the new §15.3.1 says so in
terms. §15.4 is deliberately **not** amended: what to do about a headline count that no longer
matches the class's real cost is a decision, not a correction. Neither change touches §5's
predicate, and `run_scoring.guideline_version_from_items()` keeps returning `v0.28`.

**v0.35 change:** **AN ANNOTATION RULE ADDED — forward-only; no locked item restamped, no
cassette stale.** §4.3.2 added: a third obligation-splitting shape, distinct from both existing
§4.3 worked examples (*"provide... and keep current"*, one continuing duty; *"notify and
remedy"*, two acts by the same actor). Batch 3's `C04-139` — *"Bellicum shall use, and will cause
its Subcontractors and Licensees to use, Miltenyi Products in accordance with all Applicable
Laws..."* — coordinates one verb governing the obligor's own conduct with a second governing the
obligor's duty to bind or control a **third party's** conduct. Reviewer-ruled: split into two
items. The test is locus of accountability, not object identity — the two performances do not
share an actor, which is a *stronger* form of independence than §4.3 already requires, not a
weaker one. Flagged as a pattern expected to recur (flow-down compliance clauses — "X shall do Y,
and shall cause its Subcontractors/Affiliates/Licensees to do Y" — are common commercial
drafting), so future instances are decided by citation. No corpus-wide frequency measured.
**Span mechanics for the motivating case are adjudicated separately, per-instance, not settled by
this rule** — see the batch 3 session record for `C04-139`'s own resolution.

**v0.36 change:** **AN ANNOTATION-ADJACENT SCORING RULE ADDED — forward-only; no locked item
restamped, no cassette stale.** §4.2 gains a tie-break for byte-identical gold spans, the
mechanical consequence of §4.3.2's split at `C04-139`: the object clause trails and is shared by
both coordinated verbs, so neither item's minimal contiguous span (§3.1) can be made shorter than
the other's without either breaking contiguity or dropping a field from its own span — unlike
`C14-076`'s shared-subject-split (§8.3.1), whose spans nest rather than collide. Reviewer-ruled:
accept the byte-identical spans rather than narrow either item's object to force non-colliding
ones (narrowing item 1's object to avoid the collision would understate Bellicum's own
compliant-use duty purely to solve a mechanics problem — an incomplete IR is a worse outcome than
a span-alignment complication). Tie-break is by content: match the candidate's `action` against
each tied item's `action_accept_set`, falling through to ascending `item_id` when that is
inconclusive. Scoped strictly to byte-identical spans; does not touch the ordinary
descending-IoU path, including `C14-076`'s nested (non-identical) spans, which already resolve
correctly under it.

**v0.37 change:** **A RECOMMENDATION ADDED, not a binding rule — no locked item restamped, no
cassette stale.** §4.3.2 gains a suggested `object_class` naming convention (`self_` /
`third_party_` prefixes over a shared root), added while drafting `C04-139`'s own pair of items:
the first-drafted labels (`compliant_product_use` / `subcontractor_licensee_compliant_use`)
shared no visible root, which would let a future annotator hitting another flow-down clause drift
toward an unrelated pair of labels each time rather than a recognizable pattern. Recorded now
because `C04-139` is §4.3.2's precedent-setting instance. Not mandatory, since `object_class`
accept-sets are always author-time judgment (§3.6) — a recommendation, not an exact-match rule.

**v0.38 change:** **AN ANNOTATION RULE ADDED — forward-only; no locked item restamped, no
cassette stale.** §3.2.1 added: present-tense self-executing performatives (`hereby grants`,
`hereby assigns`, `hereby appoints`, `hereby releases`, `hereby waives`) are excluded as not
obligation-bearing under IR v1's four modalities. Found at batch 3's `C22-022` — *"the Seller
hereby grants (and will cause each other Seller Party to grant, following each applicable
Closing Date...) a... license..."* — where §3.2's modality table matches none of its rows to
`hereby grants`. **The connecting principle is stated explicitly, not left as an unrelated new
category**: this is the identical non-obligation class §3.2's own "will"-future-fact exclusion
already carves out ("this Agreement will terminate on..."), one tense earlier — a performative
that takes full legal effect at execution has no future state left to monitor, whether the tense
is present or future; only the tense differs, not the reason. Does not exclude a coordinated
clause stating a genuine future undertaking (as in `C22-022` itself, whose "will cause each other
Seller Party to grant..." half is annotated normally). Flagged as expected to recur in
license/IP/assignment/release-heavy segments, parallel to §4.3.2's own "expected to recur" note.

**v0.39 change:** **AN ANNOTATION RULE ADDED (clarifying an existing one, not replacing it) —
forward-only; no locked item restamped, no cassette stale.** §2.5 added: a broad, unrestricted,
no-correlative-party rights-reservation clause (`C04-026` — *"Miltenyi reserves the right...to
manufacture,...sell,...export,...or otherwise commercialize or dispose of Miltenyi Products in
any manner and for any purpose whatsoever"*) is excluded under §2's existing "party's right, no
correlative duty" row — but that row cannot mean "any right is excluded," since `MAY` is one of
IR v1's four modalities and is by definition a right with no correlative duty. **The connecting
principle, stated explicitly rather than left as an unrelated new exclusion**: the real test is
whether the clause has a **future state worth monitoring**, not whether it is grammatically a
right — the identical underlying principle §3.2.1 already applies to present-tense
performatives, reached here from the opposite surface pattern (an ongoing entitlement rather
than a completed act). A `MAY`-shaped clause with monitorable stakes (a correlative party, a
deadline, a gating condition) is still annotated normally; grammar alone (`"reserves the right
to"`) does not decide it. Flagged as expected to recur, the same posture §4.3.2 and §3.2.1 both
took.

**v0.40 change:** **A REVIEWER-RULED CONFIRMATION AND A CITATION LIST ADDED to an existing rule
— forward-only; no locked item restamped, no cassette stale.** §3.8.1's branch 3 gains a
marker-equivalence ruling: branch 3's own test (*"does it state a circumstance that removes or
narrows the duty?"*) was already written marker-agnostic, but until now only `unless` (`C14-01`)
had a reviewer-ruled instance confirming it actually routes there. `C10-016`'s *"except to the
extent the liability arises as a result of the wilful misconduct of the Distributor"* is that
confirmation for a second marker family — the identical shape as `C14-01`, tagged the identical
`exception_unsupported`. A small, non-exhaustive, citable set of equivalent markers is named
(`unless`, `except to the extent`, `save where`, `other than in cases where`) so a future
annotator recognizes the semantic class rather than pattern-matching the literal word "unless."
**Also notes, without silently correcting it:** §8.2's own "Rule" paragraph still names the
pre-rename tag `unless_unsupported`, superseded by the tag rename already approved at the
original consolidation pass (§20.4 decision 5, 2026-08-22) but never updated in §8.2's own
prose — `exception_unsupported` is, and remains, the tag actually in use by both locked items
and by `evals/harness/report.py`'s `GAP_DIRECTION` map.

*Why v0.8 and not an edit to v0.7:* v0.7 was committed, and every gold item stamps the
guideline version it was annotated under. Amending a committed version in place would make
one version string denote two different rulesets — precisely what this document's own
versioning discipline forbids.

This guideline governs the construction of the 100-item Tier-2 gold set that blueprint
§19.7 specifies and that Phase 4 acceptance criterion 2 (Tier-2 fully-correct-IR rate
≥80%) is measured against. Criterion 1b (compile success ≥90% on the dev corpus) is
measured against the same 28 documents with a different denominator — see §9.

**Every batch records the guideline version it was annotated under.** After the freeze
(§10), any amendment requires a logged re-check of the amended rule across all prior
batches. This document is versioned, never edited silently — the same discipline
`prompts/` and Flyway migrations follow in this repo.

---

**v0.44 change:** Adds **§3.6.1** — `object_class` must not encode `action`, `obligor` or
`obligee` — and is the **first amendment in this document's history to restamp a locked item**.
Ruled from the §3.6 investigation of REDESIGN scope item 1
(`evals/goldens/holdout/OBJECT_CLASS_INVESTIGATION.md`), which decomposed §7's 7–0
`object_class` specificity signal into four mechanisms and found that only two of the seven
nested pairs — `C10-01`, `C10-02` — are a **defect** rather than a convention gap: their labels
carried material already scored by clause 2 or clause 4, making those clauses co-vary with
clause 5 so a single judgment was scored twice. **Two items restamped v0.40 → v0.44**
(`C10-01` slot `product_liability_indemnification` → `product_liability`; `C10-02` slot
`distributor_insurance_certificate_listing` → `insurance_certificate`), **no accept-set member
removed**, and **no cassette staled** — `C10-016` was never recorded and all 14 batch-3 items
already sit outside `run_scoring`'s single-stamp scoreable set. The rule is deliberately
narrow in three ways, each argued in §3.6.1's own text: the **slot** half is retroactive
because clause 5 never reads gold's slot, so it cannot fit anything to a prediction; the
**set** half is **widening-only**, because retroactive stripping would have flipped `C04-03`'s
`product_delivery` from pass to fail against a prediction `C04-087` run 2 actually emits; and
retroactive widening is confined to items with **no recorded cassette**, everything else
waiting for §10's freeze pass under §3.4's bounded exception. §3.6's forward-only clause gains
a scope note saying it governs its own two enumerations and not §3.6.1. **The §10 re-check is
logged, not asserted** — all 32 items screened, four further candidates adjudicated and all
four cleared — and it carries a Standing Principle 7 note recording that the screener **missed**
`C10-02`'s own `_listing`, because `action` holds `ESTABLISH` while the real verb is *"add"*
(§8.8): the screen is a lower bound, not a census, and is structurally blind to every
`action_not_in_taxonomy` item. **The depth question is explicitly left open** — the corrections
strip only the restating tokens so the still-unruled `product_liability` vs `liability` choice
stays unprejudiced.

**v0.45 change:** Answers **REDESIGN scope item 0's architectural question** — *is §5 one
predicate serving both pipeline scoring and annotator comparison, or two?* — and rules **two**,
in a new **§5.1**. §5 is **unchanged** and remains the pipeline's predicate; the
annotator-comparison predicate is named `A` and differs in three ways, each forced by
measurement: a **slot-only conformance gate** (an out-of-vocabulary value is `NON_CONFORMING`,
never a disagreement), **symmetric mutual-membership** accept-set comparison, and **no registry
branch** for parties. The decisive argument is structural — §5 clause 2's one-sidedness is
coherent against a predictor bound by a closed grammar and incoherent against a peer annotator —
and it is **5 of the 14** disagreements the 2026-08-29 run counted: cold wrote an off-taxonomy
`action` slot on exactly the five items `comparison.json` marks `2_action`, gold carries zero
off-taxonomy values in 32 items, and cold never once used `action_not_in_taxonomy`. **`known_gaps`
is `A`'s ninth clause** — item 0's fix (b) re-derived from clause 2 rather than assumed — and is
still reported as `G`/`G_swing`, never folded into K. **Recomputed: `K = 7/27 = 25.9%` (from
14/32), conformance failures 5/32, `G = 4/26 → DIAGNOSE` (from 6/31 → REDESIGN), `D = 14 [14–15]`
— and the REDESIGN verdict STANDS**, which is what makes the fix safe to adopt: it was ruled on
structural grounds before its effect on the verdict was known. Executable and preserved as
`evals/harness/annotator_agreement.py`, whose tests reproduce the published run **item by item
and clause by clause** in a retained legacy mode — the original comparison's script was never
preserved. **Also lands three consequences of that ruling:** **§3.6 gains an accept-set BREADTH
ruling** (REDESIGN item 1's held half — unblocked, confirmed pipeline-side, anchored on §3.6's
3–6 band and the model's measured depth distribution, with the cold annotator's median explicitly
disqualified as an anchor because cold's `action` breadth **inverts** to 1.93 against gold's 2.12
once restricted to legal verbs); **§3.6 gains a DEPTH scope ruling** (annotator-predicate scope
only, cannot ever constrain criterion 2, comparison-rule shape stays falsified, and **no
convention written** — §9.4's anchor-field precondition is unmet); and **§3.6.1 gains a
correction** — its slot half was summarised as *"free"* when only *free on the pipeline side* was
ever established, since `A` reads the very field it edits (measured: `C10-02`'s clause-5
comparison flipped, `object_class` 6→5 of 23; **K did not move**). **§7's comparison clause is
superseded in part.** **No annotation rule changed, no item restamped, no cassette stale.**
**The close-out re-validation of all 32 items (17 invariants, 544 assertions) surfaced TWO
previously-unrecorded defects, both left UNFIXED as freeze-pass work** — `C10-02`'s `obligor`/
`obligee` are **not verbatim** against their own span (`"the Supplier"`/`"the Distributor"` where
the span reads `"The Supplier"`/`"the distributor"`), which also means `RESULTS.md`'s sensitivity
B attributed that case difference to the wrong annotator; and **§3.6.1 conflicts with §4.3.2's
shared-root naming convention at `C04-04`** (`action = USE` against `object_class =
self_compliant_use`), asymmetrically, on whichever half of a split pair has the root as its own
action verb. Both are recorded in `OBJECT_CLASS_INVESTIGATION.md`'s "Re-verification findings", and
`RESULTS.md` gains a **dated correction** for the sensitivity-B attribution. **§10 gains §10.1,
a single freeze-pass queue (F1–F6)**, because both defects were found by an invariant that had
never been run while the work they belong to was tracked across five different documents — the
new defects enter as **F2** and **F3**, the latter with its own subsection since it needs a
ruling on which rule yields rather than an item fix.

**v0.46 change:** The **§8 tag-vocabulary review** — scoped by `GAP_AGREEMENT_DESIGN.md` §4's
`G = 6/31 → REDESIGN` band, **run at `G = 4/26 → DIAGNOSE`** after §5.1's two-predicate ruling
recomputed it. **No annotation rule changed, no item restamped, no cassette stale.** Three
results. **(1) §8.2's Rule paragraph is CORRECTED IN PLACE** to name `exception_unsupported`,
the tag approved at §20.4 decision 5 on 2026-08-22 and in use by all five carrying items ever
since; §3.8.1 and v0.40 had each *noted* the staleness on the reading that §8.2's text was a
dated record, and it is not — an imperative *"annotate X"* is a live rule statement, which
§10's own process note is exactly the line for. Measured before the fix: both names sat in
`annotator_agreement.py`'s `SECTION_8_TAGS`, so an annotator following §8.2 literally would
clear A1's gate and then fail §5.1 clause 9 on every carve-out item — **`G` 4/26 → 7/26,
`G_disjoint` 0 → 5**. It is the **only** alternative-encoding pair in the vocabulary; every
other pair was checked and is disjoint by construction. **(2) `GAP_AGREEMENT_DESIGN.md` §6's
deferred question — "can §8 tags legitimately co-apply?" — is CLOSED as ANSWERED**, on the
guideline's own three prior rulings (v0.22's list schema, forced by `C14-01`; v0.22 §9's
non-summable per-tag rule; v0.28 §8.3 F2 branch 3's *"Both apply… Settled here rather than left
to be discovered"*), and **its inference is corrected**: co-application makes strict set
equality *more* correct, not less, so `G` keeps strict set equality and the caveat published
with it is withdrawn. **(3) What the review found INSTEAD of an equivalence problem** — two
applicability-criterion disagreements (§8.4.1's trigger, §8.3's branch 2/3 precedence) and a
`kind`-axis question about the vocabulary as a whole — is queued at **§10.1 F7–F9**, with the
`report.py` `GAP_DIRECTION` coverage gap filed separately as **F10** on the reviewer's explicit
direction that a reporting-layer gap must not be folded into a taxonomy review.

**v0.47 change:** **Two reviewer rulings from the §8 tag-vocabulary review (§10.1 F7, F8), each
with a §10 re-check logged across all 32 locked items. Two items are ruled to change and
NEITHER IS RESTAMPED HERE** — both are cassette-backed, so both are conforming events with §22's
blocker attached and both are batched into the freeze pass alongside F2/F3, on the reviewer's
explicit direction. **(1) §8.4.2 closes §8.4.1's OPEN SUB-QUESTION**, open since v0.19 and queued
nowhere until F7, with the first of the two answers that section permitted — a decision procedure.
`mutual_obligation`'s trigger is now §3.5.1's *"is the co-obligor also the obligee?"* test, gated
on a duty-bearing modality, replacing the party-slot **form** that had been triggering it in
practice. Re-check: **exactly one item changes** — `C04-02` loses the tag. Two findings came out
of the re-check rather than the ruling: clause (a), the modality gate, exists **only** because
`C13-03` is slot-identical to `C14-01` and would otherwise have been silently pulled in against
its own locked reasoning; and a **marker regex is explicitly not the test**, since it fires on
`C04-02`'s trigger-clause *"mutually"* and misses `C17-01`'s marker-free named conjunction —
Standing Principle 7 in both directions. **(2) §8.3.2 rules `E01-01` under §8.3 branch 3's
letter** — three tags — refusing a branch-2 exemption unsupported by any defensible mapping,
because branch 2 states a mechanical test and widening it to a "feels like a legal doublet"
judgment would trade a checkable boundary for an unfalsifiable one. That ruling forced a
**correction to how §8.3's three branches read together**: branch 3's determinant is
non-membership **plus** non-mappability, since bare non-membership would fire on branch 2's own
worked example (`hold harmless`). The re-check leaves `C03-02` unchanged and opens **F11** —
whether `defend` is defensibly `INDEMNIFY`, which decides `C10-01` and was not in front of the
reviewer.

**v0.48 change:** **The first §10.1 freeze-pass batch is EXECUTED — four entries ruled, five items
restamped, and this is the first version since the batch-1 conforming pass to change locked
items.** **(1) §4.3.2 gains a ROOT CONSTRAINT (F3)**: §3.6.1 does not yield, §4.3.2's root choice
does, and a shared root may no longer restate either half's own `action`. `C04-04` and `C04-05`
move to `self_`/`third_party_regulatory_compliance` on a root that was **already an accept-set
member of both**, so §3.4's justification test is met by construction; both sets widened
monotonically, no member removed. Two documents had misstated §4.3.2 as *requiring* its
convention — it recommends it, which is why the conflict resolved as cleanly as it did.
**(2) §8.8.2 rules `defend` a GENUINE GAP (F11)**, on evidence measured across the whole
28-document corpus rather than asserted: 33 sentences use it with no `indemnify`, `C03` disjoins
*"failed to defend or indemnify"*, `C03` §(c) owes the defence *"whether or not … the allegations
are meritorious"*, and `C11` converts a failed defence duty into a payment duty. `hold
harmless`→`INDEMNIFY` is untouched, so **the two non-member verbs of one triplet land on opposite
sides of §8.3's non-mappability limb** — its first real exercise against a verb §8.8 had not
ruled on. `C10-01` gains `action_not_in_taxonomy`. **(3) F8 and F7's v0.47 rulings are applied**:
`E01-01` gains **two** tags, not the one its queue row named (`compound_action` had never been
applied to it either), and `C04-02` loses `mutual_obligation`. **(4) THE ONE PUBLISHED NUMBER THAT
MOVES: §9.2 — `C04-02`'s empty `known_gaps` puts it into §9.1's in-force criterion-2 denominator,
8 → 9.** In-force criterion 2 is now `3/9 = 33.3%` or `4/9 = 44.4%` depending on how `C04-02`
itself scores; `3/8 = 37.5%` is superseded and must not be quoted. The denominator is asserted,
the numerator is not — it is a scorer output and no run exists against the restamped items.
**(5) F10 is partially executed, scoped**: `action_not_in_taxonomy` is classified
`INCOMPLETENESS`, because F8 and F11 apply that tag and shipping them alone would have widened a
reporting gap while claiming to close a taxonomy one; the other five live tags stay
`UNCLASSIFIED`, are now named in `report.py` with reasons, and wait on **F9**. **(6) F12 is filed,
not decided** — §3.6.1 tests the `action` slot only and not `action_accept_set`; zero exposure
today, and F3's own root creates the first instance. **(7) §10.1's cassette-backed column is
CORRECTED against the directory**: `C04-139` and `C10-016` were **never recorded**, so F3 and F11
were free and were executed first; **§22's blocker attached to F7 and F8 only**, and the three
`C04-117` and three `E01-047` cassettes are now stale by design. **Cassettes stale: 6 of 36, in 2
of 12 segments. Items restamped: 5 of 32.**

**v0.49 change: §9.2's `? / 9` RESOLVES to `3/9 = 33.3%` — a MEASUREMENT entry, no rule
changed, no item restamped (`C04-02` keeps the `v0.48` stamp F7 already gave it).** The narrow
path was taken deliberately, not the full §10 conform: `C04-117` alone was re-recorded live
(3 runs, 4 model calls, `openai/gpt-oss-120b`, prompt `v3`, guideline `v0.48`) — the one
cassette F7's restamp required, and mandatory regardless of path since it carries `C04-02`
itself. Scored by pure replay against the fresh recordings: `C04-02`'s three runs are
`PARTIAL`, `MISSED`, `MISSED` — three genuinely different failures (run 1 fails the `obligee`
clause; run 2 extracts nothing at this segment; run 3's best candidate is IoU 0.25, below the
0.5 alignment threshold) — so the modal outcome is `MISSED` and no run reaches `FULLY_CORRECT`.
**The numerator holds at 3. In-force criterion 2 is `3/9 = 33.3%`. Do not quote `4/9 = 44.4%`
— that branch is now closed, not merely undecided.**

**CAVEAT, stated inline rather than left implicit — same footing as `C14-02`'s §22.1
non-conformance.** This figure is measured over a population that is still guideline-mixed:
the 18-item cassette-covered set carries `v0.28×16` / `v0.48×2` (`C04-02`, `E01-01`). The full
§10 conforming pass — restamping the remaining 16 items and re-recording all 12 segments,
~35 cassettes — was deliberately **not** run; it was weighed against the narrow path and
rejected for this session on the ground that F5/F6/F9/F12 (§10.1) are real open design
questions a recording session should not rush to close just to earn a single-stamp
denominator, and F6 is structurally blocked regardless (§9.4's missing anchor field). `3/9` is
therefore an in-force figure computed over a genuinely mixed-stamp scoreable set, not the
uncaveated single-stamp number full conforming would produce — recorded here so it is never
read as the latter.

**A structural side effect of this same re-recording, disclosed on its own footing rather than
folded into the caveat above — see §22.3.** Restamping `C04-117`'s cassette to serve `C04-02`
(`v0.48`) made it newly stale against its own sibling `C04-01` (`v0.28`, same segment,
unrestamped) — cassette staleness did not disappear, it moved from one item sharing the
segment to the other. Costless to criterion 2 today (`C04-01` was never in its denominator),
but a real, general property of a single-`guideline_version`-per-cassette scheme worth its own
citable record.

**v0.50 change: §2.7 is ADDED — REDESIGN scope item 4, decision 1, RULED (adopt; forward AND
retrofit; reconciliation is a hard review failure).** A kept segment now requires a disposition
for **every sentence in it**, not only the sentences that become items. **No existing rule is
changed, no item is restamped, and no cassette is staled** — the data lives in
`goldens/batchNN/segments/<segment_id>.json`, the shape §21 R6 already decided and
`run_scoring.load_not_annotatable()` already reads, and `Cassette.verify()` compares the
*items'* stamp, which this file does not carry. **§2.7 therefore does not engage §22's
conforming blocker**, which distinguishes it from decisions 2 and 3 of the same investigation,
both still open.

**Ruled on measurement, not on principle, and two of the measurements moved the trade.**
**(1)** The forward cost is **0.37–0.67 dispositions per segment**, not the "materially more
work per segment" the investigation's §8 estimated: conditioning on density gives **0.00**
undisposed sentences for a single-modal-sentence segment (n=9, all nine), and §2.6.1's measured
pool is **57.8%** such segments. The §8 estimate priced batch01's 3.12 mean density, which §5 of
that same note flags as an unrepresentative draw; the observed series is 1.88 → 1.00 → **0.20**
across batches 1–3. **(2)** The benefit is **19 of 24 currently-`UNEXPECTED` candidates retired
(79%)**, measured across all 35 gold cassettes with the harness's own IoU rule — §21 R6's
caveat is narrowed for the first time since it was written, though **not retired**: the residual
5 are sub-sentence spans inside already-covered sentences, which §2.7 does not reach and says so.

**Two premises corrected in the course of ruling, both recorded rather than quietly fixed.**
**(a) `C11-094` and `C17-021` are NOT §2 band violations** — both sit exactly at the 1-3 band's
ceiling at 3 obligation-bearing clauses and were correctly eligible. What a required clause count
catches on them is the **3-versus-1 arithmetic**, not an eligibility failure; the investigation's
§8 said "would have caught", never "breached", and neither may be cited as a band violation.
**(b) §6.3's ~89%-fresh figure does not transfer**, because it was measured over the 9 surplus
clauses — selected *for disagreement*, which correlates with absence of record — while §2.7
reaches 21 sentences, of which **10 already carry a genuine disposition**. §6.3 stands for what
it measured; it is the wrong denominator for this decision.

**One design fault found by the measurement and fixed in the rule text before adoption:** the
trigger **cannot** be modal-keyed. `C04-117`'s *"reserves the right to defer"* — surplus clause
#1 and the §2.5 case — carries no modal verb, so a rule scoped to modal-bearing sentences would
silently drop exactly the class §2.5 exists for. Standing Principle 7's shape, caught inside a
proposed rule rather than inside a script.

**Decisions 2, 3 and 4 of the same investigation are UNCHANGED and remain open.** §2.7 rules
only decision 1, and deliberately does not dispose of `E03-005#discuss`, the two v0.28-era `MAY`
clauses, or `C17-066` sentence 2 — each carries its own precedent weight and none is a
prerequisite for another (investigation §9).

**v0.51 change: NO RULE CHANGES. §5's `ABSENT matches ABSENT` is CONFIRMED AS FINAL against a
concern that ran backwards on measurement, and two genuine defects it surfaced are filed as
§10.1 F14 and F15.** `CLAUDE.md` scoped a session on the question *"does §5/§5.1 handle a
both-`ABSENT` (obligor + obligee) item, given `ABSENT` matches `ABSENT` would make it the first
item where 2 of 8 scored clauses pass vacuously?"* — reaching the 62 partyless agentless
passives measured pool-wide, not only `C14-076`. **It does handle it, and the premise behind the
question is falsified three ways.** Full record and scripts:
`goldens/holdout/C14_076_INVESTIGATION.md` §8 and `goldens/holdout/band_risk/`.

**(1) `ABSENT` is measured as a HARDER target than a named party, not a free pass.** Over the 35
gold cassettes, aligned with the harness's own `align()`/`iou()`: clause 3 passes **0/3** where
gold says `ABSENT` against **32/41 (78.0%)** where gold names a party; clause 4 passes **13/17
(76.5%)** against **24/27 (88.9%)**. The direction is the whole point — a vacuous clause would
score *above* the named-party rate, and neither does. The mechanism is that §5 can express
"absent" only as an empty alias, and the model supplies a hallucinated party instead:
`C04-03` emits `"Miltenyi"` on all three runs, which is precisely the possessive-on-a-**location**
inference §3.5.3's reviewer ruling forbids in terms.

**(2) The vacuous clause is 8, not 3 and 4 — and it is a proof, not a rate.** On a span naming no
registered party, grounding requires each alias to be a substring of the span, no substring can
resolve, so `_resolve_party()` appends both roles to `missing_fields` and `underspecified` is
`True` unconditionally. Gold says `True`. **Clause 8 passes for any prediction whatsoever,
including a wholly wrong one.** Measured further: across the 24 locked items whose documents
carry a committed registry, `underspecified` is predicted with **zero** mismatches by
*NOT(obligor resolves AND obligee resolves AND temporal is null)* — clause 8 is a **function of
clauses 3/4/6's inputs**, not an independent eighth check. This is F15.

**(3) The "first item where 2 of 8 pass vacuously" count is wrong as stated.** **10 of 32** locked
items already carry two absence-matched scored slots (obligee `ABSENT` + `temporal: null`), 30 of
32 carry at least one, and gold `temporal` is null on **27/32 (84.4%)**. A both-`ABSENT` item
would be the first with two *party* clauses absent — a smaller and different claim than the one
recorded.

**Why no amendment.** §5's `ABSENT` branch is the strictest cell in the party clauses on this
evidence; amending it would be fitting the predicate to a sample of one, which is what §22.1
exists to prevent. The real defect is upstream in the prompt (F14) and sideways in clause 8's
dependence (F15). **This investigation is NOT a prerequisite for `C14-076`'s band-eligibility
ruling** — see §10.1 F14/F15's own scope lines and `C14_076_INVESTIGATION.md` §8.6.

**v0.52 change: TWO RULINGS AND ONE BLOCKING DEFECT FILED. (1) §10.1 F13 is RESOLVED — §8.6 is
amended at §8.6.1, RETROACTIVE, and `C17-02` is restamped. (2)
`SPLITTING_EXCLUSION_INVESTIGATION.md`'s DECISION 3 is RULED — the general retroactivity policy is
written into §10.2 and both v0.28-era `MAY` spans are ELIGIBLE. (3) §10.1 F16 is filed and
RANKED ABOVE F5/F6/F9/F10/F12: `run_scoring.run()` cannot execute against the committed gold set
at any `guideline_version`.** One item restamped (`C17-02`), one item's notes corrected
record-only with its stamp deliberately unchanged (`C11-01`), three cassettes newly stale
(`C17-066`) with their re-record **deferred to the freeze pass by reviewer ruling**. **No published
figure moves: in-force criterion 2 stays `3/9 = 33.3%` and `K` stays `14/32`.**

**(1) F13 — §8.9's treatment governs; §8.6 is the outlier.** Ruled on a **principle**, not a vote
count: **`temporal: null` marks what IR v1 cannot REPRESENT — a bare vague qualifier, §15.2 —
never what the classifier cannot REACH.** Verified by execution: `within 24 months of the
Commencement Date` classifies to `WITHIN 24mo OF "the Commencement Date"`, so the IR expresses the
form perfectly well and `_WITHIN_RE`'s single-preposition alternation is the entire obstacle.
**Two sections beyond the two F13 first named were found siding against §8.6** — **§11 decision 1
(v0.8)**, which rules *"annotated honestly, exactly as the document writes them"* for the
parenthetical gap **on this same regex**, and **§15.5 (v0.28)**, whose existing `C11-01` treatment
is **CONFIRMED rather than changed**. §8.6's own *"why its own tag rather than §8's row"*
paragraph shows it was written looking straight at §11 and reconciled only the *tagging* question.
A second, independent ground: under the superseded rule a model that drops the timing phrase
**passes** clause 6, crediting the IR for silently discarding a deadline. §10's retroactive
re-check is logged — a screen validated on a known answer, plus a loose sweep for **any** `within`
across all 32 locked spans returning exactly **two** hits, one of which (`C11-01`) already
conforms. **Supporting evidence: no locked item carried a `WITHIN` temporal at all — zero of 32 —
so the superseded rule had removed one of §3.7's five frozen forms from the gold set by rule.**
Dual-predicate disclosure per §3.6.1's v0.45 forward requirement: `K` unchanged at `14/32`, and
the published clause profile moves `6_temporal` **2 → 3 of 23**. **Under the IN-FORCE predicate the effect is ZERO** — §5.1 A1 marks `C17-02` `NON_CONFORMING` (cold's `action` slot `OBTAIN` is off-taxonomy), so it sits outside both `A`'s numerator and denominator and **`A` holds at `7/27`**; the `14/32` movement is to the *legacy* pre-§5.1 published run, which `tests/evals/test_harness_annotator_agreement.py` still reproduces exactly via its `PRE_RESTAMP` map, **extended by this ruling rather than relaxed**.

**(2) Decision 3 — §10.2, and the reframe IS the ruling.** The investigation scoped this as two
precedents *"pointing opposite ways"* (§3.6.1 retroactive vs §22.1 retention). **They point at two
different axes.** §3.6.1 reached back because it corrects the **instrument** and was affordable;
§22.1 declined **not on the merits** — it calls `C14-02` *"a known wrong number carrying an honest
label"* — but because conforming was **mechanically blocked**. §10.2 separates them: **(a)** a
clarification reaches back, a new criterion does not — §2.5 says of itself that it clarifies §2's
existing row; **(b)** reach and cost are independent, and a known-wrong retained item must be
**labelled**; **(c)** direction is the safeguard — retroactively *adding* an item is monotone and
needs no freeze-pass protection, *removing* one or *narrowing* an accept-set is §3.4's forbidden
direction. An "affordability" fourth part was considered and **rejected**: cost decides timing,
never truth. **The retroactivity answer does not in fact decide the two spans**, which is why this
was a safe case to settle general policy on — §2's exclusion row is segment-level and gated on
*"only"*, both segments carry duties, so **both branches converge on annotate**. §2.7 gains a
sixth disposition value, **`PENDING_ANNOTATION`**, because the original five could not express
*"eligibility settled, item not yet drafted"*. **Disclosed against interest before ruling, now a
standing §10.2 requirement:** the model emits at each span on **1 of 3 runs**, so both items score
modal `MISSED` and **lower** criterion 2.

**A drafting hazard flagged into both segment files rather than left to whoever drafts them.**
Cold's `MAY` drafts are **not lockable as written** — `PURCHASE`/`BUY`/`ACQUIRE` (**zero**
taxonomy verbs) and `DEFER`/`WITHHOLD`/`SUSPEND` (**one**), against §3.4's *"every **taxonomy**
verb"*. §8.8's procedure must be run explicitly on `purchase` and `defer`, and **on `C11-094` #3
the answer moves a published figure**: `known_gaps: []` takes §9's in-force denominator 9 → 10 and
criterion 2 to `3/10 = 30.0%`, while `action_not_in_taxonomy` firing keeps it at `3/9`. §5.1 A1's
inertness ruling covers `K` only and does not licence an off-taxonomy member in gold. Measured
across all 41 cold items: **36 (87.8%)** carry ≥1 off-taxonomy accept-set member over **52**
distinct verbs — a count that **reproduces §5.1 A1's own figure exactly** and served as the
screen's known-answer gate.

**(3) F16 — the blocking defect, and it is a broken invariant, not a design question.** Verified by
execution: cassettes stand at `v0.28 ×32` / `v0.48 ×3`, `Cassette.verify()` compares one run-level
`guideline_version` by exact equality, and a stale cassette **propagates by design** — so at
`v0.28` the run dies on `C04-117` and at `v0.48` on **11 segments**, while all 10 batch-3 segments
have no cassette at all. **Cause is on the record: the v0.48 freeze-pass batch restamped `C04-02`
and `E01-01` alone, which is exactly the move §22.1's own "what must NOT happen" list forbids.**
§9.2 and the v0.49 entry disclose the resulting mixed-stamp *population*; **neither states that the
entry point stopped executing**, so this has been carried as a caveat about a number rather than a
defect in the instrument. **Consequence: every criterion-2 figure since v0.48 was produced by a
scoped or per-segment path that no session record names**, and both v0.52 rulings' stated costs are
computed by hand and cannot currently be confirmed by a run. **Not a licence to weaken a staleness
dimension** — §22.1 rejected that and its reasoning is untouched.

**v0.53 change: THE TWO `MAY` SPANS §10.2 RULED ELIGIBLE AT v0.52 ARE NOW DRAFTED AS REAL GOLD
ITEMS — `C11-02` and `C04-06` — and the §8.8 taxonomy question v0.52 flagged into both segment
files is RULED, in a new §8.8.3, with the two verbs coming out on OPPOSITE SIDES of the same
test.** The gold set moves **32 → 34 locked-shape items** (both `PENDING_REVIEW`; eligibility was
`RULED_BY_REVIEWER` at v0.52, the drafting is a §14.4 session). No existing item is restamped, no
rule that governs an existing item changes, and **no cassette is newly staled**.

**(1) `purchase` → `PROCURE` is DEFENSIBLY MAPPABLE; `defer` → `WITHHOLD` is a GENUINE GAP.**
§8.8.3 records both, together, because — like §8.8.2's two halves of the indemnity triplet — they
run through the identical *"same performance?"* test and **it discriminates**. Measured over the
same 1,547-segment pool (the rebuild reproduces 1,547 exactly, its own known-answer gate), every
detector validated against a named known answer first per Standing Principle 7. For `purchase`:
**10 of the 12 `procure` sentences in this corpus use the obtain-a-thing sense, including outright
buying**, and both §8.8.2 discriminators come back negative — purchase and procure co-occur in
**1 of 251** sentences and that one is a header-spliced fragment, not two enumerated duties. For
`defer`: **all 41 withhold-family sentences keep back something OWED, DUE or REQUESTED** (consent
~24, tax-from-payment ~9 including §8.8's own `deduct` case, held-back payment/delivery/document
~8) and **not one postpones a step not yet due**, while the corpus's own boilerplate enumerates
the two as separately failable in **10 of 41 (24.4%) across 5 documents** — *"not to be
unreasonably **withheld, conditioned or delayed**"*, the same evidence shape as §8.8.2's
*"failed to defend or indemnify"*. **Stated against interest: `defer` occurs exactly ONCE in the
whole pool**, so no base rate for it is claimed; the 41-sentence measurement is of the member
being mapped *onto*. **The 23% rate is not restated** by either addition, for §8.8.2's own reason.

**(2) The published-figure consequence, which v0.52 correctly said this ruling would decide —
and the part of it that v0.52 could not have known.** `C11-02` carries `known_gaps: []`, so it
**does** belong in §9.1's in-force criterion-2 denominator: marginal effect **+1 denominator, +0
numerator** (`3/9 = 33.3%` → `3/10 = 30.0%` in isolation), since the model emits at that span on
1 of 3 runs and scores modal `MISSED` under the disclosure pre-registered at v0.52. **It does not
move today.** Both new items are stamped `v0.53` against cassettes stamped `v0.28` (`C11-094`) and
`v0.48` (`C04-117`), so F16's per-item staleness check makes both **cassette-unscoreable**, and
they are disclosed by `report.py`'s G8 exactly as `C17-02` already is. **Backdating either stamp
to force a cassette match was considered and REJECTED** — it is precisely the move §22.1's own
*"what must NOT happen"* list forbids, and it would be false besides, since §2.5 (v0.39),
§2.5.1 (v0.41), §10.2 (v0.52) and §8.8.3 (v0.53) are all rules these items were annotated under.
The `+1` is realised when `C11-094` is re-recorded at §10's freeze pass. **`C04-06`'s denominator
was CONFIRMED rather than assumed**, as its drafting instruction required: it carries
`relative_trigger_preposition` **and** `action_not_in_taxonomy`, and either alone keeps it out of
the in-force denominator, so the §8.8 answer does not move the in-force figure for that item.

**(3) Verified by a real run, not by hand — the first ruling since F16's fix for which that was
possible.** `run_scoring.run()` executed end to end before and after: scored items hold at **15**,
cassette-unscoreable moves **17 → 19** (exactly the two new items, named with their reasons), and
**in-force criterion 2 reports `3/9 = 33.3%` with all-items `5/15` — both unmoved**. `K` is
untouched at `14/32`; these are new gold items, not restamps, and §5.1's `A` is unaffected.

**(4) Two smaller corrections made against the cold drafts rather than inherited from them.**
`C04-06`'s `missing_fields` uses **`"temporal.trigger"`**, not cold's bare `"temporal"` — checked
against `typecheck.py`'s real `_typecheck_temporal`, which appends that path for the
`RELATIVE_TO_TRIGGER` form, and matching locked `C11-01`'s existing spelling. `C04-06`'s
`object_class_accept_set` drops cold's `additional_product`/`additional_products` pair, which is
the plural-padding §3.6 forbids in terms.

**v0.54 change: BOTH v0.53 ITEMS ARE REVIEWER-APPROVED, and the one flagged call that
generalises is written into a rule.** `C11-02` and `C04-06` move `PENDING_REVIEW` → **APPROVED**
(`adjudicated_by: reviewer`), settling the drafter's three flagged calls explicitly rather than by
silence: the **singleton `action_accept_set` is KEPT** (its cost — an in-force denominator item
near-certain to fail clause 2 — is accepted rather than cured by a widening made *after* the
prediction was known, which §3.4's justification test forbids; the freeze pass stays the venue);
the **sibling `object_class` divergence is accepted as TEMPORARY** (`C11-01` `franchise_interest`
vs `C11-02` `principal_interest`, converging when §10.1 F1's queued widening lands); and
**`conditions: []` is CONFIRMED and generalised**.

**The new rule, at §3.8 with a cross-reference at §2.5.1: a reviewable-standard phrase is NOT a
`conditions` entry.** *"acting reasonably"* — and by the same logic *"in good faith"*, *"to its
reasonable satisfaction"* — governs **how** a right is exercised, not **whether** the obligation
applies, and `conditions` holds only the circumstances the obligation depends on. `C04-06` is the
first instance: no locked item had reached the question. **The apparent tension is the point, not
a defect** — the same phrase decides eligibility under §2.5.1 (it is that section's own
discriminator against *"sole business judgment"*) and is excluded from `conditions` under §3.8,
because the two sections ask different questions.

**NOTHING IS RESTAMPED AND NO FIGURE MOVES.** Both items keep `guideline_version: v0.53`
deliberately — the v0.54 rule **CONFIRMS** their existing treatment rather than changing it, and
restamping a confirmed item is the gratuitous conforming event §22.1 and `C11-01`'s own
record-only correction both refuse. `reviewer_status`/`adjudicated_by` are provenance and are read
by no harness code. In-force criterion 2 stays `3/9 = 33.3%`, all-items `5/15`, `K` `14/32`; both
items remain cassette-unscoreable until §10's freeze-pass re-record, and `C11-02`'s queued
denominator move (9 → 10, §9.2.1) is unchanged.

**v0.55 change: `C11-094`'s LAST ESCALATED SPAN IS RULED — `C11-03` — and the segment
RECONCILES FULLY. No `AMBIGUOUS` or `PENDING_ANNOTATION` span remains anywhere in the set.**
The set moves **34 → 35** items. **No rule is added or changed**; this ruling applies §8.6.1,
§3.5.3, §3.4 and §4.3.1 as they already stand, and the only guideline edit is closing §8.6.1's
now-dated *"zero of 32"* observation. **No published figure moves: in-force criterion 2 stays
`3/9 = 33.3%`** — `C11-03` carries `within_preposition`, so it is outside that denominator by
construction — **all-items `5/15`, `K` `14/32`.**

**Cold's drafted item is APPROVED IN SUBSTANCE AND CORRECTED IN FOUR FIELDS**, each correction
checked against real rule text or by execution rather than taken on citation. Its distinctness
from `C11-01` (§4.3.1 step 1), `MUST` modality (§16.2's *"shall use best efforts"* row), `TRANSFER`
action (§16.3), verbatim `the executor` obligor and **two** `conditions` entries (§3.8.2 Rule B,
§17.1's marker count, internal `or` kept per §17.2) all survive unchanged.

1. **`temporal` `null` → the `WITHIN` form**, `{WITHIN, 12, mo, "the date of the Principal's
   death"}`. **Cold is not at fault**: it annotated before v0.52, followed §8.6 as literally
   written, and flagged the tension itself — §8.6's `null` was struck **retroactively** by
   §8.6.1. Verified by execution: `within 12 months **of** the date…` classifies fine, so the IR
   represents the form and only `_WITHIN_RE`'s surface pattern rejects this input.
2. **`action_accept_set` `[TRANSFER, ASSIGN, CONVEY, SELL]` → `[TRANSFER, ASSIGN]`** — `CONVEY`
   and `SELL` are not in `ACTIONS` (checked by execution). §16.3's *"generous"* means generous
   **within** the taxonomy. The corrected set is byte-identical to locked `C11-01`'s.
3. **`obligee` `"another party approved by BKC"` → `ABSENT`**, and cold's citation does not hold.
   §3.5.3 fails to reach this clause on **two** independent grounds: it governs **agentless
   passive** clauses and this one is **active with a stated obligor**; and its rule requires the
   party *"**named** inside the span"*, where an indefinite description of a future transferee
   names none. **Decisive precedent: locked `C11-01`, same segment, same construction
   (*"to a third party approved by BKC"*), is `ABSENT` and `RULED_BY_REVIEWER`** — cold itself
   recorded `ABSENT` as defensible on this exact ground for its own sibling item.
4. **`missing_fields` gains `"temporal.of"`** — `typecheck.py`'s `WithinTemporal` branch uses
   that path, **not** the `"temporal.trigger"` used by `RELATIVE_TO_TRIGGER` (and correctly by
   `C04-06`/`C11-01`).

**A STALE CROSS-REFERENCE CORRECTED IN PASSING, and it had already propagated into a work
instruction.** `C11-094`'s own 2026-09-05 amendment note says *"§8.6 rules temporal null +
within_preposition"*. True when written, **false since v0.52**. It is left in place per the
corrections-are-new-text discipline with the correction recorded beside it. Worth naming as a
pattern rather than a one-off: **a superseded rule quoted inside a segment file outlives the
amendment that superseded it**, because §10's retroactive sweeps screen *items*, not the prose
of segment notes.

**v0.56 change: §10 AMENDMENT — §8.8.4 rules the `be`/`remain responsible`/`liable for X`
construction, resolving `C14-076` candidate 1's §14.4 escalation. THE COMPLEMENT DECIDES, NOT THE
CONSTRUCTION.** A complement naming a **performance** the obligor must render or procure is
obligation-bearing; one naming a **burden** it must absorb — a cost, a risk, or **another person's
breach or failure** — falls in §8.8's copular status class and is `NOT_OBLIGATION_BEARING`. **No
locked item is touched, no accept-set moves, nothing is restamped, no cassette is staled, and no
published figure moves: in-force criterion 2 stays `3/9 = 33.3%`, all-items `5/15`, `K` `14/32`** —
confirmed by a real `run_scoring.run()`, not by hand. The set stays at **35** items.

**The finding that set the section's shape: the starting point could not classify the case it was
required to be drafted against.** `C14_076_INVESTIGATION.md` §2.4's proposed binary
(act-nominalisation → obligation-bearing, bare-burden → status class) has **no cell for
`C03-024`** — *"remain liable for such Affiliate's **failure** to satisfy its obligations"* carries
neither a cost word nor an act nominalisation. The binary was not merely untested against the edge
case, it was structurally unable to reach it, and drafting against `C14-076` alone would have
shipped the hole.

**`C03-024` is ruled ABSORB, and its contrast pair is in the same document** — `C03-016`'s
*"responsible for any and all **obligations** of any such Affiliate"* is RENDER, against
`C03-024`'s *"liable for such Affiliate's **failure** to satisfy its obligations"*. Same obligor,
same Affiliate-accountability subject, opposite complements: accountability for a third party
therefore splits **4–3** rather than falling to one side. `C04-088` repeats the pair inside one
segment (*"all **arrangements** regarding loading, shipment"* then *"all of the following **costs
and charges**"*, same obligor, adjacent sentences).

**A CITATION ON THE RECORD IS FALSIFIED.** `C14-076` candidate 1's `AMBIGUOUS` disposition rests on
*"`C02-045`'s locked item uses almost identical 'shall be solely responsible for' language."* The
two differ by exactly the deciding thing — `C02-045` is *"responsible for **the timely payment of**
all such VAT and taxes **to the applicable Governmental Authority**"* (act, payee, standard; locked
as `C02-04`, `PAY`), `C14-076` is *"responsible for **any and all taxes imposed thereon**"*. Near
-identical construction, opposite complement. That near-miss is why the rule is about the
complement.

**Measured over the same 1,547-segment pool, both §8.8.2 discriminators applied.** 121 sentences
across 106 segments (6.9%); polarity removes 22; of the 99 affirmative, **RENDER 72** (17
documents) against **ABSORB 24** (11 documents) — 17 cost, 4 risk, 3 another's fault. **The class
is LARGER than the investigation reported and the correction is stated rather than absorbed: 24
across 11 documents, not 15 across 9**, because the earlier cell counted only the cost sub-shape.
Discriminator 1: **64 explicit pay/bear-the-cost duties across 17 documents, including all 9 of
the 9** documents that also carry a cost-allocation instance — and two sentences carry the contrast
internally (`C02-048`'s *"Subject to Antares' **obligation to cover the costs** set forth in
Section 5.3(b), AMAG shall be **responsible for** all costs…"*; `E08-041`'s *"**shall share
equally** … **but shall otherwise be responsible for** …"*), the same evidence shape as §8.8.2's
*"failed to defend or indemnify"*. Discriminator 2: a rendering clause carries act, recipient and
standard; an absorbing one carries none, so mapping it to `PAY` requires supplying a verb the text
does not contain — §9.1 ground 2's overstating direction.

**Three PRIOR filters are named because two of them already fire on LOCKED segments** — polarity
(§8.8.1, now including subject negation, `C15-052`), non-party subject (§3.5, `E07-010`), and
not-the-main-predicate (§3.2, `C04-117`, whose *"negotiate … **which Party(ies) is/are responsible
for** payment"* sits **inside locked item `C04-02`'s own span** as the content of a negotiation
rather than an allocation). **`C04-163` is the two-axis proof**: its complement reads RENDER while
polarity excludes it, and the detector's first known-answer block asserted the affirmative class
for it and correctly **FAILED**.

**The proxy's error rate is published, not hidden: 4 of 99 = 4.0%**, all four enumerated with
reasons in `responsible_for_rule.py`'s `READING_OVERRIDES`, which reports raw and read-corrected
counts side by side. One of the four is an **escalation trigger** rather than an error —
`C03-107`'s *"responsible for such **determinations**"*, where the determinations are already made
earlier in the same sentence, is a nominalisation of a **completed act of the obligor's own**: a
third shape that is neither rendering nor absorbing. `determination` is deliberately in **neither**
vocabulary; escalate under §14.4.

**§10.2 applied explicitly.** Part 1 — a clarification of §8.8's existing copular class, so it
reaches back. Part 2 — the conforming cost is **one locked segment**, `C14-076` candidate 1;
the other three locked hits need nothing — **and they are not the same shape: `C02-045` is
`ANNOTATED` (`C02-04`, `PAY`) and already consistent; `E07-010` is `NOT_OBLIGATION_BEARING`
(§3.5); `C04-117` is `ANNOTATED` as `C04-02` (`NEGOTIATE`), NOT excluded — prior filter 3 stops
the construction inside it yielding a SECOND item. This sentence originally read "`C04-117` and
`E07-010` already excluded by prior filters in their own committed files", which is false of
`C04-117`; corrected here and in §8.8.4 Part 2 after pulling the four committed files directly.** Part 3 — the ruling
removes a candidate that was never an item, so it is not §3.4's prohibited direction, and the
**against-interest disclosure is that excluding candidate 1 does NOT rescue the band**: candidate
2 alone still takes `C14-076` to 4. **Candidate 2 stays `AMBIGUOUS`, the segment stays
`ESCALATED_BAND_RISK`, and `C14-01`/`C14-02`'s locked status is untouched and still undecided.**

**v0.57 change: `C14-076`'s BAND-ELIGIBILITY ESCALATION IS RULED — candidate 2 yields ONE item,
`C14-06`, from VERB 2 ONLY. The segment sits at 3 obligation-bearing clauses, AT §2's band
ceiling and ELIGIBLE; `C14-01`/`C14-02` STAY LOCKED and are no longer at band risk.** The set
moves **35 → 36**. **No rule is added or changed** — this applies §3.1, §3.2, §3.5.3, §4.3, §8.3.1
and §2 as they stand. **No published figure moves: in-force criterion 2 stays `3/9 = 33.3%`,
all-items `5/15`, `K` `14/32`** — confirmed by a real `run_scoring.run()`, which reports 36 items,
15 scored and cassette-unscoreable 20 → 21 (exactly `C14-06`, stamped `v0.57` against `C14-076`'s
`v0.28` cassettes, disclosed by G8).

**Verb 1 — *"Israel value added tax shall be added, if applicable, to all amounts payable
hereunder"* — is NOT obligation-bearing.** It is a **stative pricing / gross-up statement**, not a
commanded act: its object is an **amount**, and its work is to say the sums stated elsewhere are
VAT-exclusive. **Verb 2 — *"and will be paid against submission of appropriate tax invoices"* — is
the genuine duty**: `MUST` (§3.2's `will`-as-undertaking), `PAY`, `obligor: ABSENT` and
`obligee: ABSENT` (§3.5.3, the same treatment as `C04-06`/`C11-03`), conditioned on invoice
submission.

**THIS IS NOT RESOLVED BY ADJUDICATED PRECEDENT, BECAUSE NONE EXISTS — stated plainly rather than
implied.** A full census (`band_risk/tax_treatment.py`; nine shapes cross-referenced against locked
items, committed dispositions and all three exclusion logs) finds **9 tax-treatment sentences in 8
segments across 8 documents, of which EXACTLY ONE had ever been classified — this sentence, as
`AMBIGUOUS`.** The class is ordinary; the gold set had simply never drawn another. *(An earlier
claim that the construction was "unique pool-wide" was a narrow-regex artifact and is corrected at
`C14_076_INVESTIGATION.md` §10.4.)* The ruling rests on two things, **each disclosed as what it is
and neither oversold**:

- **(a) `C02-044`'s real but SINGULAR structural twin** — *"Such VAT and taxes, if any, **will be
  payable in addition to** the Transfer Price"* — which the corpus itself treats as the
  **non-obligation half** of the same two-job split, writing the payment half separately and
  **with an explicit by-agent** (*"will be paid **by AMAG** to Antares"*), using the very same
  modal. **Suggestive corpus evidence, one instance — not binding precedent.** Supporting but not
  controlling: 6 of 6 comparable tax-payment duties in this corpus name the payer and candidate 2
  alone does not, and the agentless-`will be paid` cell holds exactly two members corpus-wide, the
  other being `C04-115`'s payment-**schedule** term. **Against interest:** §3.5.3 exists to admit
  agentless obligations and two locked items (`C04-03`, `C14-05`) are thing-subject agentless
  passives, so the naming convention is a **tendency, not a rule**.
- **(b) The model's own reasoning traces — model behaviour, not precedent and not authority.** On
  all three recorded runs the model reaches the sentence, calls it an obligation (**two of three
  say "Two obligations"**, reaching the split independently), and drops it for **one reason only**:
  it cannot fill `obligor_alias`. Run 2: *"No party. So we cannot extract obligor_alias because not
  present. Must be literal within span_text. So we cannot include because obligor missing. So
  skip."* That is the known, **unrelated** §10.1 F14 obligor-schema gap — **not any judgment that
  the clause states no duty.** The 0-of-3 emission rate must not be read as evidence for excluding
  the clause; `C14_076_INVESTIGATION.md` §10.6 records that its own first version characterised
  this backwards, and corrects it.

**§4's arithmetic is corrected in passing.** *"Candidate 2 ALONE puts the segment at 4"* held only
under a reading in which **both** verbs are obligation-bearing, a premise §4 never stated. What §4
established is narrower and stands: the two verbs cannot be **one item covering both**.

**Span — §8.3.1's option 4, for the same structural reason.** §3.1 asks for the minimal contiguous
substring stating the **complete** obligation; *"will be paid against submission…"* alone does not
say **what** is paid and would put `object_raw_text` outside the span, which is §8.3.1's option 3,
marked *"`NESTED_FIELD_NOT_IN_SPAN` — unreachable by the pipeline"*. The span therefore runs from
the shared subject, `[420:570]`, and unavoidably contains verb 1 — **not an inconsistency with verb
1's own exclusion**, since `C14-02`'s span `[12:253]` already contains a `NOT_OBLIGATION_BEARING`
connective in this same segment. Tagged `shared_subject_split`, **with one difference recorded
rather than conflated**: for `C14-02` the preceding clause is a sibling **item**, here it is a
**non-obligation**, so the spans are not nested against another item and §4.1 cannot collide.

**v0.58 change: TWO FREEZE-PASS QUEUE ENTRIES RULED TOGETHER — §10.1 F12 (accept-set scope) and
§10.1 F5 (breadth audit). NO ITEM IS ADDED, RESTAMPED OR RE-AUTHORED; NO CASSETTE IS STALED; NO
MEMBER IS REMOVED; NO PUBLISHED FIGURE MOVES — in-force criterion 2 stays `3/9 = 33.3%`,
all-items `5/15`, `K` `14/32`, confirmed by a real `run_scoring.run()` before and after rather
than by hand.** The set stands at **36**. They are ruled in one pass because they are one
question seen twice: F12 fixes what *counts* as a legitimate accept-set member, and F5 decides
how many members to *add* — so F12 constrains F5, and on one item they collide outright.

**(1) F12 — §3.6.1 EXTENDS to the whole `action_accept_set` (§3.6.2), retroactive,
widening-only.** Clause 2 tests `prediction ∈ action_accept_set`, so the co-variance argument
that makes §3.6.1 a *correction* rather than a convention runs through **membership**; a screen
sweeping only the slot was measuring a narrower thing than its own justification. **Exposure is
three items, not one** — the row's "exactly ONE" filled the slot × accept-set-verb cell
(`C04-04`, which reproduces exactly) and the member × accept-set-verb cell had never been
measured: `C04-01`'s `royalty_payment` and `C14-01`'s `payment_deduction` both restate `PAY`.
**Cost is ZERO, measured: 35 of 36 items already satisfy the extended rule.** Members are
**never** removed — the `C04-03`/`product_delivery` reason stands untouched, since narrowing
with predictions visible can only manufacture failures.

**(2) A FOURTH nominalisation miss by the §3.6.1 screen, recorded as a miss rather than folded
into the ruling it produced: `C22-01`'s slot `notice` restates its own `action = NOTIFY`,**
inside the **v0.44 screen's own declared scope**, and §3.6.1's v0.48 re-run names only `C02-01`
and `C14-01` as remaining slot-level hits. **`notify → notice` is SUPPLETIVE — a different
family from the three `y`/`e`-boundary misses (`deliver→delivery`, `indemnify→indemnification`,
`comply→compliance`), so no stemmer of any kind reaches it** and "stem more carefully" would not
have caught it. This ruling's own screen is hand-authored and gated on 12 known answers,
including all three prior misses, before any count was read off it (Standing Principle 7).

**(3) `C22-01` is ADJUDICATED EXPLICITLY under carve-out 1 rather than left an implicit pass**
(§3.6.2). It **clears**: the span names the thing *"any **notice** … will give the **notice** in
writing"*, so `notice` is the document's own word for the object, exactly as `retained
repository samples` and `withholding taxes` are. **It is stated as the hardest instance carve-out
1 has faced**, harder than either precedent on two axes: the precedents put the restating token
on a **modifier** over a distinct head, leaving a clean head-only label available (`tax`,
`sample`), while `notice` is a **1-token label whose entire content is the action nominal**; and
it is the **only item in the set with no member free of restated material**.

**(4) The cognate-object residue is ACCEPTED AS IRREDUCIBLE, not designed around.** For
`NOTIFY`/notice, `GRANT`/grant, `REPORT`/report, clauses 2 and 5 co-vary because the object of
the duty simply **is** the action's nominal and no faithful alternative label exists; forcing a
non-cognate label would buy instrument independence with an unfaithful annotation. **§3.6.1
bounds the co-variance defect; it does not eliminate it**, and §3.6.2 now says so rather than
letting a clean screen be read as clean independence.

**(5) F5 — NO SYSTEMATIC RETROACTIVE BREADTH PASS. F1's three items only, plus a forward
head-only rule for batch 4 onward (§3.6).** The audit's scope is **reduced**, not expanded.
Measured, the six clause-5-failing items decompose into three mechanisms: three head-only-depth
items, F1's two, and **one genuine model error** — `C17-01`'s `efforts`, which no defensible
head-noun reading of its span supports and which must **not** be widened. **AGAINST INTEREST:
the largest structural gap is worth ZERO on the in-force criterion today.** Head-only member
coverage is **13/36 (36%)** against the model emitting head-only **28%** of the time — so the
gap is real and §3.6/Ruling 3's anchor survives the four new items — but `C04-03` and `E01-01`
carry `known_gaps` and sit outside §9.1's in-force denominator, and `C02-01` already passes
clause 5 on runs 2–3. Retro-widening those three moves nothing while being authored with the
failure list visible, so it is **refused, not deferred**.

**(6) F1's VALUE IS NOW MEASURED BY A REAL RUN — `3/9 = 33.3%` → `5/9 = 55.6%`** — applied to a
scratch copy of the goldens, scored against the real cassettes and a real database, with the
repo untouched. **Movers are `C02-01`** (`obligor` its **only** failing clause; the model emits
*"Antares or its Subcontractor"* on every aligned run, which does not resolve in the committed
`C02` registry and so takes `_party_matches`' unresolved branch where §3.5.1's
`obligor_accept_set` is read) **and `C02-03`** (`object_class` its **only** failing clause, with
the repair loop rewriting the off-taxonomy `INVOICE` → `PROVIDE` so clause 5 is genuinely
reached rather than the candidate being rejected first). **`C11-01` is worth ZERO, and that is
stated first rather than buried: the item this project has cited most often as breadth's
motivating case fails `conditions` and `obligee` independently**, so its widening removes one of
three failing clauses and changes no verdict.

**(7) SEQUENCING IS NOW BINDING RATHER THAN ADVISORY.** At a measured **+2 on a 9-item
denominator**, §3.6's monotone-widening hazard is live at full strength: a delta that large
straddling two published baselines would make pipeline improvement and a loosened bar
indistinguishable. **F1 lands as ONE ATOMIC freeze-pass event**, never split across baselines,
and its post-widening figure is re-confirmed by a real `run_scoring.run()` at the moment it
lands. **F1's EXECUTION REMAINS QUEUED — this ruling authorises and sizes it, and does not
perform it.**

**(8a) A DRAFTING OVERCLAIM IN THIS SAME RULING, CAUGHT BY ITS OWN TEST AND CORRECTED BEFORE IT
LANDED.** The first draft of §3.6's bound 3 said a head-only member requirement *is* auditable
after authoring because "1-token-ness is mechanical and span-presence is mechanical." **`C04-03`
falsifies it**: its set carries `goods`, which is 1 token and genuinely present in the span
(*"the shipped goods"*), so it passes the mechanical check — while the object phrase is *"Each
quantity of Miltenyi Product(s)"*, the head noun is `product`, and the model emits exactly
`product`. The mechanical check would have marked the item compliant and changed nothing about
its failure. **The rule is now stated as PARTLY auditable, with the residual "which noun is the
head" judgment named as genuinely unsolved** — §9.4's blocker reaching the breadth item too, in
a weaker form than it reaches F6. Recorded because of how it was found: a regression test
asserting `C04-03` had no head-only member **failed**, and the assertion rather than the data
was wrong.

**(8) The forward head-only rule carries its collision NAMED IN ADVANCE**, rather than
discovered the way F3's conflict was: a head-only member and §3.6.2's cognate-object residue
collide on precisely the cognate items, since `C22-01`'s only available head-only label **is**
its action nominal. §3.6's rule 2 therefore exempts that case explicitly. It also records why it
is writable while F6 is not: §9.4's missing-anchor blocker defeats a *depth convention on the
slot*, but 1-token-ness and span-presence are both mechanically checkable, so a head-only
**member** requirement is auditable across the locked set — with the residual *"which noun is
the head"* judgment stated as unsolved rather than claimed away.

**v0.59 change: §10.1 F9 RULED — §8's tag vocabulary gains a `kind` axis (§8.10), and F10's five
formerly-`UNCLASSIFIED` tags are resolved by it. NO ITEM IS ADDED, RESTAMPED OR RE-AUTHORED; NO
CASSETTE IS STALED; NO ANNOTATION RULE CHANGES. THE IN-FORCE FIGURE MOVES, AND DOWNWARD: criterion
2 goes `3/9 = 33.3%` → `3/10 = 30.0%`, measured by a real `run_scoring.run()` before and after
rather than hand-computed.** The set stands at **36**. All-items is untouched at `5/15` and `K` at
`14/32`.

**(1) THE FINDING THAT MADE THE RULING NARROW: direction was never the first axis, and a `kind`
filter had already been operating unnamed.** `report.py`'s `GAP_DIRECTION` classified by the
direction of the IR's departure from the contract, and the five tags it classified are **exactly**
the five where IR v1 has no form for what the document says. The five that resisted classification
are exactly the five where **the IR is not the thing at fault**. So F10's five tags were never
five missing decisions — they were one wrong question asked five times. `kind` is the first axis;
`direction` is a sub-axis of `REPRESENTATIONAL` alone.

**(2) THE LINE BETWEEN THE FIRST TWO KINDS IS NOT INVENTED HERE — it is §8.6.1's own principle
promoted into the vocabulary:** *"`temporal: null` marks what the IR cannot REPRESENT, never what
the classifier cannot REACH."* §8.10's `REPRESENTATIONAL` / `REACHABILITY` split is that sentence,
given a name and applied to tags rather than to one field. Recorded because it is the ruling's main
claim to not being a fresh taxonomy imposed on settled rules: four of the five kinds are quoted out
of the sections that already define the tags (§8.6.1, §8.7's *"not a v1 compiler gap"*, §8.3.1
v0.31's *"spans are nested"*, §8.1), not authored for F9.

**(3) THE DENOMINATOR IS KIND-SCOPED AND NOT UNIFORMLY SO (§9.1, amended).** `REPRESENTATIONAL`
excludes on **ground 2** (the item is a knowing unfaithfulness). `REACHABILITY` excludes on
**neither** ground — gold is faithful — but on a third, stated separately rather than smuggled into
ground 2: it is a **structurally guaranteed failure**, rejected at compile on every run, so
admitting it would seat unwinnable items in the headline denominator and corrupt what the figure
means. `CORPUS_DEFECT` and `ANNOTATION_CONVENTION` **enter**, because §9.1 ground 1's own text —
*"items IR v1 can represent faithfully"* — describes them exactly, and ground 2 does not bite when
gold is faithful.

**(4) `WITHHELD_VALUE` IS ITS OWN FIFTH KIND AND IS HELD EXCLUDED, and the asymmetry is
principled rather than a hedge.** It is not representational (no IR change helps) and not a corpus
defect (nothing is wrong with the text — the value is absent from the world the contract
describes). Its **direction** is genuinely contested: gold asserts `null` for a field the contract
does populate, which reads as INCOMPLETENESS, yet the loss is not the IR's. Membership cannot be
settled on ground 2 while ground 2's own input is open, so the status quo stands and the direction
question is queued as **F18**. Had it been admitted the figure would read `3/11 = 27.3%` — measured,
not projected.

> **RULED v0.60 — §8.10.1. The paragraph above is a dated record from here on.** Its exclusion
> **stands** and the figure does not move (`3/10 = 30.0%`), but two of its claims do not survive
> checking. *"The value is absent from the world the contract describes"* is wrong about what the
> gap is: the redaction removes the **value** and leaves the **construction**, and the pipeline
> reads the construction — measured, `E03-005` quotes the redacted timing phrase on 3 of 3 runs and
> the repaired narrowing classifies as `BEFORE "the ** of each Calendar Quarter"`. And the
> direction is **not** contested once §5's predicate is read rather than the item: it is
> `INCOMPLETENESS`, because §8.1's own recoverability channel (`missing_fields`,
> `redacted_phrase`) is invisible to the predicate that certifies `FULLY_CORRECT`. Left as written
> per this document's corrections-are-new-text discipline.

**(5) AN UNRULED TAG EXCLUDES, LOUDLY.** `UNCLASSIFIED` is in the excluding set, so a tag added
without a §8.10 kind ruling can never drift into this phase's headline denominator; it fails a test
named for that, and G6 names it in the report. The `UNCLASSIFIED` bucket survives the ruling with
its meaning **changed**: it now means *"this tag's KIND was never ruled on"*, which is the decision
a new tag must force. `direction_of()` returns `None` for a ruled non-representational tag and
`UNCLASSIFIED` for an unruled one — **two different answers that must not collapse**, or a
genuinely undecided tag would hide among the deliberately direction-free ones.

**(6) MEASURED COST, AND WHICH ITEMS MOVE.** Whole set, the denominator goes **17/36 → 20/36**;
the three movers are `C04-01` and `C04-03` (`corpus_artifact_in_span`) and `C14-06`
(`shared_subject_split`). Of those only `C04-03` is cassette-scoreable today, which is why the
scored figure moves by one rather than three — the other two land at the freeze pass. **`C14-02`
correctly does NOT move**: it carries `mutual_obligation` alongside `shared_subject_split`, and
membership is by kind but exclusion is by **any** excluding tag, unchanged from §9's v0.22
rule. **The numerator does not move at all**, so the ruling can only lower the figure — the safe
direction for §3.6's monotone-widening hazard, and the opposite of F1's `+2`.

**(7) AGAINST INTEREST, AND IT IS THE PART THAT WAS NOT ASKED FOR: the kind axis RE-OPENS a
disagreement the legacy scope had collapsed to zero, and that is filed rather than buried.**
`gap_agreement`'s `d_gold`/`d_int`/`d_uni` are still computed on the legacy `len(known_gaps) == 0`
scope. Recomputed kind-aware they move — all-pairs band `(16,17)` → `(17,19)`, conforming
`(15,15)` → `(16,17)` — so **the conforming band stops being a point**. v0.48's own test docstring
called that point *"the substantive result… the two annotators no longer disagree at all about
which items are scoreable"*; under the kind axis they disagree again, because agreeing that an item
is tagged is not the same as agreeing on what KIND of thing the tag is. That bears directly on
CLAUDE.md's highest-priority REDESIGN item. **It is NOT taken here** — it moves a published,
dated band, which is its own decision — and is filed as **F17 with the numbers already measured**,
so the future entry is not hand-wavy. Until it lands, `render()` compares the coherence check
against the **legacy** denominator explicitly and prints a line saying the band and the criterion
are not the same scope, rather than printing them adjacent and letting a reader assume they are.

**v0.60 change: §10.1 F18 RULED — `WITHHELD_VALUE`'s direction is `INCOMPLETENESS` and the kind
stays EXCLUDED from §9.1's in-force denominator (§8.10.1). NO ITEM IS ADDED, RESTAMPED OR
RE-AUTHORED; NO CASSETTE IS STALED; NO ANNOTATION RULE CHANGES; AND — unlike v0.59 — NO PUBLISHED
FIGURE MOVES: in-force criterion 2 stays `3/10 = 30.0%`, all-items `5/15`, `K` `14/32`, confirmed
by a real `run_scoring.run()` before and after rather than hand-computed.** The set stands at
**36**. What changes is that the kind is excluded **by ruling** rather than **held** pending one,
and `DENOMINATOR_EXCLUDING_KINDS` is unchanged in content.

**(1) THE FILED PREMISE IS FALSIFIED BY MEASUREMENT, AND THAT IS WHAT DECIDES IT.** F18 asked
whether gold's `null` *"faithfully records that the value is genuinely absent from any party's
knowledge."* The redaction removes the **value**; it leaves the **construction** standing, and the
pipeline reads the construction. On `E03-005`, **3 of 3** runs, the model quotes
`"At least ** before the ** of each Calendar Quarter during the Term of this Supply Agreement"`
into `temporal_raw`; `_classify_temporal` returns `None`, repair fires, and the narrowing
`"before the ** of each Calendar Quarter"` **classifies** as `BEFORE "the ** of each Calendar
Quarter"` — verified against the production classifier, not read off the repair text. So gold's
`null` does not record an absent constraint; it **discards a stated one**.

**(2) GROUND 2 BITES BECAUSE §5 READS THE PREDICATE, NOT THE ITEM.** §8.1 already concedes the
hazard — *"that conflates 'the contract states no deadline' with 'a deadline exists and was
withheld from the filing'"* — and answers it with `missing_fields` + `redacted_phrase`, *"the
channel that keeps the withheld-versus-absent distinction recoverable."* §5 excludes
`missing_fields` from the predicate and `redacted_phrase` is non-scored, so **that channel is
invisible at the point of certification** and the bare `null` is what a `FULLY_CORRECT` verdict
would certify. **Recoverability from the ITEM is not recoverability from the PREDICATE.**

**(3) A SECOND, WEAKER GROUND, RECORDED SEPARATELY BECAUSE THE TWO FAIL DIFFERENTLY.** The item is
not winnable in practice — `E03-01` scores `PARTIAL` on `failed=['temporal', 'underspecified']`,
with clause 8 purely downstream of the unresolvable trigger, one root cause for both. **Stated
precisely rather than overclaimed: 3-of-3 measured model behaviour, NOT `REACHABILITY`'s
grammatical guarantee.** Ground 2 alone is sufficient.

**(4) AGAINST INTEREST, AND IT IS THE SHARPEST THING THE RULING FOUND: on this item the model's IR
is MORE faithful to the document than gold's is.** It recovers the real structure (`before
<trigger>`) and loses only the magnitude, which is genuinely unknowable from the filing; gold
discards the constraint entirely. **That is an argument for revisiting §8.1's `null` rule — not an
argument for admitting the item to the headline denominator**, which is what F18 asked, and the two
are deliberately not run together.

**(5) THE KIND IS NOT COLLAPSED INTO `REPRESENTATIONAL`, and the direction axis is restated on the
test that actually does the work.** §8.10's separating ground is untouched: **no IR change helps** —
v1 *has* the form, the classifier produced it. So two of five kinds carry a direction, which is
coherent under **direction is assignable wherever GOLD DEPARTS FROM THE DOCUMENT**. v0.59's
*"direction only for `REPRESENTATIONAL`"* was a **proxy** for that test — correct on the tags then
live, wrong in general — and is now stated as the test itself
(`gap_kinds.DIRECTION_BEARING_KINDS`).

**(6) A CONSEQUENCE FOUND BY EXECUTION, AND A FALSE JUSTIFICATION CAUGHT BEFORE IT SHIPPED.** Once
`redacted_value` carries a direction, G6's `WITHHELD_VALUE` bucket becomes **unreachable** — for
any direction-bearing kind `direction_of()` returns a direction or `UNCLASSIFIED` and never `None`,
so the `else kind_of(tag)` branch cannot fire. **The first draft of this ruling kept the bucket with
a written justification that was simply false** (that a future unruled withheld-value tag would land
in it; it routes to `UNCLASSIFIED`). Caught by checking the claim against the real functions rather
than by re-reading the code — Standing Principle 7's discipline applied to a piece of prose. The
bucket is removed, a test pins the unreachability, and the routing is the correct one.

**(7) ONE NEW QUEUE ENTRY OPENED RATHER THAN FOLDED IN — F19.** `E03-01`'s own notes record that its
temporal *"would fail even unredacted"* as an `EVERY` ∘ `RELATIVE_TO_TRIGGER` composition IR v1
cannot represent, which would mean the item carries an **untagged `REPRESENTATIONAL` gap masked by
its redaction tag**. It is exclusion-neutral today and **unverified**, and ruling a KIND on a sample
of one is the error §22.1 refused — so it is filed with its evidence, not folded into this ruling.

## 1. What a gold item is

**One gold item = one obligation, as a human annotator reads it, located in one segment
of one document.**

An item is *not* a sentence and *not* a candidate. One sentence may yield two items
(§4.3); one item never spans two segments.

Each item records:

| Field | Source | Notes |
| :--- | :--- | :--- |
| `item_id` | assigned | `C03-07` = document C03, 7th item |
| `doc_id` | manifest | from `corpus_manifest.json` |
| `segment_text` | verbatim | the exact segment the pipeline will be given |
| `span_char_start` / `span_char_end` | computed | offsets into `segment_text` |
| `span_text` | derived | MUST equal `segment_text[start:end]`, byte-for-byte |
| `modality` | annotated | `MUST` \| `MUST_NOT` \| `SHOULD` \| `MAY` |
| `action` | annotated | + `action_accept_set` (§3.4) |
| `obligor` | annotated | alias as it appears, or `ABSENT` (§3.5) |
| `obligee` | annotated | alias as it appears, or `ABSENT` (§3.5) |
| `object_class` | annotated | + `object_class_accept_set` (§3.6) |
| `temporal` | annotated | one of five forms, or `null` (§3.7) |
| `conditions` | annotated | ordered list of verbatim strings (§3.8) |
| `conditions_accept_set` | annotated | **optional**, parallel list-of-lists indexed to `conditions`; equivalent verbatim phrasings for a belt-and-suspenders redundant restatement (§3.8.3). Empty/absent for almost every item |
| `underspecified` | annotated | bool (§3.9) |
| `missing_fields` | annotated | reported, **excluded from the scoring predicate** |
| `vague_temporal_phrase` | annotated | literal phrase or `null`; **not scored** (§15) |
| `obligor_accept_set` | annotated | co-obligors for a joint duty (§3.5.1) |
| `redacted_phrase` | annotated | literal redacted phrase or `null`; **not scored** (§8.1) |
| `known_gaps` | annotated | **list** of the named gaps this item exercises; `[]` when none (§8, §11). Was a single string through v0.21 — see the v0.22 note |
| `annotator_confidence` | annotated | `CONFIDENT` \| `AMBIGUOUS` \| `UNCERTAIN` (§14) |
| `annotated_at` | stamped | ISO-8601 timestamp; feeds per-item pace measurement |
| `rules_cited` | annotated | **required** — the § numbers invoked (§14.5) |
| `guideline_version` | stamped | e.g. `v0.6` |
| `annotator_notes` | free text | required whenever a rule was close to the line |

---

## 2. Choosing segments

A **segment** is the unit handed to `run_pipeline()`. For the gold set, segments are cut
by hand from the source document, not by the Phase 3 segmenter — this measures the
compiler, not the segmenter.

**A segment is eligible if all of the following hold:**

- 200–2,000 characters. (`MAX_SEGMENT_CHARS` is 20,000; this is far tighter on purpose.)
- Contains 1–3 obligation-bearing clauses.
- Is self-contained: the obligation's content is readable without following a
  cross-reference out of the segment.
- Comes from born-digital text. No scanned/OCR'd filings — that would confound
  extraction quality with OCR quality.

### 2.6 Self-containment is checked at sentence granularity, not segment granularity (v0.41 — REVIEWER-RULED)

**An orphan list fragment with no self-sufficient content of its own is excluded** — that
precedent (`C04-024`, `C22-025`: a list item opening mid-enumeration, e.g. *"(2) Reverse
engineer..."*, with no subject or modal of its own and a governing stem outside the segment)
was never written into this document as a rule, only established by exclusion-log citation,
and stays exactly that narrow.

**Confirming case, and the boundary this section actually draws** — `C13-017`: an
orphan enumeration `(a)`–`(j)` (bare noun phrases — *"manufacturing, storage, and distribution
of MOXATAG..."* — with no subject/modal of their own, the identical shape as `C04-024`) that
nonetheless **wraps two fully self-contained sentences** embedded inside item (h)'s text
(*"In such a situation, DD will make available to MBRK, upon request, all of DD's pertinent
records on MOXATAG."*; *"Any and all reasonable and documented costs...shall be reimbursed by
MBRK, except to the extent..."*). Neither embedded sentence needs anything from `(a)`–`(g)` or
`(i)`/`(j)` to be understood — *"such a situation"* resolves entirely from item (h)'s own label
and the second sentence's self-referential *"such recall or market withdrawal"*, both present
in the same segment.

**Rule.** §2's *"is self-contained"* eligibility test (and, by the same logic, whether a clause
is obligation-bearing at all) is checked **per sentence, not per segment**. A segment
containing an orphan list fragment is not disqualified wholesale merely because *some* of its
content has no subject/modal of its own or depends on something outside itself — it is
disqualified (whole, or in part) only where the **specific sentence being evaluated** fails the
test. Where a segment contains both orphan fragments and self-contained sentences, annotate the
self-contained ones normally and treat the orphan fragments as non-obligation content within an
otherwise-good segment — do not exclude the whole segment, and do not force the orphan
fragments into items they cannot support. This is the identical principle `C06-016`'s own
eligibility check already applied (a segment is not disqualified by an incidental list marker
that carries its own subject and modal) — reached here from the opposite direction: instead of
one self-contained sentence happening to carry a marker, several non-self-contained fragments
happen to surround self-contained sentences.

**Distinguish from `C04-024`/`C22-025` precisely.** Those exclusions hold because the *entire*
segment was one dependent fragment with nothing self-sufficient anywhere in it. This section
does not reopen or soften that precedent — a segment that is *only* orphan fragments is still
excluded whole, exactly as before. What changes is that "the segment contains an orphan
fragment" is no longer read as sufficient by itself to exclude the whole segment when
self-contained content also exists alongside it.

**Expected to recur.** Enumerated lists wrapping a genuine sentence mid-item (typically to
carve out an exception, a notice mechanism, or a payment term specific to that one list entry)
are common commercial drafting, the same "expected to recur, decided by citation" posture
`§2.5`, `§3.2.1`, `§4.3.2`, and `§3.8.1`'s marker-equivalence note all took at their own
precedent-setting instances. No corpus-wide frequency has been measured.

**A segment is excluded if any of the following hold:**

| Exclusion | Reason |
| :--- | :--- |
| Definitions, recitals, signature blocks, pure tables | No obligation-bearing sentences |
| 4+ chained obligations in one sentence | IoU alignment degrades; one failure contaminates the segment |
| Cross-reference-dependent — **the test is scored-field dependence, not presence (v0.28)** | Excluded when **a scored field's value (§5's eight clauses) cannot be determined without resolving the reference** — *"shall be given in writing in the manner set forth in Section 12.3"* leaves the action's manner unknowable. **Mere presence does not exclude**: a cross-reference inside text quoted *verbatim* — in `span_text`, in a `conditions` entry, or in a carve-out dropped under §3.8.1 branch 3 — requires no resolution and is annotatable. *Checked against all six existing cross-reference exclusions (`C04-018`, `C04-118`, `E03-005`, `C05-043`, `C11-079`, `C15-046`): every one is a genuine dependence case and survives this test unchanged, so this writes down existing practice rather than altering it.* |
| Contains only a party's *right* with no correlative duty | Not an obligation under IR v1's four modalities |

Excluded segments are recorded with their exclusion reason. They are **not** silently
skipped — the exclusion log is part of the deliverable.

### 2.6.1 The 1-3 band's over-count rate — MEASURED (v0.41), a third instance answered with corpus-wide evidence rather than deferred again

**A second failure mode for the 1-3 band, distinct from the "4+ chained obligations in one
sentence" row above.** Three batch 3 standard-queue segments have now exceeded the band
without being chained-in-one-sentence at all: `C17-077` (a services-schedule table flattened
into prose, 7+ clauses across separate bullets), `C14-139` (one coherent, well-formed
multi-sentence subcontracting provision resolving to 6 clauses), and `C14-028` (a components-
supply provision resolving to 5-7 clauses). `enumerate_pool()` only filters on length and modal
presence (§2.1), so nothing upstream catches this; all three were caught at the annotation
stage, mechanically. The first two instances were deliberately left unresolved, on the ground
that two data points don't justify a design decision. **A third instance arrived, and this
time the right response is to measure rather than defer a third time.**

**Measured, not guessed: how common is this across the whole pool, and is it document-
concentrated?** A proxy count — sentences per pool segment matching `_MODAL_RE` (the identical
regex `enumerate_pool()` already uses to decide modal presence), computed via
`corpus.split_sentences()` + `corpus.build_pool()` directly, no reimplementation — run
against all 1,547 pool segments:

| modal-bearing sentences per segment | count | % of pool |
| --: | --: | --: |
| 1 | 782 | 50.5% |
| 2 | 376 | 24.3% |
| 3 | 194 | 12.5% |
| **4+** | **195** | **12.6%** |

**The corpus-wide baseline is 12.6%, not a rare edge case** — roughly one pool segment in eight
carries this shape, hard and standard strata alike (hard 51/408 = 12.5%, standard 144/1139 =
12.6% — stratum is not a driver). This is a **proxy**, not an exact clause count: a
modal-bearing sentence can still fail to be a genuine obligation-bearing clause (a copular
`"shall be deemed"` sentence carries a modal but isn't obligation-bearing, e.g. `E08-046`
today), so the true over-band rate by §2's own clause definition is not identical to 12.6% —
but the proxy is applied identically pool-wide, so its *relative* signal (which documents run
hot) is trustworthy even where its *absolute* number is approximate.

**It is real, and it is document-concentrated, which is the more load-bearing finding.**
Per-document rate ranges from 0% (`C07`, `C10`, `C18`, `C21`) to 25%+ on small-`n` documents,
with `C14` — the document behind two of this batch's three real instances — at **28/153 =
18.3%**, meaningfully above the corpus mean on a substantial sample, not a small-`n` fluke.
`C04` (16.0%, `n=181`) is the other clearly-elevated large document. Batch 3's standard queue
drew `C14` **three times** (`C14-003`, `C14-139`, `C14-028`) out of **twelve** candidates so
far (25.0%) — disproportionate to `C14`'s **actual 9.9%** share of the pool by segment count
(153/1,547; corrected here — an earlier draft of this section asserted "~1.4%" without
verifying it, itself a small instance of the exact failure mode Standing Principle 7 exists to
catch), and two of those three draws are exactly the two `C14` over-band exclusions. **This is sufficient
to explain the batch's elevated exclusion run as sampling from a genuinely denser-than-average
document, not as a segmentation defect or a mis-set band**: `corpus.split_sentences()` and
`reconstruct_paragraphs()` are cutting real sentence boundaries correctly here (`C14-139` and
`C14-028` are both coherent, well-formed prose, not fragments), so there is no evidence the
segmenter itself is doing anything wrong.

**Answering the three options §19.5-style, with the evidence rather than by default:**

1. **Segmenter tuning** — not supported. Nothing in `C14-139`/`C14-028` shows a cutting defect;
   both are single, well-formed provisions that are simply dense on their own terms.
2. **Narrowing the 200-2,000 char band** — not supported by this evidence either, and would
   cut against §2's own char-band rationale (`MAX_SEGMENT_CHARS` is 20,000; 200-2,000 is
   already "far tighter on purpose"). A narrower band trades this failure mode for more
   truncated/non-self-contained segments, not obviously a better trade.
3. **The 1-3 band is intentionally conservative and a ~12-18% mechanical exclusion rate on
   this specific failure mode is the expected, accepted cost of it** — **supported by this
   measurement** and the one this document adopts. §2's own stated reason for the 1-3 band —
   "IoU alignment degrades; one failure contaminates the segment" — is a real scoring-mechanism
   concern, not an arbitrary number, and 12.6% pool-wide (higher in `C04`/`C14` specifically) is
   the band correctly doing its job on real, measured density variation across the corpus, not
   a defect to fix.

**Consequence for future batches, stated so it doesn't need re-deriving:** documents `C04` and
`C14` should be expected to produce a meaningfully higher over-band exclusion rate than the
corpus average when drawn into a batch — this is a property of those documents' drafting
density, confirmed by measurement, not noise. A batch drawing heavily from either should not
trigger a fresh investigation into segmentation on that basis alone; this section is the
citation. **Not resolved here: whether the exclusion log's high rate for *this specific batch*
should itself be reported as a caveat on batch 3's own representativeness** — that is a
reporting-layer question (§9/§19-shaped), not a segmentation or band question, and is left for
whoever writes the harness's summary report.

### 2.1 Segment selection is drawn, not chosen

The drafter does **not** pick which passages become gold items. Discretion at this step is
the largest and least visible bias risk in the whole build (§13).

1. The drafter **mechanically enumerates** every segment meeting the formal criteria
   above — length band, modal presence. No judgment, just the filter.
2. Segments are auto-assigned to strata.
3. **The reviewer holds the seed and draws** which enumerated segments become items.
4. Every segment rejected as ineligible is logged **with its verbatim text and the rule
   invoked**, and a random sample of rejections goes into the reviewer's batch packet —
   so an exclusion that was really a difficulty dodge is visible.

### 2.7 Complete segment disposition (v0.50 — REVIEWER-RULED)

**§2.1 step 4's bias safeguard is segment-level and has never reached inside a kept
segment.** §2.6 moved the self-containment test to sentence granularity at v0.41 and did not
move the logging requirement with it; §4.4 defines the `NOT_ANNOTATABLE` label and §21 R6
defines its file format, but nothing obliged an annotator to record a sentence-level
non-annotation inside a segment that was kept. The consequence is structural, not incidental:
**the reviewer's rejection sample can only sample logged rejections**, so seven un-recorded
omissions across six segments were never eligible to be reviewed, while every gold item on
those same six segments is `APPROVED` or `RULED_BY_REVIEWER`. Approval of an item is not
approval of a non-item. Measured in
`evals/goldens/holdout/SPLITTING_EXCLUSION_INVESTIGATION.md` §3.

**Rule.** For every segment admitted to the gold set, the drafter records a disposition for
**every sentence in the segment**, not only those that become items. A segment's annotation is
**incomplete** — returned in review on the same standing as a missing field (§14.5) — until its
dispositions account for all of its sentences.

**The unit is the sentence, not the modal-bearing sentence, and this is load-bearing rather
than pedantic.** A rights-reservation, a copular status clause and an acknowledgment carry no
modal verb at all. `C04-117`'s *"Miltenyi, acting reasonably, **reserves the right to defer**
the inclusion of additional Miltenyi Products in Exhibit B hereto until the Parties have
reached agreement on this matter"* — the §2.5 case, and one of the nine clauses that motivated
this section — matches none of `shall|must|will|may|should`. **Any modal-keyed trigger silently
drops exactly the class §2.5 exists for**, which is Standing Principle 7's shape reached inside
a rule rather than inside a script.

**A disposition minimally contains, and deliberately nothing more:**

1. `span_char_start` / `span_char_end` / `span_text` — verbatim, per §2.1 step 4's own
   "with its verbatim text" requirement and because the harness needs offsets;
2. `disposition` — one of `ANNOTATED` (carrying `item_id`), `NOT_OBLIGATION_BEARING`,
   `NOT_ANNOTATABLE` (§4.4), `EXCLUDED` (carrying `exclusion_log_id`);
3. `rule` — the § actually invoked (§14.5);
4. one sentence of reason.

**A disposition is explicitly NOT a shadow gold item.** No `action`, no `object_class`, no
accept-set, no `temporal`, no `underspecified`, no field-level adjudication. It answers *"why
is this not an item, and under which rule"* — never *"what would it be if it were."* **This is
the whole of the cost control**, and it is the specific point on which this section departs
from the cost the investigation's §8 estimated: that estimate assumed a disposition would need
*"the same per-item adjudication a gold item gets,"* and it does not.

**Bulk disposition is permitted for a named class.** Section headings, orphan list fragments
(§2.6), and corpus artifacts (§8.7) may be disposed as a single entry citing one rule and
enumerating the spans it covers. Measured over the 22 drawn segments: 13 of the 18 non-modal
sentences fall into exactly such classes.

**Segment-level reconciliation — REVIEWER-RULED as a HARD REVIEW FAILURE.** Each segment file
states `sentences_total`, `obligation_bearing_clauses`, and `items_annotated`, and asserts they
reconcile. A segment whose obligation-bearing clause count exceeds its item count by more than
its dispositions explain is **returned in review**, not merely noted. This is the mechanical
half of the section and the reason it was ruled the load-bearing one: it would have surfaced
`C11-094` (3 obligation-bearing clauses, 1 annotated) and `C17-021` (3, 1) **at annotation
time, with no judgment involved**.

**Note precisely what the two named segments are and are not.** *Neither breaches §2's 1-3
band* — both sit exactly at its ceiling at 3 clauses and were correctly eligible. What was lost
is not an eligibility decision but its arithmetic: the clause count is already performed
implicitly on every segment in order to admit it, and was then discarded. Do not cite either as
a band violation.

**A classification is not a disposition.** `C17-02`'s `annotator_notes` name that segment's
third sentence as *"a section 8.4 mutual case"* and stop. Under this section that entry is
incomplete: it states what the clause **is** and never states that it was not annotated, or
under which rule.

**A sixth value, added at v0.52 because Decision 3's ruling created a state the original five
could not express: `PENDING_ANNOTATION`.** An escalated `AMBIGUOUS` span whose eligibility a
reviewer has since **ruled in favour of** is no longer ambiguous — but it is not `ANNOTATED`
either, because no item exists yet and §2.7 forbids a disposition from carrying field-level
adjudication that would amount to a shadow item. Leaving it `AMBIGUOUS` would assert an open
question that has been closed; promoting it to `ANNOTATED` would assert an `item_id` that does
not exist. `PENDING_ANNOTATION` carries the ruling, its date and the § invoked, and **fails
segment reconciliation exactly as a missing item does** — it is a transient state that a
drafting session clears by producing the item, never a resting place. It is deliberately kept
**out** of the `not_annotatable` array, on the identical ground `AMBIGUOUS` is: including a span
the reviewer has ruled *annotatable* in the array of non-items would resolve it silently in the
opposite direction, and `run_scoring.load_not_annotatable()` reads that array.

> **v0.53 — the value's "transient, never a resting place" claim is now DEMONSTRATED rather than
> merely asserted, and there are currently ZERO `PENDING_ANNOTATION` spans in the set.** Both
> instances the value was created for were cleared by drafting sessions one version later:
> `C11-094` #3 → `C11-02`, `C04-117` #1 → `C04-06`. Each moved to `ANNOTATED` with its `item_id`
> attached, and the reconciliation behaviour held as specified — `C04-117` reconciles fully at
> **3 of 3** and moves to `RECONCILED`, while `C11-094` **stays `ESCALATED`** on its untouched
> `AMBIGUOUS` span #2, correctly refusing to report a segment as reconciled when a real open
> question remains in it.

**Genuinely two-way dispositions are flagged `AMBIGUOUS` and escalated (§14.3/§14.4), never
disposed silently.** Three of the nine clauses that motivated this section were marked exactly
that way by the second annotator with both readings written out. The safeguard is worth nothing
if a hard call can be closed with a one-line dismissal.

**Reviewer sample.** §2.1 step 4's random rejection sample **extends to sentence-level
dispositions**. This is the entire purpose of the section, and without it the rest is
bookkeeping.

**Data location — additive to an already-decided shape, with no code change.**
`goldens/batchNN/segments/<segment_id>.json`, the file §21 R6 already specified and
`run_scoring.load_not_annotatable()` already reads (`align.py` consumes it and defaults to
empty). **No item is restamped and no cassette is staled**: `Cassette.verify()` compares the
*items'* `guideline_version` stamp, and this file carries none. Unlike the other open decisions
in the same investigation, §2.7 does **not** engage §22's conforming blocker.

**Measured cost, so this is adopted on evidence rather than on principle.** Across the 22 drawn
segments, undisposed sentences per segment distribute
`[0×11, 1×5, 2×4, 4×2]` — **zero extra work on half of them**. Conditioned on density: 1
modal-bearing sentence → **0.00** undisposed (n=9), 2 → 0.50 (n=4), 3 → 1.60 (n=5), 4+ → 2.75
(n=4). Weighting by §2.6.1's measured pool density, in which **57.8% of band-eligible segments
carry a single modal-bearing sentence**, the forward cost is **0.37–0.67 dispositions per
segment** — roughly **17–31 across the ~47 further segments** the 100-item working figure
(§19.5) implies, against 68 further full gold items, a 0.25×–0.46× surcharge. The
batch01→batch02→batch03 observed series is 1.88 → 1.00 → **0.20**; the investigation's §8 cost
sentence priced this against batch01's 3.12 mean density, which §5 of that same note flags as
an unrepresentative draw.

**Measured benefit.** Classifying all 35 gold cassettes' candidates with the harness's own
IoU rule: of the **24** grounded candidates that score `UNEXPECTED` today, **19 (79%) are
retired** by populating §4.4 from these dispositions (`COLD_ONLY` 12/13, `NEITHER` 7/11). §21
R6's caveat currently travels with every published `UNEXPECTED` figure and blocks any precision
claim from gold-set scoring.

**Known limit, stated here rather than discovered later.** This reaches **sentence** granularity
only. The residual 5 of those 24 are sub-sentence spans falling *inside* sentences that already
carry a gold item, where the model split differently within covered text. R6's caveat is
therefore **narrowed, not retired**, and must continue to travel with published figures until
those are addressed separately.

**§6.3's ~89%-fresh cost figure does not transfer to this section, and the difference is a
denominator not a contradiction.** That figure was measured over the **9 surplus clauses** — a
subsample selected *for annotator disagreement*, which correlates with absence of record. Over
the **21 sentences this section actually reaches**, 10 already carry a genuine disposition (4 in
`exclusions.json`, 6 in `annotator_notes` prose) and 1 more carries a classification without
one. Roughly half, not ~11%. §6.3 stands for what it measured.

**The practice already exists informally, and its correlation with completeness is the
strongest single argument for making it mandatory.** 9 of 32 locked items across **8 of 22
segments** already state an explicit clause count unprompted — `C14-04`: *"Segment clause count
after retraction: 2, comfortably within section 2's 1-3 band"*; `C03-02`: *"Under the rejected
two-item option this segment would hold FOUR duties and fail section 2's 1-3 band."* Of the six
segments carrying surplus clauses, **the only two that recorded a clause count (`E03-005`,
`E08-005`) are exactly the two whose surplus clauses have any recorded disposition at all.**
n=6, so this is a measured alignment and not a proven mechanism — but it is this section's own
mechanism, already observed working where it was applied voluntarily.

**Scope of adoption (v0.50).** Binding on batch 4 onward, **and** retrofitted to the 22
already-drawn segments: 39 spans (21 modal-bearing, 18 non-modal), of which ~half already have
prose to transcribe and 13 are one-line class entries. The retrofit is what retires the 79%
above on the 12 cassette-covered segments, and it is cassette-neutral. It is scheduled work with
a measured size, not a background intention.

### 3.5.2 Beneficiary-naming purpose clauses (v0.21 — REVIEWER-APPROVED)

**The rule is narrow on purpose, and the narrowing is the substance of it.** A purpose or
benefit clause supplies the `obligee` **only** when both hold:

1. No dative / indirect object already names the party owed (*"Antares shall provide
   **AMAG** with all information…"* already has its obligee; the trailing *"to enable AMAG
   to respond"* adds nothing and is not the basis).
2. The clause **names a party as the beneficiary of the duty** — `for the benefit of X`,
   `for X's account` — rather than explaining motivation or outcome.

**`on behalf of X` is explicitly NOT a beneficiary marker and does not supply an obligee.**
It routinely identifies whose *agent* is performing, i.e. it modifies the **obligor** side:
*"a Third Person manufacturing Drug and Pre-Filled Syringes **on behalf of AMAG**, shall
manufacture…"* (`C02-063`). Reading it as an obligee inverts the relationship. This carve-out
matters because `on behalf of` is the **most common** of the four constructions.

**Measured before the rule was written** (§8.6's discipline):

| Construction | segments | % of pool | Obligee-supplying? |
| :--- | --: | --: | :--- |
| `on behalf of X` | 36 | 2.3% | **No** — obligor-side marker |
| `for the benefit of X` | 9 | 0.6% | Yes |
| `to enable X to` | 6 | 0.4% | Only if condition 1 holds; usually redundant |
| `for X's account/benefit` | 2 | 0.1% | Yes |

**Why not the general rule ("any purpose clause naming a party is the obligee").** It would
be wrong on the largest class (2.3% `on behalf of`), and wrong in the opposite direction —
assigning the obligor's principal to the obligee slot. A rule that inverts the party
relationship on its most frequent input is worse than no rule.

**Not an extension of any prior precedent.** No gold item has ever been annotated on this
basis. The `"for the benefit of Customer"` phrasing sometimes associated with this question
comes from the **synthetic eval-harness pilot**, where the drafter rewrote a synthetic
*stimulus* to make its obligee explicit — not an annotation rule — and §11 places synthetic
items outside the gold set and outside every reported number.

### 3.5.3 Agentless passive clauses (v0.21 — REVIEWER-RULED, drafter dissent recorded)

**Motivating case** — `C04-03` / `C04-087`: *"Each quantity of Miltenyi Product(s) ordered by
Bellicum … **shall be delivered** FCA (Incoterms 2010) Miltenyi's Facility … to **Bellicum's**
designated carrier or freight forwarder … on the Delivery Date."*

The clause is passive with **no by-agent**. Both party names appear, and neither occupies a
core argument slot: `Miltenyi's` is a possessive on a **location**, `Bellicum` is the agent
of a *different* verb (`ordered`) inside a relative clause and a possessive on a **non-party**
recipient (the carrier).

**Rule.**

- `obligor` = **`ABSENT`**. There is no agent. A possessive on a place is not a duty-bearer;
  reading one as the obligor is §3.5's forbidden inference.
- `obligee` = **the party named inside the span** that the performance runs to, where exactly
  one such party exists — here `Bellicum`. It is *in* the span, so §3.5's positional test is
  satisfied. Where no party is named at all, or more than one candidate is equally available,
  `obligee` = `ABSENT`.
- `underspecified = true`, with `obligor` in `missing_fields`.

**Drafter's dissent, recorded rather than dropped.** The drafter recommended `ABSENT` for
both slots. The argument: `obligor` is `ABSENT` here precisely *because* a passive clause has
no agent, and `obligee` is unstated for the same grammatical reason — so taking a promoted
possessive for one slot while taking `ABSENT` for the other is asymmetric, and it lets
`ABSENT` absorb a whole construction rather than genuinely-missing parties. The reviewer
ruled for `Bellicum` on the ground that a party named in the span and owed the performance
should not be discarded. **Both readings are recorded here because this rule governs every
passive delivery and quality clause in the corpus**, and if the held-out check (§7) shows
disagreement clustering on `obligee` in passive clauses, this section is the first place to
look.

**This is NOT §3.5.2.** `C04-087` contains no purpose or benefit clause — verified
mechanically: zero occurrences of `for the benefit of`, `to enable`, `on behalf of`, `for the
account of`. The two rules cover different constructions and are cited separately.

**Precedence with §3.5.2 where a span contains both (v0.28).** Where the span contains an
`on behalf of` phrase, **§3.5.2's carve-out governs**: that party is **obligor-side** and is
never promoted to `obligee` by this section. If no other party occupies the recipient role,
`obligee` = `ABSENT`. *Measured: exactly **one** same-clause instance in the 1,547-segment pool
— `C14-148`, "the Dispute will be submitted to the project manager **on behalf of each party**
to be escalated" (0.06%). Eleven further co-occurrences were checked and rejected: three
definitions, three copular `shall be entitled/deemed` constructions, two with an explicit
by-agent (so this section never fires), and three where the two constructions sit 99–691
characters apart in different clauses.* Recorded so the two sections' overlap is settled rather
than re-derived, and so the class is never mistaken for a common one. The paragraph above
verifies only that **this section's own motivating case** has no benefit marker; it does not
ask what happens when a sentence has both, which is what this precedence line answers.

### 3.5.1 The party slot (v0.28 — merged; supersedes the v0.17 joint-obligor rule)

**This test applies to whichever slot is being filled — `obligor` or `obligee`.**

Formed at v0.28 by merging the v0.17 joint-obligor rule, §3.5.1.1's v0.25 disjunctive rule,
and §8.4.1's value half. All three answered one question — *what string goes in the party
slot?* — selected by one binary test, and stating them apart produced four different
`rules_cited` patterns across four locked items of the same shape (`C17-01` §8.4 only,
`C17-02` §3.5.1 only, `C02-01` both §3.5.1 and §3.5.1.1, `C14-01` three sections).

**Step 1 — does the span name the individual parties filling this slot?**

- **Yes** → the slot holds the **first-named** party. For the **`obligor`** slot,
  `obligor_accept_set` holds every co-obligor or alternative, verbatim, whether or not it is
  registry-resolvable. For the **`obligee`** slot there is no accept-set field — measured at
  joint 0 / disjunctive 3 of 1,547 pool segments and 0 of the 18 locked items (§20.4, F4) — so
  record the alternatives verbatim in `annotator_notes` instead. Conjunctive (`and`) and
  disjunctive (`or`) are annotated identically; record which in `annotator_notes`.
- **No, but a subject is stated** — collective (`the Parties`), distributive (`Each Party`),
  `both Parties`, or relational (`the other party`, `such parties`) → the slot holds the
  reference **verbatim**; `obligor_accept_set` is `[]`. `ABSENT` is factually false here: a
  subject *is* stated, and misusing `ABSENT` makes the item indistinguishable from a genuine
  absent-party item (§8.4.1's own reasoning, retained).
- **No party is named at all** → the slot is `ABSENT` (§3.5).

**No `known_gaps` entry in any branch.** The party slot is a field-value question, never an
item-count one: the obligation is fully representable and the only question is which co-party
a correct extraction may name, which is exactly what an accept-set decides. Whether a
*second, reciprocal* duty is lost is a separate question, answered by §8.4's tag, and
independent of this test — §8.4.1 measured the independence: only **31 of 132 (23%)**
collective-reference sentences carry any reciprocity marker.

**The accept-set must also carry the whole coordinated phrase (v0.33 — forward rule).** Where
the span names alternatives, `obligor_accept_set` holds each alternative verbatim **and** the
full coordinated string as it appears — for `C02-01`, `["Antares", "its Subcontractor",
"Antares or its Subcontractor"]`. **Measured reason:** the model stably emitted the whole
disjunction, *"Antares or its Subcontractor"*, on every aligned run — a form the rule as written
never enumerated, so clause 3 fails even once the accept-set is actually consulted (§5, v0.33).
Quoting the coordination whole is a faithful reading of a span that offers alternatives, not an
error. **Forward-only**; `C02-01` itself is queued for §3.4's freeze-pass exception.

**Non-registry-resolvable values are admitted** (`its Subcontractor`, `the other party`,
`the executor, administrator, or personal representative`). §3.5's test is **positional** —
is the alias in the span? — not resolution-based. Whether the value resolves is §3.9's
question, not this one. The rejected alternative, restricting accept-sets to
registry-resolvable parties, would score an extraction wrong for faithfully quoting an
alternative the contract itself offers.

**Distinguish from §8.4's mutual obligation.** The test is whether the co-obligor is also the
obligee:

| | Mutual (`C17-021`) | Joint (`C17-066`) |
| :--- | :--- | :--- |
| Obligee | the co-party | a third party |
| Duties that exist | **two**, mirror images | **one** |
| Lost by annotating one | **an entire second obligation** | only *which* co-party is named |
| Representable in IR v1 | **No** | **Yes** |

**Motivating cases, retained from the merged sections:** `C17-066` (*"**The Company and RGHI**
will use all commercially reasonable efforts to obtain … **from the counterparty**"*) — joint,
toward a third party. `C02-021` (*"**Antares or its Subcontractor** shall retain sufficient
quantities …"*) — disjunctive; the document promises a definition of `Subcontractor` it never
supplies, and the alternative stays in the accept-set anyway. `C04-117` sentence 3 (*"…then
**the Parties** will negotiate in good faith…"*) — collective, branch 2.

### 3.5.1.1 Disjunctive obligors — folded into §3.5.1 at v0.28

**Retained as a pointer, not deleted.** `C02-01` cites `3.5.1.1` in its `rules_cited`, and a
citation must resolve. Its rule — one item, `obligor` holds the first-named alternative,
`obligor_accept_set` lists every alternative verbatim, no `known_gaps` entry, and
non-registry-resolvable alternatives are admitted — is now §3.5.1 step 1 branch 1, which
annotates `and` and `or` identically. The v0.25 reasoning is preserved there: with `and` both
parties are bound and naming one loses information about the other; with `or` the contract
itself declines to fix which party performs, so the accept-set records the **contract's own**
indeterminacy rather than the annotator's.

**Corpus finding retained from v0.25**, relevant to the not-yet-built defined-terms registry:
of the **six** terms `C02` promises with *"(defined below)"* — `Agreement`, `Device`,
`Subcontractor`, `Syringes`, `Products`, `Trainers` — only **one** (`Device`) is actually
defined. A registry built on resolving that promise would find nothing five times out of six.

---

### 2.3 PII in archived segment text (v0.16)

Email addresses are replaced with a **same-length** placeholder
(`apps/brain/evals/corpus.py::redact_pii`) in the **exclusion log**, which is committed
permanently. Item files are **not** redacted: `segment_text` must stay byte-identical to
what `run_pipeline()` would be handed from the real document, or gold is measuring against
a text the pipeline never sees.

Measured: 6 of 1,547 pool segments carry an email, and **all six are notice or address
blocks** — already §2 exclusions — so PII does not reach item files in practice. Names are
left intact: they are sometimes part of the clause text, and §2.1 requires verbatim
exclusion text so a reviewer can tell a genuine exclusion from a difficulty dodge.

### 2.4 OCR-damaged segments (v0.20 — REVIEWER-RULED)

§2 already requires born-digital text and excludes scanned/OCR'd filings, *"that would
confound extraction quality with OCR quality."* This section states the segment-level
consequence, which §2 left implicit: **a segment carrying character-level OCR corruption is
excluded even when its document is otherwise born-digital.**

**Motivating case** — `C11-049`: *"the prime rate of **merest** charged by Citibank"*,
*"shall bear **merest** at three (3) percent"*, *"enforcing the **tern s** of this
Agreement."* Corrupted tokens would enter a **scored** span with no value any extractor
could be right about — the failure would be logged against extraction quality while
belonging entirely to the corpus.

**~~Measured extent, and it is contained.~~ SUPERSEDED AT v0.41 — see the re-sweep below.**
~~Two signatures — a word split by a stray space (excluding real one-letter words) and the
confirmed `interest`→`merest` substitution — hit 6 of 1,547 pool segments (0.4%), every one
of them in C11, and zero in the other 27 documents:~~

| segment | corruption |
| :--- | :--- |
| `C11-005` | `los s` |
| `C11-006` | `that t` |
| `C11-049` | `tern s`, `merest` ×2 |
| `C11-055` | `information o` |
| `C11-063` | `use c` |
| `C11-102` | `against o` |

~~**No retroactive re-check is required.** Batch 1's locked `C11-01` was checked before this
rule was written: clean in both its span and its full segment. C11 stays in the corpus —
this is a per-segment exclusion, not a document retirement, and retiring a whole document
over 0.4% of its segments would repeat §18.6's difficulty-correlated depletion for no gain.~~

~~**Standing consequence:** the six segment IDs above are excluded on sight in any future
draw, citing this section. A draw hitting one is logged as an exclusion, not silently
re-picked (§2.1).~~ *(Struck rather than deleted, per this document's own
corrections-are-new-text discipline. Both claims — the count and "contained" — are what the
re-sweep below falsifies. C11-01's clean-check finding is not struck: it is re-verified below
against the corrected list, independently, and still holds.)*

#### 2.4.1 Re-sweep of C11, v0.41 — the "6, contained" claim was wrong

**What triggered it.** Adjudicating batch 3's `C11-046` (standard queue) turned up
*"sold in the Franchised Restaurant **uncle** a brand name"* — plainly a corruption of
`under`, sitting inside the clause `C11-046`'s obligation-bearing span would otherwise cover.
It matches **neither** of §2.4's two catalogued signatures (no stray-space word-split; no
`interest`→`merest`-style substitution). Per this document's own Standing Principle 7 — a
detector's "measured and contained" claim is not evidence until re-checked against a case
that falsifies it — a seventh isolated instance was not simply logged and left; document C11
was re-swept in full.

**Method, and the known-answer check performed before trusting any new output (Standing
Principle 7's own discipline).** Two independent detectors run against the full raw text of
`C11.txt` (116,873 bytes) rather than against the enumerated pool alone, so nothing hides in
prose the pool filter drops:

1. A dictionary-hapax sweep — every alphabetic token checked against `/usr/share/dict/words`
   (with a narrow inflection-suffix stripper: `-s/-es/-ed/-d/-ing/-ies/-ly`), unknown tokens
   occurring exactly once inspected by hand against their surrounding context.
2. A stray-single-letter-token sweep — every whitespace-delimited token that is exactly one
   letter (excluding `a`/`I` and parenthesized list markers `(a)`, `(b)`, …) inspected the
   same way.

**Before trusting either detector's new output, both were run against the six already-known
instances and confirmed to still find every one of them** — `los s`, `that t (he)`, `tern s`,
`merest` ×2, `information o`, `use c (f)`, `against o (r)` were all independently recoverable
by these two detectors, not merely re-confirmed by re-reading the original list. This is the
check the original OCR-detector bug (`[a-hj-z]`, CLAUDE.md's Standing Principle 7 entry)
skipped, and skipping it is exactly what let that bug ship.

**Corrected finding: 14 of C11's 128 pool segments (10.9%), not 6 (0.4%) — nearly 2.5× the
document's own hard-vs-standard stratum share, and the true rate is likely still a floor**,
since both detectors miss corruption that happens to land on a real dictionary word by
accident, and a third category — corruption in paragraphs the pool filter drops entirely
(too long, too short, or no modal verb) — was also found (`availability o[f] labor`,
`BKC a[s] required`, `Franchisee Parties shall l[?] appoint`) but does not affect the gold-set
pool and is not tabulated here for that reason:

| segment | corruption | status |
| :--- | :--- | :--- |
| `C11-005` | `los s` (→ loss) | original 6 |
| `C11-006` | `that t he` (→ the) | original 6 |
| `C11-006` | `alI` (→ all) | **NEW — second instance in an already-excluded segment** |
| `C11-010` | `Franchise d Restaurant` (→ Franchised) | **NEW** |
| `C11-029` | `suppler` (→ supplier) | **NEW** |
| `C11-041` | `t e Franchisee's` (→ the) | **NEW** |
| `C11-044` | `; ny payment` (→ any) | **NEW** |
| `C11-046` | `uncle a brand` (→ under) | **NEW — the triggering instance** |
| `C11-049` | `tern s` (→ terms), `merest` ×2 (→ interest) | original 6 |
| `C11-055` | `information o` (→ information or) | original 6 |
| `C11-059` | `an d not to permit` (→ and) | **NEW** |
| `C11-063` | `use c f` (→ use of) | original 6 |
| `C11-063` | `illegal se` (→ use) | **NEW — second instance in an already-excluded segment** |
| `C11-073` | `lt is understood` (→ It), `ln the event` (→ In) | **NEW** |
| `C11-075` | `LNTEREST` (→ INTEREST, in a section heading) | **NEW** |
| `C11-102` | `against o r` (→ against or) | original 6 |

**14 distinct segment IDs** carry at least one instance (`C11-006` and `C11-063` each carry
two, one already known and one newly found, so the row count above is 16 against 14 unique
segments). Every instance is in document C11; the corpus-wide "zero in the other 27
documents" claim is not re-tested here — this re-sweep is scoped to C11 per the instruction
that produced it — and stays unverified rather than reasserted.

**Re-verified, not merely carried forward: batch 1's locked `C11-01` (segment `C11-094`) is
not among the 14** and remains clean under the corrected list, the same conclusion the
original (now-superseded) claim reached by a narrower check. No locked item requires
conforming.

**Why this is a correction to evidence, not a rule change** — the identical framing v0.34
used for §8.9's `on`/`until` rows. §2.4's *rule* (a segment carrying character-level OCR
corruption is excluded) is untouched and was never in question; only its own measurement of
how far the class reaches was wrong, in the same "detector under-reports because it was
never checked against a case it doesn't handle" shape as the `[a-hj-z]` bug this document
already carries as a named cautionary instance.

**Standing consequence, corrected.** All **14** segment IDs in the table above — not 6 — are
excluded on sight in any future draw, citing this section. A draw hitting one is logged as an
exclusion, not silently re-picked (§2.1). `C11-044` is already sitting, undrawn, in batch 2's
paused standard queue (`apps/brain/evals/goldens/batch02/draw.json`) — if batch 2 resumes and
reaches it, it excludes under this section rather than being annotated.

### 2.2 Hard-document stratum

**At least 25 of the 100 items must come from documents at ≥20% cross-reference density**
(the `xref_pct` field in `corpus_manifest.json`). Seven of the 28 documents qualify and
hold 22% of the corpus's obligation sentences, so proportional sampling would land near
this figure anyway — the stratum makes it a floor rather than a hope.

### 2.5 Unrestricted rights-reservations lack monitorable stakes (v0.39 — REVIEWER-RULED)

**Motivating case** — `C04-026`: *"Miltenyi reserves the right, at its sole discretion and
without any restriction or limitation whatsoever, to manufacture, have manufactured, use, have
used, sell, have sold, offer for sale, export, import or otherwise commercialize or dispose of
Miltenyi Products in any manner and for any purpose whatsoever."*

**This clarifies what §2's own exclusion row already means; it does not add a new, unrelated
exclusion.** §2's table excludes a segment that *"contains only a party's right with no
correlative duty."* Read literally that row would swallow the entire `MAY` modality, since
`MAY` — one of IR v1's four modalities (§1, §3.2: `is entitled to`/`is permitted to` → `MAY`) —
is by definition a right with no correlative duty on anyone else. That cannot be the intent, or
no `MAY` item could ever be annotated at all.

**The real test, stated explicitly: does the clause have a future state worth monitoring — not
whether it is grammatically phrased as a right.** This is the **identical underlying principle
§3.2.1 already applies to present-tense performatives**, reached from a different surface
pattern. §3.2.1 excludes a `hereby`-clause because it takes full effect at execution, leaving
nothing left to track. This section excludes a clause for the mirror reason: it is phrased as an
ongoing entitlement, but an **unrestricted, non-exclusive, no-correlative-party** rights
reservation — "we may do whatever we want with our own product, for any purpose" — has no
compliance stake either. There is no deadline, no correlative party relationship, no condition
whose satisfaction or breach anyone could ever observe. Structurally it can never be exercised
"wrongly" or left unexercised in a way that matters, which is the same absence of a monitorable
future state §3.2.1 already names, just reached via a right rather than a performative.

**Rule.** A `MAY`-shaped clause is annotated normally when its permission has **monitorable
stakes** — a correlative party relationship, a deadline or window, a condition gating when it
may be exercised, or any other fact whose presence or absence a monitor could meaningfully
observe (e.g. *"Customer may terminate for cause within 30 days"*). It is **excluded** under §2's
existing "party's right, no correlative duty" row when it is a **broad, unrestricted,
no-correlative-party rights reservation** with nothing to monitor either way — `C04-026`'s shape.
This is a clarification of what that row was always for, not a new criterion layered on top of
it.

**Not decided by grammar alone.** `"reserves the right to X"` is not per se excluded — a narrower,
conditioned, or correlative-party version of the identical phrasing could still be a genuine
`MAY` item. What excludes `C04-026` is the **combination** of unrestricted scope ("in any manner
and for any purpose whatsoever," "at its sole discretion and without any restriction or
limitation whatsoever"), the absence of any correlative party stake, and a ten-verb catch-all
enumeration whose evident purpose is legal completeness rather than describing ten distinct
actions — not the word "reserves" itself.

**Expected to recur.** *"Company reserves the right to..."* / *"Party retains all rights to..."*
boilerplate is extremely common contract drafting, independent of this document. No corpus-wide
frequency has been measured; recorded as a rule now so the next instance is decided by citation
rather than re-litigated, the same posture §4.3.2 and §3.2.1 both took at their own
precedent-setting instances.

#### 2.5.1 The test reaches `shall`-shaped discretion clauses too, not only `MAY`-shaped ones (v0.41 — REVIEWER-RULED)

**This section's own real test was already stated as principle, not grammar** — "does the
clause have a future state worth monitoring," not "is it phrased with `may`." §2.5's worked
example happened to be `MAY`-shaped (`C04-026`'s "reserves the right to"), which left it
untested whether the principle actually reaches a differently-phrased clause with the same
character. It does.

**Confirming case** — `C11-046`: *"The allocation of the Advertising Contribution between
international, national, regional, and local expenditures **shall be made by BKC in its sole
business judgment**."* Grammatically this is `shall`, not `may` — §3.2's table maps `shall` to
`MUST` — and unlike §3.5.3's agentless-passive class, the sentence names an explicit by-agent
(`by BKC`), so it is not excluded on that ground either. What excludes it is the **same
absence of monitorable stakes** §2.5 already named: *"in its sole business judgment"* is
explicit, unreviewable-discretion language. There is no standard BKC's allocation could be
measured against, and therefore no way the clause could ever be breached — the identical
structural absence (no deadline, no correlative party, no condition whose satisfaction a
monitor could observe) `C04-026`'s reservation had, reached here through a `shall`-phrased
duty-to-decide rather than a `may`-phrased right-to-act.

**Rule, stated so the next instance is decided by citation.** §2.5's exclusion is not scoped
to `MAY`-shaped clauses. Any clause — whatever its modal verb — that vests a party with
**unreviewable discretion and no correlative party, deadline, or gating condition capable of
being observed as satisfied or breached** is excluded under §2's "party's right, no
correlative duty" row on the identical monitorable-stakes ground, regardless of whether the
clause is phrased as a right (`may`) or as a duty-to-decide (`shall`/`must`). The modal verb
decides `modality` (§3.2) when a clause is annotated at all; it does not decide whether the
clause clears this exclusion in the first place.

**Not decided by "sole discretion" alone**, the identical caveat §2.5 already applies to
"reserves the right to." A `shall`-clause paired with a *reviewable* standard (*"BKC shall
allocate the Contribution in proportion to Gross Sales"*) or a correlative party stake (*"BKC
shall notify Franchisee of the allocation within 30 days"*) is annotated normally — what
excludes `C11-046` is the combination of an explicit unreviewable-discretion marker and the
absence of anything else a monitor could observe, not the word "discretion" by itself.

**A worked negative example, found by misapplying this section rather than by reading it
correctly the first time (v0.41).** `C14-044`'s S1 — *"NICE may, at its discretion, reschedule
delivery of units of Products for which a PO has already been issued, by shortening the Due
Date, **without any implication**"* — was briefly drafted and locked as its own item (`C14-03`)
on the reasoning that a **restricted scope** ("only already-issued POs") supplied the
monitorable stakes this section requires. That reasoning does not survive re-reading this
section's own test: **scope restriction (which instances a permission covers) is not the same
thing as monitorable stakes (whether an exercise can be checked against a standard).** No
correlative party is named in S1's own span (same as `C04-026`/`C11-046`), no deadline exists,
and *"without any implication"* is at least as direct a no-monitorable-stakes signal as
`C11-046`'s *"sole business judgment"* — arguably more direct, since it states in terms that
exercising the discretion carries no consequence at all. Caught at batch verification, not at
original drafting; `C14-03` is retracted and S1 is excluded under this section, the identical
disposition as `C04-026`/`C11-046`. Recorded here, deliberately, as a **negative** worked
example — restricted scope is *evidence worth noticing* but is not itself sufficient to clear
this section's test, and the next annotator tempted to treat "not unrestricted" as "therefore
monitorable" should check for an actual correlative party, deadline, or observable gating
condition before relying on scope alone.

**Where the reviewable-standard phrase goes once the clause IS eligible (v0.54 — REVIEWER-RULED,
first instance: `C04-06`).** This section's discriminator does **eligibility** work and stops
there: a phrase like *"acting reasonably"* is **not** carried into `conditions`. **§3.8 holds
the rule**; the split is that this section asks whether the clause can ever be checked, while
`conditions` holds the circumstances the obligation depends on. `C04-06`'s *"Miltenyi, **acting
reasonably**, reserves the right to defer…"* clears this section **on** that phrase and is
annotated `conditions: []`. Cross-referenced here so a future annotator reaching this section
does not infer that a phrase load-bearing for eligibility must also be a condition entry.

### 2.8 Forum and dispute-forum allocations owe no counterparty performance (v0.68 — REVIEWER-RULED)

**Motivating case** — `C04-172` (batch 6, hard stratum, excluded whole): *"Each Party hereto
agrees that any action, proceeding or claim it commences against the other Party pursuant to
this Agreement **shall be brought** … **in the courts of the United States for the Southern
District of New York**, and any appellate court from any thereof …"*

**Rule.** A clause whose operative work is to **allocate the forum** in which a future dispute
lies — a court, a venue, or an arbitral seat and its governing rules — is **not
obligation-bearing** and the clause is excluded, whatever its modal verb. The ground is that
such a clause **owes no counterparty performance**: it fixes the legal position of a dispute
that may never arise, rather than requiring either party to render anything to the other in the
course of performing the agreement. There is no deliverable, no deadline, and no correlative
party owed a performance; a party that never commences an action can never fail to comply.

**What this ground is NOT, stated explicitly because two nearer-looking grounds were considered
and both set aside.**

- **It is NOT the thing-subject ground.** `C04-172`'s operative subject is `any action,
  proceeding or claim` — a non-party — which is the ground `C10-029` and `C04-163` were excluded
  on. That ground is **unavailable here**, and would be wrong if relied on: `C04-03` and
  `C14-05` are both **locked items** whose spans are thing-subject agentless passives
  (*"Each quantity of Miltenyi Product(s) … shall be delivered"*), so a non-party grammatical
  subject has never been sufficient to exclude and is not sufficient now.
- **It is NOT the taxonomy gap, which was SET ASIDE AS NON-DECIDING.** Under the competing
  reading the performance is *bringing an action in a named court*, and no member of `ACTIONS`
  denotes it — `COMPLY` would, read that way, swallow any duty whatever and collapse the
  taxonomy. That is a real observation and it **does not decide this section**: §8.8 exists
  precisely so that a genuine taxonomy gap is annotated with the nearest verb and tagged, not
  excluded, and §3.7 requires known-gap forms to be annotated normally rather than avoided. A
  class must earn exclusion on what the clause *is*, never on the IR's difficulty in holding it.
  Had the clause owed a counterparty performance, the absent verb would have made it an
  `action_not_in_taxonomy` item and not an exclusion.

**It is also NOT §2.5, and this is the trap the section is written to avoid.** §2.5's
*principle* — "does the clause have a future state worth monitoring" — fits comfortably, and
citing §2.5 is the obvious move. But §2.5's **operative trigger is unreviewable discretion**
(§2.5.1: *"in its sole business judgment"*), which a forum clause has none of, and §8.8.4
already corrected a disposition that stretched §2.5 across exactly this distance. So this is a
**new ground in the same family**, recorded as its own section rather than smuggled in as a
citation to one whose trigger is absent.

**The counter-reading, recorded rather than defeated.** The clause carries `shall`, the
operative verb `be brought` is a performance rather than a copula, and a filing in the wrong
court is observable — so the clause can fairly be read as a conditional duty (*if you sue, sue
here*) whose breach a court itself remedies by dismissal or transfer. On that reading the item
would be annotated with `obligor: ABSENT` and `obligee: ABSENT` under §3.5.3 (`Each Party` is
the subject of `agrees`, `it` the agent of `commences`; neither occupies a core argument slot of
`shall be brought`), making it the second both-`ABSENT` item after `C14-06`. **This reading is
not frivolous and the ruling does not pretend it is** — what decides against it is that the
constraint runs to the forum rather than to the counterparty, so there is no performance the
other Party is owed and nothing a compliance monitor would ever carry.

**COST, measured rather than asserted, and it is why this ruling is about the record and not
about a number.** The exclusion is **figure-neutral on every published figure**: in-force
criterion 2 `5/10 = 50.0%`, all-items `7/15 = 46.7%`, `K` `14/32`, `A` `7/27`, 60 items over 35
segments — all unchanged, confirmed by a real `run_scoring.run()` **after** the ruling rather than
hand-computed (15 items scored, 45 cassette-unscoreable, teardown clean). **Stated precisely rather than
as a symmetric claim: the run was made ONCE, after.** The pre-ruling figures are the published ones
that the committed suite already reproduces, and an exclusion adds no item, so there is no
mechanism by which this change could move them — but that is an argument, not a second run.
**That is true of the competing reading too**, which is the honest half: an annotated item would
have carried `action_not_in_taxonomy` **and** `corpus_artifact_in_span` — the page header sits
at `[192:270]`, wedged between `shall be brought` (ends 191) and `in the courts of…` (starts
270), so no span stating the complete obligation can avoid it — and both tags are
`REPRESENTATIONAL`, so §9.1 excludes the item from the in-force denominator on either tag alone.
**Neither disposition could have moved the headline figure, so the ruling could not have been
reached for to protect one.**

**FORWARD GUIDANCE: the class is 9 instances across 9 documents, so the next one is decided by
citation rather than re-litigated.** Measured over the rebuilt 1,547-segment pool by a marker
screen **gated on `C04-172` being flagged before any count was read off it**: 25 sentences
flagged, of which **16 are hand-rejected — a published 64% override rate, so the screen is loose
and the hand pass is load-bearing**, not a census. The genuine class:

| segment | shape |
| :--- | :--- |
| `C02-084` | *"all claims and proceedings … shall be brought exclusively in the state or federal courts"* |
| `C03-161` | *"Any controversy or claim … shall be resolved by arbitration administered by the AAA"* |
| `C04-172` | this section's own case |
| `C12-016` | *"shall be settled by binding arbitration controlled by the rules of the AAA"* |
| `C13-047` | *"will be settled by final and binding arbitration before a single arbitrator in Asheville, NC"* |
| `C15-058` | *"Exclusive venue for any suit, action or proceeding … shall be in …"* |
| `C22-043` | *"all claims in respect of such Dispute … will be heard and determined in such courts"* |
| `E05-026` | *"any suit, action or proceeding … shall be brought in State Circuit Court or Federal …"* |
| `E08-041` | *"Any controversy, dispute or claim … shall be settled by final, binding arbitration"* |

Essentially one per document — forum clauses are universal commercial boilerplate, which is why
this is a §14.4 *"repeated uncertainty is a missing rule"* amendment rather than a per-item call.

**A NEIGHBOURING SHAPE THIS SECTION DOES NOT REACH, named so it is not swept in by analogy.**
Three further screen flags — `C04-171`, `C13-046`, `C14-148` — are **party-subject `MAY` rights
to refer a dispute** (*"either Party **may submit** such Dispute to a court of competent
jurisdiction"*). Those have a named party in the subject slot exercising a right, not a
thing-subject allocation of where a dispute lies, and at least one (`C14-148`) is already
measured under §3.5.2 for an unrelated reason. **They are deliberately left unruled**: whether a
party's right to escalate a dispute is annotable is a different question from where a dispute
lies, and this section decides only the latter. No corpus-wide frequency is claimed for that
shape beyond the three flags.

---

## 3. Field rules

### 3.1 `span_text` — the grounded field

`span_text` MUST be a literal, byte-exact substring of `segment_text`. This is the same
discipline `ground_candidates()` enforces mechanically; the annotation is held to it too.

The span is the **minimal contiguous substring that states the complete obligation**,
including any leading subordinate clause that establishes its timing, condition, or
scope. This matches `prompts/extraction/v2.yaml`'s rule exactly and is deliberate: if
gold drew spans narrowly while the prompt asks for them widely, every fronted-clause item
would fail on a disagreement we created ourselves.

### 3.2 `modality`

Map the governing modal verb:

| Text | Modality |
| :--- | :--- |
| shall, must, will (obligatory sense), agrees to, is required to | `MUST` |
| shall not, must not, may not, is prohibited from | `MUST_NOT` |
| should, ought to, is encouraged to | `SHOULD` |
| may, is entitled to, is permitted to | `MAY` |

**Efforts qualifiers do not appear in this table** — "shall use reasonable efforts" is
`MUST`, not `SHOULD`. See §16; v0.4 and earlier had a contradictory row here.

**"Will" is ambiguous** and is the most common judgment call in real contracts. Rule:
`will` is `MUST` when it states a party's undertaking; it is *not* an obligation at all
when it states a future fact about the agreement ("this Agreement will terminate on...")
— the latter is an excluded segment, not a `MUST` item.

### 3.2.1 Present-tense self-executing performatives ("hereby-clauses") (v0.38 — REVIEWER-RULED)

**Motivating case** — `C22-022`: *"the Seller **hereby grants** (and will cause each other Seller
Party to grant, following each applicable Closing Date, to the Purchaser Licensees) a
perpetual... license to use any and all Licensed Trademarks..."*

**The connecting principle, stated explicitly rather than left as an unrelated new category:
this is the same non-obligation class the "will"-ambiguity rule above already carves out, one
tense earlier.** This IR's entire purpose is monitoring a **future state** until fulfilled or
breached. The "will"-future-fact exclusion above excludes a clause that states a future fact
about the agreement rather than a party's undertaking, because there is no undertaking left to
monitor. A present-tense self-executing performative — `hereby grants`, `hereby assigns`,
`hereby appoints`, `hereby releases`, `hereby waives` — fails for the identical reason, just in
the present tense: it takes full legal effect **at execution**, so by the time any obligation
could be monitored, the act is already done. There is no future state for either construction to
monitor; only the tense differs.

**Rule.** A clause whose only verb is a present-tense self-executing performative of this kind is
**not obligation-bearing** under IR v1's four modalities and is **excluded**, the same disposition
as the "will"-future-fact case above — not annotated as `MUST` (or any other modality) on the
theory that a grant/assignment/appointment/release/waiver is implicitly an obligation to have
performed it. `§3.2`'s modality table is exhaustive of what maps to each of the four values;
`hereby grants` and its siblings match none of its rows.

**Does not exclude a coordinated clause that is genuinely future-looking.** Where a hereby-clause
is coordinated with a second verb stating a real future undertaking — as in the motivating case,
*"and will cause each other Seller Party to grant... following each applicable Closing Date"* —
the future-looking half is annotated normally under whatever rule it independently qualifies for
(here, §4.3.2's self-performance/third-party-compliance shape, reduced to **one** item because
the self-performance half is excluded under this rule rather than annotated — see `C22-02`'s own
`annotator_notes` for how this interacts with §4.3.2 in practice).

**Expected to recur.** Present-tense performatives are standard drafting in license, IP,
assignment, and release clauses specifically — exactly the segment classes where a hereby-clause
is likely to sit alongside a genuine future obligation, as it does here. No corpus-wide frequency
has been measured; recorded as a rule now so the next instance is decided by citation.

### 3.3 Modality is exact-match, not accept-set

Four closed values, and the choice is determined by the text. No accept-sets here.

### 3.4 `action` — exact-match against an **accept-set**

The 34-verb taxonomy (`compiler/ast.py`, `ACTIONS`) is closed, but **closed is not the
same as unique**: the eval pilot recorded a real case where `PROVIDE` and `REPORT` were
both defensible for "submit a compliance report." Hard exact-match would have scored a
correct extraction as wrong.

**Rule:** annotate the single best verb *and* an `action_accept_set` containing every
taxonomy verb a competent annotator could defend for this sentence. Scoring passes if the
predicted action is in the accept-set.

The accept-set is authored **at annotation time and frozen with the item**. It is never
widened after seeing a prediction — that would be fitting the gold to the model.

**AMENDMENT (v0.33) — one defined exception, and it is an amendment, not a reading of the
sentence above.** The rule as written is categorical, and it stays categorical everywhere
except here. An accept-set found to be **genuinely under-scoped** — it omits a label a
competent annotator would have defended *at authoring time*, independently of any prediction —
may be widened **only during §10's pre-scheduled freeze conforming pass**, never in between.

**Why the exception is bounded to that pass rather than granted generally.** Three properties
of the freeze pass are what make it safe, and none holds for an ad-hoc widening:

1. **It is pre-scheduled.** Its timing is fixed by §10 before any prediction is seen, so it
   cannot be reached for in response to a disappointing number.
2. **It restamps and re-records anyway.** Widening is free there; between passes it forces a
   conforming pass, mixed stamps, and **all cassettes stale at once** (§22).
3. **It is reviewed as one batch.** Every widening is adjudicated together against the whole
   set, where a pattern of self-serving widenings is visible; one at a time, it is not.

**The justification test, which is the real safeguard.** A widening qualifies only if the
omitted label is defensible **from the sentence alone**, stated without reference to what any
model emitted. If the argument for a label cannot be made without pointing at a prediction,
that is fitting gold to the model and the rule above forbids it, freeze pass or not.

**Explicitly NOT adopted: the reading that §3.4 only ever barred fitting to *this* prediction.**
That reading is defensible and was proposed, but it is a *softening* of a categorical rule, and
adopting it silently would mean the rule had been quietly relaxed by the first case that
pressed on it. It is recorded here as a **defined, bounded exception with its own name and its
own test**, so that what changed is legible in the diff and countable later.

**Applies identically to §3.6's `object_class_accept_set`** and to §3.5.1's
`obligor_accept_set`. **The full freeze-pass queue is §10.1**; these widenings are its item
**F1**. ~~and §3.6's v0.45 breadth audit (**F5**) expands them from three to a systematic pass.~~
**CORRECTED v0.58: F5 is RULED and it REDUCES this scope back to F1's three items rather than
expanding it** — no systematic retroactive pass, plus a forward-only head-only rule for batch 4
onward. See §3.6's v0.58 breadth ruling.
**Count note, v0.58 — this paragraph says TWO and F1 is THREE, and both are right.** The two
named below are the `object_class_accept_set` widenings, which is what this paragraph is about.
F1's third item is **`C02-01`**, an **`obligor_accept_set`** widening (*"Antares or its
Subcontractor"*, §3.5.1's coordinated-phrase rider) — inside this exception by the sentence
directly above, which extends it to `obligor_accept_set`, but not an `object_class` case.
Recorded because F5's v0.58 ruling leans on *"F1's three items"* and, measured, **`C02-01` is one
of the only two of the three that moves criterion 2 at all**.

**Two locked items are queued under this exception** — `C02-03`
(`invoice_costs`, a compound of two of its own accept-set members) and `C11-01`
(`principal_interest`, the possessor-anchored reading of *"the Principal's interest in
Franchisee"*, where all three existing entries anchor on the thing owned). Both are
**deliberately NOT widened now** and both **keep scoring as failures until the freeze pass**;
see §9's inline disclosure requirement for how the resulting understatement is reported.

**EXECUTED v0.62 — F1 HAS LANDED, AS ONE ATOMIC EVENT, AND THE PARAGRAPH ABOVE IS A DATED
RECORD.** All three widenings are in the committed gold set: `C02-01`'s `obligor_accept_set`
gains the whole coordinated phrase *"Antares or its Subcontractor"* (§3.5.1's v0.33 rider),
`C02-03`'s `object_class_accept_set` gains `invoice_costs`, and `C11-01`'s gains
`principal_interest`. **Nothing is removed from any set** — §3.4's exception is widening-only —
and **no item is restamped**: all three hold `guideline_version: v0.28`, on a measurement rather
than a preference (see §3.6's v0.62 execution table, where the widen-and-restamp alternative is
priced and refused). **In-force criterion 2 moves `3/10 = 30.0%` → `5/10 = 50.0%`**, confirmed by
a real `run_scoring.run()` before and after.

**The justification test was satisfied BEFORE execution and is restated here because it is the
one thing that could have been skipped.** None of the three arguments points at a prediction:
`invoice_costs` is a compound of two labels the set already held, `principal_interest` is the
possessor-anchored reading of *"the Principal's interest in Franchisee"*, and the coordinated
phrase is what the span literally offers. §3.6.2's retroactive no-restatement screen was re-run
over the widened set and returns a **byte-identical** result — the three new members introduce
zero restatement hits — and head-only member coverage holds at **13/36**, so neither of §3.6's
own invariants was loosened in passing.

**REINFORCED, not re-litigated, by §7's cold second-annotator run (v0.43, 2026-08-29).** A
second annotator, working independently and blind to this queue, produced `INVOICE`- and
`principal_interest`-shaped labels for these same two items (`C02-03`, `C11-01`) —
`apps/brain/evals/goldens/holdout/RESULTS.md`'s Attribution section. This is independent
confirmation that the widening is warranted, not new evidence that changes when it happens:
the bounded-exception rule above still governs, and both items keep scoring as failures until
the pre-scheduled §10 freeze pass.

### 3.5 `obligor` / `obligee` — and the `ABSENT` rule

Annotate the party alias **exactly as it appears inside `span_text`**.

Real contracts routinely omit the beneficiary: *"Vendor shall maintain insurance."*
Owed to whom? The grammar requires an obligee, and the current extraction prompt's own
worked example emits `"obligee_alias": ""` — undesigned behavior, not a chosen rule.

**Rule (CONFIRMED v0.7):** a party genuinely not stated in the span is annotated `ABSENT`.
An item with an `ABSENT` party is `underspecified = true` with that role in
`missing_fields`. It is **not** a compile failure and **not** a correct fully-specified
extraction.

Rationale: this matches how v1 already treats every other unresolvable reference
(`PartyRef`/`DateRef`/`TriggerRef` are two-state, and "unresolved" is an honest state, not
an error). Treating an absent obligee as a failure would penalise the pipeline for
faithfully representing what the document actually says.

Do **not** infer a party from elsewhere in the document. If it isn't in the span, it's
`ABSENT`.

**Tested and held (v0.41):** an in-segment anaphoric antecedent from a non-adjacent sentence
does **not** satisfy this rule's in-span requirement, even where the real-world agent is
obvious from context — `"such rescheduling"` unambiguously pointing back to an earlier
sentence's named actor is not the same as that actor appearing in `span_text`. This rule's
span-scoped strictness is deliberate and stays deliberate: it is a different, more
consequential boundary than §2.6/§3.8.4's segment-scoped eligibility and condition-counting
extensions, because it feeds §5 clause 3's scored predicate directly rather than an eligibility
or count decision, and "the anaphora seems unambiguous here" does not stay clean at the next
instance once admitted once. See `C14-044`'s S4 for the confirming instance — considered and
declined, `obligor: ABSENT`, the strong contextual reading recorded in `annotator_notes`
instead of acted on.

### 3.5.4 `obligee` assignment is modality-independent (v0.41 — REVIEWER-RULED)

**The first `MAY`-modality item in the gold set**, and the first time this question could even
arise: does a permission (`MAY`) get an `obligee` the same way a duty (`MUST`) does, or is
`ABSENT` the default whenever modality isn't `MUST`, on the reasoning that a right isn't "owed"
to anyone the way a duty's performance is?

**Motivating case** — `C13-041`: *"Either party shall have the right to terminate this
Agreement effective upon written notice **to the other party** in the event the non-notifying
party becomes insolvent..."* `"the other party"` is named in-span, both as the recipient of
the termination notice and as the party actually affected by the termination being exercised.

**Rule, stated so it needs no re-deriving at the next `MAY`/`SHOULD` item.** §3.5's test —
*"annotate the party alias exactly as it appears inside `span_text`"*, positional, not
modality-conditioned — governs `obligee` **identically regardless of `modality`**. `obligee`
names the party toward whom the clause's right or duty runs, not specifically "who is owed a
`MUST`." A `MAY`-modality right exercised against a specific named counterparty gets that
counterparty as `obligee`, on the same positional ground §3.5.3 already promotes an in-span
party to `obligee` for an agentless passive. `ABSENT` is reserved for a **genuine absence of
any named counterparty** — `C04-026`'s unrestricted rights-reservation is `ABSENT` (excluded
entirely under §2.5, in fact) precisely because it names no correlative party at all, not
because it is `MAY`-shaped. Modality decides which of the four values goes in the `modality`
field; it does not decide which field-assignment rule applies to `obligor`/`obligee` — those
stay §3.5's ordinary positional test throughout.

**Not a license to invent a counterparty for every `MAY`.** Where a permission genuinely names
no one it runs against (a broad self-directed right, `C04-026`'s own shape), `obligee` stays
`ABSENT` — this section changes nothing about that outcome, only about *why* it's `ABSENT`:
absence of a named party, never absence of a `MUST`.

### 3.6 `object_class` — open vocabulary, accept-set required

`object_class` is free vocabulary (snake_case). Always author an
`object_class_accept_set`. The pilot recorded a real miss here (`customer_personal_data`
predicted, gold accept-set too narrow).

Author the accept-set generously at annotation time — 3–6 plausible labels is normal.
Same freeze rule as §3.4, including its v0.33 freeze-pass exception.

**Two enumerations are REQUIRED, not optional (v0.33 — forward rule, batch 3 onward).**
Both were derived from real failures in the first scoring run, and both are cheap to satisfy
at authoring time and expensive to fix afterwards:

1. **Both nominal anchors, where the object phrase has two.** *"the Principal's interest in
   Franchisee"* can be labelled from the **possessor** (`principal_interest`) or from the
   **thing owned** (`franchise_interest`). Both are faithful readings of the same phrase; the
   accept-set must carry both. `C11-01`'s three entries all anchored on the thing owned, and
   the model stably chose the possessor on all three runs.
2. **Compound forms built from members already in the set.** Where the set holds `invoice` and
   `costs`, it must also hold `invoice_costs`. `C02-03` failed on exactly that compound while
   a sibling run emitting the bare `costs` passed — the same clause scored two ways across two
   runs of the same segment.

**Number is NOT one of these enumerations.** Do not pad a set with plurals: §5 clause 5
normalizes grammatical number on both sides as of v0.33, so a set carrying both is redundant,
not safer.

**ACCEPT-SET BREADTH — UNBLOCKED AND SCOPED (v0.45 — REVIEWER-RULED).** REDESIGN scope item 1's
breadth half was **held pending item 0**, because its shape depended on whether §5 is one
predicate or two. §5.1 rules **two**, and that settles the shape rather than merely releasing the
hold: **breadth acts on the SET, which is the thing §5 clause 5 actually reads, so it is a
pipeline-side lever and the only one in this cluster that can move criterion 2.** A convention on
the *slot* — which annotators argue about — binds no model, since the model never reads this
document; its prompt asks only for *"a short lowercase snake_case label"*.

**Two anchors, and one explicitly disqualified.** The set is authored against (i) §3.6's own
stated **3–6** band and (ii) **the depth range the model actually emits**, measured in
`OBJECT_CLASS_INVESTIGATION.md` §9.2–§9.3: the model emits a head-only (1-token) label **28%** of
the time while **62% of gold items cannot accept one at all** (only 12 of 32 sets carry a
head-only member). Where those coincide clause 5 fails regardless of any convention.
**Disqualified as an anchor: the cold annotator's median.** Cold's `object_class` sets are wider
(median 5 against gold's 3.5) but nothing shows them *calibrated* rather than merely risk-averse,
and the one field where calibration is checkable **inverts** — cold's `action` accept-sets average
3.51 as written and **1.93 once restricted to legal taxonomy verbs, below gold's 2.12, with 3 of
41 holding no legal member at all.** Anchoring on cold would be fitting gold to a single
unvalidated second annotator.

**Both §5-of-the-note hazards carry forward unchanged**: widening is **monotone**, so a breadth
pass between two criterion-2 measurements makes the delta uninterpretable — it runs **before** the
next baseline, or criterion 2 is reported against both the pre- and post-widening sets; and every
widening must be defensible **from the span alone**, stated without reference to any prediction
(§3.4's justification test). **Venue is unchanged: §10's pre-scheduled freeze pass**, whose scope
expands from the three individually-queued widenings (`C02-03`, `C11-01`, `C02-01`) to a
systematic breadth audit. Doing it piecemeal forces a conforming pass per item, which is §22's
blocker.

**BREADTH — RULED v0.58 (§10.1 F5): F1 ONLY, PLUS A FORWARD HEAD-ONLY RULE. NO SYSTEMATIC
RETROACTIVE PASS.** The v0.45 scoping above stands; what is settled here is how much of the set
the audit actually touches, and the answer is measured rather than chosen. **The real gap is
fully accounted for by F1's three already-queued items**, and a systematic pass would spend
effort re-deriving what F1 already captures while risking exactly the over-generalisation §5's
number rule refused when it declined to become a stemmer — clause 5 is the only check on an
open vocabulary, and a set widened item-by-item across 36 items is the cheapest way to hollow
it out.

**What the measurement actually found.** Six locked items fail clause 5 on at least one aligned
run, and they decompose into three mechanisms, not one:

| item | emitted | mechanism |
| :--- | :--- | :--- |
| `C02-01` | `samples` | head-only depth — **no** head-only member |
| `C04-03` | `product` | head-only depth — **has one, and it is the WRONG NOUN** (see below) |
| `E01-01` | `provisions` | head-only depth — **no** head-only member |
| `C02-03` | `invoice_costs` | **F1, already queued** |
| `C11-01` | `principal_interest` | **F1, already queued** |
| `C17-01` | `efforts` | **genuine model error — must NOT be widened** |

`C17-01` is the case that disciplines the whole item: `efforts` is a 1-token label that **no
defensible head-noun reading of the span supports** — the object is virus prevention, not
efforts — so "carry a head-only member" cannot mean "accept any 1-token label the model emits."

**AGAINST INTEREST, and it is the finding that decides the scope: the largest STRUCTURAL breadth
gap is worth ZERO on the in-force criterion today.** The head-only gap reproduces at n=36 —
**13/36 (36%)** of sets carry a 1-token member against the model emitting one **28%** of the
time, so §3.6/Ruling 3's anchor is unchanged by the four items added since. But `C04-03` and
`E01-01` both carry `known_gaps` and sit outside §9.1's in-force denominator, and `C02-01`'s
head-only failure is run 1 only while runs 2–3 already pass clause 5. **Retro-widening the three
head-only items would move the in-force figure by nothing**, while being authored with the
failure list visible — §3.4's prediction-fitting shape for no measured gain. It is therefore
refused, not deferred.

**Where the movement actually is — MEASURED BY A REAL RUN, not hand-computed.** F1's three
queued widenings, applied to a scratch copy of the goldens and scored by `run_scoring.run()`
against the real cassettes and a real database:

| | in-force criterion 2 | movers |
| :--- | :--- | :--- |
| committed baseline | **3 / 9 = 33.3%** | — |
| F1 applied | **5 / 9 = 55.6%** | `C02-01`, `C02-03` |

**EXECUTED v0.62 — AND THE SIZING ABOVE IS A DATED RECORD, RECONFIRMED RATHER THAN ASSUMED.**
The `/9` denominator above predates v0.59's kind-scoping, which moved it to `/10`. F1 was
therefore re-measured against the committed set at execution time rather than carried forward on
the v0.58 arithmetic, and **the `+2` reproduces exactly**:

| | in-force criterion 2 | all-items | movers |
| :--- | :--- | :--- | :--- |
| baseline at execution | `3 / 10 = 30.0%` | `5 / 15 = 33.3%` | — |
| **F1 applied (committed)** | **`5 / 10 = 50.0%`** | **`7 / 15 = 46.7%`** | `C02-01`, `C02-03` |
| rejected alternative (widen **and** restamp) | `3 / 7 = 42.9%` | `5 / 12 = 41.7%` | *none — both movers drop out* |

**The rejected row is the load-bearing one and it was measured, not argued.** Restamping the
three stales their cassettes, so both movers leave the denominator entirely: the numerator does
not move at all and the figure "improves" `30.0% → 42.9%` **purely by shrinking**. That is
exactly the shape F19 refused — *"a published figure improving for no improvement"* — so all
three stamps are **held at `v0.28`**. Scoreability is unchanged across the widening: 36 items,
**15 scored / 21 cassette-unscoreable** before and after, so nothing here is bought by dropping
an item.

**`C11-01` is worth zero exactly as predicted, and that prediction is now confirmed rather than
restated**: its modal outcome stays `PARTIAL`, with the failing-clause list going
`['object_class', 'conditions', 'obligee']` → `['conditions', 'obligee']`.

**A SECOND-INSTRUMENT EFFECT THE v0.58 SIZING DID NOT MEASURE, disclosed here rather than left
to be found.** §3.6.1's v0.45 requirement is that a retroactive edit state its effect on **both**
predicates, and the sizing above priced only §5. Measured at execution: **`K` is UNMOVED at
`14/32`** (verdict `REDESIGN` unchanged) and **in-force `A` is UNMOVED at `7/27`** — but the
**published legacy per-clause profile** would have drifted `5_object` **6 → 5 of 23**, via
`C11-01`, because `A` compares slots by mutual membership and reads gold's set directly where
§5 clause 5 never reads gold's slot. That drift is a change to a **dated, published** run, not to
a current figure, so it is held by the same `PRE_RESTAMP` mechanism §10.1 F11 and F13 already
use, extended to a widening rather than a restamp. **The widening is not weakened and the
published run still reproduces exactly, item by item and clause by clause.**

- **`C02-01`** — `obligor` is its **only** failing clause; the model emits the coordinated
  phrase *"Antares or its Subcontractor"* on every aligned run, which does not resolve in the
  committed `C02` registry and so takes `_party_matches`' unresolved branch, where §3.5.1's
  `obligor_accept_set` is read. **+1.**
- **`C02-03`** — `object_class` is its **only** failing clause, and the repair loop rewrites the
  off-taxonomy `INVOICE` → `PROVIDE`, so clause 2 passes at scoring time and `invoice_costs` is
  genuinely scored rather than being rejected before clause 5 is reached. **+1.**
- **`C11-01`** — **worth zero**, and this is stated first rather than buried: it fails
  `object_class`, `conditions` **and** `obligee` independently, so the widening removes one of
  three failing clauses and changes no verdict. **The item this project has singled out most
  often as the motivating case for breadth is the one F1 widening that cannot move criterion 2.**

**FORWARD RULE (batch 4 onward, RESTAMPS NOTHING): every `object_class_accept_set` must carry a
head-only member — the head noun of the object phrase, standing alone.** Uniform, applied to
every new item without reference to any prediction, which is what keeps it inside §3.4 exactly
as §5's number rule is. Three bounds, each load-bearing:

1. **It is the head noun of the object phrase, not any 1-token label.** `C17-01`'s `efforts` is
   the counter-example: a head-only member is owed for *virus prevention*, and `efforts` is not
   a reading of that phrase at all.
2. **Exempt where the head noun is the item's own action nominal** — §3.6.2's cognate-object
   residue. `C22-01` is the instance: its only available head-only label is `notice`, which
   §3.6.2 rules is the document's own name for the thing and not a restatement. The exemption is
   written here in advance precisely so this does not resurface as F3's shape did.
3. **It is PARTLY auditable after authoring — more so than a depth convention, and NOT fully.
   This is stated at its real strength because a first draft of this ruling overstated it, and
   the item that falsifies the stronger claim is `C04-03`.** §9.4's blocker — neither annotator
   records the object noun phrase a label was built from — defeats a *depth convention on the
   slot* outright, because "keep the head" is stated against an anchor gold does not store. A
   head-only **member** requirement escapes it only in part. What IS mechanical: whether a
   1-token member exists, and whether its token appears in the span. What is NOT: whether it is
   the head noun **of the object phrase** rather than some other noun the span happens to
   contain.
   **`C04-03` is the worked counter-example, and it passes the mechanical check while still
   failing clause 5.** Its set carries `goods` — 1 token, and genuinely present in the span
   (*"the shipped **goods**"*). But the object phrase is *"Each quantity of Miltenyi
   **Product(s)**"*, so the head noun is `product`, the model emits exactly `product`, and the
   set holds `product` only inside the 2-token `miltenyi_product`. A rule reading "carry any
   1-token span-present member" would therefore mark `C04-03` **compliant** and change nothing
   about its failure. The rule means the head noun of the object phrase, and **that residual
   judgment is genuinely unsolved, not merely unstated** — it is §9.4's blocker reaching the
   breadth item too, in a weaker form than it reaches F6.

**Locked items are NOT re-authored against this**, per §3.6's own forward-only clause, and the
freeze pass's breadth scope is hereby **reduced back to F1's three items** rather than expanded
to a systematic audit.

**DEPTH — SCOPED TO `A`, AND STILL UNWRITTEN (v0.45 — REVIEWER-RULED).** The specificity/depth
question (`C06-01` `adequate_assurance_of_future_performance`/`adequate_assurance`, `C13-01`
`pertinent_records`/`records`, `C14-01` `withholding_tax`/`taxes`) is ruled to be **§5.1 `A`'s
scope and nothing else** — a convention on which label occupies the *slot*. Consequences, stated
so the scope cannot later be misread as larger than it is:

- It **cannot** constrain criterion 2, now or ever, because §5 clause 5 never reads gold's slot.
  Anything written here governs annotator agreement and any §7 re-run.
- Its **pipeline half does not exist separately** — it collapses into the breadth item above
  (`OBJECT_CLASS_INVESTIGATION.md` §9.3), which is where set coverage of the model's real depth
  range is handled.
- The **comparison-rule shape stays dead**: head-only matching was falsified by measurement
  (§9.5 — it buys one legitimate depth fix by erasing three real distinctions, including the
  `self_`/`third_party_` pair §4.3.2's naming convention exists to keep apart).

**No depth convention is written here, deliberately.** §9.4's precondition is unmet: neither
annotator records the object noun phrase a label was built from, so any depth rule
("keep the head", "keep head plus restrictive modifiers", "keep the whole NP") is stated against
an anchor gold does not store, and is therefore **checkable at authoring time and unverifiable
afterwards** — a limitation that now also attaches to §3.6.1. Writing a rule whose compliance
cannot be audited across the locked set would be the shape of guarantee this project has
repeatedly had to undo. **Open, with its cost stated: three items, all batch-3 and cassette-less,
so writing it later is as cheap as writing it now.**

**This rule is forward-only and restamps nothing.** It governs items annotated from batch 3
onward. Locked items are not re-authored against it — that is the freeze pass's job (§3.4's
exception, §10). **Scope note added at v0.44: this forward-only clause governs the two
enumerations above and nothing else.** §3.6.1 is retroactive and says so in its own text; the
two are different in kind, and the difference is argued there.

### 3.6.1 `object_class` must not encode `action`, `obligor` or `obligee` (v0.44 — REVIEWER-RULED, RETROACTIVE)

`object_class` names **the thing the obligation is about**. It must not carry material whose
content is already the value of clause 2 (`action`), clause 3 (`obligor`) or clause 4
(`obligee`) for the same item.

**The restatement test.** Take the object noun phrase — the phrase in `span_text` naming what
the duty acts on, the same phrase `prompts/extraction/v3.yaml` asks the model to record as
`object_raw_text`. Identify its head noun. For each remaining token group in a candidate label,
ask: **does it name the duty type or a party, rather than a property of the thing?** If it does,
it is restated material and does not belong in the label.

**Two carve-outs, both load-bearing, both derived from real locked items.**

1. **A token that appears in the span as part of the object's own name is never a restatement**,
   even where it shares a root with the item's `action`. `C02-01`'s span reads *"…as **retained
   repository samples**…"* and `C14-01`'s reads *"…including **withholding taxes**…"* — both
   label the object by the name the document itself gives it, and both were checked against this
   rule at v0.44 and cleared. The test is **content-relative to this item's own field values and
   its own span**, never a string blacklist against the `ACTIONS` list. §3.6's own enum-2 example
   `invoice_costs` clears for the same reason: `invoice` there names a document, not the act, and
   `C02-03`'s `action` is `PROVIDE`.
2. **§4.3.2's `self_` / `third_party_` naming convention is unaffected.** Those prefixes name
   *whose conduct* the object concerns in a flow-down split; in `C04-05` the third party is
   neither the obligor nor the obligee. A prefix falls foul of this rule only when it reproduces
   **this item's actual `obligor`/`obligee` value**, as `distributor_` does in `C10-02`.

**Why this is a CORRECTION and not a convention — the argument that makes it retroactive.**
§5 is conjunctive, so a label that restates the `action` makes clauses 2 and 5 **co-vary**: one
judgment gets scored twice. An item can lose two clauses for a single mistake and gain two for a
single lucky guess. That is a defect in the instrument rather than a preference between two
faithful labels, and it is wrong under *any* specificity convention — which is exactly what
distinguishes it from §3.6's two enumerations. An older item authored without those is merely
narrower; an item violating §3.6.1 is measuring the wrong thing. **It is also detectable without
reference to any prediction**, so applying it retroactively raises no §3.4 freeze-rule question.

**Scope, and the asymmetry between the slot and the set — this is the part that constrains the
rule, and it was settled by measurement.**

- **The slot rule is a correction and applies retroactively.** §5 clause 5 never reads gold's
  slot value at all (it tests `prediction ∈ accept_set`), so correcting a slot has **zero**
  effect on criterion 2 and cannot fit anything to a prediction. It affects annotator
  comparison only.

  > **CORRECTION (v0.45): "free" was the wrong word for this, and only "free on the pipeline
  > side" was ever established.** The bullet above is accurate as written — the correction is to
  > how the ruling was *summarised*, in v0.44's changelog entry and commit message, as a slot
  > half that is *"retroactive and free."* It is free of any effect on criterion 2. It is **not**
  > free of effect on the other predicate, because §5.1's `A` compares the **slot** — which is
  > exactly the field this rule changes — so a "free" retroactive edit moves a published
  > measurement. Measured rather than inferred: restamping `C10-02` flipped its clause-5
  > comparison against the sealed cold output from *disagree* to *agree*, moving the published
  > clause-level profile's `object_class` count from **6 to 5** of 23. **K itself did not move**
  > (`C10-02` still disagrees on clauses 2, 3 and 4, so it stays one of the 14) and no verdict
  > changes — this is a real but bounded effect, and it is stated at that size rather than
  > inflated. **The rule stands unchanged; what changes is the disclosure owed with it.**
  >
  > **A second, separate defect in this rule surfaced at v0.45's close-out and is NOT fixed
  > here: §3.6.1 CONFLICTS with §4.3.2's shared-root naming convention at `C04-04`** (`action =
  > USE` against `object_class = self_compliant_use`), asymmetrically, on whichever half of a
  > flow-down split has the root as its own action verb. It is a rule conflict rather than a bad
  > label, it is reproducible by any future §4.3.2 split on a taxonomy-verb root, and the v0.44
  > §10 screen missed it — its **second** recorded miss. Tracked as **§10.1's item F3**, with the
  > three candidate resolutions and their costs stated there.
  >
  > **RESOLVED v0.48 (§10.1 F3) — §3.6.1 does NOT yield; §4.3.2's root choice does.** The ruling
  > and both restamps are in **§4.3.2**, not here, because what changed is a *naming convention*
  > and not this rule: §4.3.2 now constrains the shared root so neither half's label restates its
  > own item's `action`, and `C04-04`/`C04-05` move to `self_regulatory_compliance` /
  > `third_party_regulatory_compliance`. **Nothing in this section is amended by that ruling** —
  > it stands categorical, and it stayed categorical because that is precisely why it won. One
  > premise of the conflict was also false and is corrected there: §4.3.2 *recommends* its
  > convention, it does not require it.
  >
  > **The v0.44 screen was re-run at v0.48 against all 32 items and validated first**, against 12
  > known answers including both this section's own corrected instances, `C04-03`'s retained
  > `product_delivery` member, and `C10-02`'s documented `_listing` blind spot. Its first draft
  > failed two of the twelve — it missed `deliver`→`delivery` and `indemnify`→`indemnification`,
  > both nominalisations of verbs this very section has already ruled on — and was corrected
  > before being trusted, Standing Principle 7 applied to a re-run of the screen that principle
  > was already attached to. **Result: after the two restamps, `C04-04` is cleared and the only
  > remaining slot-level hits in the whole set are `C02-01` and `C14-01`, both carve-out 1 clears
  > already adjudicated at v0.44.** The screen's stated limitation is unchanged — it is still a
  > lower bound, still blind to an item whose label restates a *real* verb `action` does not hold,
  > and the by-hand re-run against the §8.8 items is still owed at the freeze pass.
  >
  > **A THIRD defect in this rule is now filed rather than fixed: it tests the `action` SLOT
  > VALUE only, and not `action_accept_set`.** The v0.44 screen swept each item's `action`,
  > `obligor`, `obligee` and `obligor_accept_set` — the action accept-set was never in it. The
  > co-variance argument that makes this section a correction runs through the accept-sets, since
  > §5 clause 2 tests *membership*, not slot equality.
  >
  > **MEASURED, AND THE FIRST MEASUREMENT WAS WRONG — the corrected numbers are these.** Across
  > all 32 items, the accept-set screen finds **exactly one instance, and it is the same item
  > before and after F3**: `C04-04`'s *old* slot `self_compliant_use` restated `COMPLY` (via
  > `compliant`) as well as `USE`, and its new slot `self_regulatory_compliance` restates `COMPLY`
  > via `compliance`. **Exposure was 1 before v0.48 and is 1 after.** F3's root choice therefore
  > neither creates this hazard nor removes it — it **inherits** one that was already there, which
  > is a materially weaker objection to the chosen root than the one first written down.
  >
  > **The first pass reported ZERO, and that was a detector failure, not a fact.** The screen's
  > stemmer generated `complyance` rather than `compliance`, so `COMPLY` → `compliance` was
  > invisible to it; the miss surfaced only because the automated count contradicted a claim
  > reached by reading the label. **This is the THIRD nominalisation miss by this same screen in
  > one session** — `deliver`→`delivery` and `indemnify`→`indemnification` were the other two, both
  > caught by the known-answer gate before any count was trusted, this one caught by a
  > contradiction with prose. All three are the same `y`/`e`-boundary family. Standing Principle 7,
  > and specifically its *"a clean-looking result is not evidence until you have checked what it
  > does on a case whose answer you already know"* clause: **a zero is exactly as much a detector
  > output as a positive count, and reads more reassuringly.**
  >
  > Extending this rule to accept-sets is a retroactive rule change and is **§10.1 F12**,
  > deliberately not decided inside F3.
  >
  > **Forward requirement.** Any retroactive slot edit states its effect on **both** predicates,
  > and "free" is never used unqualified for either. §5.1 §A2 is why: the slot is unread by §5
  > and read by `A`, so the two predicates have *opposite* sensitivities to exactly this kind of
  > edit, and a single word cannot honestly cover both.
- **The set rule is WIDENING-ONLY: an accept-set must contain at least one member that names
  the object with no restated material.** **Scope EXTENDED at v0.58 (§10.1 F12) — "restated
  material" is read against the whole `action_accept_set`, not the `action` slot value alone;
  see §3.6.2.** A member is **never removed** by this rule. The
  reason is measured, not stylistic: `C04-03`'s set carries `product_delivery` (against
  `action = DELIVER`), and `C04-087` run 2 **emits exactly `product_delivery`**. Stripping
  restating members retroactively would therefore flip a currently-passing clause 5 to failing
  — a **narrowing made with the prediction already visible**, which is §3.4's prohibition
  running in the more dangerous direction, since narrowing can only manufacture failures.
  Widening-only is monotone and cannot.
- **Retroactive widening is confined to items with no recorded cassette.** For `C10-01` and
  `C10-02` there is *no prediction in existence* — `C10-016` was never recorded — so the
  widening is provably not prediction-fitted. For any item that **is** cassette-backed, a
  §3.6.1 widening waits for §10's freeze pass under §3.4's bounded exception, alongside the
  widenings already queued there.

**The v0.44 re-check across all prior batches (§10's requirement), logged rather than asserted.**
All 32 locked items were screened, every `object_class` slot value and every accept-set member,
against each item's own `action`, `obligor`, `obligee` and `obligor_accept_set`. Four candidates
beyond the two rulings were adjudicated individually and **all four cleared**: `C02-01` and
`C14-01` under carve-out 1 above; `C22-02` as a detector false positive (`license`, the thing
granted, prefix-matching the obligee `the Purchaser Licensees` — and its `action` is `ENSURE`,
so `_grant` restates nothing either); `C04-03`, whose **slot** `product_shipment` is clean, with
its `product_delivery` accept-set member retained under the widening-only rule above.

**Standing Principle 7 note on that screen, recorded because it failed in the instructive
direction.** The screener matches action nominalizations by stem, and **it did not flag
`C10-02`'s `_listing`** — the item's `action` is `ESTABLISH` while the real verb is *"add"*
(§8.8), so no stem could match. The violation was already known from the investigation, which is
the only reason the miss was visible. **The screen is therefore a lower bound on §3.6.1
violations, not a census**, and specifically it is blind to any item carrying an
`action_not_in_taxonomy` tag, where the label may restate the *real* verb while `action` holds a
different one. Re-run it by hand against the §8.8 items at the freeze pass.

**The two corrected instances (v0.44).**

| item | field | was | now | restated material removed |
| :--- | :--- | :--- | :--- | :--- |
| `C10-01` | slot | `product_liability_indemnification` | `product_liability` | `_indemnification` restates `action = INDEMNIFY` |
| `C10-02` | slot | `distributor_insurance_certificate_listing` | `insurance_certificate` | `distributor_` restates `obligee`; `_listing` restates the real verb *"add"* |

Both accept-sets gain their corrected slot value and keep every existing member. `C10-01`
already satisfied the set rule before this amendment — `design_defect_liability` carries no
restated material — so **only its slot changed**; `C10-02`'s set satisfied it nowhere (all three
members restate: `_listing`, `_addition`, `_designation`), so `insurance_certificate` is added
under the widening-only rule.

**A named, deliberate residue.** The violating members stay in both sets, so the instrument
still *admits* a prediction that duplicates a scored field — it simply no longer *requires* one.
Removing them is a narrowing and belongs to the freeze pass, not here. Recorded so it is a known
cost rather than an oversight.

**What this rule does NOT settle.** It says nothing about how specific a label should be once
the restated material is gone — `product_liability` versus `liability` is the **depth** question,
which is open and separately scoped. The slot corrections above therefore strip **only** the
restating tokens and change nothing else, so that the depth ruling stays unprejudiced.

#### 3.6.2 §3.6.1 reaches the whole `action_accept_set`, not the `action` slot alone (v0.58 — REVIEWER-RULED, §10.1 F12, RETROACTIVE, WIDENING-ONLY)

**The rule.** Wherever §3.6.1 says an `object_class` label must not restate the item's
`action`, read `action` as **every member of that item's `action_accept_set`**, not its slot
value alone. Both halves of §3.6.1 inherit the wider scope, with their existing asymmetry
intact: the **slot** rule is a correction and reaches back; the **set** rule stays
**widening-only** — a member is never removed, ever, for the `C04-03` reason §3.6.1 already
gives and which this ruling does not disturb.

**Why the narrower scope was incoherent with §3.6.1's own justification.** §3.6.1 is a
*correction* rather than a convention because §5 is conjunctive and a label restating the
`action` makes clauses 2 and 5 **co-vary** — one judgment scored twice. But clause 2 does not
test slot equality; it tests `prediction ∈ action_accept_set`. So the co-variance the section
exists to remove runs through **membership**, and a screen that swept only the slot was
measuring a narrower thing than the argument it was written to serve.

**Exposure is THREE items, not one, and the record's "exactly ONE" was scope-correct but
incomplete.** The screen is a 2×2 grid and only three cells had ever been filled:

| | label = **slot** | label = accept-set **member** |
| :--- | :--- | :--- |
| verb = `action` **slot** | v0.44 scope — swept | v0.44 scope — swept |
| verb = accept-set **member** | **F12's measured 1: `C04-04`** — reproduces exactly | **NEVER MEASURED: `C04-01`, `C14-01`** |

- `C04-01` member `royalty_payment` restates `PAY`, an accept-set verb; the slot is `REIMBURSE`.
- `C14-01` member `payment_deduction` restates `PAY`; the slot is `WITHHOLD`.

F12's own `1 → 1` statement about F3 is a **slot-side** claim and is untouched — `C04-04`
reproduces exactly. What was never measured is the member × accept-set-verb cell.

**COST: ZERO, measured rather than asserted.** Screened across all 36 locked items, **35 of 36
already satisfy the extended set rule** — each carries at least one member restating no
accept-set verb and neither party. The single exception is `C22-01`, and its hit is against its
own **slot** verb, i.e. inside v0.44's scope and outside F12's; it is adjudicated below and
clears. **So the extension restamps no item, stales no cassette, removes no member, and moves
no published figure** — in-force criterion 2 stays `3/9 = 33.3%`, confirmed by a real
`run_scoring.run()` before and after rather than by hand.

**The screen was gated on 12 known answers before any count was read off it** (Standing
Principle 7), including all three nominalisation misses this same screen has already made in
this project — `deliver→delivery`, `indemnify→indemnification`, `comply→compliance`. It is a
hand-authored forms table, **deliberately not a stemmer**: every one of those misses was a
stemmer `y`/`e`-boundary artifact, so the fix is to stop stemming rather than to stem better.

##### `C22-01` — the explicit carve-out 1 adjudication, and a FOURTH nominalisation miss

**`C22-01`'s slot is `notice` and its `action` is `NOTIFY`.** That is a slot-level §3.6.1 hit
inside the **v0.44 screen's own declared scope**, and §3.6.1's v0.48 re-run states that *"the
only remaining slot-level hits in the whole set are `C02-01` and `C14-01`"*. `C22-01` is not
among the four candidates it logs as adjudicated. **It is a fourth miss by that screen, and it
is a DIFFERENT FAMILY from the other three**: `notify → notice` is suppletive, not a `y`/`e`
boundary, so no stemmer of any kind reaches it and "stem more carefully" would not have caught
it. Recorded as a miss rather than folded into the ruling it produced.

**It CLEARS under carve-out 1, and the reason is the carve-out's own: the span itself names the
thing `notice`.** The span reads *"Each party giving any **notice** required or permitted under
this IP Agreement will give the **notice** in writing"* — the document's own word for the
object, twice, exactly as `retained repository samples` and `withholding taxes` are in
`C02-01` and `C14-01`. Carve-out 1 is content-relative to this item's own span, never a string
blacklist against `ACTIONS`, and on that test `notice` is the object's name and not a
restatement of the duty type.

**Stated as the hardest instance carve-out 1 has faced, rather than left as an implicit pass.**
It is harder than either precedent on two axes at once. `withholding_tax` and `retained_sample`
put the restating token on a **modifier** over a distinct head noun, so a head-only label
(`tax`, `sample`) is available that restates nothing; `notice` is a **1-token label whose entire
content is the action nominal**, so no such escape exists. And it is the **only item in the set
with no member free of restated material** — all three of `notice` / `written_notice` /
`contract_notice` carry it. The set rule is satisfied not by a clean member but because, on this
item, there **is** no restated material to be free of.

**The residue this exposes is ACCEPTED, not a defect to be designed around.** For
cognate-object obligations — `NOTIFY`/notice, `GRANT`/grant, `REPORT`/report — clauses 2 and 5
co-vary **irreducibly**, because the object of the duty simply *is* the action's own nominal and
no faithful alternative label exists. Forcing a non-cognate label to break the co-variance would
buy instrument independence with an unfaithful annotation, which is the worse trade for a gold
set whose whole purpose is faithfulness. **So §3.6.1 bounds the co-variance defect; it does not
eliminate it, and this section says so rather than letting a future reader infer that a clean
screen means clean independence.** Carve-out 1 is doing exactly its intended job here.

**Forward consequence for §3.6's head-only rule.** A head-only member and this residue collide
on precisely these items: `C22-01`'s only available head-only label **is** its action nominal.
§3.6's v0.58 head-only requirement therefore carries an explicit exemption pointing here — named
in advance rather than discovered as F3's conflict was.

### 3.7 `temporal` — one of five forms, or `null`

Annotate the form and its constituents:

| Form | Example | Constituents |
| :--- | :--- | :--- |
| `WITHIN` | "within 30 days of receipt" | amount, unit, trigger |
| `BY` | "by 2027-03-01" | date or alias |
| `EVERY` | "every 30 days" | amount, unit |
| `DURING` | "during 2027-01-01..2027-12-31" | start, end |
| `RELATIVE_TO_TRIGGER` | "after the Effective Date" | direction, trigger |

`temporal = null` **only** when the obligation genuinely carries no timing phrase. A
vague phrase ("promptly", "as soon as practicable") is annotated as `null` **with
`annotator_notes` recording the phrase** — v1's typechecker cannot distinguish vague-
temporal from no-temporal by design (`typecheck.py`'s module docstring), so gold must not
pretend to either.

**Known-gap forms (§8) are annotated normally.** Do not avoid them.

#### 3.7.1 Two redaction tags, because they are two different facts (v0.13)

Confidential-treatment redactions come in two shapes, and collapsing them would destroy
real information — the same reason §14.1 keeps `AMBIGUOUS` and `UNCERTAIN` strictly apart.
**Measured across the corpus: 155 embedded occurrences against 85 whole-clause ones, over
96 segments.** Both are common; neither is a corner case.

| Tag | The fact it records | Shape in the document |
| :--- | :--- | :--- |
| `redacted_value` | **A constraint of this kind exists; its magnitude is unknown.** | The clause survives and its wording establishes what kind of constraint it is; only the operative value is withheld — *"At least \*\* before the \*\* of each Calendar Quarter"* |
| `redacted_clause` | **Whether an obligation exists here at all is unknown.** | An entire clause or sentence is replaced, leaving nothing to read — *"…unless otherwise mutually agreed. \[\*\*\] ."* |

**`redacted_value` — annotate the item.** The obligor, action and object survive, so the
obligation is real and annotatable. Set the affected field to `null`, name that field in
`missing_fields`, `known_gaps` gains `"redacted_value"`, and record the literal phrase in
`redacted_phrase` (§8.1). **Do not set `underspecified` on account of the redaction (v0.28)** —
§3.9's trigger list is closed and a missing temporal is not in it (§15.3).

**`redacted_clause` — do not annotate an item for the redacted clause.** There is no
obligation to annotate; asserting one would be fabrication, and asserting its absence would
be equally unfounded. Other obligations in the same segment are annotated normally. The
segment is tagged `redacted_clause` at segment level so the gap is visible downstream.

**Precedence when combined with another tag (v0.22).** `redacted_clause` is the one tag
whose semantics differ from every other: it removes a span from **both** criteria's
denominators as unscoreable, rather than merely flagging it. If it ever appears in a
`known_gaps` list alongside another tag, **unscoreable dominates** — the item leaves both
denominators regardless of what else it carries. This cannot arise under the rule as
written (a `redacted_clause` is tagged at *segment* level and no item is annotated for it),
but the list format makes the combination expressible for the first time, so the precedence
is stated rather than left to be discovered.

**The scoring consequence, which is the real reason this needs its own tag.** A
whole-clause redaction makes the ground truth for that span *unknowable*, not merely
absent. So over a `redacted_clause` span the pipeline's output cannot be scored in either
direction: an extraction there is **not** counted as a spurious extraction, and the absence
of one is **not** counted as a `MISSED`. Both are excluded from criterion 1b's and
criterion 2's denominators and reported separately as an unscoreable count. Tagging these
as `redacted_value` would have silently pushed 85 unknowable spans into a denominator as
though they were known-empty — which is precisely the information loss this split
prevents.

### 3.8 `conditions`

A list of verbatim condition phrases from within `span_text`. Order-insensitive but
**count-sensitive** when scored: two conditions in gold require two `Condition` entries in
the output.

Do **not** split a single condition string on internal `AND`/`OR` — `ir_compile.py`
deliberately does not do this, and gold must test what the extractor produces, not ask
the compiler for behavior it doesn't have.

**A reviewable-standard phrase is NOT a `conditions` entry (v0.54 — REVIEWER-RULED, first
instance: `C04-06`).** A phrase that states the **standard by which a party's exercise of a
right or duty is judged** — *"acting reasonably"*, and by the same logic *"in good faith"*,
*"to its reasonable satisfaction"* — governs **how** the act may be performed, not **whether**
the obligation applies. `conditions` holds the circumstances the obligation *depends on*, so a
standard belongs in neither the list nor its count. `C04-06`'s *"Miltenyi, **acting reasonably**,
reserves the right to defer…"* is annotated `conditions: []`, and the phrase does its real work
in **§2.5.1**, where it is that section's own named discriminator against unreviewable discretion
(*"sole business judgment"*) and is what makes the clause eligible at all. **The same phrase
deciding eligibility and being excluded from `conditions` is the point, not a tension:** §2.5.1
asks whether the clause can ever be checked, §3.8 asks what must be true before it bites. Keep
`conditions` for the latter. Recorded so the next instance is decided by citation rather than
re-derived — no locked item before `C04-06` had reached the question.

### 3.8.2 Where a condition quote starts, and when two phrases are two entries (v0.33)

Two conventions §3.8 never fixed, each of which cost a real clause-7 failure in the first
scoring run. **Both are forward authoring rules: they govern items annotated from batch 3
onward, restamp no locked item, and no cassette goes stale.**

**Rule A — the quote begins at the qualifier's own introducing marker, exclusive of any
coordinating adverb or conjunction that merely attaches it to the previous clause.** Quote
from `provided that`, not from `further provided that`; from `if`, not from `and if`. The
excluded words (`further`, `and`, `also`, `moreover`) join the qualifier to its neighbour and
say nothing about the circumstance itself.

*The failure that produced it.* `C04-01`'s gold entry reads *"**further** provided that amounts
owed…"*; the model emitted *"provided that amounts owed…"* — identical but for that one leading
word, **97.8% string similarity, and a clause-7 failure on all aligned runs**, because clause 7
is exact equality after whitespace normalization.

**This is recorded as a SYMMETRIC ambiguity, and the rule does not pretend otherwise.** Both
strings are verbatim substrings of the segment and §3.8 gave no rule for where a qualifier
quote begins, so gold's inclusion of `further` was **arbitrary, not correct**. Rule A picks a
convention for future items; it does **not** establish that the model was wrong, and it must
not be cited as evidence of an extraction defect. The alternative — changing the prompt to
match gold's arbitrary choice — was considered and rejected as fitting the model to an
accident.

**Rule B — adjacent conditional phrases are separate entries, one per syntactically distinct
phrase, even when juxtaposed with only a comma and no conjunction.**

*The failure that produced it.* `C11-094` opens *"If the Principal is a natural person, upon the
death or mental incapacity of a Principal, …"* — two distinct circumstances, annotated as two
entries. The model emitted them as **one** comma-joined string in runs 1 and 3 and as **two** in
run 2: unstable 2:1 against gold on byte-identical input at temperature 0.

**Rule B is NOT §17.2's boundary, and the two must not be conflated.** §17.2 declines to split
`and`/`or` **inside** one condition, because `ir_compile.py` deliberately does not do that and
gold must test what the extractor produces. Rule B concerns two **separate** phrases that were
never one condition — no internal boolean is involved, and nothing is being asked of the
compiler.

**Neither rule is validated against model behaviour, and neither may be assumed to fix
anything.** Whether the extraction prompt can be worded to produce either convention is a fact
about the model, settleable only by a live probe — see the Tier-B probe tracked in CLAUDE.md
against segments `E07-010`, `C11-094` and `C04-117`. Until that probe runs, these rules make
**gold's** side of the convention explicit and nothing more.

> **THE PARAGRAPH ABOVE IS A DATED RECORD AS OF v0.67 — THE PROBE HAS RUN (§10.1 F31(1),
> 2026-10-06), AND IT SETTLES THE TWO RULES DIFFERENTLY. Left as written per the
> corrections-are-new-text discipline; this is the correction.** Full record and the 9 probe
> cassettes: `apps/brain/evals/probes/conditions_v4/`.
>
> **RULE B IS VALIDATED. `v4` conforms on 3 of 3 runs on every pair tested, with no instability**,
> against a `v3` baseline of 1 of 3 unstable — `C11-094` pair 1 (`MERGED` 2/3 → `CONFORM` 3/3),
> pair 2 (`DROPPED` 2/3 → `CONFORM` 3/3) and the **hold-out** `E02-010` (`MERGED` 2/3 →
> `CONFORM` 3/3). **The hold-out's own `v3` baseline FAILS, which is what makes its pass mean
> anything**, and `C11-02`'s single-condition **negative control stays one entry**, so the wording
> did not simply make the model split everything. **What this licenses is ACHIEVABILITY on cases
> selected because they fail today; `E02-010` is the only generalisation evidence and it is ONE
> segment, not a rate.**
>
> **QUEUED FOR THE §10 FREEZE PASS, ADDED 2026-10-08 BY `C14-095`: RULE A HAS NO STATED EXTENT FOR A
> COMPOUND MARKER, AND THE FIRST ONE HAS NOW BEEN ANNOTATED.** Rule A says the quote begins at the
> qualifier's own introducing marker, **exclusive of any coordinating adverb or conjunction that
> merely attaches it to the previous clause** — its worked examples being bare `if` against `and if`,
> and `provided that` against `further provided that`. `C14-07`'s condition opens on the **compound**
> marker *"**if and to the extent** such record retention is required by tax or similar authorities…"*,
> where the `and` is **INTERNAL to the marker** rather than attaching the qualifier to a neighbour —
> so Rule A's exclusion does not bite, and the entry was begun at `if`, taking the whole compound
> phrase. **That reading is defensible and is NOT what Rule A says**, because Rule A's exclusion test
> is stated over *coordinating* words without distinguishing a marker-internal `and` from an
> attaching one. **WHY IT IS A FREEZE-PASS ITEM RATHER THAN A ROW OR AN AMENDMENT NOW: the answer
> does not change any locked item's disposition today** — `C14-07`'s entry is the only instance, its
> extent was reasoned from the removal test and recorded in full, and conforming it later is a
> quote-extent edit of exactly the kind §10's conforming pass exists to batch. **It is also the same
> class of question as Rule A's OWN still-open gold-side fix** (the v0.67 probe established that
> `C04-01` does not conform to Rule A and that the fix is gold-side at the freeze pass), so the two
> belong in one pass rather than being settled piecemeal. **DO NOT re-derive this from `C14-07`'s
> notes**: the item records the reasoning, this records that it is queued.
>
> **RULE A NEEDED NO CALL, AND ITS PROBE QUESTION WAS MIS-SCOPED — which is a correction to this
> section's own framing, not just to its status.** Replayed from the committed `v3` cassettes at
> `C04-117`, the model **already emits Rule A's convention on 3 of 3 runs, byte-identically**
> (`provided that amounts owed…`, no leading `further`), and emits gold's `further` form zero
> times. So the question is not whether the prompt can produce the convention — it does, unprompted
> — but whether **gold** conforms, and `C04-01` (locked at **v0.28**, four versions before Rule A
> existed, so §10.2 does not reach it) does not. A prompt change could only have made this worse,
> which is what this section already said when it rejected that change as *"fitting the model to an
> accident"*. **The fix is gold-side conforming at the §10 freeze pass.**
>
> **CLOSED 2026-10-06 — commit `812ad45`, CI run
> [37463404290](https://github.com/Arrkkkk/obligo/actions/runs/37463404290) green on
> `workflow_dispatch`: real pytest summary `711 passed, 16 skipped`, zero `FAILED`/`ERROR` lines,
> zero non-`success` steps, `headSha` confirmed `812ad459f51d32d2f9923a0d9482a90e3c44db28`. The
> count reconciles `692 + 18 + 1 = 711` against the chain's own baseline and was forecast before
> the run, and the chain record itself (`7bd9e6c`) is green at the identical `711 passed, 16
> skipped` on run [37465776645](https://github.com/Arrkkkk/obligo/actions/runs/37465776645). The
> probe's own results commit (`da2b3db`) is red on a defect of this session's making
> — a consolidation test pinning the queue's live total broke when F34 was added — recorded as red
> in CLAUDE.md rather than folded into "covered".
>
> **`v4` IS NOT ACTIVATED and a pass does not license activating it.** `registry.yaml` is
> byte-unchanged at `extraction: default: v3`; the probe injected `v4` directly, so no gold
> cassette went stale. The flip is Tier C — it stales all 35 gold cassettes at once and `C17-021`
> run 3 is unobtainable (§6.1) — and it now has a **second, measured** precondition: see §10.1
> **F34**, `v4`'s observed `temporal_raw` side effect on a field its text never mentions.

**What makes a phrase a condition (v0.28 — F8).** A `conditions` entry states a **circumstance
under which the duty applies**. A phrase that restricts **which instances of the object** are
covered belongs to the object, not to `conditions`.

**Removal test.** Delete the phrase. If the **duty** now applies in circumstances it previously
did not → **condition**. If the duty is unchanged and only the **set of things it covers** is
broader → **object scope**, and it is not a `conditions` entry.

| phrase | verdict |
| :--- | :--- |
| *"in connection with any action, suit or other proceeding"* (probe `E05-P1`) | **object scope** — the duty to indemnify is unchanged; only the covered Damages broaden |
| *"giving any notice required or permitted under this IP Agreement"* (`C22-01`) | **condition** — without it the duty applies to every party at all times |
| *"upon reasonable notice and approval by TIBCO"* (`E07-01`) | **condition** |
| *"solely to the extent Miltenyi's exercise of rights … is required"* (`C04-01`) | **condition** |

**This matches the extraction prompt's own field definitions**, which is what gold must predict:
`prompts/extraction/v2.yaml` asks for `object_raw_text` as *"the literal phrase from span_text
**naming** that object"* and `condition_raws` as *"a list of literal 'if'-type conditional
phrases … that this obligation depends on."* A scope modifier on the object is neither, so a
correct extraction emits it in neither field — and gold annotating it as a condition would score
a correct extraction wrong on §5's count-sensitive clause 7.

**Verified against every existing entry: all 8 `conditions` entries across the 18 locked items
pass the removal test as conditions, and none is an object-scope phrase.** The test overturns
nothing. Measured exposure for the class it settles: obligations carrying an
`in connection with` / `arising out of` / `relating to` post-modifier occur in **93 pool
segments (6.0%)**.

### 3.8.1 Routing a trailing qualifier (v0.28)

A qualifier attached to an obligation has **three** possible destinations, and through v0.27
no rule chose between them: an ordinary `conditions` entry (§3.8); a carve-out dropped from
`conditions` and tagged (§8.2); or a **second gold item** (§4.3). §8.2 covered exactly one
marker word. The locked set had already made this choice twice by intuition — `C14-01` routed
*"(unless an exemption is provided)"* to destination 2, `C04-01` routed *"further provided that
amounts owed … are actually paid"* to destination 1 — both defensible, neither citable.

**Marker words do not decide the destination.** Apply in order.

**Branch 1 — would this qualifier, standing alone, be an obligation-bearing clause under §2
and §3.2?** A real deontic undertaking borne by a party — or by an unstated agent under
§3.5.3 — is a **separate obligation**: split under §4.3 and annotate it as its own item, or log
it as a §2 exclusion if it fails eligibility alone. It does **not** go in `conditions`.

*Not branch 1:* a future fact about the agreement (§3.2 — *"the Gas shall be deemed 'dry'"*);
an interpretive or savings provision with a non-party subject (§8.8's class — *"nothing in this
Section shall limit…"*, *"no such severability shall be effective…"*); a conditional clause
using the archaic conditional `shall` (*"if a claim shall be made against the other parties"*).

**Branch 2 — does it state a circumstance under which the duty applies?** (affirmative) →
**one verbatim `conditions` entry** (§3.8). Internal `and`/`or` stays unparsed (§17.2).
— `C04-01`.

**Branch 3 — does it state a circumstance that removes or narrows the duty?** (negative
carve-out) → `conditions` does **not** receive it; `known_gaps` gains
**`exception_unsupported`**; the full carve-out is recorded verbatim in `annotator_notes`; the
span still contains it per §3.1. — `C14-01`.

**Branch 1 is tested first.** A qualifier carrying its own obligation is an obligation whatever
marker introduced it, and misfiling one as a condition loses an entire item — the loss §8.4
already refuses to accept for mutual obligations.

**Why branch 1 delegates rather than applying its own test (F3, §20.4).** Two earlier drafts
failed. *"Has its own subject and modal"* has a measured **63.3% false-positive rate**
(hand-classified seeded sample, n=30: 11 genuine against 19 interpretive/definitional).
*"Predicates a deontic modal of a party subject"* wrongly rejects agentless passives that
§3.5.3 explicitly admits as obligations. Delegating to §2, §3.2, §3.5.3 and §8.8 — which
already decide what counts as an obligation-bearing clause — survives both cases and adds no
fourth independent judgment.

**Why branch 3 drops rather than absorbs.** `packages/ir-spec/SPEC.md` §6: an `UNLESS`
*"must never be silently dropped, and never silently absorbed into `condition` as if it had
been an `IF` clause. Silently discarding a legal carve-out is a correctness bug with real
stakes for a compliance tool."* Gold honours that — the carve-out is neither absorbed nor lost,
it is tagged and recorded. **The compiler currently does not**; see §8.2.

**Measured, with the limits of the measurement stated.**

| marker | segments | % of pool | occurrences | modal in tail | genuine branch 1 |
| :--- | --: | --: | --: | --: | :--- |
| `provided (that / , / , however)` | 159 | **10.3%** | 171 | 128 (74.3%) | **~47 (~27%)**, 95% CI [21.9%, 54.5%] |
| `unless` | 103 | 6.7% | 109 | 36 (33.0%) | **unmeasured** |
| `except that / as / for / to the extent` | 119 | **7.7%** | 137 | 62 (45.3%) | **unmeasured** |
| `subject to` | 175 | 11.3% | 198 | 90 (45.5%) | **unmeasured** |

**Only `provided that` was hand-classified.** The 63.3% false-positive correction is measured
for that row alone; the other three rows' modal-in-tail figures are **upper bounds, not
branch-1 estimates**, and must not be quoted as shares. What holds regardless: non-`unless`
carve-out markers outnumber `unless` roughly **1.85 : 1** by segment across 19–21 of the 28
documents, and §8.2 covered none of them.

**Marker equivalence for branch 3 (v0.40 — REVIEWER-RULED).** Branch 3's own test — *"does it
state a circumstance that removes or narrows the duty?"* — was already written marker-agnostic;
nothing in it names the word `unless`. What was missing was a **reviewer-ruled confirmation**
that a non-`unless` marker actually routes there in practice, not just in the abstract, plus a
citable list so future annotators recognize the semantic class rather than pattern-matching on
one literal word.

**Motivating case** — `C10-016`: *"...except to the extent the liability arises as a result of
the wilful misconduct of the Distributor."* This narrows the Supplier's indemnification duty
under a stated circumstance — the identical shape as `C14-01`'s *"unless an exemption is
provided"* — headed by `except to the extent` instead of `unless`. Reviewer-ruled: routes
through branch 3 exactly like `unless` does. `known_gaps` gains `exception_unsupported`; the
carve-out is not absorbed into `conditions`; the full text is recorded verbatim in
`annotator_notes`, matching `C14-01`'s and `E01-01`'s treatment exactly.

**The underlying principle, stated so the next instance is decided by citation rather than
re-litigated: this was never about the word "unless."** It is about a **semantic category** — a
carve-out that narrows or removes an otherwise-stated duty under a stated circumstance — which
`packages/ir-spec/SPEC.md` §6's frozen no-exception-construct decision makes unrepresentable in
IR v1 regardless of which English marker introduces it.

**The test IS the rule; the list below is citation convenience, not a whitelist (made
explicit v0.41, after `except where` became a fifth confirmed marker at `C02-045` without
needing its own fresh re-litigation).** Membership in branch 3 is decided by branch 3's own
test — *does this phrase state a circumstance that removes or narrows the duty?* — applied to
whatever English marker introduces it. A marker matching the *shape* of an entry already on the
list below is not required for branch 3 to apply, and a marker's mere absence from the list is
not grounds to re-derive the test from scratch or to demand a fresh reviewer-ruled instance
before applying it — that demand was reasonable exactly once, to confirm the test actually
holds in practice beyond `unless` (§20.4/`C10-016`), and the confirmation generalizes. The list
exists so a future annotator recognizes the pattern quickly by example, not so every new
preposition needs to join it by ceremony. A small, non-exhaustive set of markers known to carry
this class, named here for quick recognition rather than as an exhaustive test: **`unless`,
`except to the extent`, `save where`, `other than in cases where`, `except where`** (the fifth,
confirmed at `C02-045`: *"Except where AMAG is required by Applicable Law to account for any
VAT..., Antares shall be solely responsible for..."* — narrows Antares's payment duty under the
stated AMAG-accounts-for-it-instead circumstance, the identical shape as the other four). The
`except that / as / for / to the extent` row in the table above is already a
measured pool pattern at 7.7% (119 segments) — this ruling is what confirms its branch-3
disposition; `save where` and `other than in cases where` are not yet measured in this corpus
and are recorded by citation only, the same posture §4.3.2 and §3.2.1 took at their own
precedent-setting instances.

**Note on the tag name, since §8.2's own "Rule" paragraph is stale and this is not the place to
silently edit it.** §8.2 still literally reads `known_gaps gains "unless_unsupported"`. That was
superseded by the tag rename already approved at the original consolidation pass (2026-08-22,
§20.4 decision 5 — *"the class is semantic, not lexical"* — `E01-01` and `C14-01` re-stamped to
`exception_unsupported` at the time). §8.2's prose was never updated to match its own approved
rename. `exception_unsupported` is the tag in actual use — by both locked items and by
`evals/harness/report.py`'s `GAP_DIRECTION` map — and is the one this section uses throughout.
Left as a note here rather than an edit to §8.2's original text, per this document's own
corrections-are-new-text discipline.

### 3.8.3 Belt-and-suspenders redundant condition restatements (v0.41 — REVIEWER-RULED)

**A different shape from both §3.8.2 rules, and from §4.3.1's restatement rule.** §3.8.2 Rule B
splits **adjacent, distinct** circumstances into separate entries; §4.3.1 handles a whole
**obligation** stated twice in one segment. Neither covers a single condition — one real-world
circumstance — stated **twice, non-adjacently**, sandwiching the obligation's verb and object,
common in drafting that tracks a statutory formula and then adds a belt-and-suspenders echo.

**Motivating case** — `C06-016`: *"the designee...shall be required, **if requested by the
applicable counterparty**, to provide adequate assurance of future performance with respect to
such Lease or Contract **if the applicable counterparty so requests**;"* Both bracketed phrases
state the identical triggering fact (the counterparty's request); the second is an anaphoric
echo of the first ("so requests" refers back to the same request already named), not an
independent circumstance the removal test (§3.8.2) would find non-redundant if deleted only
once — deleting *either* phrase still leaves the condition stated once, whereas deleting a
genuine §3.8.2 Rule B pair (`C11-094`'s two distinct circumstances) removes information both
times.

**Applicability gate, checked before any tiebreak is needed.** This section fires **only** when
every candidate occurrence states the identical real-world circumstance with **no
informational difference** between them — the removal test (§3.8.2) applied to *each*
occurrence independently must find the *other(s)* redundant, not merely similar. If one
occurrence carries any detail the other lacks (a sub-condition, a qualifier, a deadline, a
narrower scope), they are **not** a belt-and-suspenders pair: this section does not apply, and
the two are either two genuine §3.8.2 Rule B entries (if both independently gate the duty) or
the single more-detailed phrasing is simply the one true `conditions` entry, with the vaguer
phrasing noted in `annotator_notes` as imprecise but not entered as a second condition. This
gate is what makes the tiebreak below purely mechanical: **because §3.8.3 only ever compares
occurrences that are informationally identical by its own admission criterion, "which one is
more complete" can never be a live question inside this section** — there is nothing left to
compare on except position.

**Rule — collapses to one `conditions` entry, chosen by a hard positional tiebreak.** Quote the
occurrence **structurally closest to the clause's own governing modal verb** (the verb recorded
in `modality`, §3.2) — measured as the shorter character distance from the end of the modal
phrase to the start of each candidate occurrence in `span_text`. This is not a default or a
usual case: it is the rule, unconditionally, for every occurrence count. With three or more
redundant occurrences, the same measurement picks one winner (the modal-nearest) and every
other occurrence — not just the runner-up — goes into `conditions_accept_set[i]` together. In
the vanishingly unlikely case of an exact tie in modal-distance, the occurrence with the
earlier character offset in `span_text` wins, so the outcome is always deterministic and never
depends on annotator taste. Apply §3.8.2 Rule A's quote-extent convention to whichever
occurrence wins. Record every non-winning occurrence verbatim in `annotator_notes`, exactly as
§4.3.1 records a restated obligation's redundant span — **not scored, not silently dropped.**
Do not record more than one occurrence as a `conditions` entry: they are one real-world
circumstance, and recording more than one would assert an implicit-AND over a single fact
rather than count multiple circumstances, which is what count-sensitive clause 7 exists to
measure.

**Why modal-distance and not, say, clause order or length.** Clause order was considered and
rejected: in `C06-016` the modal-nearest occurrence also happens to be the earlier one, but
nothing guarantees that in general (a differently-ordered sentence could easily place the
modal-nearest phrase second). Length/"completeness" was considered and rejected for the reason
the applicability gate above states directly: within this section's own scope, every candidate
is informationally identical, so length differences (if any) reflect phrasing verbosity, not
information content, and are not a principled basis for a choice that must be reproducible by a
different annotator reading the same sentence cold. Modal-distance is chosen because it is the
one property that is always computable directly from the text, never requires a semantic
judgment, and tracks the linguistically natural reading — the occurrence syntactically bound to
the operative clause is the "real" one; a trailing echo is definitionally the more detachable of
the two.

**The scoring risk this creates, and the mechanism that closes it.** A real extraction may
reasonably quote *either* phrasing — nothing about the sentence privileges one occurrence over
the other from a model's perspective, only gold's own quote-extent convention (§3.8.2 Rule A)
does. Scoring gold's chosen phrasing by exact string match alone would fail a correct
extraction that happened to quote the other occurrence, a clause-7 miscount caused by the
document's own redundant drafting rather than by extraction quality — the identical shape of
risk §3.4/§3.6/§3.5.1's accept-sets exist to close for `action`/`object_class`/`obligor`, not
previously needed for `conditions` because no locked item before this one carried a redundant
restatement.

**Mechanism — a new, optional `conditions_accept_set` field, not a rewrite of `conditions`
itself.** `conditions` stays exactly what §3.8 already defines: an ordered list of canonical
verbatim strings, order-insensitive/count-sensitive at scoring. `conditions_accept_set` is a
parallel list of the same length and order; `conditions_accept_set[i]` holds zero or more
**additional** verbatim substrings of `span_text` that are accepted as equivalent phrasings of
`conditions[i]`'s same real-world circumstance — here, `conditions_accept_set[0] = ["the
applicable counterparty so requests"]`. Absent or empty for every existing locked item and for
the overwhelming majority of future ones; this is not a general paraphrase-tolerance mechanism
and must not be used to admit a phrasing that states a genuinely different circumstance —
that stays a straightforward mismatch. **Scoring (clause 7):** a predicted condition string
matches gold entry `i` if it equals (whitespace-normalized) either `conditions[i]` or any
member of `conditions_accept_set[i]`; the **count** that clause 7 checks is still `len(conditions)`,
unaffected by how many accepted phrasings any entry carries.

**Why not treat this as already covered by §3.8.2 Rule A's quote-extent flexibility.** Rule A
governs where a *single* quote's boundary starts (trimming a leading `further`/`and`); it says
nothing about choosing between two textually distinct substrings elsewhere in the sentence that
express the same fact. The two phrases here differ in more than boundary — different words
entirely (`"if requested by..."` vs `"...so requests"`) — so Rule A's mechanism does not reach
this case, and a purpose-built accept-set is the narrower, more honest fix.

**Forward-only.** Governs items annotated from batch 3 onward; restamps no locked item
(none of the 18 carries this shape); no cassette goes stale (an annotation-schema addition,
not a prompt or model change). `§1`'s field table gains `conditions_accept_set` as an
optional field pointing here.

### 3.8.4 Context-setting anaphora is not an independent condition (v0.41 — REVIEWER-RULED)

**A third shape, distinct from both §3.8.2 Rule B (two genuinely independent conditions) and
§3.8.3 (the identical fact stated twice as two condition-shaped phrases).** Here, a phrase
that *looks* like a condition and passes §3.8.2's bare removal test in isolation is actually
parasitic on scope **already fixed elsewhere in the segment by non-condition-shaped text** — a
list-item heading, a topic label, or the sentence's own position inside a labeled block —
rather than adding a genuinely new, independently variable restriction.

**Motivating case** — `C13-01`'s span (`C13-017`): *"**In such a situation**, DD will make
available to MBRK, **upon request**, all of DD's pertinent records on MOXATAG."* — embedded
directly after item `(h) handling all voluntary recalls and market withdrawals of MOXATAG` in
an enumerated list (§2.6). The bare removal test says both bracketed phrases are conditions:
deleting either changes when the duty applies. But `"In such a situation"` restates a scope
item (h)'s own heading **already fixes** for this whole block — delete the phrase and leave the
sentence positioned right after that heading, and a reader still understands the duty as
scoped to recall-handling, because the heading did that work already. `"upon request"` has no
such anchor anywhere else in the segment; it is the only place anything makes DD's
record-sharing conditional on MBRK actually asking.

**Rule — the two-anchor removal test.** Before entering a candidate phrase as its own
`conditions` entry, check whether **some other part of the same segment — not itself a
condition-shaped phrase — already, independently states the identical restriction**
(a heading, a preceding topic sentence, an enumeration label the clause sits under). If yes,
the candidate is anaphoric scene-setting: it is **not** entered as a separate `conditions`
entry, and is recorded in `annotator_notes` instead, same "not scored, not silently dropped"
treatment §3.8.3 and §4.3.1 already give their own non-scored redundant text. If no such
independent anchor exists anywhere in the segment, the candidate is a genuine condition under
the ordinary §3.8.2 test.

**Why this is not §3.8.3.** §3.8.3 fires when **two condition-shaped phrases** state the
identical fact — both readable as candidate `conditions` entries on their own. Here the anchor
(item (h)'s heading) is not condition-shaped at all — it is a list-item label, never itself a
candidate for `conditions` — so §3.8.3's applicability gate (informationally identical
*condition* occurrences) does not fire, and this needed its own test.

**Why this matters for scoring, not just tidiness.** Double-counting a restated-by-position
phrase as an independent condition would make count-sensitive clause 7 fail a correct
extraction that reasonably reads the duty as having one real gate (`"upon request"`), the
identical shape of extraction-quality-unrelated miscount §3.8.3 exists to prevent — reached
here through redundant *structure* rather than redundant *phrasing*.

**Expected to recur wherever §2.6 applies** — an obligation embedded inside a labeled
enumeration item is exactly the shape where a sentence echoes its own heading's scope in
passing. No corpus-wide frequency measured; decided by citation going forward.

### 3.9 `underspecified`

`true` when **any** of:

1. **a party reference `symbols.resolve_party()` cannot match.** This includes `ABSENT`
   (§3.5); any collective or distributive reference (§3.5.1 step 1 branch 2); any relational
   reference (`the other party`, `such parties`); any role description (*"the executor,
   administrator, or personal representative"*); and any alias absent from the scoring
   registry (§21).
2. a `DateRef` that cannot resolve;
3. a `TriggerRef` that cannot resolve;
4. a business-day (`bd`) duration.

**`temporal: null` is never a trigger** (§15.3) — `typecheck.py` returns `None` for an absent
temporal without appending to `missing_fields`, deliberately and by documented design.

**Trigger 1 restates the code; it does not add a rule (v0.28).** `typecheck.py` computes
`underspecified = bool(missing_fields)`, and `_resolve_party` appends whenever
`resolve_party()` returns `None` — not when a party is `ABSENT`. `ABSENT` is one input that
yields `None` among many: **437 of 1,547 pool segments (28.2%) carry a party reference that can
never resolve.** Because §3.9 is scored (§5 clause 8), gold must predict what a correct
extraction actually produces; where this section and `typecheck.py` disagree, **the code is
authoritative and this section is the defect.** The pre-v0.28 wording made `C14-01` and
`C14-02` guaranteed clause-8 failures and left 11 further items undecidable.

**In v1 this will be true for a large share of real items**, because
`symbols.resolve_date()` and `resolve_trigger()` unconditionally return `None`. That is a
**pass**, not a failure — the item is scored correct if the pipeline also reports
`underspecified = true`. See §9 for why this must be stated whenever the headline number
is reported.

---

## 4. Alignment and splitting

### 4.1 Alignment
A predicted obligation aligns to a gold item when their span offsets overlap with
**IoU ≥ 0.5** within the same segment.

### 4.2 Tie-break
**One predicted span aligns to at most one gold item.** Pairing is greedy by descending
IoU, and the chosen pairing is recorded with the score.

**Byte-identical gold spans (v0.36 — REVIEWER-RULED).** Two or more gold items in the same
segment occasionally carry **byte-identical span offsets** — the case §4.3.2's flow-down split
produces when the object clause trails and is shared by both coordinated verbs, so neither
item's minimal contiguous span can be made shorter than the other's without either breaking
§3.1 contiguity or dropping a field from its own span. Where this happens, **IoU cannot
discriminate between the tied items for any candidate prediction that reaches the shared span**
— every candidate scores the identical IoU against both, so plain descending-IoU pairing is
silently implementation-order-dependent rather than a real decision.

**Rule: break the tie by content, not geometry.** Match the candidate's `action` against each
tied item's `action_accept_set`:

- Falls in exactly **one** tied item's accept-set → pair there.
- Falls in **more than one**, or in **none** → fall through to a final deterministic tie-break
  by **ascending `item_id`** (lowest first), so the outcome never depends on iteration order.

**Scope: byte-identical spans only.** This does **not** touch the ordinary greedy-descending-IoU
path for different-offset spans, including nested ones — `C14-076`'s shared-subject-split spans
(§8.3.1) already resolve correctly under plain IoU, because an exact match to the shorter span
always scores strictly higher than a match to the longer, containing one. The new rule fires only
where geometry is genuinely uninformative, which by construction is only the identical-span case.

**Why action, not some other field.** `action` is already the field §5's predicate checks by
accept-set membership rather than exact match (§3.4), which is exactly the discrimination this
tie-break needs — the two tied items are designed to differ in which verb's accept-set covers
them (self-performance vs. third-party-compliance, §4.3.2), so the field that already carries
that distinction for scoring is the natural tie-break key, not a new one invented for this case.

**Deterministic in every case, including the realistic single-candidate one.** If the model
emits one merged candidate for the whole sentence (plausible, since this is a hard case for
extraction too), it pairs to whichever tied item's accept-set contains its action; the sibling
item correctly scores `MISSED` — the honest signal that only one of the two independently-
breachable duties was captured, not a scoring artifact.

### 4.3 Multi-obligation sentences (v0.28 — merged with §8.3's test)

*"Vendor shall notify Customer and shall deliver a report within 5 days."*

**Rule: the test is whether the verbs are aspects of one indivisible performance, or
separate performances.** Object identity is *evidence*, never the criterion.

- **Separate performances** → **two items.** §3.1's span rule applies to each; where the
  second span cannot carry the shared subject, §8.3.1 governs.
- **One indivisible performance** → **one item**, primary verb in `action`, the full verb
  phrase verbatim in `annotator_notes`, and §8.3's `compound_action` tag.

**Worked boundary cases:**

| sentence | verdict | why |
| :--- | :--- | :--- |
| *"shall deliver the report and the invoice"* | **one item** | one verb, compound object; both tests agree |
| *"shall promptly notify and remedy any breach"* | **two items** | shared object but **independent** performances — the case v0.1's object test decided wrongly |
| *"provide to AT&T, and keep current, an escalation document"* (`C03-02`) | **one item** | two verbs, one indivisible performance |
| *"shall deduct such taxes … and shall promptly furnish … tax receipts"* (`C14-01`/`C14-02`) | **two items** | separate objects **and** separate performances |

**Why this replaced the v0.1 object test (v0.28).** v0.1 said *"split when the sentence has
two distinct governing verbs with separately identifiable objects"*; §8.3 (v0.15,
reviewer-confirmed) said the discriminating test is *"not 'one object or two' on its own"* and
gave `notify and remedy any breach` as the counter-example. Both were in force and gave
opposite answers on that sentence. The conflict was latent, not academic: **29 pool segments
(1.9%), 12 documents** carry one modal governing two coordinated bare verbs over a shared
object — `manufacture and test all Devices`, `obtain and maintain all necessary licenses`,
`label and package the Products` — where the two tests diverge. Splitting an indivisible
performance manufactures two items that are not separable, the same over-mechanical failure
§17.2 declined for `AND`/`OR` inside one condition.

A gold item that ends up unaligned because the model emitted one merged span is scored
`MISSED`. That is a real recall finding, not an annotation error.

### 4.3.1 Restated obligations within one segment (v0.28 — F9)

A segment may state the same duty twice, typically flagged `For the avoidance of doubt`,
`For clarity`, `it being understood`, or `without limiting the foregoing`.

**Step 1 — is it actually a restatement?** It is one **only if every scored field (§5 clauses
1–8) would be identical**. If **any** differs — a different trigger, a different object
restriction, a different modality — the two clauses are **distinct obligations** and are
annotated as two items under §4.3's ordinary treatment. **The marker word is not the test.**

*Demonstrated on the segment that surfaced this rule.* Probe `C06-113` carries two
`Agent may abandon` clauses, the second flagged *"For the avoidance of doubt"* — and they are
**not** restatements: the triggers differ (`the conclusion of the Sale or the Designation Rights
Period` against `the Sale Termination Date or termination of the Designation Rights Period`) and
so do the objects (`any FF&E **not sold in the Sale**` against `any FF&E **located at a Store
or, Distribution Center**…`). Neither contains the other, so an instruction to "annotate the
more complete one" would have had **no referent** — the same defect §8.4.1 found in §8.4's
*"first-named party"* when the subject was collective. `C06-113` resolves to three distinct
items and never reaches step 2.

**Step 2 — if it is a genuine restatement:**

- Annotate **one** item, on the span stating the obligation most completely.
- Mark the redundant span **`NOT_ANNOTATABLE` (§4.4)**, so a prediction aligning to it counts as
  **neither a correct item nor a false positive**.
- Record it verbatim, with offsets, in `annotator_notes`.

**No new tag** — §4.4 already carries exactly this semantics, and extending its scope is cheaper
than a parallel mechanism.

**Why not the alternatives.** *Annotate both* → a model sensibly emitting one candidate per duty
scores a `MISSED`, a recall loss caused by the contract's redundancy and attributed to
extraction. *Annotate one and drop the other* → a model emitting the other scores `UNEXPECTED`,
a false positive for correctly reading the document. Only §4.4's treatment is neutral in both
directions.

**Measured:** `for the avoidance of doubt` 23 segments (1.5%), `for clarity`/`to be clear` 16
(1.0%), `it being understood/agreed` 8 (0.5%), `without limiting the foregoing` 15 (1.0%) —
**62 segments (4.0%) across 16 of 28 documents.** That is the **marker** population and is an
**upper bound** on step 2's class, not its size: step 1 reclassifies an unknown share as distinct
obligations, as it does for `C06-113`. The surviving share has **not** been measured.

**STATUS OF STEP 2: UNTESTED — no instance has arisen in any material seen so far**, the same
footing §8.3's split branch carried until `C14-076` arrived. Step 1 is demonstrated; step 2 is
logically sound and unexercised, and must not borrow confidence from step 1.

### 4.3.2 Self-performance vs. third-party-compliance flow-down splits (v0.35 — REVIEWER-RULED)

**Motivating case** — `C04-139`: *"Bellicum shall use, and will cause its Subcontractors and
Licensees to use, Miltenyi Products in accordance with all Applicable Laws and all requirements
of Regulatory Authorities applicable to such use."*

**A third shape, distinct from both existing §4.3 worked examples.** *"Provide... and keep
current"* is one continuing duty over one deliverable; *"notify and remedy any breach"* is two
acts by the same party on its own initiative. This sentence is neither: one verb governs the
obligor's **own conduct**, the other governs the obligor's duty to **bind or control a third
party's conduct** — a flow-down clause of the common commercial shape *"X shall do Y, and shall
cause its Subcontractors/Affiliates/Licensees to do Y."*

**Rule: split into two items.** The discriminating test is **locus of accountability, not object
identity**: a duty to perform an act oneself and a duty to ensure a third party performs
(materially) the same act are **independently breachable** — the obligor can satisfy one while
failing the other (Bellicum can itself comply with law while failing to bind or police its
Subcontractors and Licensees, or vice versa) — and a breach of each is attributed differently:
the first is the obligor's own non-performance, the second is a failure of oversight over a party
who is not bound by this obligation at all. That is a stronger form of the independence §4.3
already requires for a split, not a weaker one — the two performances do not even share an actor.

**Item 1 — self-performance.** `action` holds the verb governing the obligor's own conduct
(`USE`, in the motivating case). `obligor` is the named party; `obligee` follows §3.5 normally
(here `ABSENT` — no dative names a beneficiary in the span).

**Item 2 — third-party-compliance.** `action` holds the taxonomy verb nearest to "cause/bind a
third party to perform" — apply §3.4's accept-set discipline rather than hard-coding one verb,
since "cause X to do Y" has no single exact taxonomy match. `obligor` remains the **named party
with the flow-down duty** (Bellicum), never the third party — the third party is not bound by
this obligation at all, only referenced as the target of the obligor's own oversight duty.

**Why this is not §8.3's compound-action case.** §8.3 keeps one item when two verbs are aspects
of one indivisible performance by the **same actor**. Here the two verbs' underlying performers
differ (the obligor itself, versus the obligor's discharge of an oversight duty over a distinct
third party) even though both are grammatically governed by the obligor as sentence subject —
the same distinction that makes a mutual obligation (§8.4) two duties rather than one, applied to
a different pair of roles.

**This pattern is expected to recur.** Flow-down compliance clauses (a party's own performance
plus a parallel duty to bind subcontractors, affiliates, or licensees to the same standard) are
common commercial drafting and are not particular to this document. No corpus-wide frequency has
been measured; recorded as a rule now so the next instance is decided by citation rather than
re-litigated.

**Span mechanics are a separate question, not settled by this rule.** Whether the two items'
spans can be made non-colliding under §3.1/§4.1 when the object clause trails and is shared by
both coordinated verbs (as in the motivating case) is addressed on its own, per-instance basis —
see the adjudication for `C04-139` itself for the shape this took there.

**`object_class` naming convention (v0.37 — RECOMMENDED, not mandatory).** Anchor the
self-performance item's label with a `self_` prefix and the third-party-compliance item's label
with a `third_party_` prefix, over the same compliance/action root — `self_compliant_use` /
`third_party_compliant_use` for the motivating case, rather than two labels with no visible
shared root. This makes the split's own self/third-party structure legible in the accept-set
vocabulary itself, not only in `annotator_notes`, and gives a future annotator hitting another
flow-down clause an obvious pattern to reach for rather than inventing an unrelated pair of
labels each time. Not mandatory because `object_class` accept-sets are always author-time
judgment calls (§3.6); recorded as a recommendation precisely because `C04-139` is this rule's
precedent-setting instance and the naming choice made here is the one future batches will see
first.

**ROOT CONSTRAINT (v0.48 — REVIEWER-RULED, §10.1 F3). The shared root must be chosen so that
neither half's label restates its own item's `action`.** The prefixes are unchanged and stay
recommended; what is constrained is the root.

**Why this rule yielded rather than §3.6.1.** `C04-139`'s own pair was authored as
`self_compliant_use` / `third_party_compliant_use`, and at v0.44 §3.6.1 forbade a label carrying
material already scored by clause 2. `use` **is** `USE`, so the self-performance half violated it
— and the third-party half did not, because `use` is not `ensure`. The collision therefore lands
on **exactly one half of a split pair**: whichever half's own action verb happens to equal the
root. Both rules were live and the item cited both.

**It was ruled as a genuine conflict of rules, and §3.6.1 does not yield.** §3.6.1 is a
categorical correction of an **instrument** defect — a label restating the action makes clauses 2
and 5 co-vary, so one judgment is scored twice — and it is retroactive on that ground. This
section's naming convention is an **author-time recommendation** by its own text above. A
recommendation gives way to a categorical rule; the reverse would put a named exception into the
one rule whose whole force is that it has none, and §3.4's history with exactly that move is on
record. Narrowing §3.6.1 to exempt a §4.3.2 root would not remove the double-scoring, it would
bless it.

**What was NOT ruled, stated so the constraint is not read as wider than it is.** Nothing here
requires the root to avoid the `ACTIONS` list as a *string* — §3.6.1's test is content-relative to
**this item's own field values**, never a blacklist, and its carve-out 1 (a token that appears in
the span as part of the object's own name) applies here unchanged. A pair whose natural root
happens to be a taxonomy verb neither half holds as its `action` is unaffected.

**The two corrected instances (v0.48).**

| item | field | was | now |
| :--- | :--- | :--- | :--- |
| `C04-04` | slot | `self_compliant_use` | `self_regulatory_compliance` |
| `C04-05` | slot | `third_party_compliant_use` | `third_party_regulatory_compliance` |

`regulatory_compliance` was chosen because it was **already an accept-set member of both items**
before this ruling, so the root is defensible **from the span alone** and was authored before any
prediction for `C04-139` could exist — §3.4's justification test, satisfied by construction rather
than by argument. Both new slot values are added to their own accept-sets (the slot ∈ accept-set
invariant holds 32/32 across the locked set), a **monotone widening** permitted by §3.6.1's
widening-only set rule; **no member is removed from either set.**

**`C04-05`'s change is driven by THIS section, not by §3.6.1, and is recorded that way so it is
not later re-read as a second §3.6.1 violation.** Its old slot was already §3.6.1-clean. It moves
only to keep the pair on a shared root once `C04-04` moved — which is this convention's entire
purpose, and the distinction §9.5 of `OBJECT_CLASS_INVESTIGATION.md` measured head-only matching
would destroy.

**A constraint on label choice, stated as a real cost rather than a free fix.** On `C04-139` every
*natural* root collides with one half: `use` restates `C04-04`'s `action`, and `compliance` shares
a root with `COMPLY`, which sits in `C04-04`'s `action_accept_set`. The chosen root is clean under
§3.6.1 **as written**, which tests the `action` **slot value** only — but that it needed checking
at all is the point, and the accept-set question it raises is filed as **§10.1 F12** rather than
decided here.

**Measured, because the honest version of that cost is smaller than it first looked.** The old
label `self_compliant_use` restated `COMPLY` too — via `compliant` — so on the accept-set axis the
item's exposure is **1 before this ruling and 1 after**. The new root **inherits** an existing
hazard rather than introducing one, which is why F3 was ruled without waiting on F12. Stated
plainly because the first measurement of this said *zero before, one after*, which would have made
the new root look worse than the old one; that reading came from a stemmer that could not see
`COMPLY`→`compliance`, and is corrected in §3.6.1's own note.

**One live instance, and the class is nonetheless real.** A validated screen over all 32 locked
items (below) finds `C04-04` to be the only §3.6.1 slot violation in the set, so this is a
one-member class. It is still filed as a rule rather than a bad label because **any future §4.3.2
split whose root is one half's own taxonomy verb reproduces it** — and the set's *other* §4.3.2
application nearly did. `C22-02` is this rule's second live instance (its own notes say so); it
reduces to a single item because §3.2.1 excludes the self-performance half, and `GRANT` **is** a
taxonomy verb, so had that half survived, `self_…_grant` / `third_party_…_grant` would have
collided identically.

**A finding about this convention's own standing, recorded because it is what made the ruling
cheap.** `C22-02` was annotated at `guideline_version v0.38` — *after* this convention was written
at v0.37 — carries `object_class = trademark_license_grant` with **no prefix, no shared root, and
no reference to this convention at all**, and is `reviewer_status: APPROVED`. The one other live
application of §4.3.2 declined the naming convention outright and was approved. That is direct
evidence the convention is optional in practice and not merely on paper, which is what a ruling
making it yield requires.

**Two propagated misstatements, corrected here rather than silently.** §10.1.1 (v0.45) and
`OBJECT_CLASS_INVESTIGATION.md` §11 each state that this section ***requires*** the prefixes over
a shared root. It does not, and never did — the heading above reads *RECOMMENDED, not mandatory*
and its closing sentence says so again. The conflict was real, but it was between §3.6.1 and one
**root choice**, not between two mandates.

### 4.4 `NOT_ANNOTATABLE`
A clause inside an otherwise-good segment that the exclusion rules of §2 would reject on
its own is labelled `NOT_ANNOTATABLE`. A prediction aligning to it counts as **neither**
a correct item **nor** a false positive.

**Scope widened at v0.28 (F9).** This label also covers a clause excluded **not** because §2
would reject it standalone, but because **another span in the same segment already carries the
same obligation** (§4.3.1 step 2). A restatement is a well-formed obligation and §2 would not
reject it on its own, so the original wording did not reach it.

---

## 5. The scoring predicate

An aligned item is `FULLY_CORRECT` iff **all** of the following hold — this is
**conjunctive**, not weighted:

1. `modality` exact
2. `action` ∈ `action_accept_set`
3. `obligor` matches (see the party-comparison rule below)
4. `obligee` matches (see the party-comparison rule below)
5. `object_class` ∈ `object_class_accept_set`, **compared with grammatical number
   normalized on both sides** (v0.33 — see the number rule below)
6. `temporal` form matches, **and** amount/unit/date constituents match exactly
7. `conditions` match as an order-insensitive, count-sensitive set
8. `underspecified` matches

**The party-comparison rule for clauses 3 and 4 (v0.28).**

- Pipeline emits a **`ResolvedParty`** → the clause passes iff gold's verbatim alias resolves,
  through the registry's own `canonical_name`/`aliases` matching, to the **same `party_id`**.
- Pipeline emits an **`UnresolvedParty`** → whitespace-normalized string equality against
  gold's alias.
- `ABSENT` matches `ABSENT`.

**Why not compare against the alias the model itself quoted.** It is not available:
`ast.ResolvedParty` carries only `(party_id, canonical_name)` and discards the span alias, and
`PipelineResult` retains the `LLMCandidate` **only for rejected and quarantined candidates** —
a successfully typechecked obligation, the only kind that can score `FULLY_CORRECT`, carries
neither. Three further reasons, each independently sufficient: clause 3 measures *party
identity*, not surface form, and the registry's `aliases` array is that accept-set already
authored (the same principle §3.4/§3.6 apply to `action`/`object_class`); which of two in-span
mentions a model quotes varies run to run, so path-matching would put §6's sampling
non-determinism inside a scored clause; and registry matching is **monotone** — adding an alias
can only turn a fail into a pass — while path-matching moves with model behaviour.

**The number rule for clause 5 (v0.33).** Grammatical number is normalized on **both** sides
before the membership test: `taxes` matches an accept-set holding `tax`, `retained_samples`
matches `retained_sample`, `agreement_provisions` matches `agreement_provision`.

**Why this is a comparison rule and not an accept-set widening.** It widens no set and is
fitted to no prediction — it applies uniformly to every item, past and future, and **deletes a
distinction neither side was ever asked to make.** `prompts/extraction/v3.yaml` asks only for
*"a short lowercase snake_case label"* and one of its own three worked examples
(`deliverables`) is plural; §3.6 fixes no convention either. So which number an item's
accept-set happens to spell was arbitrary, and clause 5 was enforcing it. §3.4's freeze rule is
untouched: nothing is widened after seeing a prediction.

**Measured before the rule was written** (§8.6's discipline). Across the 37 aligned
`object_class` comparisons in the first scoring run: **25 exact, 7 number-only mismatches, 5
genuinely different labels.** Number-only mismatches hit 3 of the 18 locked items — `C02-01`,
`C14-01`, `E01-01` — and in all three the model follows the **document's own** number (*"such
taxes"*, *"retained repository samples"*, *"No provisions of this Agreement"*) while gold
singularized. **Zero of the 18 accept-sets hedge by carrying both numbers**, so the items that
pass do so only because gold happened to author the same number — `required_quantities` and
`third_party_royalties` both pass as plurals. It was a coin flip, not a measurement.

**Deliberately a narrow number-normaliser, NOT a stemmer.** `-s`, `-es` after a sibilant,
`-ies`→`-y`, and stop. A Porter-class stemmer would conflate `retention`/`retain` and
`provisions`/`provide`, which would make clause 5 nearly vacuous — the opposite failure, and a
worse one, since clause 5 is the only check on an open vocabulary. The normaliser is pinned by
a known-answer test table (Standing Principle 7), including `taxes`→`tax`, which the first
draft of this very analysis got **wrong** by stripping only a trailing `s`.

**Scope: clause 5 only.** Clause 7 (`conditions`) is NOT number-normalized — §3.8 requires
verbatim quotes and normalizing a quotation is a different act from normalizing a label.

**Named, accepted asymmetry:** a *resolved* party is scored leniently (any registered alias
passes) and an *unresolved* one strictly (exact string). This tracks a real epistemic
difference rather than an arbitrary one — a resolved party **is known** to be one entity, while
two unresolved strings are **not known** to corefer, and asserting they do is the inference
§3.5 forbids. Same UNRESOLVED-is-honestly-not-yet-known posture the IR itself takes.

`missing_fields` is **reported but excluded** from the predicate.

Other outcomes: `PARTIAL` (aligned, predicate fails), `MISSED` (no aligned prediction),
`UNEXPECTED` (prediction aligned to no gold item and not `NOT_ANNOTATABLE`).

### 5.1 §5 is the PIPELINE's predicate. Comparing two annotators uses a different one — `A` (v0.45 — REVIEWER-RULED)

**The question, asked and answered.** `RESULTS.md`'s REDESIGN response left one architectural
question open and ordered it ahead of everything else: *is §5 one predicate serving both
pipeline-vs-gold scoring and gold-vs-cold annotator comparison, or two predicates that happen
to share eight clauses?* **Ruled: two predicates, sharing eight clause definitions and §4's
alignment, differing in three comparison rules.** §5 above is **unchanged** and is the pipeline's
predicate. The annotator-comparison predicate is named `A` and is defined here.

**The decisive argument is structural, not a preference.** §5 clause 2 tests
`prediction ∈ gold's accept_set` — **one-sided by construction**. One-sidedness is *coherent*
against a predictor bound by a closed grammar: `grammar/obligation.lark`'s `ACTION` terminal is a
closed set of 34 verbs, so an out-of-vocabulary emission is impossible and the accept-set can do
its real job of absorbing genuine sentence ambiguity. It is *incoherent* against a peer
annotator, for whom an out-of-vocabulary value is **not a competing reading of the sentence but a
malformed annotation**. §7 already half-conceded this in its own wording — *"a **prediction**
inside the accept-set is not a disagreement"* — while describing two annotators.

**Measured, not argued: this is 5 of the 14 disagreements the 2026-08-29 run counted.** The cold
annotator wrote an off-taxonomy `action` slot on exactly five matched items — `C02-03` `INVOICE`,
`C10-02` `INSURE`, `C14-04` `COMPLETE`, `C17-01` `PREVENT`, `C17-02` `OBTAIN` — and those are
**exactly** the five items `comparison.json` marks `2_action`, a 5-of-5 correspondence. Gold
carries **zero** off-taxonomy values across all 32 items. Cold used `action_not_in_taxonomy`
**0 times in 41 items**; gold used it twice, on two of those same five. So on `C10-02` and
`C14-04` **both annotators saw the same thing** — a real verb outside the taxonomy — and encoded
it differently: gold as *(nearest taxonomy verb + tag)* per §8.8, cold as *(true verb, no tag)*.
K saw only the clause-2 half, because `known_gaps` is not one of its clauses. Two of the fourteen
(`C02-03`, `C17-02`) fail on **nothing else at all**.

**The three differences, each forced by something measured.**

**A1 — a conformance gate, applied before comparison, and it is SLOT-ONLY.** A closed-vocabulary
field whose own value falls outside its vocabulary makes the item `NON_CONFORMING`: it leaves
**both** the numerator and the denominator of K and is reported as its own figure. It is **never**
counted as a disagreement. The closed vocabularies are `modality` (4), `action` (34, §8.8),
`temporal.form` (5) and `known_gaps` (§8's tag set).

> **The gate does not reach accept-set members, and that boundary was PROVEN by execution rather
> than argued** (Standing Principle 7). An off-vocabulary *accept-set member* is **inert**: it can
> only ever be compared against a slot value, every legal slot value is in the vocabulary, so it
> can never produce a match in either direction. Measured — stripping all **52** of cold's
> off-taxonomy accept-set members from both sides changes **no clause outcome on any item**.
> Gating on them instead marks **27 of 32** items `NON_CONFORMING` and leaves K over **n=5**,
> which supports no inference whatever. **The instrument is destroyed by a gate one scope too
> wide, and the first draft of this rule had exactly that scope.**

**A2 — accept-set fields are compared symmetrically, by MUTUAL MEMBERSHIP.** Agreement iff gold's
slot ∈ the other's accept-set **or** the other's slot ∈ gold's accept-set — precisely §5's own
test run in both directions and disjoined, not a new rule. Applies to clause 2 (`action`), clause
3 (`obligor`, via `obligor_accept_set`), clause 5 (`object_class`, with §5's number rule) and
clause 7 (via §3.8.3's `conditions_accept_set`).

> **The looser alternative is REJECTED at zero measured cost.** Non-empty *intersection* of the
> two accept-sets — the form `RESULTS.md`'s sensitivity A measured — gives the **identical**
> result under the A1 gate (`K = 7/27` either way), because the only item separating them
> (`C02-03`: both sets hold `REPORT` while neither slot is in the other's set) is gated out for an
> off-taxonomy slot. Intersection therefore buys nothing measurable and would "agree" an item
> whose slot value the field cannot hold. The tighter rule is taken on principle, and the fact
> that it costs nothing is stated so nobody re-opens it expecting a different number.

**A3 — parties are compared as strings; there is no registry branch.** §5's lenient identity
branch fires when the *pipeline* resolved a party; a cold annotation carries an alias and nothing
else, so that branch is not merely unused but **unavailable**. Resolving both annotators' aliases
through the document registry was considered and is **deferred, not adopted**, on two measured
grounds: it changes nothing (of 31 matched pairs, 16 gold obligors and 10 gold obligees resolve,
and **zero** disagreements flip), and registries exist for only **10 of the 15** documents, so
adopting it would make the instrument's strictness vary by document — a silent coverage hazard
bought for an effect measured at zero. Revisit when a cold run puts a genuine
same-party/different-alias pair in front of it.

**Clause 9 — `known_gaps` belongs to `A`, and is still reported separately.** This is the answer
to REDESIGN item 0 stated in its proper place: `known_gaps` is an annotator judgment, so it is
`A`'s ninth clause and has no business in §5, which scores a pipeline that structurally cannot
emit the field. It is nonetheless reported as its own instrument — `G`/`G_swing`,
`GAP_AGREEMENT_DESIGN.md` — and is **never added to, averaged with, or folded into K**. Clauses
1–8 produce K; clause 9 produces G; conformance produces its own rate. **Three figures, always
published together, never combined.** Option (a)'s disqualification stands, and the ground the
design note gave for it — *"§5 is a gold-vs-prediction predicate… this alone settles it"* — is now
a **ruled** fact rather than the assumption it was when written. *(Recorded plainly because the
ordering was wrong: the design note pre-answered this question while `RESULTS.md` was saying it
"has never been asked and should be asked before either fix." The conclusion survives independent
re-derivation from clause 2; the ordering does not, and is logged rather than tidied away.)*

**Verdict bands are DERIVED at `A`'s own `n`, never transcribed.** A1's gate changes the
denominator, and reusing counts fixed for n=32 would silently change the band's evidential
strength. `PREREGISTRATION.md` §4's own method — preserve §7's Wilson₉₅ **lower** bound at each
trigger (0.0279 DIAGNOSE, 0.0807 REDESIGN) — is applied at whatever `n` survives the gate. The
derivation reproduces the published n=32 bands (DIAGNOSE ≥3, REDESIGN ≥6) exactly, which is the
known-answer check that makes it usable at any other `n`.

**The 2026-08-29 run, recomputed under `A`. The published verdict is NOT overturned.**

| | published (§5, one-sided) | under `A` |
| :--- | :--- | :--- |
| K | **14 / 32 = 43.8%**, Wilson₉₅ [28.2%, 60.7%] | **7 / 27 = 25.9%**, Wilson₉₅ [13.2%, 44.7%] |
| conformance failures | not measured | **5 / 32 = 15.6%** — all cold's, all `action` slots |
| bands at that `n` | DIAGNOSE ≥3 / REDESIGN ≥6 | DIAGNOSE ≥3 / REDESIGN ≥5 |
| **verdict** | **REDESIGN** | **REDESIGN** |
| G | 6 / 31 = 19.4% → REDESIGN | **4 / 26 = 15.4% → DIAGNOSE** |
| G_swing | 2 / 31 → BANDED | **1 / 26 → BANDED** |
| `D` band | 15 [15–17] | **14 [14–15]** |

**Read the K row precisely.** The instrument fix moves the number a long way and moves the
**decision** not at all. That is the outcome that makes the fix safe to adopt: it was ruled on
structural grounds before its effect on the verdict was known, and had it flipped the verdict
this section would say so.

**The G row is a substantive finding, not bookkeeping.** Both items `A` removes from G — `C10-02`
(swing) and `C14-04` (disjoint) — were removed for the **same** conformance failure, cold never
once using `action_not_in_taxonomy`. So part of G's own REDESIGN was the artifact A1 exists to
remove, and **`G_disjoint` falls to zero**: `GAP_AGREEMENT_DESIGN.md` §6's deferred *"can §8 tags
legitimately co-apply?"* question had exactly one motivating instance and it was a conformance
artifact. That question is not thereby answered — one instance disappearing is not evidence
either way — but its only evidence is gone, and the §8 tag-vocabulary review should be told so.

**Executable, and preserved.** `evals/harness/annotator_agreement.py`, with
`tests/evals/test_harness_annotator_agreement.py` reproducing the published run **item by item
and clause by clause** in a retained one-sided legacy mode. That reproduction is required rather
than decorative: the original comparison's script was **never preserved** — the defect
`evals/goldens/holdout/audit/README.md` was written about, and the reason `RESULTS.md` Finding
2's counts are not re-derivable at all — and an aggregate-only match is what
`OBJECT_CLASS_INVESTIGATION.md` §0's struck reproduction already proved insufficient.

**What `A` does NOT do.** It does not change §5, does not restamp any item, does not touch any
cassette, and does not alter criterion 1b or criterion 2 — `A` never scores a prediction. It
governs §7 re-runs and any future annotator comparison, and nothing else.

---

## 6. Non-determinism

Temperature 0.0 is **not** a determinism guarantee — the eval pilot reproduced different
extractions for 2 of 10 items across two identical runs.

**The harness runs the full gold set 3× and reports the per-item modal outcome plus a
count of items unstable across runs.** Three, not two: with two you cannot break a tie.
No single-run number is ever published without this caveat attached.

### 6.1 When a third run cannot be recorded (added v0.29; tie rule amended v0.30)

A third run is occasionally **unobtainable**, not merely unrecorded: the provider can
reject the request itself, reproducibly, for one segment. When that happens the rule is
**report the segment on the runs that exist and say so inline** — never silently average
over two, and never alter the request to force a third.

- The stability figure for such a segment is computed over the runs actually recorded,
  and **every place that figure appears must state the run count and the reason on the
  spot**, not in a footnote or a methods section the reader may not reach. "Modal outcome
  over 2 runs (third refused by the provider, see §6.1)" is the shape.
- **Tie-breaking is unavailable at n=2 by construction, and the tie resolves to the WORST
  observed outcome** — `report.py`'s G2 rule, which already governs the no-unique-mode case
  at n=3. The item is always counted unstable. *(Amended at v0.30. As first written at v0.29
  this clause said "reported as unstable with no modal outcome, not resolved by picking one",
  which contradicted G2 — an inconsistency introduced by writing §6.1 without reconciling it
  against the already-built reporter. G2 wins on two grounds: it embodies the same principle
  §6.1 was reaching for — never round in the pipeline's favour, take the conservative reading
  — and "worst observed" is a **defined** status, whereas "no modal outcome" leaves the item's
  standing in criterion 2's numerator undefined and invites some later piece of code to
  improvise a treatment for it. Deferring keeps the item honestly scored and inside criterion
  2's denominator.)*
- **Do not change the completion cap, temperature, prompt, or any other request parameter
  to obtain the missing run.** A cassette recorded under different parameters is not
  comparable with the rest of the set, so forcing one trades a single clean data point for
  a confound spanning every number the set produces. This is a real finding about the
  model, not a gap to be closed by re-rolling.

**The instance that created this rule: `C17-021` run 3, 2026-08-24.** `openai/gpt-oss-120b`
returned HTTP 400 `json_validate_failed` with an **empty** `failed_generation` on three
consecutive attempts, the last as the first call of a cold process, while runs 1 and 2 of the
byte-identical request had recorded cleanly. `C17-021` is the reciprocal-duty segment behind
§8.4's `mutual_obligation` gap. See CLAUDE.md's debt list for the full failure-mode entry.
`C17-021` is therefore scored over **2 runs**, and its 35 sibling cassettes over 3.

---

## 7. Held-out blinding

> **STATUS (v0.42): the prospective mechanism described in this section was NEVER PERFORMED
> and is now established as unperformable for this project's drafting cadence. It ran once,
> on 2026-08-29, in the amended one-sided form described in §7.1 below, and returned
> `K = 14/32` → REDESIGN.** The original text is retained unedited beneath this line, per
> this document's corrections-are-new-text discipline; **§7.1 is the operative process**,
> and the text below is a dated record of the design that was superseded, not instructions
> to follow.

- Per batch, a seeded draw selects **2 of 10** items to withhold.
- **The reviewer holds the seed and runs the draw.** The drafter never sees which items
  are held out until session 11.
- Withheld drafts live in `gold/holdout/drafts/` (gitignored). Review packets are
  *generated* documents containing only the reviewable items — the reviewer never
  navigates the raw annotation tree.

**Second-annotator mechanism (CONFIRMED v0.7).** At the held-out checkpoint, a **fresh
subagent** annotates all 20 cold from `holdout_annotation.md` (guideline + raw segments +
empty templates; no drafts, no access to this session's history). Its completed
annotations are **committed and hashed before** the comparison is run. The reviewer then
adjudicates every disagreement, and additionally **spot-checks 5 of the 20 items** drawn
by the same seeded mechanism — the spot-check is what keeps the reviewer's own eyes on
items where the two annotators *agreed*, which is exactly where a shared blind spot hides.

**This is a weaker claim than an independent human second annotator, and is reported as
one.** The subagent shares a model family, and therefore shares priors, with the drafter.
Its errors are **correlated** with the drafter's in a way a second human's would not be:
where the guideline is ambiguous in a way that biases a language model, both annotators
tend to go wrong in the same direction, and the disagreement count K cannot see it. K is
therefore a **lower bound** on the true disagreement rate against a genuinely independent
annotator, not an estimate of it. Every published use of K must say so. The 5-item
reviewer spot-check is a partial, deliberately-acknowledged-as-partial mitigation: five
items cannot certify anything, but they can catch a gross shared error.
- **K counts disagreements, not confirmed first-pass errors** — if adjudication finds the
  second annotator wrong, it still counts. Item-level, not field-level. A prediction
  inside the accept-set is not a disagreement; a defensible label *outside* it is.

> **SUPERSEDED IN PART BY §5.1 (v0.45).** The clause above is the one place this document ever
> stated how two annotators are compared, and it says *"a **prediction** inside the accept-set"* —
> reaching for the pipeline's word while describing two annotators, which is the conflation §5.1
> rules on. **From v0.45, every annotator comparison uses §5.1's predicate `A`, not §5.** Three
> things change: an out-of-vocabulary value is `NON_CONFORMING`, never a disagreement; accept-set
> clauses compare by mutual membership rather than one-sidedly against gold's set; and bands are
> derived at the surviving `n`. The 2026-08-29 run recomputed under `A` gives **K = 7/27**, still
> **REDESIGN** — see §5.1's table.

**Thresholds, fixed in advance:**

| K / 20 | Verdict |
| :--- | :--- |
| 0–1 | **PROCEED** — report K/20 with its Wilson CI; claim no rate below 5% |
| 2–3 | **DIAGNOSE** — clustered (≥2 on one field/rule) → fix rule, re-check across all 100, draw a second disjoint 20, proceed iff K₂ ≤ 1. Diffuse → treat as ≥4 |
| ≥4 | **REDESIGN** — re-annotate all 100 under a revised guideline *and* a changed process |

N=20 catches a ≥15% error rate ~82% of the time, is a coin flip at 10%, and cannot
certify 5%. It is a tripwire, not an estimator, and must be reported as one.

### 7.1 Amendment (v0.42) — what was actually run, and why the design above could not be

**This is a process amendment, not a correction of a typo.** The mechanism above assumes a
*prospective* withhold: items set aside at draw time and never seen by the reviewer until
the check. **That assumption was never satisfied for any batch, and by the time §7 was
attempted it could not be satisfied retroactively.** All 32 locked items had been
individually reviewer-signed-off — 24 carry `adjudicated_by: reviewer`, 2 carry
`reviewer_status: RULED_BY_REVIEWER`, all 32 are `APPROVED` — so there was no item in the
set the reviewer had not already adjudicated, and `gold/holdout/drafts/` had never existed.

**The root cause is a cadence mismatch, and it is worth naming so the next design does not
repeat it.** §7 presumes batches are drawn, annotated, and closed with a subset quarantined
throughout. This project's actual cadence is *iterative and reviewer-coupled*: every item is
escalated, adjudicated, or at minimum signed off item-by-item as it is drafted, and the
guideline is amended from the items as they are annotated. Under that cadence a prospective
withhold is not merely skipped, it is **incompatible** — an unreviewed item cannot be locked,
and §14.4's own rule removes reviewed items from the holdout pool, which at 100% review
coverage empties the pool.

**What was run instead — one-sided blinding.** A fresh cold annotator (never the drafter's
session, and deliberately not a context-inheriting fork) annotates from a field-allowlisted
packet of raw segments plus this guideline. **The cold annotator is blind to the drafts; the
reviewer is blind to nothing.** The result is therefore a **cold second-annotator check**,
not a held-out one, and must be published under that name.

**Consequential differences from the design above, each of which must travel with any
published K:**

1. **Census, not a 2-of-10 sample.** With nothing withheld there is no sample to draw, and
   the leak measurement below caps the uncontaminated subgroup regardless of N. The whole
   locked set is annotated cold. **A census has no sampling error** — K/N is exact for the
   locked set, and the Wilson interval speaks only to extrapolating to future items.
2. **§14.4's holdout-pool filter is suspended**, being inoperative once every item is
   reviewed. One consequence is favourable and is claimed: the sample is **not**
   systematically easier than the gold set, which §14.4's own accepted limitation concedes
   the original design could not avoid.
3. **Verdict bands must be re-derived for the actual N**, by preserving §7's *evidential
   strength* (the Wilson₉₅ lower bound at each trigger) rather than its raw counts. At
   N=32 that gives PROCEED ≤2 / DIAGNOSE 3–5 / REDESIGN ≥6. Bands are fixed **before** the
   comparison and never revised after K is known.
4. **The guideline leaks the answers, and this is now measured rather than suspected.**
   20 of 32 items have their `span_text` quoted verbatim in this document; grading the
   remaining 12 by citation leaves **3** items uncontaminated. K is therefore reported as an
   L0/L1/L2 leak gradient with every N inline — *and* the gradient is confounded with
   difficulty, because this document works through exactly the segments that were hard.
   **A leak-controlled comparison is not available from a corpus the guideline was authored
   from.** The channel that survives is the one this document never states for any segment:
   **item count and exclusion decisions**.
5. **The spot-check's stated purpose does not survive.** §7 justifies it as the reviewer's
   *fresh* eyes on agreements; those eyes are not fresh. It is still run, and on this
   occasion it earned its place — see the `known_gaps` finding below.

**The finding that most matters, and it is about this document, not about an annotator.**
`known_gaps` is **not one of §5's eight clauses**, so no disagreement on it can affect K.
Measured: the two annotators disagree on `known_gaps` for **19.4% of matched items**, and
that disagreement moves §9's in-force criterion-2 denominator (`len(known_gaps) == 0`) from
**15 items to 17** — a ~13% swing in the denominator of this project's headline acceptance
figure, entirely invisible to the instrument meant to be measuring annotation quality.
**Until this is resolved, no K should be trusted, including any K computed to check whether
a REDESIGN response worked.** Whether the fix is a ninth §5 clause or a separately-tracked
and separately-thresholded agreement rate is an **open decision, deliberately not taken
here** — it turns on whether §5 is one predicate serving both pipeline scoring and annotator
comparison, or two predicates sharing eight clauses. Full statement of both options in
`apps/brain/evals/goldens/holdout/RESULTS.md`.

**Full record** — pre-registration, seeds, leak classification, sealed cold annotations,
comparison, and the run log including a failed first attempt — is in
`apps/brain/evals/goldens/holdout/`.

---

## 8. Known v1 gaps — annotate honestly, do not avoid

These forms are **deliberately included** in the gold set. Annotate what the document
says; if v1 cannot compile it, that is a measurement, not an annotation error.

| Gap | v1 behavior |
| :--- | :--- |
| `within thirty (30) days` | `UNMAPPABLE_TEMPORAL` — `_WITHIN_RE` requires a bare digit |
| `no later than` / `on or before` / `prior to` | `UNMAPPABLE_TEMPORAL` (pinned regression) |
| `during the Term` | `UNMAPPABLE_TEMPORAL` — `_DURING_RE` needs two ISO dates |
| business-day durations | always `underspecified` (no calendar model) |
| any trigger-bearing temporal | always `underspecified` (`resolve_trigger()` returns `None`) |
| `EVERY` + `DURING` composed | **CORRECTED v0.61 (F19) — this row stated the GRAMMAR path and was read as the pipeline's. On the EXTRACTION path it is `UNMAPPABLE_TEMPORAL`, whole candidate rejected**: `_EVERY_RE` is `$`-anchored after the unit, so `every 30 days during …` matches no form at all. `EVERY`-only-with-a-warning is real but reachable only from a hand-built DSL string, which extraction never produces (§8.11) |
| Lead-time deadline (`at least N <unit> before <trigger>`) | Unrepresentable — **no v1 form pairs a `duration` with a `direction`**, so the lead time has nowhere to go and composition does not rescue it (§8.11) |
| `within N <unit> after/from/following` | `UNMAPPABLE_TEMPORAL` — `_WITHIN_RE` requires the preposition `of` (§8.6) |
| `upon` / `following` / `prior to` / `on` / `at` / `as of` + trigger | `UNMAPPABLE_TEMPORAL` — `_RELATIVE_RE` accepts only `before`/`after`; **133 of 164 trigger-bearing segments rejected** (§8.9) |
| Mutual/reciprocal duty (both parties bound) | Unrepresentable — one `obligor`, one `obligee`, CHECK they differ (§8.4) |
| Compound-action duty (two verbs, one object) | Only the primary verb is representable — `action` holds one verb (§8.3) |
| `UNLESS` / any exception carve-out | **Does NOT fail to parse on the extraction path (v0.28 correction).** The grammar rejects a literal DSL `UNLESS`, but `ir_compile._build_dsl()` quotes every `condition_raws` entry, so a carve-out arriving as extracted text compiles into an `AtomPredicate` verbatim. The failure is **silent** — a clause-7 `PARTIAL`, or a spuriously `FULLY_CORRECT` item whose carve-out was dropped — not a visible compile failure (§8.2, §3.8.1) |
| Redacted value (`**`, `[***]`) | Value withheld in the filing; unresolvable by any pipeline stage (§8.1) |
| Running header/footer spliced mid-sentence | Not a v1 *compiler* gap — a corpus-text gap that lands inside a scored span (§8.7) |

**Measured in this corpus: 74% of `WITHIN` deadlines (119 of 161) use the parenthetical
form v1 rejects.** See §11 — this is the open scope question from session 1. The ratio
held at 74% both before and after the corpus was rebuilt (§13), across 12 and then 28
documents, which makes it a property of real contract drafting rather than of the sample.

**Independently re-measured in v0.7: 84% (152 of 180).** The second measurement
(`apps/brain/evals/corpus.py profile`) counts every `WITHIN` deadline in the corpus and
classifies it by asking the real `_WITHIN_RE` — imported from `compiler/ir_compile.py`,
not reimplemented — whether it would accept the numeral. It therefore measures what the
compiler actually rejects rather than what a proxy regex predicts it rejects. The two
measurements disagree on the exact count (their sentence-splitting and phrase-extraction
rules differ) and agree on the finding: **the large majority of real `WITHIN` deadlines in
this corpus are uncompilable under v1.** No plausible reading of either number changes the
scope decision in §11.

### 8.1 Redacted values (v0.10)

Confidential-treatment redactions (`**`, `[***]`) replace the operative value of a field —
most often a deadline or a quantity. **Measured: 96 of 1,679 pool segments (5.7%) carry
one, but 14.5% of the hard stratum does** — the high-cross-reference documents are the
complex commercial agreements that got confidential treatment (C04, C02 and E03 hold 91 of
the 96).

**Rule.** Annotate the item. Set the affected field to `null`, name the field in
`missing_fields`, `known_gaps` gains `"redacted_value"`, and record the literal redacted phrase
in the non-scored `redacted_phrase` field.

**`underspecified` is NOT set by this rule (v0.28 — struck).** Through v0.27 this rule said
*"`underspecified = true` with the field named in `missing_fields`"*, which contradicted
**three** other rules at once: §3.9's closed trigger list (a missing temporal is not a trigger),
§14.2's prohibition on using the field for anything outside that list, and §15.3's explicit
argument that *"annotating `underspecified = true` would make **every** such item fail clause 8
of the conjunctive predicate automatically — not because extraction was wrong, but because gold
asserted a capability v1 explicitly declined to build."* `underspecified` follows §3.9 alone,
from the item's parties, dates, triggers and `bd` durations. `missing_fields` is unaffected: §5
excludes it from the predicate, and it is the channel that keeps the withheld-versus-absent
distinction recoverable, which is this rule's actual purpose.

**Why not exclude them.** Excluding redacted segments is the one answer that is clearly
wrong: at 2.5× concentration in the hard stratum it would deplete exactly the documents
§2.2's 25-item floor exists to protect — the same failure mode as the enumeration defect in
§18.6, arriving through an annotation rule instead of a parsing one.

**Why not simply `temporal: null` with no tag.** That conflates *"the contract states no
deadline"* with *"a deadline exists and was withheld from the filing"*. They are different
facts about the document, and untagged they become indistinguishable in criterion 1b and
criterion 2.

### 8.3 Compound-action duties (v0.15 — REVIEWER-CONFIRMED; application ratified 2026-08-22)

**Label discrepancy, recorded rather than quietly reconciled.** This section has carried
*REVIEWER-CONFIRMED* since v0.15, but `C03-02`'s own annotator notes recorded that the ruling
*"was requested three times and not given"* and treated both the tag and the rule as reversible.
The two artifacts disagreed. The reviewer ruled on 2026-08-22 (B1) — one item, confirmed — and
acknowledged the earlier requests had gone unanswered. The rule and its application are now
genuinely confirmed; the discrepancy is left visible because a label that overstated its own
authority for thirteen versions is worth being able to find again.

**The rule, as ruled:** *compound action verbs governing one shared, indivisible object
stay a single item with the full action recorded verbatim; only split when the verbs
govern genuinely separate objects.*

| Shape | Treatment |
| :--- | :--- |
| Two verbs, **one shared indivisible object** — *"provide to AT&T, **and keep current**, an escalation document"* | **One item.** Primary verb in `action`, full verb phrase verbatim in `annotator_notes`, `known_gaps: ["compound_action"]` |
| Two verbs, **genuinely separate objects** — *"responsible for **the installation of new software releases** … **and the distribution of documentation updates**"* | **Two items** (§4.3) |

The discriminating test is **not** "one object or two" on its own: *"shall promptly notify
and remedy any breach"* shares an object yet the performances are independent. The test is
whether the verbs are **aspects of one indivisible performance** or **separate
performances**.

**That test moved to §4.3 at v0.28 and is stated there, once, for both sections.** It was
duplicated here and in §4.3 in contradictory forms — §4.3 tested object identity, this section
tested performance identity — and the two gave opposite answers on this section's own
`notify and remedy` example. §8.3 now governs only the **tag**: when the split decision made
under §4.3 yields one item, what is recorded about the verb that `action` cannot hold.

`known_gaps: ["compound_action"]` is retained on single items even though the annotation is
*correct* under this rule: IR v1's `action` still holds one verb, so the field genuinely
under-records the sentence, and the tag keeps that recoverable from data rather than from
prose.

**The tag records a loss, and fires only where there is one (v0.28 — F2).**

- Dropped verb maps to a **different** taxonomy verb than `action` → **tag**. *"provide … and
  keep current"* → `PROVIDE` + `MAINTAIN` (`C03-02`).
- Both verbs map to the **same** taxonomy verb → **do not tag.** A legal doublet such as
  *"indemnify and hold harmless"* loses nothing — §8.8 names `hold harmless`→`INDEMNIFY` as
  defensibly mappable — and tagging it would assert a v1 limitation that does not exist while
  removing a fully-scoreable item from §9's `len(known_gaps) == 0` denominator. Same objection
  §3.5.1 raises against tagging joint obligors.
- Dropped verb is **outside the taxonomy entirely** (*"label and package"*) → it is genuinely
  lost: tag **`compound_action` and `action_not_in_taxonomy`** (§8.8). Both apply; §9's per-tag
  counts are non-summable and already say so. Settled here rather than left to be discovered.

**Branch 3's determinant is non-membership PLUS non-mappability, not bare non-membership
(v0.47 — REVIEWER-RULED, and this is a correction to how the three branches read together).**
The branches above are stated in terms of what a dropped verb *"maps to"*, which is §8.8's
**defensible-mapping** notion, not raw membership in `ACTIONS`. Read as bare membership, branch 3
fires on branch 2's **own worked example**: `hold harmless` is not in the 34-verb list either, yet
§8.8 names `hold harmless`→`INDEMNIFY` as defensibly mappable and branch 2 exists precisely to say
that doublet loses nothing. So the test is:

> a dropped verb triggers branch 3 iff it is **neither a taxonomy member nor defensibly mappable
> to the verb in `action`**.

Found while ruling §8.3.2 below; recorded here because it governs all three branches, not only the
item that exposed it.

### 8.3.2 Near-synonym chains whose alternatives are all off-taxonomy (v0.47 — REVIEWER-RULED)

**Ruled: branch 3 applies on its letter. The tags are cumulative.** `E01-01` — *"No provisions of
this Agreement shall be deemed **waived, amended, supplemented or modified** by any Party
hereto…"* — takes **three** tags: `compound_action`, `action_not_in_taxonomy` and (for its
separate carve-out) `exception_unsupported`. `WAIVE` is a taxonomy member; **`AMEND`, `SUPPLEMENT`
and `MODIFY` are not**, verified against `compiler/ast.py`'s real `ACTIONS`, and none is defensibly
mappable to `WAIVE` — amending a provision and waiving one are different legal acts, and gold's own
notes claim no mapping, only that *"only WAIVE exists in the 34-verb taxonomy."*

**The rejected alternative, and why.** Branch 2's *spirit* was genuinely arguable here: both
annotators independently described the chain as one act-type — gold *"a compound near-synonymous
action"*, cold *"disjunctive alternatives of one prohibited act-type over one indivisible
object"* — which is the same intuition branch 2 uses to exempt *"indemnify and hold harmless"*.
**Rejected because branch 2 states that intuition as a mechanical mapping test, and extending it
to a "feels like a legal doublet" judgment would trade a checkable boundary for an unfalsifiable
one** — the same preference for precise mechanical tests over vague ones that §2.5.1, §3.8.2 and
§5's number rule each already record. Where a defensible mapping genuinely exists, branch 2 still
fires on its own terms; what is refused is a branch-2 exemption with no mapping behind it.

**Neither annotator's answer is adopted as-is, and cold's near-miss is instructive.** Gold applied
no branch at all — it recorded branch 3's condition in its notes (*"only WAIVE exists…"*) and drew
no tag from it. Cold reached branch 3's **conclusion** through branch 1's **premise**: *"the
dropped verbs map to different taxonomy labels than the primary"* — they map to **none**. A right
answer via a false premise is not adopted, because the premise is what generalises.

**Re-check across all prior batches, per §10.** Every locked item carrying `compound_action` or
`action_not_in_taxonomy` was re-read against the corrected branch test:

| item | dropped verb(s) | status | outcome |
| :--- | :--- | :--- | :--- |
| `C03-02` | *"keep current"* → `MAINTAIN` | a **taxonomy member** | branch 1 — `compound_action` only. **Unchanged** |
| `E01-01` | *amend, supplement, modify* | non-members, **no** defensible mapping | **branch 3 — gains `action_not_in_taxonomy`.** Restamp pending, §10.1 F8 |
| `C10-01` | *defend*, *hold harmless* | `hold harmless`→`INDEMNIFY` is §8.8's own named mapping; **`defend` is neither a member nor mappable (§8.8.2)** | **branch 3 — gains `action_not_in_taxonomy`. RULED and restamped v0.48** |
| `C10-02`, `C14-04` | n/a — single-verb items | carry `action_not_in_taxonomy` on §8.8's own ground | **Unchanged** |

**`C10-01` is deliberately NOT decided here.** Its own notes state branch 3's raw condition —
*"DEFEND and HOLD_HARMLESS are not taxonomy members at all"* — so a bare-membership reading would
restamp it too. Whether **`defend` is defensibly `INDEMNIFY`** is a substantive question (a duty to
defend is conventionally distinct from a duty to indemnify) that was **not** in front of the
reviewer when this ruling was made, and it is not folded in silently. Queued as **§10.1 F11**.

**DECIDED v0.48 — §8.8.2.** `defend` is ruled a genuine gap on corpus evidence (33 sentences use
it with no `indemnify` anywhere in them; `C03` disjoins *"failed to defend or indemnify"*; `C03`
§(c) owes the defence *"whether or not litigation is actually commenced or the allegations are
meritorious"*; `C11` converts a failed defence duty into a payment duty). Branch 3 fires and
`C10-01` is restamped at v0.48. **The parenthetical above — *"a duty to defend is conventionally
distinct from a duty to indemnify"* — was the hypothesis this ruling tested, not an assumption it
rested on, and it held.** Note what the outcome does to this section's own worked reasoning:
`hold harmless` and `defend`, the two non-member verbs of a single triplet, land on **opposite**
sides of the mappability limb — the clearest available demonstration that the limb discriminates
rather than rubber-stamping.


**The full verb phrase goes verbatim in `annotator_notes` in every branch, tagged or not** —
the record of what the sentence said does not depend on whether the tag fires.

**Instances on record:** probe `E05-019` (*"shall be indemnified and held harmless by WHDX and
11i"*) and `C17-066` (*"shall indemnify and hold harmless the other Party and its Affiliates"*),
the latter in a locked item's own source segment and found independently of the probe by M2's
verification sweep. **No corpus-wide rate was measured** — the class's frequency is recoverable
later from `known_gaps` data once the harness runs, and the refinement's correctness does not
depend on it: where nothing is lost, a tag recording a loss is simply wrong.

**Open consequence, recorded not resolved:** for the split case, two items drawn from one
coordinated verb phrase cannot both satisfy §3.1's *minimal contiguous substring*
requirement — "shall … notify … any breach" is not contiguous once "and remedy" is removed.
Overlapping or identical spans then collide under §4.1's IoU alignment. **No split case has
arisen in batch 1** (the one candidate, `E07-010` sentence 3, fails first on its obligor
being "These personnel", not a party), so this is flagged for whichever batch first hits
it rather than solved speculatively.

**Superseded status note:** One sentence can impose two duties on one object
with two verbs — *"Vendor will provide to AT&T, **and keep current**, an escalation
document"* is a one-time `PROVIDE` and an ongoing `MAINTAIN`. IR v1's `action` holds a
single verb, so the sentence cannot be represented whole.

**Rule.** Annotate **one** item on the primary (first) verb, tag
`known_gaps` gains `"compound_action"`, and record the dropped verb(s) verbatim in
`annotator_notes`.

**Why not two items on the same span.** Two gold items with byte-identical spans collide
under §4.1's IoU alignment, which assumes one item per span region — it would create a
scoring defect to record an annotation nuance.

**Why not silence.** Dropping *"keep current"* with only a prose note weakens a continuing
duty into a one-off, the same silent-weakening `ir_compile.py` refuses for temporals (it
raises `UNMAPPABLE_TEMPORAL` rather than quietly emitting `temporal=None`). The tag keeps
the loss recoverable from the data.

**Consequence for §2's clause count:** a compound-action sentence counts as **one**
obligation-bearing clause, not two, for the 1–3 eligibility band.

### 8.7 Corpus artifacts spliced inside a span (v0.18 — REVIEWER-ADJUDICATED)

**Motivating case** — `C04-117`: *"…solely to the extent Miltenyi's exercise of rights
under such licenses is required **27 Miltenyi Biotec-Bellicum Supply Agreement (Execution
Copy, March 27, 2019)** to supply Miltenyi Product to Bellicum…"*

A running page header, bankruptcy docket stamp, `TM` marker or CUAD `Source:` footer is
spliced **mid-sentence** in the source text. Paragraph reconstruction (§18.6) cannot strip
it: the artifact is genuinely inside the sentence in the document, not on a line of its
own. Batch 1 recorded the class (`E07-01`'s notes) and deferred it — that item's span
happened to stop before the artifact. Batch 2's did not, and could not: §3.1's
minimal-*complete*-span rule requires a scope clause that sits on **both sides** of the
splice.

**Measured before the rule was written**, the same discipline §8.6 used:

| | count | note |
| :--- | --: | :--- |
| Pool segments matching the splice pattern | 76 / 1,547 (4.9%) | mechanical match |
| Genuine artifacts after inspection | ~60 (3.9%) | rest are real durations (*"within 30 Days"*) and notice blocks |
| C04 running header | 22 | 12% of that document's segments, **all 22 mid-sentence** |
| C06 docket stamp | 15 | `Case 18-10248-MFW Doc 632-1 Filed 04/18/18 Page 7 of 60` |
| E07 page header · CUAD `Source:` · C22 · E01 · C05 | 7 · 5 · 4 · 2 · 2 | |

**It is document-concentrated, not uniform.** Which documents a batch draws decides how
often it bites, and C04 is a **hard-stratum** document.

**Rule.** Annotate the item. `span_text` and any `conditions` entry carry the artifact
**verbatim**; tag `known_gaps` gains `"corpus_artifact_in_span"`; record the artifact's literal
text and its segment offsets in `annotator_notes`. Criterion 2 is reported with and
without artifact-in-span items, the same paired-reporting shape §9 already applies to
`known_gaps`.

**Why verbatim (Reading A).** `segment_text` must stay byte-identical to what
`run_pipeline()` is handed — §2.3's own rationale, applied to the span instead of to PII.
A gold span that silently cleans the text measures a document the pipeline never sees.

**Why not truncate the span before the artifact (Reading B).** It drops half a scope
clause and one whole `Condition` entry, violating §3.1 and weakening the obligation in
exactly the way §8.3 refuses for dropped verbs.

**Why not exclude artifact-bearing segments (Reading C).** It would remove ~3.9% of the
pool and **12% of C04**, a hard-stratum document — §13's and §18.6's
difficulty-correlated depletion arriving through a third mechanism. Batch 1's measurement
that artifacts overall are *not* difficulty-correlated (hard 1.2%, standard 9.1%) does not
cover this subclass: the mid-sentence splice is concentrated in C04 and C06.

**Two second-order consequences, recorded because both are scored, not cosmetic:**

1. The artifact contaminates `conditions` as well as `span_text` — `C04-01`'s first
   condition entry carries it — so §5's clause 7 is affected, not only span alignment.
2. The C04 artifact **contains a real date** (*March 27, 2019*) inside an item whose
   `temporal` is `null`. That is a live false-positive hazard for date extraction.

**This is not a v1 compiler gap.** Unlike §8.1–§8.6, nothing about IR v1 causes it and no
grammar change fixes it. It is a property of the corpus text, and the tag exists so its
effect on criterion 2 is countable rather than folded silently into extraction quality.

---

### 8.3.1 The split-span case (v0.23 — DEFAULT, PENDING CONFIRMATION)

§8.3 recorded this as an **open consequence** and deferred it explicitly: *"two items drawn
from one coordinated verb phrase cannot both satisfy §3.1's minimal contiguous substring
requirement… No split case has arisen in batch 1, so this is flagged for whichever batch
first hits it rather than solved speculatively."*

**It arrived at `C14-076`:** *"**Each party** shall **deduct** such taxes from the payments
due to the other party hereunder … and shall promptly **furnish** such other party with
appropriate tax receipts."* Two governing verbs, genuinely separate objects (*taxes* vs *tax
receipts*), so §4.3 requires two items — and the shared subject `Each party` sits at the head
of the sentence, governing both.

**The trilemma, stated before the choice:**

| Option | Fails on |
| :--- | :--- |
| Both spans = the whole sentence | Byte-identical spans **collide** under §4.1's IoU ≥ 0.5 alignment — §8.3's own stated wall |
| Second span = subject + second verb phrase, skipping the first | **Non-contiguous**, violating §3.1's byte-exact-substring requirement outright |
| Second span = the contiguous verb phrase alone | `obligor` is then taken from **outside** `span_text` |

**~~Rule (default).~~ SUPERSEDED AT v0.31 — see "Amendment (v0.31)" below.** ~~Take the third
option. The second item's `span_text` is the **contiguous verb phrase without the shared
subject** (*"shall promptly furnish such other party with appropriate tax receipts"*). The
shared `obligor` is annotated from the sentence head, and the item is tagged
**`shared_subject_split`** so the exception is countable rather than silent.~~

**Why.** §3.1's byte-exact contiguity is a *hard* requirement the grounding gate enforces
mechanically; §3.5's positional rule is a *methodological* one guarding against inference
from elsewhere in the **document**. Taking a subject from the same sentence, three words
away, is a far smaller departure than either breaking contiguity or colliding the alignment
— and the two spans stay **disjoint**, which keeps §4.1 sound. The cost is real and is
tagged, not hidden: for these items alone, `obligor` is not verifiable from `span_text`.

### Amendment (v0.31) — the third option is mechanically unreachable, and there is a fourth

**The v0.23 default was wrong, and the first real scoring run proved it.** Its reasoning
turned on a distinction between hard and soft constraints: *"§3.1's byte-exact contiguity is
a **hard** requirement the grounding gate enforces mechanically; §3.5's positional rule is a
**methodological** one."* That is the error. The grounding gate enforces **more than
contiguity**: `ground_candidates()` rejects any candidate whose nested fields — `obligor_alias`
included — are not literal substrings of `span_text`, as `NESTED_FIELD_NOT_IN_SPAN`. So
"obligor taken from outside `span_text`" is **not** a methodological cost. It is a second
mechanical rule of the *same gate* that rules out option 2, and it makes **option 3
unreachable by the pipeline by construction**.

**Measured, not argued.** Scoring the 35 recorded cassettes put `C14-02` at `MISSED` on all
three runs. The model had in fact extracted the duty correctly — run 3 emitted an obligation
with `action = PROVIDE`, matching *furnish* — but with `span_text` spanning `[12:253]`
against gold's `[184:253]`, IoU 0.286. It could not have done otherwise: emitting gold's span
while naming `Each party` as obligor is precisely what the grounding gate refuses.

**The fourth option, absent from the original trilemma.**

| Option | Fails on |
| :--- | :--- |
| 1 · Both spans = the whole sentence | Byte-identical spans collide under §4.1 |
| 2 · Subject + second verb phrase, skipping the first | Non-contiguous; violates §3.1 |
| 3 · Contiguous verb phrase alone *(the v0.23 default)* | **`NESTED_FIELD_NOT_IN_SPAN` — unreachable by the pipeline** |
| **4 · Contiguous, from the shared subject through the END of the second verb phrase** | **Nothing mechanical. Adopted.** |

**Rule (v0.31).** The second item's `span_text` runs **contiguously from the shared subject
through the end of its own verb phrase**, and therefore properly **contains** the first
item's span. For `C14-076` that is `[12:253]` — *"Each party shall deduct … and shall
promptly furnish such other party with appropriate tax receipts"* — against `C14-01`'s
`[12:178]`. Contiguous (§3.1 ✓), `obligor` and `obligee` both inside `span_text` (grounding
gate ✓), and **not** byte-identical to the first span, so §4.1 does not collide. The item
stays tagged **`shared_subject_split`**: the exception is still countable, and what is tagged
has changed from "obligor unverifiable" to "spans are nested".

**The cost, stated rather than buried.** The two spans are **nested**, with IoU 0.689 between
them — above §4.1's 0.5 threshold. Greedy-by-descending-IoU resolves this correctly *when the
model emits both spans*: an exact match to `[12:178]` pairs with `C14-01` at IoU 1.0 before
`[12:253]` is considered, which then pairs with `C14-02`. Run 3 of the recorded set emitted
exactly that pair, so this is observed behaviour, not a hoped-for one. **When the model emits
only ONE span the pairing is genuinely ambiguous** and one of the two items will be `MISSED`.
That is a real, accepted limitation of option 4 — and it is strictly better than option 3,
under which the item could never be scored correctly at all.

**Conforming.** `C14-02` is the only locked item carrying `shared_subject_split` and is the
only item this amendment changes. **It is NOT yet conformed** — doing so restamps it and
collides with two invariants that need their own decision; see §22.

**Why this is not §8.3's one-item case.** §8.3 keeps *one* item when two verbs are aspects of
one indivisible performance. Deducting tax and furnishing a receipt are separate
performances with separate objects, which is exactly the branch §8.3 sends to §4.3 — and
that branch had never been exercised until now.

**Pending confirmation because it sets the span rule for every future split.** If the
reviewer prefers the whole-sentence option, §4.1 needs an accompanying tie-break amendment
for identical spans, which is why that option is not merely a matter of taste.

### 8.8 Out-of-taxonomy action verbs (v0.24 — REVIEWER-RULED)

`compiler/ast.py`'s `ACTIONS` is a **closed 34-verb list**. Real contract verbs routinely fall
outside it with no defensible member to map onto.

**Measured at the granularity that matters.** A seeded random sample of 40 party-subject
obligation clauses (seed `108325`), hand-classified:

| Class | n | Share of annotatable |
| :--- | --: | --: |
| Not an obligation clause at all (copular *"shall not be liable/entitled"*, non-party subject, Agreement-as-subject) | 14 / 40 | — |
| Verb **is** in the taxonomy | 10 | 38% |
| **Defensibly mappable** — `hold harmless`→`INDEMNIFY`, `nominate`/`designate`→`APPOINT`, `arrange`→`PROCURE`, `address and correct`→`CURE`, `continue to maintain`→`MAINTAIN`, `deduct`→`WITHHOLD` | 10 | 38% |
| **Genuine gap** — `resign`, `discontinue`, `perform` ×2, `approve`, `request` | **6** | **23%** |

**23%, 95% Wilson CI [11%, 42%].** An earlier token-weighted estimate of 44% is superseded: it
measured share of verb *tokens* over the head of the distribution, over-weighting a few
frequent verbs, and answers a different question than *"what share of items will have an
untaggable action."*

**Rule.** Applies **only** to the genuine-gap class. A defensibly mappable verb is **not**
tagged — `deduct`→`WITHHOLD` (`C14-01`) is the worked example of a mapping that lands.

- `action` holds the **nearest** taxonomy verb.
- `action_accept_set` holds **that verb alone**, no widening.
- The real verb is recorded **verbatim** in `annotator_notes`.
- `known_gaps` gains **`"action_not_in_taxonomy"`**.

**Why not widen `ACTIONS`.** A v1 IR change against blueprint §21's explicit freeze, and it
would tune the IR to the corpus it is about to be graded on — the identical objection §11
raised against widening `_WITHIN_RE` before measuring.

**Why not generous accept-sets.** A set wide enough to admit `PROCESS` for *"perform the
capsule appearance test"* stops measuring whether extraction identified the action at all,
which is what §3.4 exists to prevent.

**SUB-CHOICE, adopted as default and flagged — v0.24 default, pending confirmation.** The
single-verb accept-set means an extractor scores clause 2 correct only by picking the *same*
near-miss the annotator picked; §14.4's objection to defaults partly applies. The alternative
— an **empty** `action_accept_set`, making every such item an automatic `PARTIAL` — is more
honest that no correct answer exists, but converts a measurement question into a guaranteed
failure for roughly one item in four. Revisit once batch 3 supplies a second rate.

**CONFIRMED AND THE FLAG DISCHARGED at v0.64 — see §8.8.5 (§10.1 F22).** The single-verb
accept-set stands; the empty-set alternative is re-priced with v0.59's kind-scoping (which has
since removed every item in this class from §9.1's in-force denominator, so its v0.24 cost lands
only on the all-items figure) and still rejected; the narrow "widen among near-synonyms of the
nearest verb" fix is rejected on a measurement — it admits **nothing** on 4 of 4 items that
recorded a runner-up. The complaint stated in the paragraph above is **not** dismissed: it is
answered by a reporting rule (§8.8.5's G9), not by a data change. **The paragraph above is left
as written and is a dated record of the open question, not live status.**

**Consequence, stated rather than discovered later.** At 23% this tag attaches to about one
gold item in four. With batch 1's ~40% structurally-uncompilable finding it is a **second,
independent** arithmetic constraint on criterion 2's ≥80% bar. It is not an extraction-quality
finding and must not be reported as one.

**No locked item carries this tag yet** — `dispose` (`C02-049`) and `analyze` (`C04-118`) both
sit in segments excluded under §2, so the first real instance is still ahead.

**Superseded (v0.48): the paragraph above is a dated record, not live status.** Locked items now
carry this tag — `C10-02` and `C14-04` on this section's own ground, and, from v0.47/v0.48's
rulings, `E01-01` (§8.3.2) and `C10-01` (§8.8.2 below). Left unedited per the corrections-are-new-
text discipline.

#### 8.8.2 `defend` is a GENUINE GAP, not defensibly `INDEMNIFY` (v0.48 — REVIEWER-RULED, §10.1 F11)

**The question, and why it was not answerable by lookup.** §8.3.2's v0.47 re-check left `C10-01`
open: its span reads *"the Supplier shall **indemnify** the Distributor, **defend** and **hold
harmless** against any liability…"*, and §8.3's corrected branch test fires branch 3 iff a dropped
verb is **neither a taxonomy member nor defensibly mappable** to the verb in `action`.
`hold harmless`→`INDEMNIFY` is already this section's own named mapping, so the item turned
**entirely** on `defend`. Whether a duty to defend is conventionally the same duty as a duty to
indemnify is a substantive question about contract drafting, not a taxonomy-lookup question, and
it was put to the corpus rather than asserted.

**Ruled: `defend` is NOT defensibly mappable to `INDEMNIFY`. Branch 3 fires. `C10-01` gains
`action_not_in_taxonomy`**, joining `E01-01` as the set's second three-tag item.
`action_accept_set` already read `['INDEMNIFY']`, which is this section's single-verb requirement,
so **no accept-set change**. Verified against `compiler/ast.py`'s real 34-verb `ACTIONS`: there is
no `DEFEND`, and no member denotes conducting a defence (`RECOVER` and `REPAIR` are the nearest by
appearance and neither is one).

**MEASURED ACROSS THE WHOLE 28-DOCUMENT CORPUS, not argued from outside it.** 187 sentences use an
indemnity-family term. The detector was validated first against two known sentences — `C10`'s own
`C10-016` verb string and `C17`'s *"indemnify and hold harmless"*, the instance §8.3.2 already
cites — before any count was read off it.

| `indemnify` | `defend` | `hold harmless` | sentences |
| :--- | :--- | :--- | --: |
| ✓ | — | — | **86** |
| ✓ | ✓ | — | 30 |
| — | **✓** | — | **30** |
| ✓ | ✓ | ✓ | 28 |
| ✓ | — | ✓ | 9 |
| — | ✓ | ✓ | 3 |
| — | — | ✓ | 1 |

**33 sentences carry `defend`/`defence` with no `indemnify` in them at all.** A synonym is not
used alone 33 times and added 58 times.

**Three passages settle it, and all three are the corpus's own words.**

1. **`C03` — the contract treats them as two obligations that can be failed independently:**
   *"…except in a case where a Party has **failed to defend or indemnify** the other Party where
   it had an obligation to do so pursuant to Sections 3.15 or 3.36…"*
2. **`C03` §(c) — the defence duty is expressly triggered by allegations that may be meritless,
   which no indemnity can be:** *"Vendor shall conduct the defense … at Vendor's expense, against
   any claim … within the scope of Subsection (a) above, **whether or not litigation is actually
   commenced or the allegations are meritorious**…"* Subsection (a) is the indemnity; (c) is a
   separately numbered defence clause. A duty owed on a meritless allegation is a duty owed when
   there is, by definition, no loss to indemnify. This is the black-letter *"the duty to defend is
   broader than the duty to indemnify"* distinction, appearing **in this corpus** rather than
   imported into it.
3. **`C11` — breach of the defence duty *converts into* a payment duty, so they cannot be one
   duty:** *"If Franchisee **fails to assume the defense**, BKC may defend the action … and
   Franchisee **shall pay** to BKC all costs, including attorney's fees, incurred by BKC in
   effecting such defense, **in addition to** any sum which BKC may…"*

Structurally the same: defence carries counsel selection, litigation control, settlement authority
and progress reporting — 11 sentences across 5 documents assign defence *control* to a named
party, 15 across 11 documents tie settlement to it. An indemnity carries none of these.
**`defend` is a duty to *do* something; `indemnify` is a duty to *bear a loss*.** Mapping one onto
the other does not lose a shade of meaning, it loses the entire performance — which is exactly
what §8.8's mappable list never does: every entry there (`hold harmless`→`INDEMNIFY`,
`nominate`→`APPOINT`, `arrange`→`PROCURE`, `deduct`→`WITHHOLD`) maps a verb onto a member
denoting the **same** performance.

**`hold harmless`→`INDEMNIFY` is untouched and stays in the mappable list.** `hold harmless` alone
would have kept `C10-01` on branch 2; it is `defend` alone that moves it. The two halves of the
classic triplet come out on **opposite sides of the same test**, which is the useful result: this
is the first exercise of §8.3's v0.47 non-mappability limb against a verb this section had not
already ruled on, and the limb **discriminates** rather than rubber-stamping.

**Added to this section's genuine-gap class**, alongside `resign`, `discontinue`, `perform`,
`approve` and `request` — and it is the first entry there that is not merely *absent* from
`ACTIONS` but affirmatively **distinct from its nearest member**. Recorded as its own class of
reason so the next mapping question asks *"same performance?"* rather than *"close enough?"*.

**The 23% measured rate is NOT restated upward by this ruling.** That figure came from a seeded
40-clause sample; `defend` did not appear in it, and one adjudicated verb outside the sample does
not move a sample-based rate. The rate stands at 23%, 95% Wilson CI [11%, 42%], unchanged.

#### 8.8.3 `purchase` is MAPPABLE to `PROCURE`; `defer` is a GENUINE GAP (v0.53 — §14.4 drafting session, `C11-094` #3 and `C04-117` #1)

**Why both are adjudicated in one subsection.** They arrived together — the two `MAY` spans §10.2
ruled eligible at v0.52 — and v0.52 flagged both into their segment files as *"must not be
silently resolved by whoever drafts it"*. They are kept together because, like §8.8.2's two halves
of the indemnity triplet, **they go through the identical test and come out on opposite sides**,
which is the result worth recording: the test discriminates rather than rubber-stamping in either
direction.

**The test applied is §8.8.2's, unchanged** — not *"close enough?"* but *"does a taxonomy member
denote the SAME PERFORMANCE?"*, with its two corpus discriminators: does the corpus treat the two
as separately failable, and does one carry performance machinery the other lacks. Every count
below comes from the same 1,547-segment pool, rebuilt from `evals/corpus.py` (**the rebuild
reproduces 1,547 exactly**, which is the pool's own known-answer gate), and **every detector was
validated against a named known answer before any count was read off it** (Standing Principle 7).

##### `purchase` → `PROCURE`: DEFENSIBLY MAPPABLE. No tag.

`ACTIONS` has no `PURCHASE`, `BUY` or `ACQUIRE` — checked by execution against the real 34-verb
list, which is why cold's `PURCHASE`/`BUY`/`ACQUIRE` set was unlockable. **`PROCURE` is the
nearest member, and it denotes the same performance: obtaining the thing.**

**Measured, and the sense of `procure` in THIS corpus is what settles it.** The verb occurs in
**12** sentences, and **10 of the 12 use the obtain/secure-a-thing sense**, including outright
buying — `C06-064` *"additional merchandise **procured by Agent**"*, `E08-002` *"from import or
from domestic **procurement**"*, `C03-028` *"shall **procure** all approvals, bonds, certificates,
insurance, inspections, licenses, and permits"*, `C03-064` *"**procure** the required insurance"*.
Only **2** (`C14-104` *"undertakes to **procure that** its Personnel…"*, `C10-002` *"**procure
permission for** the Distributor"*) use the causative cause-a-third-party sense. Purchasing is a
**species** of procuring, and this corpus uses the genus for things that are plainly bought.

**Discriminator 1 — separately failable? No.** Across **251** sentences carrying
`purchase`/`procure`/`acquire`, the two co-occur in **exactly 1**, and that one (`C03-078`) is a
header-spliced fragment where *"**procurement** or trial of Work … **purchased** under this
Agreement"* puts the words in different grammatical roles — **not two enumerated duties**.
Contrast §8.8.2's `defend`, used alone **33** times *and* added alongside `indemnify` **58** times:
that pattern is what separately-failable looks like, and it is absent here.

**Discriminator 2 — distinct machinery? No.** `purchase` adds consideration (*"at fair market
value"*). That is a **differentia of means**, not a different act: BKC ends up holding the
Principal's interest either way. §8.8's own accepted mapping `arrange`→`PROCURE` is a **looser**
fit than this one — arranging does not even require the arranger to end up holding the thing.

**Consequence, stated because it is not obvious from the outcome.** `C11-02`'s
`action_accept_set` is `["PROCURE"]` — a **single member, and NOT because §8.8's genuine-gap rule
fired**. It is single because §3.4 asks for every taxonomy verb a competent annotator could
defend and no second member clears: `PAY` does not compose with this item's own `object_class`
(*"pay the Principal's interest"* is not what the span says), and `TRANSFER` names the executor's
side of the conveyance, not `BKC`'s. **A singleton accept-set must not be read backwards as
evidence of a tag.**

##### `defer` → `WITHHOLD`: GENUINE GAP. `action_not_in_taxonomy` fires.

`ACTIONS` has no `DEFER`, `POSTPONE` or `SUSPEND`; `WITHHOLD` is the nearest member by appearance
— both name an abstention — and cold's `DEFER`/`WITHHOLD`/`SUSPEND` set held exactly one legal
verb. **But nearest is not the same performance, and here it is not.**

**Measured: every `withhold` in this corpus keeps back something OWED, DUE, or REQUESTED.** All
**41** withhold-family sentences fall in three classes and **not one postpones a step that is not
yet due**:

| what is withheld | instances | examples |
| :--- | --: | :--- |
| consent / approval | ~24 | *"such consent not to be unreasonably **withheld**"* (`C02-012`, `C02-076`, `C05-075`, `C13-048`, `E03-044`, …) |
| tax deducted from a payment | ~9 | `C14-076` *"**withhold** such taxes from the payments due"* — **§8.8's own `deduct`→`WITHHOLD` worked case** |
| a payment, delivery or document held back | ~8 | `C15-043` *"**withholds** payment of any disputed amount"*, `C14-087` *"will not **withhold** delivery"*, `C17-043` *"may **withhold** any document"* |

**Miltenyi's deferral keeps back nothing owed.** No duty to include additional Products in
Exhibit B exists — *that is precisely what the Parties have yet to agree*. Labelling it `WITHHOLD`
asserts that inclusion **was** due and is being kept back, which is a **stronger** proposition
than the contract's: the **overstating** direction §9.1 ground 2 names as a validity failure, in
§8.2's own words *"stronger than the one the contract imposes."*

**Discriminator 1 — separately failable? YES, and the corpus says so in its own boilerplate.**
**10 of the 41 withhold-family sentences (24.4%), across 5 documents** (`C02`, `C03`, `C13`,
`C15`, `E03`), coordinate `withhold` with a delay verb in the standard formula — *"not to be
unreasonably **withheld, conditioned or delayed**"* (5), *"**withheld or delayed**"* (3),
*"**withhold**, condition or **delay**"* (1), *"**withheld, conditioned, or delayed**"* (1).
Drafters who thought withholding and delaying were one performance would not enumerate both,
systematically, across five documents. **This is the same evidence shape as §8.8.2's
`C03` *"failed to defend or indemnify"*.**

**Discriminator 2 — distinct machinery? YES, and it is the asymmetry that matters.** Withholding
may be permanent; deferring resolves by construction — it carries an **end-point**, here
*"until the Parties have reached agreement"*. **`withhold` is refusing to release something due;
`defer` is postponing a step not yet due.** Mapping loses the whole act, not a shade.

**A tempting counter-argument, considered and REJECTED.** One could say the deferral's temporal
content is not lost, because the IR's own `temporal` field carries
`RELATIVE_TO_TRIGGER(before, "the Parties have reached agreement on this matter")`. **That
reasoning is unsound and must not be reused**: it makes the `action` ruling depend on *another
field's* content for *this one item*, so a bare *"may defer"* with no stated end-point would
decide the same verb the opposite way. §8.8 asks about the **verb**.

**Stated against interest: `defer` occurs EXACTLY ONCE in the whole 1,547-segment pool** —
`C04-117`'s own sentence. There is **no base rate for `defer` itself**, and none is claimed; the
41-sentence measurement is of `WITHHOLD`, the member being mapped *onto*, which is the side the
same-performance test actually needs.

**Added to §8.8's genuine-gap class** alongside `resign`, `discontinue`, `perform`, `approve`,
`request` and (§8.8.2) `defend`. **`purchase` is added to the defensibly-mappable list.**

**Neither addition restates the 23% rate**, for the reason §8.8.2 already gave: that figure is a
seeded 40-clause sample, neither verb appeared in it, and adjudicated verbs from outside a sample
do not move a sample-based rate. It stands at 23%, 95% Wilson CI [11%, 42%].

#### 8.8.4 `be`/`remain` + `responsible`/`liable` **for** X — THE COMPLEMENT DECIDES, NOT THE CONSTRUCTION (v0.56 — §10 amendment, from `C14-076` candidate 1 and `C03-024`)

**Why this is an amendment and not a per-item call.** The construction runs to **121 sentences
across 106 of the 1,547-segment pool (6.9%)**, and `C14_076_INVESTIGATION.md` §2.3 established
that one whole cell of it — affirmative polarity, bare-burden complement — had **no adjudicated
instance anywhere in the gold set**, at 15 instances across 9 documents. §14.4's standing rule
applies: *"repeated uncertainty is a missing rule, and converting it into one is the entire point
of the pre-freeze period."*

**THE STARTING POINT COULD NOT CLASSIFY THE CASE IT WAS TO BE DRAFTED AGAINST, and that is the
finding that set this section's shape.** `C14_076_INVESTIGATION.md` §2.4 proposed, explicitly as a
starting point and not a ruling, *"act-nominalisation complement → obligation-bearing; bare-burden
complement → §8.8 status class"*, and required it be drafted against `C03-024` —
*"AT&T Mobility LLC shall **remain liable for** such Affiliate's **failure** to satisfy its
obligations hereunder"*. **`C03-024` is in neither cell.** Its complement carries no cost word and
no act nominalisation, so the census files it in `OTHER`: the proposed binary is not merely
untested against the edge case, it is **structurally unable to reach it**. Drafting against
`C14-076` alone would have shipped a rule with a hole exactly where the instruction said to look.

##### The rule

**Precondition — this section governs COPULAR predication only.** It applies where a clause
predicates `be`/`remain` + `responsible`/`liable` **for** X of a party. An **active-verb**
allocation is an ordinary obligation and is outside this section entirely: *"Antares shall **bear
the cost** of disposition"* (`C02-049`) and *"Each Party shall **bear its own costs**"* (`E03-027`)
are annotated normally. That is not an arbitrary line — §8.8's excluded class has been the
**copular** one since it was named (*"copular 'shall not be liable/entitled', non-party subject,
Agreement-as-subject"*), and §8.8.1 extended it to `shall have no right` while keeping the
stative-predication core intact.

**Three PRIOR filters, applied before the complement is looked at.** All three are existing rules;
none is created here. They are listed because each has a real worked instance in this construction
and because two of them fire on **locked** segments.

1. **Polarity (§8.8.1).** `C04-163` — *"shall **not** be responsible for payments"* — is excluded
   here even though its complement is an act nominalisation that would otherwise read RENDER.
   **The two axes are independent and neither answers for the other.** Includes **subject**
   negation, which §8.8.1's worked cases do not show: `C15-052`'s *"**NO PARTY** SHALL BE LIABLE
   FOR CONSEQUENTIAL… DAMAGES"* is the same disclaimer with the negator on the subject.
2. **Non-party subject (§3.5).** `E07-010` — *"**These personnel** shall also be responsible for
   the installation of new TIBCO software releases"* — is already excluded in a **locked** segment.
   Its complement is a clean act nominalisation, so the exclusion is on an **orthogonal** ground
   and neither confirms nor falsifies anything about this section.
3. **Not the main predicate (§3.2/§3.2.1).** Where the construction is the **content** of another
   predicate it states nothing about anyone's duty. `C04-117`, inside **locked item `C04-02`'s own
   span**: *"the Parties will negotiate in good faith **which Party(ies) is/are responsible for
   payment** of such Third Party royalties"* — the obligation is `NEGOTIATE`; the responsibility is
   what the negotiation is *about*, and is not yet allocated to anyone. Likewise `C11-070`'s
   *"nor upon **a claim that** BKC is responsible for Franchisee's act or omissions"*.

**Then the complement test, which is §8.8.1's own removal test asked of the complement:**

> **Does the complement name a PERFORMANCE the obligor must render or procure — or a BURDEN the
> obligor must absorb?**
>
> - **RENDER → obligation-bearing.** Annotate normally. The clause commands conduct.
> - **ABSORB → §8.8's copular status class. `NOT_OBLIGATION_BEARING`.** The clause answers
>   *"whose pocket?"*, not *"who must act?"* Nobody is told to do, or to refrain from, anything.

**A head-noun proxy, offered as a census aid and NOT as the rule.** The head noun of the
complement — the first noun, before its post-modifiers — classifies:

| | head noun | worked instances |
| :-- | :--- | :--- |
| **RENDER** | a gerund, or an act nominalisation (`payment`, `performance`, `delivery`, `provision`, `installation`, `procurement`, `ordering`, `obtaining`…); also `obligations` / `duties` / `work`, and a functional domain the obligor must run | `C02-045`, `C14-139`, `C14-028`, `C03-016`, `E01-024`, `E03-004` |
| **ABSORB** | (a) a **cost**: `cost`, `expense`, `tax`, `fee`, `charge`, `surcharge`, `value`; (b) a **risk**: `loss`, `damage`, `liability`, `penalty`, `deficiency`; (c) **another person's fault**: `breach`, `failure`, `default`, `act`/`omission`, `negligence` | `C14-076`, `C15-050`, `C10-021`; `C14-118`, `C17-028`, `E08-022`; **`C03-024`**, `C04-151`, `C13-008` |

##### `C03-024` is decided by limb (c) — and its contrast pair is in the SAME DOCUMENT

This is what the rule is drafted against, and it is `C03`'s own words rather than a distinction
imported into the corpus:

- **`C03-016` — RENDER:** *"provided that **AT&T Mobility LLC shall be responsible for any and all
  obligations of any such Affiliate** under this Agreement."*
- **`C03-024` — ABSORB:** *"so long as **AT&T Mobility LLC shall remain liable for such
  Affiliate's failure to satisfy its obligations** hereunder."*

**Same document, same obligor, same Affiliate-accountability subject — and the drafter chose
different complements.** One puts AT&T Mobility on the hook to see that the obligations are
*performed*; the other allocates the *consequence* of their non-performance. Nothing is commanded
of AT&T Mobility by the second: it is told what its legal position is if someone else fails.
`C03-024` carries an independent second ground besides — the clause is a `so long as` proviso
**conditioning a permitted assignment**, not a standalone undertaking.

The same pair recurs inside one segment and one obligor at **`C04-088`**: *"Bellicum shall be
responsible for all **arrangements** regarding loading, shipment, insurance…"* (RENDER, make the
arrangements) immediately followed by *"Bellicum also shall be responsible for all of the
following **costs and charges**…"* (ABSORB, pay for them).

**Accountability for a third party therefore splits 4–3 rather than falling to one side**: RENDER
where the complement is the third party's *performance*, *obligations* or *work* (`C14-139`,
`C03-016`, `E01-024`, `E03-004` — the last saying so in terms, *"to the same extent it would if it
had done such work itself"*); ABSORB where it is the third party's *failure*, *breach* or *acts and
omissions* (`C03-024`, `C04-151`, `C13-008`).

##### A CITATION THIS RULING FALSIFIES, and it is on the record in a committed artifact

`C14-076` candidate 1's `AMBIGUOUS` disposition justifies itself with *"`C02-045`'s locked item
uses almost identical **'shall be solely responsible for'** language."* The two clauses differ by
exactly the one thing that decides them:

- `C02-045` → **RENDER**: *"solely responsible for **the timely payment of** all such VAT and taxes
  **to the applicable Governmental Authority**"* — an act, a payee, and a standard. Locked as
  `C02-04`, `action: PAY`.
- `C14-076` → **ABSORB**: *"solely responsible for **any and all taxes imposed thereon**"* — a tax,
  and nothing else.

Near-identical on the construction, opposite on the complement. **That is the whole reason this
section is about the complement and not the construction**, and it is why the near-miss citation
survived in the record for as long as it did.

##### Measured — the two §8.8.2 discriminators, over the same 1,547-segment pool

Every count from `evals/goldens/holdout/band_risk/responsible_for_rule.py`; the pool rebuild
reproduces 1,547 exactly (its own known-answer gate), and the classifier is checked against **11**
cases whose disposition is already on record — both sides of the line, plus `C03-024` — before any
total is read off it (Standing Principle 7).

| | sentences | documents |
| :--- | --: | --: |
| construction, pool-wide | **121** | 106 segments (6.9%) |
| removed by the prior polarity filter | 22 | — |
| **RENDER** | **72** | 17 |
| **ABSORB** | **24** | 11 |
| — of which cost / tax / expense | 17 | 9 |
| — of which loss / damage / liability | 4 | 4 |
| — of which **another person's fault** | 3 | 3 |
| escalated (§14.4), embedded, polarity-missed | 1 + 1 + 1 | — |

**The class is LARGER than the investigation reported, and the correction is stated rather than
absorbed: 24 instances across 11 documents, not 15 across 9.** The earlier figure counted the
cost-only sub-shape with a determiner-prefix head test; limbs (b) and (c) — risk allocation and
another person's fault — are in the same class and were not in that cell. `C03-024`'s own cell,
limb (c), is the smallest at 3, which is precisely why it needed drafting rather than discovering.

**Discriminator 1 — does the corpus treat allocation and payment as separately failable? YES.**
**64 explicit pay/bear-the-cost duties across 17 documents** (*"shall reimburse Antares for any
costs"*, *"shall pay as an Expense"*, *"shall bear its own costs"*), and they appear in **all 9 of
the 9 documents** that also carry a cost-allocation ABSORB instance. Drafters who thought
*"responsible for the cost"* **was** the payment duty would not separately write 64 payment duties
alongside it. **Two sentences carry the contrast internally**, which is the strongest form of this
evidence and the same shape as §8.8.2's *"failed to defend or indemnify"*:

- **`C02-048`:** *"**Subject to Antares' obligation to cover the costs set forth in Section
  5.3(b)**, AMAG shall be responsible for all costs incurred due to the Recall…"* — the sentence
  cross-references the **duty** as something that lives elsewhere, and states only the allocation.
- **`E08-041`:** *"The Parties **shall share equally** any applicable arbitration fees … **but
  shall otherwise be responsible for** their respective costs and expenses…"* — one sentence, an
  **active duty verb** for the duty and the **copular** form for the allocation.

**Discriminator 2 — distinct machinery? YES.** A rendering clause carries act, recipient and
standard (`C02-045`: *the timely payment … to the applicable Governmental Authority*). An absorbing
clause carries none of them, and the corpus supplies the mechanics separately, in its invoicing and
reimbursement provisions. Mapping an absorbing clause to `PAY` requires the annotator to **supply a
verb the text does not contain**, and to invent the payee and the timing — asserting a duty
stronger and more specific than the contract's, the overstating direction §9.1 ground 2 and §8.2
both name as a validity failure.

##### The proxy's own error rate, stated rather than hidden

The head-noun proxy is wrong on **4 of the 99 affirmative sentences (4.0%)**. All four are
enumerated in `responsible_for_rule.py`'s `READING_OVERRIDES` with reasons, and the script reports
raw and read-corrected counts side by side so the rate stays visible:

1. **`C05-057` — coordinated predicate.** *"responsible for **and bear the expense of** any filing,
   prosecution, maintenance and enforcement"* — the proxy took its head from the second verb
   phrase. The shared complement is RENDER. Sole instance pool-wide.
2. **`C15-052` — subject negation** (prior filter 1 above). Sole instance pool-wide.
3. **`C11-070` — embedded** (prior filter 3 above). Would have been counted ABSORB, i.e. the right
   answer for the wrong reason.
4. **`C03-107` — genuinely undecided, and recorded as an ESCALATION rather than forced.**

**The escalation trigger, named so it is not rediscovered as a defect.** *"AT&T shall be
responsible for such **determinations**"*, where the same sentence has AT&T already making and
notifying those determinations. A nominalisation of a **completed act of the obligor's own** is a
third shape: `responsible for` there means *answerable for its correctness*, which is neither
rendering a performance nor absorbing an allocated burden. `determination` is deliberately in
**neither** vocabulary. Escalate under §14.4 rather than reading the head noun.

##### Retroactivity and its measured cost — §10.2

**Part 1 — this is a CLARIFICATION and reaches back.** It says what §8.8's copular
"not an obligation clause at all" class already meant, applied to one construction; §8.8.1 did the
same for negated entitlement. No new criterion is layered on.

**Part 2 — the conforming cost is ONE locked segment, measured rather than assumed.** Against all
**22** locked gold segments the construction appears in exactly four, and three need nothing. The
committed disposition of each is stated here rather than summarised, because "no locked item is
touched" is what the whole retroactivity argument rests on and the three are **not** all the same
shape:

| segment | committed disposition | why §8.8.4 changes nothing |
| :--- | :--- | :--- |
| `C02-045` | **`ANNOTATED`** → locked item `C02-04` (`PAY`) | RENDER. Already annotated consistently with this section |
| `C04-117` | **`ANNOTATED`** → locked item `C04-02` (`NEGOTIATE`) | Prior filter 3. The sentence **is** a gold item, but its obligation is to *negotiate*; the construction inside it is the **content of that negotiation**, so §8.8.4 yields no second item and `C04-02` is untouched |
| `E07-010` | **`NOT_OBLIGATION_BEARING`** (§3.5), in `not_annotatable` | Prior filter 2, non-party subject. Already excluded, on an orthogonal ground |
| `C14-076` | candidate 1 — the ABSORB hit | The one span this ruling moves; never an item |

**`C04-117` is the one to read carefully, and an earlier draft of this paragraph got it wrong.**
It said `C04-117` and `E07-010` were both *"removed by prior filters… already disposed of that way
in their committed segment files."* That is true of `E07-010` and **false of `C04-117`**, whose
span is `ANNOTATED`, not excluded. The correct statement is the narrower one in the table: a
locked item exists there and **keeps** its existing `NEGOTIATE` reading, because prior filter 3
prevents the construction from yielding an item of its own — not because the sentence was thrown
out. Corrected in place rather than struck, per §10's live-rule-statement rule; it was caught by
pulling the four committed files directly instead of trusting this paragraph's own summary.

**No locked ITEM is touched, no accept-set moves, and nothing is restamped.**

**Part 3 — direction.** The ruling **removes a candidate**, which is the conservative direction
here rather than §3.4's prohibited one: §3.4's prohibition is on narrowing an accept-set or
removing a **locked item** to manufacture agreement with a prediction already seen, and this
removes neither — candidate 1 has never been an item. **Against-interest disclosure, per §10.2
Part 3's standing requirement: excluding candidate 1 does NOT rescue `C14-076`'s band.** Candidate
2 alone takes the segment to 4 (`C14_076_INVESTIGATION.md` §4 — its two verbs have different
obligors), so the ruling that would most help the segment's locked status is the one this section
declines to make.

##### What this section does NOT decide

- **`C14-076`'s band eligibility.** Candidate 2 alone decides it and remains `AMBIGUOUS` and
  escalated. The segment stays `ESCALATED_BAND_RISK`.
- **Any `action` mapping.** Nothing here widens or narrows `ACTIONS`, and no accept-set changes.
- **A forward note, not a finding.** The RENDER side contains a **functional-domain** sub-shape —
  *"all matters relating to compensation and benefits"* (`C03-128`, `C03-180`), *"the logistics
  associated with its marketing efforts"* (`C05-025`, `C05-032`), *"all regulatory activities"*
  (`C04-054`, `C04-055`). These command conduct and are obligation-bearing, but unspecifically, so
  they are likely §8.8 genuine-gap on `action` and hard for §3.6 on `object_class`. Named here so
  the next annotator to meet one recognises it rather than rediscovering it.

#### 8.8.5 The single-verb accept-set is CONFIRMED, and §14.3 never reached this class (v0.64 — REVIEWER-RULED, §10.1 F22)

**What was open, in this section's own words.** §8.8's SUB-CHOICE paragraph is marked *"v0.24
default, pending confirmation"* and states its own complaint plainly: *"The single-verb
accept-set means an extractor scores clause 2 correct only by picking the SAME near-miss the
annotator picked; §14.4's objection to defaults partly applies."* It named one alternative — an
**empty** `action_accept_set` — and deferred: *"Revisit once batch 3 supplies a second rate."*
Batch 3 supplied two (`C10-02`, `C14-04`); `E08-04` is the third, and its segment file logs the
collision as a forcing function. **Ruled here: the default is CONFIRMED and the flag is
discharged — but for a reason v0.24 did not have, and the collision it was filed under does not
exist.**

##### The class is EIGHT items, not three — measured before anything was ruled about it

| item | real verb | slot | accept-set | `annotator_confidence` |
| :--- | :--- | :--- | :--- | :--- |
| `C10-01` | *defend* (+ *hold harmless*) | `INDEMNIFY` | `['INDEMNIFY']` | `AMBIGUOUS` |
| `C10-02` | *add* | `ESTABLISH` | `['ESTABLISH']` | `AMBIGUOUS` |
| `C14-04` | *perform … to complete* | `PROCESS` | `['PROCESS']` | `AMBIGUOUS` |
| `E01-01` | *amend, supplement, modify* | `WAIVE` | `['WAIVE']` | `AMBIGUOUS` |
| `C04-06` | *defer* | `WITHHOLD` | `['WITHHOLD']` | `CONFIDENT` |
| `C02-07` | *cease and desist* | `PROCESS` | `['PROCESS']` | `CONFIDENT` |
| `E03-03` | *guarantees* | `ENSURE` | `['ENSURE']` | `CONFIDENT` |
| `E08-04` | *dispute* | `PROCESS` | `['PROCESS']` | `CONFIDENT` |

**8 of 48 locked items, 16.7%.** Every one already carries a singleton, so the rule is applied
uniformly across eight items and the three logged instances are only where the collision was
**noticed**. The 16.7% sits inside §8.8's sampled 23%, 95% Wilson CI [11%, 42%]; it is recorded
as a corroborating observation and **the sampled rate is NOT restated**, on §8.8.2's own ground
that a census of locked items does not move a sample-based estimate.

##### THE COLLISION IS A ROUTING ERROR AT §14.1, NOT A CONFLICT BETWEEN TWO LIVE RULES

§14.3 routes an ambiguity *"in an accept-set field"* to a widening. §8.8's genuine-gap branch
forbids widening. They look like they both fire on the same item. **They do not, because
§14.3's precondition is not met.** §14.1 defines `AMBIGUOUS` as *"**The sentence** admits ≥2
defensible readings that yield different gold values"* and glosses the distinction in terms:
*"`AMBIGUOUS` is a property of the text. `UNCERTAIN` is a property of the annotator."*

In a genuine-gap item the **text** is not in doubt. `C10-02`'s sentence says *add*, `C14-04`'s
says *complete*, `E08-04`'s says *dispute* — no annotator disputes what the duty is. What is
in doubt is the **encoding**: which member of a closed list to settle for once it is already
established that none of them denotes the performance. That is §14.1's `UNCERTAIN`, whose route
is §14.4. **And it is the route all three in fact took** — every one carries
`adjudicated_by: reviewer`, and `E03-03`'s notes state the reasoning explicitly for a different
field (*"the ambiguity is not in an accept-set field, so §14.3 routed it to §14.4 rather than to
a widening"*).

##### A SECOND GROUND, which does not depend on that reading — and `C10-02` is why it is stated

**Disclosed rather than glossed: the routing argument is strong for `C14-04` and `E08-04` and
GENUINELY ARGUABLE for `C10-02`.** Its notes weigh `ESTABLISH` (the literal act, *"set up an
entry"*) against `GRANT` (*"adding a party to an insurance certificate does confer
additional-insured status"*), and a reader can fairly call that two readings of the sentence
rather than two encodings of one reading. The ruling does not rest on defeating that.

**§14.3's remedy presupposes that each competing reading is REPRESENTABLE.** Widening records a
fact about the sentence: it admits both, and both are expressible, so the accept-set is the
honest encoding of a real ambiguity — the eval pilot's `PROVIDE`/`REPORT` case for *"submit a
compliance report"*, where **both verbs are correct**. In a genuine gap **none** of the
candidates is correct; the annotator has already ruled that, and the tag is that ruling written
into the data. Widening there does not record what the sentence admits. It records the
annotator's own indecision among known-wrong answers — which is **§14.2's prohibition** (*"Do
not mark an item `underspecified` because you are unsure of the answer… it is a scored field in
the conjunctive predicate"*) applied to clause 2 instead of clause 8.

**The principle, promoted from §14.2 rather than authored here**, in the same shape §8.6.1 took:

> **`action_accept_set` records what the SENTENCE admits, never what the TAXONOMY forces the
> annotator to settle for.**

##### THE NARROW FIX IS REJECTED — ON A MEASUREMENT, NOT A PREFERENCE

The candidate put to this ruling was *"permit widening only among near-synonyms of the nearest
verb, rather than across the full accept-set."* It is worth stating why it is attractive: it
preserves §8.8's *"why not generous accept-sets"* purpose while removing the part §14.3 objects
to. **Both available readings of it collapse, and the first collapses on its own motivating
items.**

**Reading 1 — near-synonyms of the NEAREST verb (the verb in `action`). Measured across every
item in the class that recorded a runner-up, it admits NOTHING:**

| item | nearest | runner-up the annotator actually weighed | near-synonym of the nearest? |
| :--- | :--- | :--- | :--- |
| `C10-02` | `ESTABLISH` | `GRANT` — the notes' *"strongest competitor"*, taken on the legal **effect** | no |
| `C14-04` | `PROCESS` | `DELIVER` | no |
| `E08-04` | `PROCESS` | `COMPLY`, `NEGOTIATE` | no |
| `E03-03` | `ENSURE` | `GUARANTEE`, `WARRANT`, `ASSURE` | **yes — and all three are OFF-TAXONOMY** |

**4 of 4: zero admitted.** The structural reason is visible in the table and is not an artifact
of these four. A runner-up in a genuine-gap item is a **competitor** to the nearest verb — a
different bad fit reached from a different angle — not a synonym of it; and where genuine
synonyms of the nearest verb do exist, they are outside `ACTIONS`, which is what made the item a
gap in the first place. **The fix is not a smaller version of widening. It is the status quo
with extra machinery**, and on `C10-02` it excludes the very competitor that motivated it.

**Reading 2 — near-synonyms of the REAL verb.** That is §8.8.2's mappability test (*"does a
taxonomy member denote the SAME PERFORMANCE?"*) verbatim, and it returns **NO for the whole
class by construction** — a YES is exactly what makes an item defensibly mappable and untagged.

**And it has no mechanical test.** §8.8.2's *"same performance?"* is the only verb-closeness
relation this guideline owns. The narrow fix needs a relation weaker than that and stronger than
*"any taxonomy verb"*, and none exists. Authoring one would trade a checkable boundary for an
unfalsifiable one — **the identical objection §8.3.2 already sustained** when it refused to
extend branch 2 to a *"feels like a legal doublet"* judgment, and the same preference §2.5.1,
§3.8.2 and §5's number rule each record.

##### THE EMPTY-SET ALTERNATIVE IS PRICED WITH THE FACT v0.24 LACKED, AND STILL REJECTED

Stated against this ruling's own conclusion, because the alternative has become materially
cheaper since it was deferred and a confirmation that hid that would be worthless.

**What changed: v0.59's kind-scoping (§8.10, F9) removed every item in this class from the
criterion that matters.** `action_not_in_taxonomy` is `REPRESENTATIONAL`, so §9.1's in-force
denominator already excludes all eight. §8.8's decisive objection in v0.24 — *"converts a
measurement question into a guaranteed failure for roughly one item in four"* — now lands
**only** on the all-items figure, which §9.1 labels *"reported alongside, never as the
criterion."* The v0.24 pricing is a dated record.

**Rejected anyway, and the ground is narrower than the v0.24 one.** Both figures are recoverable
from the committed data under either option: the `action` slot holds the nearest verb whether
the set is `[that verb]` or `[]`, so an analyst wanting the empty-set number computes it from
the tag, and one wanting the singleton number computes it from the slot. **Nothing is destroyed
either way, so the choice is only about which figure is the DEFAULT reading** — and the
singleton keeps clause 2 answering a real, if low-value, question (*did the model settle on the
same near-miss?*) where the empty set makes it answer nothing at all. A tie goes to the rule
already in force and already applied uniformly to eight items.

##### WHAT IS ADDED, because a confirmation must not leave the section's own complaint unanswered

The SUB-CHOICE paragraph's objection is **legitimate and survives this ruling**: on a
genuine-gap item clause 2 is not measuring what clause 2 exists to measure. Confirming the rule
without saying so anywhere the number appears would bank the complaint and publish the figure.

**Rule: wherever criterion-2 figures are reported, clause 2 on an `action_not_in_taxonomy` item
is disclosed as a FORCED-CHOICE AGREEMENT CHECK, not an action-identification measurement**, and
the affected items are named on the spot. This is the honest half of the empty-set alternative
without its data change, and it is the same on-the-spot discipline §9.1's G6 and §6.1 already
require, for the same reason: a reader who does not reach the methods section still gets the
caveat. Implemented as `report.py`'s **G9**.

##### COST — MEASURED ON FOUR INDEPENDENT GROUNDS, EACH VERIFIED BY EXECUTION

**No published figure moves, and a widening on any of the eight would not have moved one
either.** The second half matters more than the first: it means this ruling could not have been
reached for to protect a number.

| instrument | why it cannot move | how it was checked |
| :--- | :--- | :--- |
| **in-force criterion 2** | `action_not_in_taxonomy` is `REPRESENTATIONAL`; §9.1's kind table excludes it | `gap_kinds.GAP_KIND` read by execution |
| **all-items criterion 2** | **ALL EIGHT tagged items are cassette-unscoreable today**, for three different reasons, so none of them reaches either denominator | a real `run_scoring.run()` names each one: no cassette at all (`C10-01`, `C10-02`, `C14-04`, `C02-07`, `E03-03`), no committed §21 R1-R3 registry (`C10-01`, `C10-02`, `E08-04`), and a §22.3 guideline-version mismatch on an existing cassette (`E01-01` at `v0.48` against `v0.28`; `C04-06` at `v0.53` against `v0.48`). **Two of the eight ARE cassette-backed — `E01-01` and `C04-06` — and a first draft of this row said otherwise**; corrected by reading the run's own G8 list rather than the cassette directory |
| **`A` (`7/27`) and `G`** | `C10-02` and `C14-04` are `NON_CONFORMING` under §5.1's A1 gate — cold's paired slots are `INSURE` and `COMPLETE`, both off-taxonomy — so they sit outside **both** sides of the fraction and were already removed from `G`. `E08-04` is outside the published population entirely | `annotator_agreement.compute()` returns `Agreement.NON_CONFORMING` for both |
| **legacy published `K` (`14/32`)** | both fail `2_action` today and **no LEGAL widening can flip it**: legacy clause 2 is `cold_slot ∈ gold_set ∪ {gold_slot}`, cold's slots are off-taxonomy, and §3.4 admits only **taxonomy** verbs into a gold accept-set. A structural guarantee, not a measurement of one option | `compare_clauses(..., symmetric=False)` read directly, plus the two cold slots checked against the real 34-verb `ACTIONS` |

Baseline and post-ruling both confirmed by a real `run_scoring.run()`: **in-force criterion 2
`5/10 = 50.0%`, all-items `7/15 = 46.7%`, 48 items, 15 scored, 33 cassette-unscoreable**, `K`
`14/32`, `A` `7/27`.

##### `E08-04`'s PROVISIONAL DISPOSITION — DISCHARGED, NOT CHANGED

Its interim answer was `PROCESS` + singleton + `action_not_in_taxonomy`, ruled *"so the batch is
not blocked"* pending this section. **This ruling CONFIRMS the rule it was decided under, so
not one field changes.** What ends is the provisional status.

**NOT RESTAMPED.** It holds `guideline_version: v0.62`, on `C11-02`/`C04-06`'s v0.54 precedent:
a rule that **confirms** an item's treatment rather than changing it does not earn a restamp,
and restamping a confirmed item is the gratuitous conforming event §22.1 and `C11-01`'s own
record-only correction both refuse. Its segment has no cassette, so a restamp would be free —
**and "free" is not a reason**, which is the same discipline §22.1 applied in the opposite
direction. The item's `annotator_notes` and `E08-016`'s observation are updated record-only.

##### WHAT THIS SECTION DELIBERATELY DOES NOT DO

- **It does not correct `annotator_confidence` on the four `AMBIGUOUS` items.** Under the routing
  finding above their correct §14.1 state is arguably `UNCERTAIN`, but `C10-02`'s case is
  genuinely arguable (see the second ground), the field is **read by no code under `apps/brain`**
  — verified, `grep` exits 1 over the whole tree — and flipping provenance labels retroactively
  on an arguable reading buys nothing. The observation is recorded; the data is not touched.
- **It does not widen or narrow `ACTIONS`.** §8.8's *"why not widen"* paragraph is untouched.
- **It does not decide any individual mapping.** §8.8.2's *"same performance?"* test governs
  which items enter the class, and no item enters or leaves it here.
- **It does not resolve F21.** `action_not_in_taxonomy`'s own direction (`INCOMPLETENESS`) is
  uniform across its members and was never the mixed case F21 was opened for.

#### 8.8.1 Negated entitlement is the same copular class as affirmative entitlement (v0.41 — REVIEWER-RULED)

**The class this section names — *"not an obligation clause at all (copular 'shall not be
liable/entitled', non-party subject, Agreement-as-subject)"* — was stated and measured only in
its affirmative-modal form.** Every worked instance on record (`C04-163`'s *"shall not be
responsible for payments"*, this section's own table row) negates the **verb** (`shall NOT be
liable`) while asserting a status. Left untested was the mirror construction: a clause that
negates the **object of possession** instead (*"shall have **no** right of X"* /
*"shall have any right of X...unless"*) while keeping the verb affirmative. Grammatically these
look different — one has "not" before the copula, the other doesn't — but the test this class
applies was never about where the negation sits.

**Confirming case** — `C11-101`: *"(c) No Principal shall have any right of subrogation,
repayment, reimbursement or indemnity whatsoever, unless and until the Obligations are paid or
performed in full..."* This states a legal status (a Principal does not currently hold
subrogation rights) rather than commanding or forbidding any party's conduct — nobody is being
told to do, or to refrain from doing, an act. That is the identical question `C04-163`'s
already-excluded clause answers the same way, just phrased as "shall have no right" rather than
"shall not be entitled."

**Rule, stated so the next instance is decided by citation.** §8.8's copular "not an obligation
clause at all" class covers a clause asserting a party's legal status, right, or liability
**regardless of which word carries the negation** — `"shall not be liable/entitled to X"` and
`"shall have no right of X"` / `"shall have any right of X...unless"` are the same shape.
Negation placement does not decide the class; what decides it is the removal test this class
has always applied: does the clause command or forbid **conduct**, or does it describe a
**status**? A negated-entitlement clause commanding no conduct fails the same way its
affirmative counterpart does.

**Does not exclude a genuine `MUST_NOT`-on-conduct clause that happens to use "have."**
*"Franchisee shall not have any employee operate machinery without training"* commands
conduct (who may operate what) and is not excluded by this note — the test is what the clause
asserts, not the presence of the verb "have."

### 8.2 `UNLESS`-dependent clauses (v0.10)

IR v1 has **no exception construct at all**, by the deliberate freeze decision recorded in
`packages/ir-spec/SPEC.md` §6. A clause whose operative meaning sits in an `unless` therefore
cannot be represented faithfully.

**Correction (v0.28) — the stated v1 behaviour was wrong, and it was tested rather than
assumed.** Through v0.27 this section said an `UNLESS` *"does not underspecify, it fails to
parse."* That is true only of the **DSL path**, which extraction never takes. Run against the
real pipeline, `condition_raws = ["unless an exemption is provided"]` produces a clean
`Obligation` carrying
`Condition(predicate=AtomPredicate(raw='unless an exemption is provided'))` — because
`ir_compile._build_dsl()` quotes every `condition_raws` entry, so the grammar's `UNLESS`
rejection is never reached. This is exactly what `SPEC.md` §6 forbids — a legal carve-out
silently absorbed into a condition — and it is an **unfixed production defect**, recorded in
CLAUDE.md's debt list and tied there to the Normalizer checkpoint. Its consequence for gold:
`exception_unsupported` items fail **silently**, not loudly, so §15.3's loud-versus-silent
taxonomy files this class on the wrong side of the line.

**Rule.** Annotate the **carve-out-free reading** with `known_gaps` gains
`"exception_unsupported"`, and record the full carve-out verbatim in `annotator_notes`.

**Correction in place, v0.46 — this paragraph named the pre-rename tag `unless_unsupported` for
six versions after the rename was approved, and that is a live rule statement, not a dated
record.** The rename (`unless_unsupported` → `exception_unsupported`, *"the class is semantic,
not lexical"*) was approved at the original consolidation pass on 2026-08-22 (§20.4 decision 5),
which re-stamped `E01-01` and `C14-01` at the time; §8.2's own Rule paragraph was never updated
to match. §3.8.1 and §10's v0.40 changelog entry both **noted** the staleness without editing it,
each on the reading that §8.2's text was a dated record. It is not — §10's own process note draws
exactly this line, and *"annotate X"* in the imperative is the operative instruction an annotator
follows, so it is **corrected in place** and the history is preserved here rather than in the
rule line. Nothing else changes: `exception_unsupported` was already the tag in use by all five
carrying items, by `evals/harness/report.py`'s `GAP_DIRECTION`, and by §3.8.1's branch 3.

**Why this was worth doing ahead of every other tag-vocabulary question (measured, 2026-09-02).**
Both names sat in `annotator_agreement.py`'s `SECTION_8_TAGS`, so a second annotator following
this paragraph **literally** would pass A1's conformance gate and then fail §5.1 clause 9's set
comparison on every carve-out item. Recomputed against the 2026-08-29 cold run with that single
substitution applied: **`G` rises from 4/26 (DIAGNOSE) to 7/26 (REDESIGN), `G_disjoint` from 0 to
5** (`C02-04`, `C10-01`, `C13-02`, `C14-01`, `E01-01`). One stale sentence carried more
`G`-inflation than every disagreement the run actually observed. This is also the **only**
alternative-encoding pair in §8's vocabulary — every other pair was checked and is disjoint by
construction, `within_preposition`/`relative_trigger_preposition` explicitly so under §8.9's own
boundary paragraph — which is why it is a one-line fix rather than a taxonomy problem.

**The cost, stated rather than hidden:** the annotated obligation is *stronger* than the
one the contract imposes — a flat prohibition where the document has a conditional one.
That is deliberate. The alternative, excluding the class, makes v1's single largest
representational gap invisible in the gold set, and §8's standing posture is that a known
gap is annotated honestly and measured, never avoided. Every such item is tagged, so the
overstatement is always recoverable from the data rather than baked silently into a score.

---


### 8.4 Mutual obligations (v0.16 — REVIEWER-CONFIRMED)

*"Provider and Recipient shall **each** use its commercially reasonable efforts to prevent
… into the Systems of the other Party."* Both parties bear the same duty toward each
other. IR v1's `Obligation` holds exactly one `obligor` and one `obligee`, with a CHECK
that they differ, so a reciprocal duty **cannot be represented at all**.

**Rule.** Annotate **one** item, tag `known_gaps` gains `"mutual_obligation"`, and record in
`annotator_notes` that the reciprocal direction is structurally unrepresentable.

**The party *value* is not decided here — §3.5.1 decides it (v0.28).** This section's v0.16
text said *"first-named party as `obligor`"*, a value instruction inside a tag rule. That
instruction had no referent when the subject was a collective reference, which is the defect
§8.4.1 was written to repair; at v0.28 the value logic moved to §3.5.1 and only the tag
remains here. §8.4 answers one question: **is a second, reciprocal duty lost?**

**Why not two items.** The two duties genuinely *are* separable — different obligor,
different obligee — so §8.3's "split when genuinely separate" principle points that way.
But both would carry a byte-identical span and collide under §4.1's IoU alignment, the
same wall §8.3 hit. The tag preserves the fact at no cost to alignment.

**Why not just let it fall into `UNRESOLVED_PARTY`.** Annotating `obligor` as the verbatim
"Provider and Recipient" would resolve to nothing and land in the generic unresolved-party
bucket, hiding a *representational* gap inside what looks like a *resolution* failure.
Mutual obligations are a common real-world contract pattern; that they cannot be expressed
in IR v1 is a diagnostic fact about the IR, and it should be countable.

### 8.4.1 Collective-reference parties — "the Parties" (v0.19 — REVIEWER-ADJUDICATED)

**Motivating case** — `C04-117` sentence 3: *"…then **the Parties** will negotiate in good
faith which Party(ies) is/are responsible for payment of such Third Party royalties…"*

**The defect this fixes.** §8.4 instructs the annotator to put the **first-named party** in
`obligor`. That instruction assumes the span names the parties individually, as its own
motivating case did (*"Provider and Recipient shall each…"*). A span whose subject is the
collective *"the Parties"* names **no** party, so the instruction has no referent, and
every other available value is blocked by a **stronger, more general** rule:

| Option | Blocked by |
| :--- | :--- |
| `obligor: "Bellicum"` (the agreement's first-named party) | §3.5: *"Do not infer a party from elsewhere in the document."* |
| `obligor: ABSENT` | Factually false — a subject **is** stated; `ABSENT` means *not stated*, and misusing it makes the item indistinguishable from a genuine absent-party item |
| §3.5.1's `obligor_accept_set` | No individual names exist in the span to put in the set |

**Rule — moved to §3.5.1 step 1 branch 2 at v0.28.** This section is retained for its
measurement table below and its `ABSENT`-is-false reasoning, both of which §3.5.1 cites;
`C04-02`, `C14-01` and `C14-02` cite `8.4.1` and those citations must resolve. The rule as
originally written, now living in §3.5.1: annotate the slot with the collective reference
**verbatim as it appears**
(`"the Parties"`, `"the parties"`, `"both Parties"`, and the **distributive** `"Each party"`
/ `"Each Party"`), per §3.5's as-it-appears rule. The distributive form was measured
separately at **4.7% of pool segments** and is covered by the identical rationale: it names
no party either, so `obligor` holds it verbatim.
`obligor_accept_set` stays empty — there are no names to accept. §8.4's `known_gaps` entry
`"mutual_obligation"` still applies whenever the duty is reciprocal; the tag, not the
`obligor` value, is what keeps the representational gap countable, which is exactly the
answer §8.4's own *"why not `UNRESOLVED_PARTY`"* objection was asking for.

**Scope of §8.4's original instruction, restated:** *"first-named party"* governs spans
that name the parties individually. It does not govern collective references, which this
section covers.

**Measured frequency, taken before the rule was written** (§8.6's discipline):

| Form | sentences | segments | % of pool | hard-stratum segments |
| :--- | --: | --: | --: | --: |
| Collective `the Parties` + modal | 132 | 114 | **7.4%** | 42 |
| Distributive `Each Party` + modal | 97 | 73 | 4.7% | 25 |
| Named conjunction `X and Y` + modal (§8.4 / §3.5.1's shape) | 54 | 49 | 3.2% | 8 |
| `both Parties` + modal | 3 | 3 | 0.2% | 2 |

Spread across ≥6 documents (C04 24, C05 24, C14 15, C17 11, C02 10, E03 9), so it is a
property of contract drafting, not of one document. Precision on a seeded 12-sentence
sample: 12/12 genuine. Proportionally this is ~7 of the 100 gold items.

**OPEN SUB-QUESTION — RESOLVED v0.47, REVIEWER-RULED. The decision procedure is §8.4.2 below;
the statement of the question is retained unedited because §8.4.2's rule is only legible against
it.** Recorded not resolved from v0.19 to v0.46 — seven versions, and queued nowhere until
§10.1 F7. Only **31 of
132 (23%)** of collective-reference sentences carry any reciprocity marker (`each other`,
`the other Party`, `between the Parties`, `mutually`, `jointly`). For the remaining 77% —
*"The Parties shall cooperate in good faith to resolve such dispute"*, *"The Parties shall
share equally any applicable arbitration fees"* — the span states neither the co-obligor
names nor an obligee, so **§3.5.1's discriminating test (is the co-obligor also the
obligee?) is undecidable at span scope**. That makes 23% a **lower bound** on the mutual
share, not a split, and it means the `mutual_obligation` tag's own count is
systematically under-stated for this form. Batch 3 should either supply a decision
procedure or record that the discrimination is not makeable from the span alone.

### 8.4.2 The `mutual_obligation` trigger — a decision procedure (v0.47 — REVIEWER-RULED)

**This closes §8.4.1's open sub-question with the first of the two answers it permitted — a
decision procedure — rather than the second (record the discrimination as not makeable).** The
ruling adopts **§3.5.1's own discriminating test, *"is the co-obligor also the obligee?"***, as the
definitive trigger, in place of the party-slot **form** that had been triggering it in practice.

**The tag fires iff all three hold. Evaluate in order; the first failure ends it.**

| | test | why it is there |
| :-- | :--- | :--- |
| **(a)** | `modality` is duty-bearing — `MUST`, `MUST_NOT`, `SHOULD`, **never `MAY`** | §8.4's gap is a **lost second duty** (*"one obligor, one obligee, CHECK they differ"*). A symmetric **right** loses nothing when annotated once |
| **(b)** | the obligation **binds two or more parties** — read from the `obligor` slot for the collective and distributive forms (`"the Parties"`, `"Each party"`, `"Either party"`), **or from the span** for the named-conjunction form | §8.4's own *"first-named party"* rule deliberately collapses `"Provider and Recipient shall each"` into a single `obligor` slot, so for that form the slot **cannot** carry the multi-party fact and the span must be read instead |
| **(c)** | the **`obligee` is that same counterparty** — a reciprocal reference (`"the other party"`, `"such other party"`), or the **named** co-obligor | This is §3.5.1's test proper. `obligee: ABSENT` is a **failure**, not a deferral: with no obligee stated the discrimination is undecidable at span scope, which is exactly the 77% §8.4.1 measured |

**Worked, against all four locked items that carry the tag plus the one near-miss.** These are
the known-answer cases the procedure was checked against before it was written down, per
Standing Principle 7 — and the first two drafts of it failed here rather than in review.

| item | (a) | (b) | (c) | tag | note |
| :--- | :-- | :-- | :-- | :-- | :--- |
| `C17-01` | `MUST` | span: *"Provider and Recipient shall **each**"* | `"Recipient"` — the named co-obligor | **fires** | §8.4's original named-conjunction shape; both annotators agreed |
| `C14-01` | `MUST` | `"Each party"` | `"the other party"` | **fires** | gold's reading confirmed |
| `C14-02` | `MUST` | `"Each party"` | `"such other party"` | **fires** | |
| `C04-02` | `MUST` | `"the Parties"` | **`ABSENT`** | **does not fire** | **the item that changes.** Restamp pending — §10.1 F7 |
| `C13-03` | **`MAY`** | `"Either party"` | `"the other party"` | **does not fire** | (b) and (c) both pass; **(a) is the only thing excluding it** |

**`C13-03` is why (a) exists, and it was found by the re-check rather than by the ruling.** Its
slots are structurally identical to `C14-01`'s, so a two-part test on (b)+(c) alone would have
pulled it in and silently contradicted a locked, reasoned annotation — its own notes already
argue the point: *"unlike section 8.4's mutual_obligation gap (which protects against silently
losing an entire SECOND duty when naming only one obligor of a MUST), naming 'Either party'
verbatim already fully communicates the symmetry within the value itself."* (a) is that argument
promoted from one item's notes into the rule.

**A marker regex is NOT the test, and saying so is load-bearing.** §8.4.1's five reciprocity
markers (`each other`, `the other Party`, `between the Parties`, `mutually`, `jointly`) are a
**recognizer for (c)'s reciprocal form only**. Grepping them over the span instead fails in both
directions, measured on this set: it **fires on `C04-02`**, whose span contains *"the Parties
**mutually** agree"* inside the `if`-clause — a marker attached to the **trigger**, not to the
duty — and it **misses `C17-01`** entirely, whose reciprocity is carried by a named conjunction
with no marker word at all. Both are Standing Principle 7's shape: a detector that looks
authoritative while measuring something adjacent to the question.

**Consequence for the tag's own count, stated rather than left implicit.** §8.4.1 called 23% a
lower bound and warned the tag is *"systematically under-stated for this form."* Under this
procedure that is no longer a defect to be corrected — it is the **definition**: the collective
form with no stated obligee does not carry the gap, because the second duty is not demonstrably
there to be lost. The count becomes interpretable at the price of being narrower.

**Re-check across all prior batches, per §10.** Run over all 32 locked items: **exactly one
changes** — `C04-02` loses the tag. `C17-01`, `C14-01` and `C14-02` keep it; `C13-03` stays
untagged; no untagged item gains it. **Not restamped here** — `C04-117` is cassette-backed, so
this is a conforming event with §22's blocker attached, batched into the freeze pass at §10.1 F7.

---

### 8.6 `WITHIN` preposition gap (v0.17)

**Motivating case** — `C17-066`: *"The Company and RGHI will use all commercially
reasonable efforts to obtain **within 24 months following the Commencement Date** … any
needed consent…"*

**This is NOT §8's parenthetical-numeral gap, and NOT scope/location "within".** The
numeral is bare (`24`), so §8's stated cause — *"`_WITHIN_RE` requires a bare digit"* —
does not apply, and both phrasings are duration usages. The failure is the **preposition
following the duration**, verified against the production regex:

| Phrase | `_WITHIN_RE` |
| :--- | :--- |
| `within 24 months of the Commencement Date` | MATCH |
| `within 24 months following the Commencement Date` | **NO MATCH** |
| `within twenty-four (24) months of X` | NO MATCH — the separate §8 gap |

**Measured across the pool**, the word following `within N <unit>`: `of` 40, **`after` 34,
`from` 17, `following` 8**. Only `of` matches — the rejected prepositions outnumber the
accepted one 59 to 40. Restricted to bare numerals, where §8 cannot explain the failure,
there are **7 confirmed instances across 7 documents** (`C09`, `C13`, `C14`, `C17`×2,
`E08`).

**Rule (v0.17 — SUPERSEDED at v0.52 by §10.1 F13; kept, not edited, per this document's
corrections-are-new-text discipline).** ~~`temporal: null`~~, `known_gaps:
["within_preposition"]`. **`underspecified` per §3.9 — not set by this rule (v0.28 — struck).**
Same defect and same reasoning as §8.1's struck clause.

#### 8.6.1 AMENDED RULE (v0.52 — REVIEWER-RULED, §10.1 F13, RETROACTIVE): annotate the `WITHIN` form

**Rule, in force.** Annotate `temporal` as the **`WITHIN` form** with its amount, unit and
trigger **verbatim**, exactly as the document writes them, whichever preposition follows the
duration. `known_gaps` keeps **`within_preposition`**. `underspecified` per §3.9 — trigger 3
fires regardless, since `symbols.resolve_trigger()` returns `None` throughout v1. The expected
v1 outcome is `UNMAPPABLE_TEMPORAL`, **a loud failure visible in criterion 1b** — word for word
§8.9's own expected outcome for its sibling gap, and §11 decision 1's for the parenthetical gap
on this very regex.

**The unifying principle, stated as a principle rather than settled by counting sections:
`temporal: null` marks what the IR cannot REPRESENT, never what the classifier cannot REACH.**

- **`null`** when IR v1 has **no form** for the timing at all — a bare vague qualifier
  (*"promptly"*, *"as soon as practicable"*, *"within a reasonable time"* with no trigger),
  §15.2. There is nothing to annotate, so `null` is the honest answer.
- **Annotate the form** when the IR **can** express the timing and only the classifier's
  surface pattern rejects the input. Verified by execution against the production classifier,
  not inferred from the pattern: `within 24 months of the Commencement Date` →
  `WITHIN 24mo OF "the Commencement Date"`; `within 24 months following the Commencement Date`
  → `None`. **The IR is fully capable of the form; `_WITHIN_RE`'s single-preposition
  alternation is the entire obstacle.** That is a reachability defect in one regex, not a
  representational gap in the IR, and §8 exists to record representational gaps honestly —
  not to launder a regex's blind spot into an assertion about the contract.

**Reconciliation — the four sections §8.6 as written was inconsistent with, in version order.**
The conflict was surfaced by the cold annotator, who flagged it in `C11-094` item 2's notes,
resolved it per §8.6 as literally written, and applied that resolution to `C17-066` as well for
consistency (`goldens/holdout/C14_076_INVESTIGATION.md` §7.4). It is real, and it is wider than
first filed:

| section | version | says | on |
| :--- | :--- | :--- | :--- |
| **§11 decision 1** | **v0.8** | *"Parenthetical-form `WITHIN` items are **annotated honestly, exactly as the document writes them**… the expected v1 outcome is `UNMAPPABLE_TEMPORAL` under the current grammar, and that is a **measurement, not an annotation error**"* | **`_WITHIN_RE` — the same regex** |
| §3.7 | — | *"Known-gap forms (§8) are **annotated normally**. Do not avoid them."* — and `temporal = null` **only** when the obligation *"genuinely carries no timing phrase"* | general |
| §15.5 | v0.28 | *"This is **not** a reason to annotate `null` — §8's standing posture and §11's `_WITHIN_RE` decision both hold that a known gap is annotated honestly and measured, never avoided"* | anchored-regex unreachability |
| §8.9 | v0.28 | annotate the form + trigger verbatim; `relative_trigger_preposition` | `_RELATIVE_RE` |
| **§8.6 (v0.17)** | — | **`temporal: null`** | `_WITHIN_RE` |

**§11 is the decisive one, and §8.6's own text shows it was written looking straight at it.**
§8.6's *"Why its own tag rather than §8's row"* paragraph distinguishes itself from §11's
parenthetical gap on **tagging** — correctly, and that argument survives this amendment intact
— and then silently adopted the **opposite annotation treatment** from the rule it was
distinguishing itself from, on the same regex, without noticing. §8.9 (v0.28) was later written
explicitly as §8.6's sibling (*"Why its own tag rather than §8.6's"*) and reconciled the tag
question while never reaching the annotation question either.

**§15.5's treatment was already right and is CONFIRMED, not changed.** `C11-01`'s *"within a
reasonable time **after** the Principal's death"* is `RELATIVE_TO_TRIGGER(after, …)` with the
vague qualifier in `vague_temporal_phrase` — the same call this amendment makes, reached one
version earlier on a sentence carrying both a vague quantity and a reachable form. This
amendment generalises §15.5 rather than competing with it.

**A second, independent argument, and it is about the direction of the error.** Under the
superseded rule, a model that emits `temporal_raw: null` for a clause plainly carrying a
deadline **passes clause 6** — gold agrees that there is no timing. A compliance IR would be
credited for silently discarding a timing constraint. That is the same direction of loss
`packages/ir-spec/SPEC.md` §6 calls *"a correctness bug with real stakes for a compliance tool"*
for a dropped carve-out. Under the amended rule that emission fails clause 6, which is correct.

**Supporting evidence, measured across the locked set: NO locked item carries a `WITHIN`
temporal. Zero, of 32.** The superseded rule had removed one of §3.7's five frozen forms from
the gold set entirely — not by any item happening not to need it, but by rule.

> **CLOSED at v0.55 — the "zero" above is a DATED observation and is no longer live status.**
> The set now carries **two** `WITHIN` temporals: `C17-02` (restamped by this very amendment)
> and **`C11-03`**, the first item drafted *under* this rule rather than corrected *by* it.
> `C11-03` is worth naming because it shows the retroactive sweep was correctly scoped and not
> merely lucky: the sweep covered *locked spans*, and `C11-094` #2 was an `AMBIGUOUS` span at
> the time, so it was rightly outside — and then landed on this rule the moment it became an
> item. **It also exercises the "two gaps, one tag" boundary for the first time**: its phrase
> (*"within twelve (12) months **from** the date…"*) trips **both** this section's preposition
> gap and §8's separate parenthetical-numeral gap, verified by execution, and only
> `within_preposition` is tagged — exactly as §8.6 requires and as §8.9 reiterates.

**Retroactive, and the §10 re-check is logged rather than asserted.** A screen over all 32
locked spans for `within <numeral> <unit> <word>` was **validated against a known answer before
its counts were trusted** (Standing Principle 7): it must find `C17-02`, and it does. A
deliberately looser sweep for **any** occurrence of the bare word `within` in any locked
`span_text` returns exactly **two** hits — `C17-02`, and `C11-01`, which §15.5 already governs by
name and which this amendment leaves untouched. **Exposure: one item.**

| item | field | was | now |
| :--- | :--- | :--- | :--- |
| `C17-02` | `temporal` | `null` | `{"form": "WITHIN", "amount": 24, "unit": "mo", "trigger": "the Commencement Date"}` |

The restamped value is **confirmed by execution**, not by reading §3.7's constituent table:
`score._canonical_gold_temporal()` on the dict above and `score._canonical_temporal()` on the
`ast.WithinTemporal` a real `WITHIN 24mo OF "the Commencement Date"` parse produces both return
`{'form': 'WITHIN', 'amount': 24.0, 'unit': 'mo', 'trigger': 'the Commencement Date'}`. Note
`unit` is the AST's `"mo"`, not the document's `"months"` — clause 6 compares the canonical
forms, and a `"months"` stamp would fail against every correct prediction.

**`missing_fields` is repaired by this restamp rather than disturbed by it.** `C17-02` already
carried `["obligee", "temporal"]`, which was anomalous under §3.9's *"`temporal: null` is never a
trigger"*; under the amended rule §3.9 trigger 3 fires and the existing value becomes correct.
`underspecified` stays `true`. No other field moves.

**Effect on criterion 2: ZERO, on both denominators — measured, not assumed.** `C17-02` carries
`within_preposition`, so it is outside §9.1's in-force `len(known_gaps) == 0` denominator either
way. It also scores `MISSED` either way, which was checked against the cassettes rather than
predicted: `openai/gpt-oss-120b` quotes `"within 24 months following the Commencement Date"` into
`temporal_raw` on **3 of 3 runs**; the repair loop returned `{"repairs": []}` on runs 1 and 2 and
on run 3 proposed `"within 24 months"` — the grammar-unsatisfiable narrowing already tracked in
`CLAUDE.md`'s debt list, since `within_form` makes `OF trigger` mandatory. No candidate survives
compile on any run. A second, independent blocker: the model emits `action: "OBTAIN"`, which is
**not** one of `ACTIONS`' 34 verbs. **In-force criterion 2 stays `3/9 = 33.3%`.**

**Effect on the OTHER predicate, stated because §3.6.1's v0.45 forward requirement demands both
and forbids the unqualified word "free."** The cold annotator annotated `C17-066` under §8.6 as
written (`temporal: null`), and its output is sealed, so restamping gold flips clause 6 from
agree to disagree. **`K` does not move — it stays `14/32`**, because `C17-02` already disagreed
on `2_action` and is already one of the 14. What moves is the published clause-level failure
profile: **`6_temporal` goes from 2 to 3 of 23.** Real, bounded, and disclosed here rather than
found later. **And under the IN-FORCE predicate the effect is
zero, which is the sharper statement and was proven by execution rather than argued:** §5.1 A1
marks `C17-02` **`NON_CONFORMING`** — cold's `action` slot is `OBTAIN`, off-taxonomy — so the item
sits outside **both** `A`'s numerator and its denominator, and **`A` holds at `7/27` unchanged**
(`tests/evals/test_harness_annotator_agreement.py` asserts `k == 7`, `n == 27` and `C17-02`
∈ `non_conforming` against the live, restamped gold, and passes). The `14/32` movement above is to
the **legacy** pre-§5.1 published run, which the same test file continues to reproduce exactly
item-by-item via its `PRE_RESTAMP` map — extended by this ruling rather than relaxed.

**Cassette cost, and §22.3's transfer does NOT apply.** `C17-066`'s three cassettes go stale
against the restamped item. `C17-066` backs **only** `C17-02` — checked against the directory,
not against a queue row — so there is no sibling for validity to transfer to, unlike `C04-117`.
**The re-record is DEFERRED to §10's freeze pass rather than spent live now** (reviewer-ruled
2026-09-05): the item has zero criterion-2 effect in either direction, so it does not justify its
own live-spend session, and it rides along with the batched freeze-pass re-recording. Until then
`C17-02` is a **known-stale, honestly-labelled** item — the same footing §22.1 gives `C14-02`,
and recorded as such rather than left implicit.

**What this amendment does NOT do.** It does not touch §15.2 or §15.5's vague class: a bare vague
qualifier with no reachable form stays `null` with the phrase in `vague_temporal_phrase`. It does
not widen `_WITHIN_RE` — §11's *"changing the classifier first would tune the compiler to the
corpus it is about to be graded on"* still holds, and this amendment strengthens that decision by
making the gap countable in criterion 1b instead of invisible. It does not restamp `C11-01`,
`C13-03` or `C22-02`, all of which already conform. It changes no tag vocabulary, so **§10.1 F9
and F10 are untouched**.

**Why its own tag rather than §8's row.** Different cause, different fix: this is a
one-word regex widening (`of|after|from|following`), while the parenthetical case is a
genuine numeral-parsing problem. Filing them together would inflate the parenthetical
gap's measured size with cases that are trivially fixable — and §11's scope decision is
being made against that number.

---

### 8.9 `RELATIVE_TO_TRIGGER` preposition gap (v0.28)

**Motivating case** — probe `E05-019` (`apps/brain/evals/probes/E05-019.json`):
*"Escrow Agent shall be indemnified and held harmless by WHDX and 11i **upon demand by the
Escrow Agent**…"*

`ir_compile._RELATIVE_RE` is `^(before|after)\s+(.+)$` — **two prepositions.** Anything else
falls through all five temporal forms and returns `None` → `UNMAPPABLE_TEMPORAL`, which
**rejects the whole candidate**, not merely its temporal. Verified against the production
classifier by execution, not inferred:

| `temporal_raw` | `_classify_temporal` |
| :--- | :--- |
| `after the receipt by the Escrow Agent of notice` | `AFTER "the receipt … of notice"` |
| `after demand` | `AFTER "demand"` |
| `upon demand by the Escrow Agent` | **`None`** |
| `immediately upon the termination` | **`None`** |

**Measured across the pool before the rule was written** (§8.6's discipline), trigger-noun
alternation `receipt|demand|request|termination|expiration|occurrence|delivery|notice|
execution|completion`:

| preposition | `_RELATIVE_RE` accepts | segments | % of pool |
| :--- | :--- | --: | --: |
| **`upon <trigger>`** | **NO** | **92** | **5.9%** |
| `after <trigger>` | YES | 29 | 1.9% |
| `prior to <trigger>` | **NO** | 11 | 0.7% |
| `following <trigger>` | **NO** | 11 | 0.7% |
| `before <trigger>` | YES | 2 | 0.1% |
| `on <trigger>` | **NO** | 0 | 0.0% |
| `at <trigger>` | **NO** | 19 | 1.2% |
| `as of <trigger>` | **NO** | 3 | 0.2% |

**Accepted 31 segments, rejected 133 — a ratio of 4.29 : 1.**

*Data correction (probe pass 3, `C06-113`): the last two rows were missing from the original
table, which reported **111 rejected, 3.58 : 1**. `at the conclusion of the Sale` and
`as of the Sale Termination Date` both return `None` from `_classify_temporal`, confirmed by
execution. **This is a correction to the evidence, not to the rule** — the rule already reads
"the direction the **preposition expresses**", with `upon`/`following`/`on`/`prior to` given as
examples rather than an exhaustive list, so `at` (→ `after`) and `as of` (→ `after`) were always
covered. The undercount was in the measurement, and it understated the gap by 20%.* For scale, §8.6's
`within_preposition` gap, which has its own tag and section, was sized at **7** confirmed
instances. This is the same defect class in the sibling temporal form, an order of magnitude
larger.

*Second data correction (v0.34, from the compile-stage bottleneck investigation — again a
correction to the **evidence**, not to the rule, on the identical ground the probe-pass-3 note
above states). Two rows of the table above are wrong, and both were exposed by real model output
rather than by re-reading the pattern:*

| row | table says | measured v0.34 | note |
| :--- | :--- | :--- | :--- |
| `on <trigger>` | **0 segments, 0.0%** | **5 segments (0.3%)** | not a genuine zero — an undercount |
| `until <trigger>` | **absent entirely** | **7 by the narrow alternation; 72 (4.7%) for `until <anything>`, every one carrying a modal** | never measured |

*The measurement is corroborated against known answers before its two divergent rows are trusted
(Standing Principle 7): re-run over the same 1,547-segment pool it reproduces this table's `upon`
row at **90** against 92 and its `after` row at **29** against 29 exactly. `until` is covered by the
rule as written — it expresses a `before` direction — so no rule text changes; it simply was never
counted. The `on` row's undercount has a identifiable cause: the trigger-noun alternation
(`receipt|demand|request|termination|…`) cannot see the shape that actually occurs, which is
`on the <Defined> Date` — measured separately at **12 segments (0.8%)**, and the exact construction
in locked item `C04-03` (`"on the Delivery Date"`). Together `on the <X> Date` and `until` are
**77 segments (5.0%)**, comparable to `upon`'s 5.8%, so neither is a corner case.*

*Observed in the cassettes, which is how this surfaced: `on <trigger>` 3 times (`C04-087`, all
three runs) and `until <trigger>` 3 times (`C04-117` ×2, `C02-021` ×1). **A consequence worth
stating because it is not obvious from the rule: `C04-03`'s gold answer is unreachable under EITHER
reading.** Gold annotates it `BY` with the alias `the Delivery Date`; under this section's rule the
form is arguably `RELATIVE_TO_TRIGGER(after, …)`. Neither is producible — `BY` requires a literal
`by` and `RELATIVE_TO_TRIGGER` a literal `before`/`after`, and the span says `on`. That is the same
structural class as §8.3.1's v0.31 finding and §15.5's F7, and it means §8.9's "Cost: zero locked
items" line below is true as a statement about **tags** while being misleading as a statement about
**exposure**. No item is restamped and no rule changes; recorded so the next reader of that line
knows what it does and does not claim.*

**Rule.** Annotate `RELATIVE_TO_TRIGGER` with the direction the preposition expresses
(`upon` / `following` / `on` → `after`; `prior to` → `before`) and the trigger verbatim.
`known_gaps` gains **`relative_trigger_preposition`**. `underspecified` per §3.9 — trigger 3
fires regardless, since `symbols.resolve_trigger()` returns `None` throughout v1.

**Expected v1 outcome: `UNMAPPABLE_TEMPORAL`, a loud failure** visible in criterion 1b. This
class sits on §15.3's **loud** side — unlike `exception_unsupported`, which §8.2 records as
failing silently.

**Why its own tag rather than §8.6's.** Different regex, different cause, different fix:
§8.6 is `_WITHIN_RE` requiring the preposition `of` *after a duration*; this is `_RELATIVE_RE`
requiring the phrase to *begin* with `before` or `after`. Filing them together would inflate
§8.6's measured size with a differently-caused class — the identical objection §8.6 itself
raised against folding into §8's parenthetical row.

**It also breaks a rule already in force.** §15.5's `"Immediately upon X"` bullet (v0.4,
still `PENDING CONFIRMATION`, in force since before batch 1) instructs `RELATIVE_TO_TRIGGER`,
a form the compiler cannot produce for `upon`. Every item annotated under that bullet is a
guaranteed `MISSED`, and v0.28's decision 6 extends the bullet's reach across the 92-segment
`upon` class. That is not an argument against decision 6 — it is the reason this gap needs a
tag, so the loss is countable rather than dissolving into an unattributed `MISSED` count.

**Widening `_RELATIVE_RE` is deferred, not rejected** — the same treatment §11 gave
`_WITHIN_RE`, and the third time in this consolidation pass that this reasoning has been
applied (§11's original `_WITHIN_RE` decision; decision 6's rejection of restricting §15.5 to
compiler-friendly prepositions; here). Revisit only once paired criterion-1b numbers exist.
Changing the classifier first would tune the compiler to the corpus it is about to be graded
on and destroy the baseline that makes the widening's value measurable.

---

### 8.10 The tag vocabulary's `kind` axis (v0.59 — REVIEWER-RULED, §10.1 F9; F10 resolved under it)

**The question F9 asked.** §8's `known_gaps` vocabulary was one flat set, and §9's denominator
treated every tag in it identically, although the tags plainly record different **kinds** of
thing — an IR that cannot express the clause, a regex that cannot reach it, a defect in the
corpus text, an exception forced by the gold set's own span rules, a value withheld from the
filing. F10 filed the visible symptom separately: five tags in live use with no direction
assigned, each of which resisted classification for the same reason.

**The finding, and it is why this ruling is narrow rather than a fresh taxonomy.** Direction was
never the first axis. The five tags `report.py` **could** classify are exactly the five where IR
v1 has no form for what the document says; the five it could not are exactly the five where **the
IR is not the thing at fault**. A `kind` filter had been operating unnamed, as the precondition
for direction being answerable at all. F10's five tags were never five missing decisions — they
were one wrong question asked five times.

**The rule. The vocabulary carries two axes. `kind` is the first; `direction` applies only where
`kind` is `REPRESENTATIONAL`.**

| kind | what the tag records | direction? | is gold faithful? | live tags |
| :--- | :--- | :--- | :--- | :--- |
| **`REPRESENTATIONAL`** | IR v1 has **no form** for what the document says; the loss is baked into the gold item itself | **required** | **no** — knowingly unfaithful | `exception_unsupported`, `unless_unsupported`, `compound_action`, `mutual_obligation`, `action_not_in_taxonomy`, `lead_time_unrepresentable` (§8.11, v0.61), `temporal_composition` (§8.12, v0.63 — **direction DEFERRED**, F21) |
| **`REACHABILITY`** | The IR **can** express the form; a production surface pattern rejects the input | none | yes | `within_preposition` (§8.6), `relative_trigger_preposition` (§8.9) |
| **`CORPUS_DEFECT`** | The source **text** is defective — §8's own table: *"not a v1 compiler gap… no grammar change fixes it"* | none | yes (carries the defect verbatim, by rule) | `corpus_artifact_in_span` (§8.7) |
| **`ANNOTATION_CONVENTION`** | Neither the IR nor the corpus is at fault — the gold set's **own** span/alignment rules force an exception | none | yes | `shared_subject_split` (§8.3.1 v0.31) |
| **`WITHHELD_VALUE`** | The operative **value** was withheld in the filing — the **construction** survives | **`INCOMPLETENESS`** (v0.60, F18 — was *contested*) | **no** — see §8.10.1 | `redacted_value` (§8.1) |
| **`UNCLASSIFIED`** | A tag whose kind has **not been ruled** | n/a | n/a | — (none, and a test enforces that) |

**The `REPRESENTATIONAL` / `REACHABILITY` line is NOT invented here.** It is §8.6.1's own
principle — *"`temporal: null` marks what the IR cannot REPRESENT, never what the classifier
cannot REACH"* — given a name and applied to tags rather than to one field. The same is true of
the other three: each is quoted out of the section that already defines its tag. That is the
ruling's claim to legitimacy. A taxonomy authored fresh, with the failure list visible, would be
open to the objection §3.4's justification test makes about accept-set widenings.

**F10 is resolved, and not by finally assigning five directions.** For `REACHABILITY`,
`CORPUS_DEFECT` and `ANNOTATION_CONVENTION`, **gold is faithful** — the annotation states exactly
what the document says — so nothing departs from the contract and **there is no direction to
assign**. `report.py` records this as `None`, which is a **ruling**, distinct from
`UNCLASSIFIED`, which remains *"a decision is owed"*. The two must not collapse: if they did, a
genuinely unruled tag would hide among the deliberately direction-free ones, which is the exact
inversion F10 was filed separately to prevent.

**What a new tag must now do.** State its **kind** first. If and only if that kind is one where
**gold departs from the document** (§8.10.1 — `REPRESENTATIONAL` or `WITHHELD_VALUE`; through
v0.59 this said `REPRESENTATIONAL` alone), state its **direction** as well. **v0.63 (F21) adds a third possibility on the second axis**: a direction-bearing tag whose
direction is **ruled open** rather than unruled states `DIRECTION_DEFERRED` and says where the
question is filed — see §8.12. That is not a licence to skip the axis; it requires an argument
that the direction *varies*, not merely that it is hard. An unruled tag is `UNCLASSIFIED`, is
**excluded** from the in-force denominator, and is named in G6 — the loud, conservative default,
so a vocabulary addition can never quietly move this phase's headline acceptance figure.
`tests/evals/test_harness_gap_kinds.py` fails on any tag the committed gold set uses without a
kind here.

**Where it is implemented.** `evals/harness/gap_kinds.py` — `GAP_KIND`, `GAP_DIRECTION`,
`DENOMINATOR_EXCLUDING_KINDS` and `in_force_scope()` in **one module**, deliberately, because
§9.1's denominator and G6's disclosure must move together by construction. CLAUDE.md's debt list
records three instances of an indirection that was only as real as the tests that bypassed it; a
second call site re-deriving this predicate by hand would be a fourth.

**What this does NOT do.** It changes **no annotation rule**, restamps **no item**, stales **no
cassette** and adds **no tag**. It changes one predicate — which denominator an item is reported
in — and the reporting layer that discloses it.

### 8.10.1 `WITHHELD_VALUE`'s direction — **RULED v0.60 (§10.1 F18); `INCOMPLETENESS`, and the kind stays EXCLUDED**

**The figure does not move. `3/10 = 30.0%` stands**, all-items `5/15`, `K` `14/32` — confirmed by
a real `run_scoring.run()` before and after, not hand-computed. What changes is that
`WITHHELD_VALUE` is now excluded **by ruling** rather than **held** pending one, and
`DENOMINATOR_EXCLUDING_KINDS` is unchanged in content.

**F18's premise is falsified by measurement, and that is what decides it.** The question was
filed as *"does gold's `null` faithfully record that the value is genuinely absent?"* The
redaction removes the **value**; it leaves the **construction** standing, and the pipeline reads
the construction. Measured on `E03-005`, all **3 of 3** runs, the model quotes the redacted phrase
into `temporal_raw` verbatim:

> `"At least ** before the ** of each Calendar Quarter during the Term of this Supply Agreement"`

`_classify_temporal` returns `None` on it → `UNMAPPABLE_TEMPORAL` → the repair loop fires. Run 1
quarantines at IoU 1.000 (`MISSED`); runs 2–3 the repair narrows it to
`"before the ** of each Calendar Quarter"`, **which classifies** — verified by execution against
the production classifier, not read off the repair text:

> `'before the ** of each Calendar Quarter'` → `BEFORE "the ** of each Calendar Quarter"`

So the prediction carries `RELATIVE_TO_TRIGGER(before, "the ** of each Calendar Quarter")` against
gold's `null`. That is `E03-01`'s scored result exactly: `PARTIAL`, `failed=['temporal',
'underspecified']`, with clause 8 purely downstream — the unresolvable trigger forces
`underspecified: true` against gold's `false`. **One root cause, both clauses, and the root cause
is the redaction rule.**

**Ground 2 bites, and §8.1 concedes its own premise.** §8.1 already names the hazard — *"that
conflates 'the contract states no deadline' with 'a deadline exists and was withheld from the
filing'"* — and answers it with `missing_fields` + `redacted_phrase`, *"the channel that keeps the
withheld-versus-absent distinction recoverable, which is this rule's actual purpose."* **That
channel is invisible at the point of certification**: §5 excludes `missing_fields` from the
predicate and `redacted_phrase` is non-scored. So what a `FULLY_CORRECT` verdict would certify is
the bare `null`, and the bare `null` discards a constraint the document plainly states.
**Recoverability from the ITEM is not recoverability from the PREDICATE, and ground 2 reads the
predicate.** Direction is therefore `INCOMPLETENESS` — the IR claims **less** than the document,
and a monitor built on `E03-01` never checks the forecast lead time at all.

**A second, independent ground, recorded separately because the two fail differently.** The item
is not winnable in practice: every prediction available from this input either quotes the redacted
timing phrase (→ non-null `temporal`, or quarantine) or drops it (→ `null`, clause 6 passes), and
across 3 runs the model has never dropped it, because the phrase is plainly present and plainly
temporal. **Stated precisely rather than overclaimed: this is measured model behaviour, not
`REACHABILITY`'s grammatical guarantee — it is the weaker of the two grounds, and ground 2 alone
is sufficient.**

**AGAINST INTEREST, and it is the sharpest thing this ruling found: on this item the model's IR is
MORE faithful to the document than gold's is.** It recovered the real structure (`before
<trigger>`) and lost only the magnitude, which is genuinely unknowable from the filing. Gold
discards the constraint entirely. **That is an argument for revisiting §8.1's `null` rule — it is
not an argument for admitting the item to the headline denominator**, which is what F18 asked, and
the two must not be run together.

**Why the kind is NOT collapsed into `REPRESENTATIONAL`.** §8.10's ground for separating them
stands untouched: **no IR change helps**. IR v1 *has* the form — the classifier produced it. The
gap is in the input, not in the representation. So the taxonomy keeps five kinds while two of them
carry a direction, which is coherent under a sharper principle than v0.59's:

> **Direction is assignable wherever GOLD DEPARTS FROM THE DOCUMENT** — `REPRESENTATIONAL` because
> the IR has no form for the clause, `WITHHELD_VALUE` because §8.1 rules the field `null` though
> the IR has the form. The other three carry none because gold does not depart at all.

v0.59's *"direction only for `REPRESENTATIONAL`"* was a **proxy** for that test, correct on the
tags then live and wrong in general. This states the test itself
(`gap_kinds.DIRECTION_BEARING_KINDS`).

**A consequence found by execution rather than reasoned about, and corrected before it shipped.**
Once `redacted_value` carries a direction, G6's `WITHHELD_VALUE` **bucket becomes unreachable**:
for any direction-bearing kind `direction_of()` returns a direction or `UNCLASSIFIED` and never
`None`, so the `else kind_of(tag)` branch cannot fire for it, and a future withheld-value tag with
no ruled direction routes to `UNCLASSIFIED` — the correct report, and the same treatment a new
`REPRESENTATIONAL` tag already gets. The bucket is **removed** rather than left in place, because
a bucket kept after it can no longer be reached reads as *"no such items"* when it in fact means
*"no such path"*. A test pins the unreachability. **The first draft of this ruling kept the bucket
with a justification that was simply false**, and it was caught by checking the claim rather than
by re-reading the code.

### 8.11 Lead-time deadlines are a SINGLE-FORM gap, not a composition gap (v0.61, F19)

`E03-01`'s own `annotator_notes` recorded that *"the temporal would fail even unredacted: the
underlying obligation is recurring-with-lead-time, plausibly `EVERY` composed with
`RELATIVE_TO_TRIGGER`, which IR v1 cannot represent (§7 composition gap)"*, flagged as **plausible**
and never verified. Checked against the real IR: **the conclusion holds and the mechanism does
not.**

**The conclusion, confirmed through the production `compile_candidate()`** (not read off the
regexes): `"At least ** before the ** of each Calendar Quarter during the Term…"` as emitted on 3
of 3 runs, and a plausible unredacted `"At least thirty (30) days before the first day of each
Calendar Quarter during the Term…"`, **both return `UNMAPPABLE_TEMPORAL`**. So the item genuinely
owes a second gap, and `known_gaps` was under-reporting.

**The mechanism, on three grounds.** *(a)* Neither claimed operand is available for this text:
`'each Calendar Quarter'` and `'every Calendar Quarter'` both classify to `None`, because
`Duration` is `{amount, unit ∈ h/d/bd/w/mo/y}` with **no `UNRESOLVED` alias variant** (unlike
`DateRef`/`TriggerRef`), so a recurrence named by a defined term has no slot; only the paraphrase
`'every 3 months'` classifies, and gold never performed that constant-fold. *(b)* The load-bearing
failure is **single-form expressiveness**. A mechanical slot check over all five forms:

| form | slots |
| :--- | :--- |
| `ByTemporal` | `datetime` |
| `WithinTemporal` | `duration`, `of` |
| `EveryTemporal` | `duration` |
| `DuringTemporal` | `start`, `end` |
| `RelativeToTriggerTemporal` | `direction`, `trigger` |

Forms carrying `{duration, direction, trigger}`: **NONE**. Forms carrying `duration` **and**
`direction`: **NONE**. `at least ** before the **` is one atomic timing element needing all three.
Confirmed: `'at least 30 days before …'` → `None`, `'30 days before …'` → `None`, and only the
duration-**stripped** `'before the first day of each Calendar Quarter'` classifies. *(c)* The note
omits `during the Term` entirely — §7's *actual* named operand.

**THE DECISIVE TEST, and it is why §7 is the wrong citation: granting free composition of all five
v1 forms does NOT rescue this clause.** Composition joins whole forms, and no form holds the
`{duration, direction}` pair a lead time needs. The nearest composable approximation,
`WITHIN 30d OF X` ∧ `BEFORE X`, denotes `X−30d ≤ t < X` — the **complement** of *"at least 30 days
before X"* (`t ≤ X−30d`). v1 cannot build it, and if it could it would state the opposite.

**Hence a tag of its own, `lead_time_unrepresentable`** — kind `REPRESENTATIONAL` on §8.6.1's test
(the IR has no form; this is not a surface pattern rejecting input the IR could hold), direction
**`INCOMPLETENESS`**, reached independently of the note: the IR drops the lead-time duration and
keeps at most the bare direction, so a monitor never checks the advance-notice period and misses a
real breach. `OVERSTATING` was considered and rejected on the semantics above.

**THE TWO ANNOTATORS' AGREEMENT ON `redacted_value` IS NOT CORROBORATION, and this is recorded
because it reads as corroboration at a glance.** Cold's `known_gaps` for this item is
`["redacted_value"]`, identical to gold — but cold **explicitly considered and declined** the
composed reading, and identified the composed element as **`during the Term` (`DURING`)** where
gold's note says **`EVERY` ∘ `RELATIVE_TO_TRIGGER`**. Two annotators, two *different* and mutually
inconsistent characterisations of one clause, converging on one tag. Set equality on `known_gaps`
is agreement about a **tag**, never about the **mechanism** behind it — which is the same blind
spot §7.1 already names for `K`, reached one level down.

**Cold's decision was influenced by a guideline error, which is why §8's row is corrected rather
than merely annotated.** Cold's note reasons: *"§8's gap table records … an `EVERY`+`DURING`
composition as `EVERY`-only-with-warning — so no reading of it changes `temporal` from null here."*
That row stated the **grammar** path. On the **extraction** path `every 30 days during …` matches
`_EVERY_RE` not at all (`$`-anchored after the unit) and the whole candidate is rejected as
`UNMAPPABLE_TEMPORAL` — verified end to end, alongside a confirmation that the grammar path *does*
still warn, so the guarantee is real and simply unreachable from extraction.

**THIS IS THE FOURTH TRACKED INSTANCE of a guarantee proven at the grammar/DSL layer that the real
extraction path bypasses**, after (1) `UNLESS` absorption (§8.2 / `SPEC.md` §6), (2)
`ir_compile.py` never building an `AndPredicate`/`OrPredicate` despite AST and grammar support
(§17.3), and (3) the IR-Compiler trailing-period bug. The pattern's signature is constant: the
guarantee is real where it was tested, the extraction path never reaches that layer, and every
instance was found by **testing rather than by reading**. Unlike the first three it is recorded
here as a *documentation* defect as well as a code one — the row was not merely wrong, it was
**cited by an annotator as a reason not to tag**, so a layer confusion in a reference table
propagated into the gold set itself.


### 8.12 Multi-element temporals are a SLOT gap, not a form gap — and the direction axis cannot answer for them (v0.63, F21)

**Two logged instances forced this, and they are the forcing function §22.1's discipline
asks for — a kind is not ruled on a sample of one.** `C04-051#temporal-composition`
(instance one, `exclusions.json`) and `C04-072#temporal-composition` (instance two,
`segments/C04-072.json`) each record a clause whose timing is **three** elements. Both were
logged rather than resolved inside an annotation pass, and both are corrected here on points
that did not survive execution.

**The rule. `temporal_composition`, kind `REPRESENTATIONAL`, direction DEFERRED BY RULING
(F21).** It fires when a span states **two or more temporal elements that constrain the duty
differently** and IR v1's single `temporal` field can hold at most one. It does **not** fire on
a redundant restatement of the same bound, which loses nothing.

**Why it is not §8.11, restated on the corrected evidence.** §8.11's decisive test was that
*"granting free composition of all five v1 forms does NOT rescue the clause"*, because no form
pairs a `duration` with a `direction`. Here the test comes out the other way — but **only on
instance two**, and both logged notes overclaim it. Measured through the production
`_classify_temporal()`:

| element | classifies to |
| :--- | :--- |
| `after expiry of the said 6-month period` | `AFTER "expiry of the said 6-month period"` |
| `during the Term of this Agreement` | **`None`** |
| `until Bellicum has secured an alternate source…` | **`None`** |
| `within 30 days of the Effective Date` | `WITHIN 30d OF "the Effective Date"` |
| `by 31 December of each Calendar Year` | `BY "31 December of each Calendar Year"` |

So *"each element has a v1 form on its own"* is **false as written in both notes**: one of three
for instance one, two of three for instance two. Instance one's own note measures the two `None`s
a few lines below the claim without reconciling them. The distinction from §8.11 **survives on
instance two**, where free composition genuinely would rescue the deadline pair, and instance one
is a **mixed** case: `until <event>` has no v1 form at any layer — `DuringTemporal` is
`{start: DateRef, end: DateRef}`, so there is no end-only slot and no trigger-typed terminus — so
that element is itself §8.11-shaped. **The sibling is `compound_action` (§8.3), not
`lead_time_unrepresentable`:** one slot, several stated members, and the tag records what the slot
cannot hold.

**Kind is `REPRESENTATIONAL` and the alternative is ruled out rather than waved past.** Not
`REACHABILITY`: nothing is rejected — both instances **compile**, and a perfect classifier could
not help, because `ast.Obligation` carries one `temporal` field. Not `CORPUS_DEFECT` or
`ANNOTATION_CONVENTION`: neither the text nor a gold rule is at fault. §8.6.1's test applies
directly — this is what the IR cannot **represent**, not what the classifier cannot **reach**.

#### The scope is the SLOT LIMIT, not the greedy swallow

Both notes describe a *"greedy `(.+)$` capture"* swallowing the surplus bounds into the trigger
string, and instance two rightly observes that the shared trailing capture makes this a property
of the classifier's **shape** rather than of one pattern. **That is a symptom, not the defining
condition**, and it is confined to the cases where the surplus sits **inside** the quoted phrase.
Scoping the tag by the swallow would make a `REPRESENTATIONAL` tag record a **classifier
artefact**, which is incoherent. So the tag is scoped by the slot limit, with two consequences
recorded explicitly:

- **`C02-047`'s logged near-miss IS in scope**, and `C02-07` is tagged. Its note's mechanical
  observation stands and was re-verified — the terminal bound sits outside the annotated phrase,
  nothing is swallowed, and `until a decision by AMAG has been made…` classifies to `None` — and
  its refusal to inflate the instance count stands too. **What the ruling separates is the
  question that note ran together: what counts as an INSTANCE for the forcing function is not
  what falls in the TAG'S SCOPE.** The instance count behind this amendment is still **two**.
- **`E03-01` is swept in**, from §8.11's own observation that the F19 note *"omits `during the
  Term` entirely"*. That omission is not just a defect in the note: it is a second temporal
  element, and the two tags are **distinct with neither subsuming the other** — §8.11 says the
  lead-time element has no form at all, §8.12 says only one element can reach the slot even if
  every element had one. §9's per-tag counts are already non-summable.

#### Direction is DEFERRED BY RULING, and the ground the notes gave for deferring it is the wrong one

Both notes leave direction open because *"the greedy-swallow yields a trigger string asserting a
WRONG window rather than a missing one, which is closer to a misstatement."* That measures the
**pipeline's** output. §8.10.1's test is whether **gold** departs from the document, and gold
never swallows — it records one element and drops the rest. **"Misstatement" is therefore not a
candidate direction here at all**, and no third value is minted for it.

**Direction is deferred on a different and stronger ground: it varies by instance, and within a
single item.**

| dropped element | what gold's IR then claims | shape |
| :--- | :--- | :--- |
| a **narrowing** bound — `during the Term`, `until an alternate source is secured` | the duty subsists longer than the contract imposes; a monitor flags a breach the contract exempts | **OVERSTATING** |
| an **additive** deadline — `thereafter by 31 December of each Calendar Year` | a required performance disappears; a monitor misses a real breach | **INCOMPLETENESS** |

`C04-08` drops **one of each**. A tag-level value would therefore certify a direction that does
not describe what is actually wrong with a specific item — the failure §9.1 ground 2 exists to
prevent. **An OVERSTATING assignment was drafted and rejected**, on evidence that looked adequate
and is not: it is attested in 2 of 2 instances (both drop a scope bound), it matches
`unless_unsupported`'s own ground (a dropped narrowing bound is a carve-out in the time
dimension), and in instance one gold has **no choice** — its narrowing bounds are exactly the
unrepresentable ones. **Winning 2-of-2 on instance count is not the same as describing the class**,
and minting a wrong-in-general rule to close out a session is the thing this queue exists to avoid.

**So the vocabulary gains a third state on axis 2: `DIRECTION_DEFERRED`
(`gap_kinds.DIRECTION_DEFERRED`).** It is spelled **explicitly**, never as a missing
`GAP_DIRECTION` entry, for the same reason §8.10 keeps `None` and `UNCLASSIFIED` apart one level
up: an absence is indistinguishable from *"someone forgot"*, and a deliberate deferral must not
be a place an unruled tag can hide. Three answers now, all distinct: a direction; deferred by
ruling; unruled. G6 gains a matching bucket.

**This costs nothing today, which is why deferring is available at all.** §9.1's denominator reads
**kind**, not direction, and `REPRESENTATIONAL` excludes on its own — so the tag excludes its
items without a direction having to do that work. **All three items were already outside the
in-force denominator on existing tags** (`redacted_value`, `action_not_in_taxonomy` /
`relative_trigger_preposition`, `redacted_value` + `lead_time_unrepresentable`), so the amendment
is **exclusion-neutral**, confirmed by a real `run_scoring.run()` before and after.

**Second-instrument effects, measured rather than assumed (§3.6.1's v0.45 dual-predicate rule).**
`K` holds at `14/32`, in-force `A` at `7/27`, the F17 band at `(16, 17)`, and — unlike F19, which
moved it — **`G` holds at `7/31`**. The reason is structural rather than lucky, which matters
because v0.61 found `G` had been matching its published figure by two drifts cancelling:
`E03-01`'s pair is **already** in `superset_items` (gold ⊃ cold), so a further gold-only tag
cannot change which class it falls in. The dated 2026-08-29 reproduction is untouched, held by
the same `PRE_TAG` map. **`A` is unmoved only because the tag was added to the SECOND vocabulary
copy in the same commit** — v0.61's own trap, where a tag reaching `gap_kinds.GAP_KIND` alone
left `annotator_agreement.SECTION_8_TAGS` stale and silently marked its item `NON_CONFORMING` in
a different instrument. Both are pinned by tests.

**Not restamped, on F19's precedent.** `known_gaps` is not one of §5's eight scored clauses, so
none of this can change how an item scores; `E03-01` keeps `v0.28` and the batch-4 pair keep
`v0.62`. `C02-07` and `C04-08` have no cassette at all, and restamping `E03-01` would stale
`E03-005`'s three and drop a scored `PARTIAL` item out of the all-items denominator — a figure
improving for no improvement.

**CLOSED 2026-09-23** — commit `142fd98`, CI run
[35857252335](https://github.com/Arrkkkk/obligo/actions/runs/35857252335) green on
`workflow_dispatch`: `654 passed, 10 skipped`, zero `FAILED`/`ERROR` lines, `headSha` confirmed,
all 14 steps `success`. The count reconciles against the branch's actual last green run
(`1d9eab1`, `639 passed, 10 skipped`) at `+15` — the new test file in full.


### 8.13 `within_parenthetical` is MINTED, kind `REACHABILITY` — and §11's tag had never existed in code (v0.65)

**§11 decision 1 has instructed, in the imperative, since v0.8: *"Every such item is tagged
`known_gaps: ["within_parenthetical"]` so the two denominators are computed mechanically rather
than reconstructed by hand afterward."* It was a PAPER TAG.** Verified by execution against the
committed harness rather than by reading: it is absent from `gap_kinds.GAP_KIND`, absent from
`annotator_agreement.SECTION_8_TAGS`, and carried by **zero** of the 48 locked items. Under §8.10's
forcing function the first item to use it would have **failed a test**, because no `kind` had ever
been ruled for it. Minted here because batch 5's `E02-02` is that first item.

**Kind is `REACHABILITY`, on §8.6.1's own test, verified by execution and not read off the regex.**
`_WITHIN_RE`'s numeral group is `(\d+(?:\.\d+)?)`, which cannot read the parenthetical form. But
`within 3 days of receipt of the billing data` → `WITHIN 3d OF "receipt of the billing data"`, so
**the IR HAS the form and only the surface pattern rejects the input.** That is a reachability
defect in one regex, not a representational gap — §8.6.1's *"`temporal: null` marks what the IR
cannot REPRESENT, never what the classifier cannot REACH"*, applied to its sibling sub-pattern.

Consequences follow from the kind and are not separately chosen: **no direction** (gold is
faithful — it annotates the `WITHIN` form exactly as the document writes it, so nothing departs
from the contract and there is nothing to assign; `None`, a **ruling**, never `UNCLASSIFIED`);
**excluded from §9.1's in-force denominator** on the **third** ground stated there — a
structurally guaranteed compile failure, so admitting it would seat an unwinnable item in the
headline figure. **Identical treatment to `within_preposition` in every respect**, which is the
point: they are two gaps in one regex, and the ruling is that they are two *tags*, not one.

**Expected v1 outcome: `UNMAPPABLE_TEMPORAL`, a LOUD failure visible in criterion 1b** — §8.9's
side of §15.3's line, and word for word what §8.6.1 and §11 decision 1 each state for their own gap.

#### §11's tag and §8.6's "two gaps, one tag" practice are RECONCILED here, not silently merged

**They contradict each other, and the contradiction is the same shape as F13's** — two live rule
statements giving different instructions about the same regex, each internally consistent, neither
aware of the other:

| | says | on |
| :--- | :--- | :--- |
| **§11 decision 1** (v0.8) | *"Every such item is tagged `known_gaps: ["within_parenthetical"]`"* | the parenthetical numeral |
| **§8.6's v0.55 note** | `C11-03` *"trips **both** … and only `within_preposition` is tagged — exactly as §8.6 requires"* | a phrase tripping the numeral gap **and** the preposition gap |

CLAUDE.md's own `C11-03` entry states the premise §8.6 was operating on in terms: *"the numeral gap
has no tag."* **That was true as a fact about the code and false as a reading of §11**, and the two
were never put side by side.

**Ruled: both survive, because they answer different questions.** §11 says the class is **tagged**.
§8.6's note says that where a phrase trips **two** gaps, **one** tag is filed. Neither is amended:

> **A `WITHIN` phrase files the tag for the gap that is the ITEM'S OWN least-repairable obstacle,
> and exactly one tag.** Where the preposition is rejected, `within_preposition` governs and
> absorbs any co-present numeral or unit defect — `C11-03`'s disposition, **unchanged and not
> restamped**. Where the preposition is accepted and the numeral is not, `within_parenthetical`
> governs — `E02-02`'s disposition, and the first time that cell has ever been occupied.

**§10 re-check, logged rather than asserted, and it was gated on a known answer first** (the sweep
must find `C11-03` and `C17-02`, §8.6.1's two named `WITHIN` items, and it does). Over all 48
locked items, four spans carry a `WITHIN` deadline:

| item | phrase | rejecting sub-pattern(s) | disposition |
| :--- | :--- | :--- | :--- |
| `C11-03` | *within twelve (12) months **from*** | numeral + preposition | `within_preposition` alone — **unchanged** |
| `C17-02` | *within 24 months **following*** | preposition only | `within_preposition` — unchanged |
| `E08-03` | *within 30 days **of*** | **none — compiles** | untagged, unchanged |
| `C11-02` | *within the twelve (12) month period* | numeral + preposition | **no tag owed** — see below |

**`C11-02` is a screen false positive and was ADJUDICATED rather than reported.** Its phrase sits
inside the `if`-clause (*"If the conveyance … has not taken place within the twelve (12) month
period"*), and its own `temporal` is `null`: the duty it annotates carries no timing of its own.
A `known_gaps` entry records what the item's **IR** cannot hold, so no tag is owed. The span-scoped
screen over-fires here by design — §19.7's high-recall, low-precision posture — and this is the
adjudicated answer, pinned by a test. **`C11-02` is one of the ten items in §9.1's in-force
denominator, so had this gone the other way it would have moved this phase's headline figure.**

**EXPOSURE IS ONE ITEM AND IT IS THE NEW ONE. No item is restamped, no cassette is staled, and no
published figure moves.**

#### The corpus measurement the ruling rests on

Every `WITHIN` deadline in a modal sentence across all 28 documents — **179** — decomposed by which
sub-pattern rejects it. The screen is preserved at
`evals/goldens/holdout/within_parenthetical/screen.py` and is gated **twice** before any total is
read off it (Standing Principle 7): six named known answers, **and** exact reconciliation with
`corpus.py`'s own published bare/parenthetical split (`20 / 159`).

| rejecting sub-pattern(s) | n | % | documents |
| :--- | --: | --: | --: |
| numeral + preposition | 103 | 57.5% | 21 |
| numeral only | 48 | 26.8% | 20 |
| preposition only | 12 | 6.7% | 8 |
| **accepted — compiles** | **8** | **4.5%** | **4** |
| numeral + unit + preposition | 6 | 3.4% | 4 |
| numeral + unit | 2 | 1.1% | 2 |

**The numeral gap reaches 159 of 179 (88.8%) across 22 documents, and only 8 of 179 `WITHIN`
deadlines in this corpus compile at all.** That is the scale §11's still-open widening decision is
being made against, and it is why the tag was worth minting rather than folding into a neighbour.

**THE FIRST DRAFT OF THAT SCREEN FAILED ITS OWN SECOND GATE, and the failure is kept in the file
because it is the instructive one.** It captured *"three (3) calendar"* as a single numeral blob,
so the unit class came back **zero** — a clean zero that **reproduced `corpus.py`'s conflation
instead of measuring it**. Standing Principle 7's own clause: *"a zero is exactly as much a
detector output as a positive count, and reads more reassuringly."*

#### A measurement defect in `corpus.py`, REPORTED and NOT fixed

`classify_within()` reconstructs a probe `within {blob} {unit} of X` and buckets **any** rejection
as parenthetical, so the 8 unit-modifier instances are counted as numeral ones. **`corpus.py`'s
published `within_parenthetical` statistic is therefore inflated by 8 of 159 (5.0%)**, and §11's
scope decision is made against that number. This is precisely the objection **§8.6 raised against
itself** when it refused to fold into §8's parenthetical row: *"filing them together would inflate
the parenthetical gap's measured size with cases that are trivially fixable — and §11's scope
decision is being made against that number."* Not fixed here: it is a change to a metric definition
that feeds a published manifest figure, which is its own decision.

#### The calendar-days unit gap is NOT minted — §10.1 F23

`_UNIT_ALTERNATION` has no entry for `calendar days`. It is a **third** `_WITHIN_RE` reachability
defect, mechanistically distinct from both existing ones — a different sub-pattern with a different
fix (a one-word alternation widening against genuine numeral parsing) — and it is documented
nowhere: not in §8's table, not in §11, not in §8.6.

**It is not minted, on a measurement rather than a preference: 8 instances across 6 documents
(`calendar days` ×7, `continuous months` ×1), and ZERO of them occur without the numeral gap.**
There is no `unit` or `unit + preposition` cell at all. A separate tag could never fire alone on
any evidence that exists, and repairing the unit alternation alone would fix **zero** phrases in
this corpus. §22.1's discipline applies directly — a kind is not ruled on a sample of one, and
`E02-02` would be that sample.

**Forcing function, stated so it is not re-derived: a SECOND independent instance, or — far more
informative — an instance where the unit gap occurs WITHOUT the numeral gap**, which has never
happened in 179 deadlines and is the only evidence that would give a separate tag discriminating
power. Logged as observation `E02-006#calendar-days-unit-gap` and queued as **§10.1 F23**. A test
pins that the tag stays out of **both** vocabularies, so minting one later is a visible decision.

#### Cost — measured by a real `run_scoring.run()` before and after, never hand-computed

**No published figure moves. In-force criterion 2 `5/10 = 50.0%`, all-items `7/15 = 46.7%`,
`K` `14/32`, `A` `7/27`** — and `E02-02` could not have moved one in either direction, because
`E02-006` has no cassette and the item is disclosed cassette-unscoreable by G8 like every other
batch-4 and batch-5 item. **Both vocabulary copies were written in the same commit**, v0.61's own
trap, and a test pins each. Three planted defects were each **verified RED before green** and each
one *executes* rather than failing to compile — §8.8.5's lesson that *"a defect that fails to
compile is not a red test, it is an absent one"*: giving the tag a direction, removing it from
`SECTION_8_TAGS` alone, and minting the calendar-days tag.


## 9. The two criteria have different denominators

- **Criterion 2 (≥80%)** — `FULLY_CORRECT` / 100 gold items.
- **Criterion 1b (≥90%)** — of candidates that survive grounding and reach the compiler,
  the fraction producing a typechecked `Obligation` within ≤2 repairs, over all 28
  documents.

**1b is gameable in isolation**: a prompt emitting fewer, safer candidates scores higher
while extracting less. **1b is therefore always reported paired with the `MISSED` count.**

**1b is also always reported twice (v0.8, §11):** once over all items, once excluding
items carrying **any** `known_gaps` entry. Both are published together; neither is quoted
alone. The split is computed mechanically from the `known_gaps` field, not reconstructed by
hand.

**The exclusion test is membership, never a count (v0.22).** An item is excluded from the
without-gaps denominator when `len(known_gaps) > 0`. A two-tag item is scored **identically**
to a one-tag item: `known_gaps` appears nowhere in §5's conjunctive predicate, so it changes
which denominator an item is reported in, never whether it is `FULLY_CORRECT`.

**Per-tag figures are non-exclusive and MUST NOT be summed (v0.22).** Each is reported as
*"N items carry this tag."* Because one item may carry several, the per-tag counts overlap
and their sum exceeds the number of tagged items. Summing them to obtain a tagged-item total
is a reporting error, and it is named here because a list makes it possible for the first
time. Same "report alongside, never fold in" discipline as §15.4.

Both numbers are reported alongside: the spurious-extraction count over zero-obligation
segments, the share of items correctly `underspecified` (so "compiled faithfully" is not
misread as "resolved"), and the prompt/model/grammar versions in force.

### 9.1 Criterion 2's dual denominator — **IN FORCE as of v0.33 (was RECOMMENDED at v0.26)**

~~**Criterion 2 needs the same dual denominator, and does not yet have it (v0.26 — RECOMMENDED,
NOT YET APPROVED).**~~ **SUPERSEDED AT v0.33 — approved and in force. The v0.26 text is struck
in place rather than deleted, per this document's own corrections-are-new-text discipline; the
reasoning below is what is operative.**

**The rule.** Criterion 2 is reported **twice**, always together, neither quoted alone:

| denominator | scope | standing |
| :--- | :--- | :--- |
| `gap_kinds.in_force_scope()` | items IR v1 can represent faithfully | **PRIMARY** — this is criterion 2 |
| all items | every locked item, tagged or not | **reported alongside**, never as the criterion |

**THE PRIMARY DENOMINATOR'S PREDICATE CHANGED AT v0.59 (§8.10, §10.1 F9), and the figure moved.**
Through v0.58 it was `len(known_gaps) == 0`. It is now **by tag KIND**, because the two grounds
below do not apply to every kind and applying them as though they did was excluding items this
section's own ground 1 describes as in scope. **Measured by a real `run_scoring.run()` at the
moment the ruling landed: `3/9 = 33.3%` → `3/10 = 30.0%`.** The numerator does not move, so this
LOWERS the figure — the safe direction, and the opposite of an accept-set widening.

| kind | in the in-force denominator? | on what ground |
| :--- | :--- | :--- |
| `REPRESENTATIONAL` | **excluded** | **ground 2** — the item is a knowing unfaithfulness, so certifying it `FULLY_CORRECT` certifies an IR that misstates the contract |
| `REACHABILITY` | **excluded** | **neither ground** — gold is faithful. A **third** ground, stated separately rather than smuggled into ground 2: it is a **structurally guaranteed failure**, rejected at compile on every run, so admitting it seats unwinnable items in the headline denominator and corrupts what the figure means |
| `CORPUS_DEFECT` | **enters** | **ground 1's own text** — *"items IR v1 can represent faithfully"* — describes it exactly. Ground 2 does not bite: gold is faithful |
| `ANNOTATION_CONVENTION` | **enters** | same as `CORPUS_DEFECT` |
| `WITHHELD_VALUE` | **excluded — RULED v0.60 (F18), no longer held** | **ground 2**, on the direction ruled at §8.10.1 (`INCOMPLETENESS`): §8.1 sets the field `null` for a clause the document states **is** constrained, and §5 cannot see the `missing_fields`/`redacted_phrase` channel §8.1 makes it recoverable through — so the bare `null` is what a `FULLY_CORRECT` verdict would certify. A **second, weaker** ground is recorded separately: measured on `E03-005`, the item is not winnable in practice (3 of 3 runs quote the redacted timing phrase; the repaired narrowing classifies). **Membership is unchanged, so the figure does NOT move** — `3/10 = 30.0%` stands, and the rejected alternative would have read `3/11 = 27.3%` |
| `UNCLASSIFIED` | **excluded** | a tag whose kind was never ruled must never enter this phase's headline denominator silently. Excluding is the loud default, and G6 names it |

**Exclusion is still by MEMBERSHIP, never by count — §9's v0.22 rule is untouched, only the
predicate it applies.** An item is excluded if **any** of its tags is of an excluding kind. That
is why `C14-02` (`mutual_obligation` + `shared_subject_split`) stays excluded on the strength of
the representational tag alone even though its convention tag now admits.

This is the treatment §11 already gave criterion 1b, applied to criterion 2. The split is
computed mechanically from `known_gaps`, by membership never by count (see the v0.22 rule
above). `known_gaps` still appears nowhere in §5's conjunctive predicate: it changes which
denominator an item is reported in, never whether it is `FULLY_CORRECT`.

**Two independent grounds. Either alone is sufficient; they are recorded separately because
they fail differently and a future reader should not think the decision rests on one number.**

**Ground 1 — reachability (v0.26, the original argument).** At the measured
structurally-uncompilable rate (7 of 18 locked items, 38.9%, 95% CI [20.3%, 61.4%]; 9 of 18
if `corpus_artifact_in_span` spans are counted), criterion 2's ceiling over all items is
roughly **39–61%**, so blueprint §21's **≥80% bar is arithmetically unreachable over that
denominator at every point in the measured interval**. Not a sample-size problem; no target
size fixes it. *This ground is contingent: it holds only while the measured gap rate holds,
and its interval is wide.*

**Ground 2 — validity (v0.33, new, and it does NOT depend on the 38.9% rate).** The all-items
denominator can count an IR that is **knowingly not a faithful representation of the
obligation** as `FULLY_CORRECT`. This is not hypothetical and not marginal:

- **It is already happening.** Two of the five items in the first scoring run's numerator carry
  a tag — `C03-02` (`compound_action`, the second verb unrepresented) and `C04-02`
  (`mutual_obligation`, the reciprocal direction lost). Both IRs are **incomplete**: they
  under-report a duty. A monitor built on them misses a real breach.
- **The worse direction is one comparison rule away.** `C14-01` fails today on `object_class`
  alone (`taxes` against an accept-set holding `tax`). Under §5 clause 5's number rule (v0.33)
  it becomes `FULLY_CORRECT` and enters the all-items numerator — measured, 27.8% → 33.3%,
  the entire `+1` being that item. Its IR is **overstated**, not merely incomplete: §8.2's own
  words, *"the annotated obligation is stronger than the one the contract imposes."* A monitor
  built on it flags a breach the contract expressly exempts.

**Why that is a validity failure and not a caveat.** §8.2 defends the carve-out-free annotation
convention on exactly this promise — *"Every such item is tagged, so the overstatement is
always recoverable from the data rather than baked silently into a score."* A denominator that
does not read the tag **is** baking it into the score. The convention was sound; the reporting
layer was not keeping its half of the bargain. Ground 2 closes that, and it would still hold
if the gap rate were 5%.

**What this does NOT do.** It does not change any annotation rule, restamp any item, or alter
§5's predicate. Items keep their `v0.28` stamp, `run_scoring.guideline_version_from_items()`
keeps returning `v0.28`, and **no cassette goes stale** — the same footing as v0.29/v0.30.

**Ceiling.** §9 asks for "the expected all-items ceiling stated in advance." None is stated:
the tag-derived 39–61% figure was shown wrong item by item during the consolidation pass (most
tagged items compile fine), so publishing it would quote a number already known unsound. The
report states tag counts and the observed rate and says explicitly that no per-item
reachability ceiling has been computed (`report.py` G4).

**Inline disclosure is mandatory (v0.33).** Wherever the criterion-2 figures appear, any
numerator item carrying a non-empty `known_gaps` is named **on the spot**, split into
*overstating* gaps (`exception_unsupported` — the IR claims more than the contract) and
*incompleteness* gaps (`compound_action`, `mutual_obligation` — the IR claims less). Not a
footnote: the same on-the-spot discipline §6.1 already requires for a short run, for the same
reason — a reader who does not reach the methods section still gets the caveat. Implemented as
`report.py` G6.

### 9.2 The v0.48 freeze-pass batch MOVES THE IN-FORCE DENOMINATOR: 8 → 9 (§10.1 F7)

> **SUPERSEDED AS A LIVE FIGURE AT v0.59 — `3/9 = 33.3%` IS A DATED RECORD FROM HERE ON AND MUST
> NOT BE QUOTED AS THE CURRENT CRITERION.** §10.1 F9's ruling (§8.10) makes §9.1's denominator
> **kind-scoped**, and `corpus_artifact_in_span` no longer excludes, so `C04-03` enters:
> **in-force criterion 2 is `3/10 = 30.0%`**, confirmed by a real `run_scoring.run()`. Everything
> below remains correct **as the record of what F7 did to the denominator under the predicate then
> in force** — 8 → 9 by `C04-02`'s empty `known_gaps` — and that arithmetic is untouched by F9,
> which changes the predicate rather than any item's tags. This section is left as written per
> this document's corrections-are-new-text discipline; the correction is this block, §9.1's
> per-kind table, and the v0.59 changelog entry.

**Stated at the top of §9 rather than in a note, because it changes this phase's own headline
acceptance figure.** F7's ruling (§8.4.2) removes `mutual_obligation` from `C04-02`, leaving its
`known_gaps` **empty**. §9.1's in-force criterion-2 denominator is `len(known_gaps) == 0`, so the
item **enters** it.

| | before v0.48 | after v0.48 |
| :--- | :--- | :--- |
| in-force denominator (over `run_scoring`'s single-stamp v0.28 set) | **8** | **9** |
| in-force criterion 2 | `3/8 = 37.5%` | **`3/9 = 33.3%` — RESOLVED v0.49** |

**RESOLVED v0.49.** `C04-117` was re-recorded live (the narrow §10.1-precondition-2 path, not a
full §10 conform — see the v0.49 changelog entry above) and scored by pure replay: `C04-02`'s
three runs are `PARTIAL`/`MISSED`/`MISSED`, modal `MISSED`, never `FULLY_CORRECT` on any run.
**The numerator holds at 3. In-force criterion 2 is `3/9 = 33.3%`; `4/9 = 44.4%` is closed, not
merely undecided.** The 8 → 9 move itself is arithmetic over the locked items and was computed,
not estimated: the clean items were `C03-01`, `C03-03`, `C11-01`, `C22-01`, `E07-01`, `C02-01`,
`C02-02`, `C02-03`, and `C04-02` joins them. **Do not quote `3/8 = 37.5%` anywhere after v0.48** —
it understates the denominator of the very criterion §21 grades this phase on — **and do not
quote `4/9 = 44.4%`** — that branch is now measured shut, not open. This figure still carries the
mixed-stamp caveat stated in the v0.49 changelog entry: it is computed over a genuinely
guideline-mixed 18-item set (`v0.28×16`/`v0.48×2`), not the single-stamp population a full §10
conform would produce.

**Direction of the change, stated so it is not read as bad news or good.** The denominator grew
because an item stopped claiming a v1 gap it could not demonstrate — the instrument got *more*
honest, and a larger denominator on the same numerator reads as a *lower* percentage. That is the
correct behaviour of a dual denominator, not a regression. §9.1's ground 2 says so in terms: a
denominator that does not read the tag bakes the gap into the score; one that reads a tag which
should never have fired does the same thing in reverse.

**The other three entries in the batch leave the denominator untouched, checked rather than
assumed.** `E01-01` (F8) already carried `exception_unsupported`, so `len(known_gaps)` was already
non-zero; `C10-01` (F11) already carried two tags; `C04-04`/`C04-05` (F3) are batch-3 items outside
the single-stamp scoreable set entirely, and their `known_gaps` stay `[]` either way.

**Inline-disclosure consequence, and it is why F10 was folded into this batch.** F8 and F11 each
add `action_not_in_taxonomy`, which `report.py`'s `GAP_DIRECTION` did **not** classify — so the
mandatory on-the-spot split above would have reported the set's two three-tag items as
`UNCLASSIFIED` at exactly the moment they became numerator-relevant. It is now classified
**INCOMPLETENESS**, on the same ground as `compound_action`: §8.8 puts the *nearest* verb in
`action` and the real verb is lost, so the IR claims less than the document. Five tags remain
deliberately unclassified and `report.py` now names them and says why — they turn on **F9**'s open
`kind`-axis question, which this batch does not decide.

#### 9.2.1 A THIRD in-force denominator move is now QUEUED but NOT YET REALISED: 9 → 10 (v0.53)

**Stated here rather than only in the v0.53 changelog, because a reader checking this phase's
headline figure should find the pending change next to the figure itself.** `C11-02` (§14.4
drafting session, v0.53) carries `known_gaps: []` — §8.8.3 rules its `purchase` **defensibly
mappable** to `PROCURE`, so no `action_not_in_taxonomy` fires — and §9.1's in-force denominator is
`len(known_gaps) == 0`, so the item belongs in it. Marginal effect: **+1 denominator, +0
numerator**, `3/9 = 33.3%` → `3/10 = 30.0%` **in isolation**.

> **CORRECTED v0.62 — THE "FIGURE TO QUOTE TODAY" IN THE PARAGRAPH DIRECTLY BELOW IS TWICE
> SUPERSEDED. IT IS *NOT* AN INSTANCE OF §10's CLOSE-OUT DRIFT, AND AN EARLIER DRAFT OF THIS
> CORRECTION CALLED IT "A FIFTH LOGGED INSTANCE" OF EXACTLY THAT — WRONG TWICE OVER, ON THE
> ORDINAL AND ON THE CLASS.** *(Recorded rather than quietly fixed: the number was obtained by
> INCREMENTING the previous claim instead of counting the list, which is the specific habit this
> project has been wrong about before.)*
>
> **On the class, which is the substantive half. §10's check reads exactly three places** — the
> `**Version:**` line, the `**Status:**` line, and the newest changelog entry. **§9.2.1 is body
> prose and is none of the three, so the check would never have caught this and its scope is not
> at fault.** The *mechanism* is identical (wording accurate when written, falsified by a later
> ruling, and nothing in the normal editing flow revisits it), but the *class* is the *body-text*
> analogue — the same gap §10's retroactive sweeps already have against segment-note prose (v0.55,
> `C11-094`'s stale §8.6 citation, which outlived §8.6.1 inside a committed artifact). **That is a
> real and so-far-unclosed scope gap in the check, and it is the finding here — not a tally mark.**
> A live figure quoted in a body section is exactly as quotable as one in the Status line, and
> nothing screens it.
>
> **On the ordinal, stated so the collision is visible rather than silently renumbered. The
> document keeps a RUNNING tally with explicit ordinals, and it already stood at four before
> v0.56:** (1) the header's *"no items have been annotated"* and (2) the v0.15/v0.17 changelog
> pair, both corrected at v0.26 and cited by §10 as *"the first two"*; (3) v0.28's own header and
> changelog still reading *"no v0.28 rule is adopted"*, labelled **THIRD** in v0.28's changelog
> entry; (4) the Status line's *"consolidation pass in progress"*, labelled **FOURTH** at v0.29
> and the first the check caught itself. **§20's v0.56 note therefore labels its Status-line drift
> *"the fourth logged instance"* when four was already taken — it is the FIFTH of that running
> tally.** That note is a dated record and is **left as written**; this is the correction.
> *(§19.3's local heading "four false claims corrected" counts the v0.15 and v0.17 entries
> separately and is not a rival tally — its own closing parenthetical reconciles it to the running
> count in terms: "the count in §10's own prose — 'three times' — is now four.")* It reads
> `3/9 = 33.3%`; v0.59's kind-scoping moved that to `3/10 = 30.0%` and **v0.62's execution of F1
> moves it to `5/10 = 50.0%`**. Neither ruling revisited this sentence, because nothing in the
> normal editing flow does — which is exactly the failure mode §10's process note names. The
> paragraph is left as written per the corrections-are-new-text discipline; **the figure to quote
> today is `5/10 = 50.0%`.** *`C11-02`'s own marginal arithmetic below is UNAFFECTED and still
> correct as stated* — it is a `+1 denominator, +0 numerator` claim, which holds against any
> baseline; only the baseline it was expressed against has moved.

**It is NOT realised yet, and the figure to quote today is still `3/9 = 33.3%`.** `C11-02` is
stamped `v0.53` against `C11-094`'s `v0.28` cassettes, so F16's per-item staleness check makes it
**cassette-unscoreable** and `report.py`'s G8 discloses it by id and reason. Confirmed by a real
run, not by arithmetic: scored items hold at **15**, cassette-unscoreable moves **17 → 19**, and
both criterion-2 figures are **unmoved**. The move lands when `C11-094` is re-recorded at §10's
freeze pass.

**"In isolation" is load-bearing.** The freeze pass re-records everything, so other currently
unscoreable items enter the denominator at the same moment. `3/10 = 30.0%` is this item's own
marginal contribution, **not a prediction of the post-freeze figure**, and must not be quoted as
one. Its sibling `C04-06` moves nothing on the in-force denominator in either direction — it
carries `relative_trigger_preposition` **and** `action_not_in_taxonomy`, and either alone excludes
it; that was **confirmed by reading the item's tags rather than assumed** from the §8.8 outcome,
as its drafting instruction required.

See §19.5 for why the 100-item target is a working figure rather than a derived one, and
CLAUDE.md's debt list for the compile-stage loud-path fix (`ir_compile` routing a carve-out to
`compile_quarantine` instead of `IF`) that would make the spec-compliant behaviour reachable at
all — tracked against the **Normalizer checkpoint**, deliberately not built as part of this
amendment.

---

## 10. Versioning and freeze

**PROCESS NOTE — close-out consistency check (added 2026-08-23).** Any session that edits
this document runs a **header/changelog consistency check before it ends**: re-read the
`**Version:**` line, the `**Status:**` line, and the newest changelog entry, and confirm each
still describes the document as it now stands. Mid-pass wording ("in progress", "no rule
adopted yet", "no items have been annotated") is accurate when written and becomes false the
moment the pass completes — and nothing in the normal editing flow revisits it.

**This document has carried a false header claim three times.** §19.3 records the first two;
the third was `v0.28`'s own header and changelog still reading *"no v0.28 rule is adopted"*
and *"none has been written into a rule section"* after all 16 proposals had been ruled and
written into live sections — contradicted by §20's own status line and by §3.5.1, §3.8.1 and
§8.9 sitting in the file. It was caught by the *next* session's verification step, which is
one session too late.

The check costs a minute. **Live status statements are corrected in place; dated records are
struck with a superseded marker and kept** — §19.3's distinction, which is what makes this a
mechanical check rather than a judgment call.



- v0.1 → amended freely during batches 1–3.
- **Freeze after batch 3 (30 items).** Batches 1–3 are conformed to the frozen version.
- Post-freeze amendments require a logged re-check of the amended rule across all prior
  batches, recorded in the manifest.
- Every item stamps its `guideline_version`. If held-out disagreements cluster in
  pre-freeze batches, that is diagnostic — the freeze worked.
- **Consolidation pass inserted before batch 3 (v0.26).** The conforming step above is run
  **now, at 18 items**, rather than being deferred to the freeze. Measured debt: **154
  outstanding item × rule re-checks** (§19.3), of which 139 clear mechanically (§19.7).
  Deferring to the freeze would face an estimated ~390 in one tangle. The freeze itself stays after batch 3, unchanged: at the
  measured discovery rate (§19.2) freezing earlier would put ~82 items on the post-freeze
  path, where every amendment requires a logged re-check across all prior batches.

### 10.2 Does an amendment reach items stamped at an earlier version? (v0.52 — REVIEWER-RULED, general policy)

**Why this is a rule and not a per-item call.** The question first arose as
`SPLITTING_EXCLUSION_INVESTIGATION.md`'s **decision 3** — whether §2.5/§2.5.1's
monitorable-stakes clarification (v0.39/v0.41) reaches segments locked at v0.28 — and was scoped
there as *"§3.6.1 is the precedent for a retroactive correction; §22.1 is the precedent for
deliberate retention. Both are on the books and they point opposite ways."* **They do not point
opposite ways. They answer different questions, and the record had been reading one axis as
two.** §3.6.1 reached back because it **corrects the instrument** and doing so was affordable.
§22.1 declined **not because retention was right on the merits** — it says in terms that
`C14-02` is *"a known wrong number carrying an honest label"* — but because conforming was
**mechanically blocked** by invariants A and B. Separating the two axes is what makes this
decidable rather than a coin flip between precedents.

**Part 1 — a CLARIFICATION reaches back; a NEW CRITERION does not.** A section that states, of
itself, that it says what an existing rule already meant applies to every item whatever its
stamp — because **the rule it clarifies was already in force**, and there is nothing to make
retroactive. §2.5's own text is the worked case: *"This clarifies what §2's own exclusion row
already means; it does not add a new, unrelated exclusion"* and *"a clarification of what that
row was always for, not a new criterion layered on top of it"*; §2.5.1 likewise, *"§2.5's own
real test was already stated as principle."* Ruling that §2.5 does **not** reach v0.28 items
would require asserting that its own self-description is false — which is a legitimate position,
but it is an **amendment to §2.5**, made openly, not a reading available by default. A section
adding a genuinely new criterion is **forward-only** unless separately and explicitly ruled
retroactive, as §3.6.1 was.

**Part 2 — REACH and CONFORMING COST are separate questions, and neither answers the other.**
Reach tells you what the item's **correct** value is. §22 tells you **when you may pay** to
change the artifact. An item may legitimately sit *known-wrong-and-retained* — that is exactly
`C14-02` under §22.1, and now `C17-02` between §8.6.1 and the freeze pass. **What is never
permitted is leaving such an item unlabelled**, because an unlabelled known-wrong item is
indistinguishable from a correct one, which is the failure mode §10.1 exists to prevent. A
retroactive ruling therefore always produces **either** a restamp **or** a dated entry recording
what the correct value is and why the artifact has not moved yet.

**Part 3 — DIRECTION is the safeguard, and it is what makes Part 1 safe to apply with
predictions already visible.** A retroactive application that **removes** an item or **narrows**
an accept-set is §3.4's prohibited direction — it can only manufacture agreement with a
prediction already seen — and waits for §10's pre-scheduled freeze pass under §3.4's bounded
exception. A retroactive application that **adds** an item, or widens an accept-set, is monotone
in the conservative direction: it can only lower criterion 2 or leave it unchanged, so it cannot
be self-serving and does not need the freeze pass's protections.

> **A disclosure requirement that comes with Part 3, and it is not optional.** Where the
> predictions for an affected span are already recorded, the session applying a retroactive
> ruling **states what they are, before the ruling, and says which way they cut.** Decision 3's
> own ruling did this: the two `MAY` spans it makes eligible are emitted by the model on **1 of
> 3 runs each**, so both score modal `MISSED` (§6) and both **lower** criterion 2. Disclosing an
> against-interest measurement up front is what distinguishes a ruling from a fitted one; a
> ruling that would *raise* the number carries the same duty and a heavier burden.

**A fourth part, deliberately NOT adopted: an "affordability" exception.** It was considered and
rejected. §22.1 already governs whether conforming is paid for, and folding cost into the reach
test would let a ruling's *correctness* depend on how expensive its artifact change happens to
be — which is precisely the standing incentive not to fix a broken rule that §22 identifies as
its own central defect. Cost decides **timing**, never **truth**.

### 10.1 The freeze-pass queue (added v0.45) — one list, so nothing is tracked only in a session record

**Why this exists.** Work deferred to the freeze pass has been accumulating in five different
places — §3.4's bounded exception, §22.1's decision, CLAUDE.md's debt list, `RESULTS.md`, and
`OBJECT_CLASS_INVESTIGATION.md`'s ruling log — with no single list. Two of the entries below were
found in one afternoon by an invariant that had never been run, which is direct evidence that
"it is mentioned somewhere" is not tracking. **This table is the queue. An item deferred to the
freeze pass is added here, or it is not deferred, it is dropped.**

| # | item(s) | what has to be decided or done | cassette-backed? | source |
| :-- | :--- | :--- | :--- | :--- |
| **F1** | `C02-03`, `C11-01`, `C02-01` | **EXECUTED v0.62 — ALL THREE WIDENINGS LANDED AS ONE ATOMIC EVENT, AND THIS IS THE FIRST QUEUE ENTRY SINCE F9 TO MOVE A PUBLISHED FIGURE UPWARD: in-force criterion 2 `3/10 = 30.0%` → `5/10 = 50.0%`, all-items `5/15` → `7/15 = 46.7%`, confirmed by a real `run_scoring.run()` BEFORE AND AFTER rather than hand-computed.** `C02-01` gains the coordinated phrase *"Antares or its Subcontractor"* (§3.5.1's rider), `C02-03` gains `invoice_costs`, `C11-01` gains `principal_interest`. **THE v0.58 SIZING WAS RECONFIRMED, NOT CARRIED FORWARD** — it was stated on a `/9` denominator that v0.59's kind-scoping has since moved to `/10`, so the `+2` was re-measured against the committed set; it reproduces exactly, movers `C02-01` and `C02-03`. **`C11-01` is worth ZERO as predicted**, confirmed rather than restated: modal outcome stays `PARTIAL`, failing clauses `['object_class', 'conditions', 'obligee']` → `['conditions', 'obligee']`. **NOT RESTAMPED, and the alternative was MEASURED rather than argued: widen-and-restamp reads `3/7 = 42.9%`** — both movers drop out of the denominator, the numerator does not move at all, and the figure "improves" purely by shrinking, the shape F19 refused. Stamps held at `v0.28`; scoreability unchanged at 15 scored / 21 cassette-unscoreable; no member removed; §3.6.2's restatement screen byte-identical over the widened set; head-only coverage holds at 13/36. **A SECOND-INSTRUMENT EFFECT THE SIZING NEVER PRICED IS DISCLOSED RATHER THAN LEFT TO BE FOUND (§3.6.1's dual-predicate requirement): `K` is UNMOVED at `14/32` and in-force `A` UNMOVED at `7/27`, but the published LEGACY per-clause profile would have drifted `5_object` 6 → 5 of 23 via `C11-01`** — held by the same `PRE_RESTAMP` mechanism F11 and F13 already use, extended to a widening rather than a restamp, so the dated published run still reproduces exactly. **A LATENT DEFECT IN THAT VERY MECHANISM WAS FOUND WHILE EXTENDING IT AND IS FIXED HERE: `PRE_RESTAMP` held `C10-01` TWICE**, so F19's v0.61 `known_gaps` block silently overwrote F11's v0.44 slot correction and Python reported nothing. **It was INERT** — `C10-01` fails `5_object` under either reading, so `K` reproduced correctly throughout and no published figure was ever wrong — **but the guard was dead for two rulings**, and would have failed silently the moment `C10-01`'s own set was widened. Merged into one entry, with an AST-based duplicate-key test that reads the module's source (the evaluated dict is already collapsed) and was verified RED against the reintroduced defect before being trusted. **DONE** | yes | §3.4, §3.6 |
| **F2** | `C10-02` | **`obligor`/`obligee` are not verbatim against their own span** — gold has `"the Supplier"`/`"the Distributor"` where the span reads `"The Supplier"`/`"the distributor"`, in *opposite* directions. A §3.5 violation and an instance of the exact §21 R2 case-sensitivity trap. Restamp both slots | no | v0.45 re-validation; `RESULTS.md`'s 2026-09-01 correction |
| **F3** | `C04-04`, `C04-05` | **EXECUTED v0.48 — §4.3.2's ROOT CONSTRAINT.** §3.6.1 does not yield; §4.3.2's *root choice* does, and §4.3.2 now forbids a root that restates either half's own `action`. One premise of the conflict was false: §4.3.2 **recommends** its convention, it does not require it (§10.1.1 and `OBJECT_CLASS_INVESTIGATION.md` §11 both misstated this; corrected). Both halves restamped to `self_`/`third_party_regulatory_compliance`, both accept-sets widened monotonically. **F12 filed, not decided.** **DONE** | **NO — see the cassette correction below** | v0.45 re-validation |
| **F4** | `C14-02` | §22.1's **deliberately-retained** non-conformance under the superseded §8.3.1 v0.23 rule. Revisit only if §22's forcing function (a second independent conforming instance) has arrived — **F2 and F3 are candidates, and whether either counts is itself part of this item** | yes | §22.1 |
| **F5** | whole set → **reduced to F1's three items** | **RULED v0.58 — NO SYSTEMATIC RETROACTIVE PASS; F1 ONLY, plus a forward head-only rule for batch 4 onward (§3.6).** The audit's scope is *reduced*, not expanded: measured, the six clause-5-failing items decompose into three head-only-depth items, F1's two, and one genuine model error (`C17-01`'s `efforts`, which must **not** be widened). **AGAINST INTEREST: the largest structural gap is worth ZERO on the in-force criterion** — head-only member coverage is 13/36 (36%) against the model emitting head-only 28% of the time, but `C04-03`/`E01-01` carry `known_gaps` and `C02-01` already passes clause 5 on runs 2–3, so retro-widening those three would move nothing while being authored with the failure list visible. **F1's own value is now MEASURED BY A REAL RUN, not hand-computed: `3/9 = 33.3%` → `5/9 = 55.6%`, movers `C02-01` (obligor its only failing clause) and `C02-03` (object_class its only failing clause, `INVOICE` repaired to `PROVIDE` so clause 5 is genuinely reached). `C11-01` — the item most often cited as breadth's motivating case — is worth ZERO: it fails `conditions` and `obligee` independently.** **SEQUENCING IS NOW BINDING, not advisory**: at a measured +2 on a 9-item denominator §3.6's monotone-widening hazard is live at full strength, so F1 lands as **one atomic freeze-pass event**, never straddling two published baselines, and its post-widening figure is re-confirmed by a real `run_scoring.run()` at the time it lands. **DONE as a ruling; F1's EXECUTION remains queued** | mixed | §3.6, `OBJECT_CLASS_INVESTIGATION.md` Ruling 3 |
| **F6** | `C06-01`, `C13-01`, `C14-01` | the **depth convention** (§3.6, v0.45) — annotator-predicate scope only, **and blocked on a precondition**: §9.4's missing anchor field means any depth rule is unverifiable after authoring. Decide the precondition before the rule | no | §3.6, Ruling 4 |
| **F7** | `C04-02` | **EXECUTED v0.48, RE-RECORDED AND SCORED v0.49.** Ruled v0.47 (§8.4.2); restamp applied at v0.48. `C04-02` loses `mutual_obligation` (obligee `ABSENT`, so the discrimination is undecidable at span scope). **MOVES §9's IN-FORCE DENOMINATOR 8 → 9** — its `known_gaps` is now empty, so it enters the criterion-2 denominator; see **§9.2**. `C04-117` re-recorded live at v0.49 (3 runs, 4 calls) and scored: `C04-02` modal `MISSED` (`PARTIAL`/`MISSED`/`MISSED`), never `FULLY_CORRECT`. **Numerator resolved at 3 — criterion 2 is `3/9 = 33.3%`. DONE, fully closed.** | **yes** (`C04-117`, 3 runs — re-recorded v0.49, now stale against `C04-01` instead; see §22.3) | §8.4.2; v0.46 §8 review |
| **F8** | `E01-01` | **EXECUTED v0.48.** Ruled v0.47 (§8.3.2); restamp applied here. **The row as originally written understated the work: `E01-01` carried only `exception_unsupported` — `compound_action` had never been applied to it either — so the restamp adds TWO tags, not one**, reaching the three §8.3.2 requires. **DONE** | **yes** (`E01-047`, 3 runs — now stale) | §8.3.2; v0.46 §8 review |
| **F9** | whole set | **RULED v0.59 — §8.10 ADDS A `kind` AXIS; `direction` BECOMES A SUB-AXIS OF `REPRESENTATIONAL` ALONE, AND §9.1'S DENOMINATOR IS KIND-SCOPED.** The finding that made the ruling narrow: **direction was never the first axis** — the five tags `report.py` could classify are exactly the five where IR v1 has no form for the clause, and the five it could not are exactly the five where the IR is not at fault, so a `kind` filter had been operating unnamed as direction's own precondition. **The `REPRESENTATIONAL`/`REACHABILITY` line is §8.6.1's own principle promoted into the vocabulary** (*"`temporal: null` marks what the IR cannot REPRESENT, never what the classifier cannot REACH"*), and each of the other three kinds is quoted out of the section that already defines its tag — the taxonomy is **promoted, not authored with the failure list visible**. **Denominator, per kind, NOT uniformly:** `REPRESENTATIONAL` excludes on ground 2; `REACHABILITY` excludes on a **third** ground stated separately (a structurally guaranteed compile failure, not an unfaithfulness); `CORPUS_DEFECT` and `ANNOTATION_CONVENTION` **enter**, because ground 1's own text describes them; `WITHHELD_VALUE` is **held excluded pending F18**; `UNCLASSIFIED` excludes loudly, so a new tag can never drift into the headline figure. **COST MEASURED BY A REAL RUN, BEFORE AND AFTER: `3/9 = 33.3%` → `3/10 = 30.0%`; whole set 17/36 → 20/36, movers `C04-01`, `C04-03`, `C14-06`. The numerator does not move, so the ruling can only LOWER the figure** — the safe direction, unlike F1's `+2`. `C14-02` correctly does not move (its `mutual_obligation` still excludes). No item added, restamped or re-authored; no cassette staled; no annotation rule changed; all-items `5/15` and `K` `14/32` untouched. **AGAINST INTEREST, and filed rather than buried: the kind axis RE-OPENS an annotator disagreement the legacy scope had collapsed to zero** — recomputed kind-aware, `gap_agreement`'s conforming band stops being a point, `(15,15)` → `(16,17)` — **queued as F17 with the numbers already measured**, because it moves a published band. **DONE** | mixed | v0.46 §8 tag-vocabulary review |
| **F17** | whole set — reporting/instrument layer | **`gap_agreement`'s `d_gold`/`d_int`/`d_uni` are still LEGACY-scoped (`len(known_gaps)==0`) while §9.1's criterion is now KIND-scoped (F9, v0.59), so the G7 band and the figure it brackets are not the same denominator.** Measured at the time F9 landed, not projected: kind-aware recomputation moves the all-pairs band **(16,17) → (17,19)** and the conforming band **(15,15) → (16,17)**. **The substantive part is the conforming one: v0.48's own test docstring called `(15,15)` "the substantive result… the two annotators no longer disagree at all about which items are scoreable", and under the kind axis they disagree again** — because agreeing that an item is *tagged* is not agreeing on what KIND of thing the tag is. That bears directly on CLAUDE.md's highest-priority REDESIGN item (`known_gaps` disagreement invisible to `K`). **NOT taken at v0.59 on purpose: it moves a published, dated band, which is its own decision, and F9 was already moving the headline figure.** Until it lands, `render()` compares its coherence check against the legacy denominator **explicitly** and prints a line saying band and criterion are different scopes, rather than printing them adjacent and letting a reader assume otherwise | yes (the published `K`/`G` run) | v0.59 F9 ruling; `report.py` G7 |
| **F18** | `E03-01` today; the `WITHHELD_VALUE` kind generally | **RULED v0.60 — §8.10.1: DIRECTION IS `INCOMPLETENESS`, AND THE KIND STAYS EXCLUDED. THE FIGURE DOES NOT MOVE (`3/10 = 30.0%`), confirmed by a real run before and after; only the REASON changes, from *held* to *ruled*.** **The filed premise is falsified by measurement, and that is what decides it**: the redaction removes the **value** and leaves the **construction**, which the pipeline reads — `E03-005` quotes `"At least ** before the ** of each Calendar Quarter…"` into `temporal_raw` on **3 of 3** runs, and the repaired narrowing classifies as `BEFORE "the ** of each Calendar Quarter"` (verified against the production classifier, not read off the repair text). So gold's `null` does not record an absent constraint; it **discards a stated one**. **Ground 2 bites because §5 reads the PREDICATE, not the item**: §8.1 concedes the conflation in its own words and answers it with `missing_fields` + `redacted_phrase`, both of which are invisible to §5 — so the bare `null` is what a `FULLY_CORRECT` verdict certifies. A **second, weaker** ground is recorded separately (the item is not winnable in practice) and is explicitly **not** `REACHABILITY`'s grammatical guarantee. **AGAINST INTEREST: on this item the model's IR is MORE faithful than gold's** — it recovers the structure and loses only the unknowable magnitude — which is an argument for revisiting §8.1's `null` rule, **not** for admitting the item, and the two are kept apart. The kind is **not** collapsed into `REPRESENTATIONAL` (no IR change helps; v1 *has* the form), and the direction axis is restated on the test that actually does the work: **direction is assignable wherever gold departs from the document**. Rejected alternative measured at `3/11 = 27.3%`. **DONE** *(original entry follows, left as written)* **DOES `redacted_value` CARRY A `GAP_DIRECTION`, AND THEREFORE DOES ITS KIND ENTER §9.1'S DENOMINATOR?** §8.10 rules the kind distinct — not representational (no IR change helps) and not a corpus defect (nothing is wrong with the text; the value is absent from the world the contract describes) — and **deliberately does not rule its direction**. The two-sidedness is real: gold asserts `null` for a field the contract **does** populate, which reads as `INCOMPLETENESS`, yet the loss is not the IR's, which is the whole reason the kind exists. **v0.59 holds it EXCLUDED — the status quo — on the ground that membership cannot be settled on ground 2 while ground 2's own input (is this a knowing unfaithfulness?) is open.** Measured, admitting it reads **`3/11 = 27.3%`** against the ruled `3/10 = 30.0%`. Decide the direction first; membership follows from it | yes (`E03-005`, 3 runs) | v0.59 §8.10 ruling; §8.1, §9.1 |
| **F19** | `E03-01`; any redacted item whose underlying temporal is itself composed | **RULED v0.61 — §8.11: YES, IT OWES A SECOND GAP, AND THE ANNOTATOR'S STATED MECHANISM IS WRONG. `lead_time_unrepresentable` is added (`REPRESENTATIONAL` / `INCOMPLETENESS`); NO PUBLISHED FIGURE MOVES — in-force `3/10 = 30.0%`, all-items `5/15 = 33.3%`, confirmed by a real `run_scoring.run()` before and after.** The *conclusion* survives: through the production `compile_candidate()`, both the phrase as emitted (3/3 runs) and a plausible unredacted one return `UNMAPPABLE_TEMPORAL`. The *mechanism* does not: it is **not** a §7 composition gap. Neither claimed operand is available for this text (`Duration` has no `UNRESOLVED` alias variant, so `each Calendar Quarter` has no form; `RelativeToTriggerTemporal` has no `duration` slot, so `at least ** before` has no form), and the note omits `during the Term`, §7's actual operand. **THE DECISIVE TEST: granting free composition of all five forms does NOT rescue the clause**, because composition joins whole forms and **no form pairs a `duration` with a `direction`** — the nearest composable approximation (`WITHIN 30d OF X` ∧ `BEFORE X`) denotes the **complement** of *"at least 30 days before X"*. So the gap is **single-form expressiveness**, and it earns its own tag rather than a composition one. **NOT RESTAMPED, and the alternative was MEASURED rather than argued**: `known_gaps` is not one of §5's eight scored clauses so this cannot change how the item scores, and restamping would stale `E03-005`'s cassettes and move all-items **`5/15 = 33.3%` → `5/14 = 35.7%`** by dropping a `PARTIAL` item out of the denominator — a figure improving for no improvement. **THE TWO ANNOTATORS' AGREEMENT IS NOT CORROBORATION**: cold also tags `redacted_value` alone, but explicitly declined the composed reading and named a **different** composed element (`DURING`, not `EVERY` ∘ `RELATIVE_TO_TRIGGER`). **A GUIDELINE ERROR IS CORRECTED, AND IT HAD PROPAGATED**: §8's `EVERY`+`DURING` row stated the grammar path (`EVERY`-only-with-warning) where the extraction path is `UNMAPPABLE_TEMPORAL` — the **fourth** tracked instance of a grammar-layer guarantee the extraction path bypasses, and the first cited by an annotator as a reason not to tag. **F17 IS UNMOVED, measured on a scratch copy: the kind-scoped band holds at `(17, 19)`** — `redacted_value` already excludes the item on both sides and membership is by ANY excluding tag — **but `G` moves `6/31 → 7/31`** (Wilson lower 9.19% → 11.40%) as the pair becomes `SUPERSET`. **CORRECTION TO THIS RULING'S OWN FIRST PRICING, made before it landed: F19 is NOT verdict-neutral.** The all-pairs `G` does stay `REDESIGN` either way — but the **conforming-scoped** `G` (§5.1, a second instrument with its own `n`) moves `4/26 → 5/26` and **crosses its `REDESIGN` anchor**, so v0.48's framing that restricting `G` to conforming pairs *"moves it off its own REDESIGN trigger"* is true of the published run and **false of the current set**. No headline figure moves and `G_swing` on conforming pairs stays `0` with the band the point `(15,15)` — the annotators still do not disagree about which conforming items are **scoreable** — but *"no verdict moves"* would have been wrong. **A new entry is opened rather than folded in, F20** (the `G` reproduction's population/tag pinning). **DONE** *(original entry follows, left as written)* **DOES `E03-01` ALSO OWE AN UNTAGGED `REPRESENTATIONAL` GAP, MASKED BY ITS REDACTION TAG?** Surfaced while ruling F18 and deliberately **not** folded into it. The item's own `annotator_notes` record that *"the temporal would fail even unredacted: the underlying obligation is recurring-with-lead-time, plausibly `EVERY` composed with `RELATIVE_TO_TRIGGER`, which IR v1 cannot represent (§7 composition gap)"*. If that reading holds, the item carries **two** gaps — a withheld value **and** a composition gap IR v1 has no form for — and only one is tagged, so `known_gaps` under-reports why the item cannot be scored. **Kept out of the F18 ruling on purpose**: it is a fact about ONE item, and ruling a KIND on a sample of one is the error §22.1 refused. **Exclusion-neutral today** — the item is already excluded on `redacted_value` alone, so adding a tag moves no published figure; what it moves is the ACCURACY of the tag record and, through it, any future per-tag or kind-scoped figure (see **F17**, which is exactly a kind-scoped band). **Not yet verified**: the claim is the original annotator's, recorded as *plausible*, and it needs checking against §7's composition rules and the real IR before any tag is added | yes (`E03-005`; the item's own notes) | v0.60 §8.10.1 (F18) ruling; §8.1, §7 |
| ~~**F9 (original entry, left as written)**~~ | whole set | **§8's tag vocabulary carries at least three different KINDS of thing under one flat set** — IR-representational gaps, corpus-text defects (`corpus_artifact_in_span`, which §8's own table says is *"not a v1 compiler gap"*), annotation-convention exceptions (`shared_subject_split`) and scoreability removals (`redacted_clause`) — and §9's `len(known_gaps) == 0` denominator treats all of them identically. Decide whether the vocabulary needs a `kind` axis before it gains more tags | mixed | v0.46 §8 tag-vocabulary review |
| **F10** | n/a — reporting layer | **RESOLVED v0.59 UNDER F9's `kind` AXIS — and NOT by finally assigning five directions.** For `REACHABILITY`, `CORPUS_DEFECT` and `ANNOTATION_CONVENTION`, **gold is faithful**: the annotation states exactly what the document says, so nothing departs from the contract and **there is no direction to assign**. `report.py` now records that as `None` — a **ruling** — and discloses those tags in G6 **by their KIND** instead. `redacted_value` (`WITHHELD_VALUE`) is the one tag whose direction is genuinely contested rather than inapplicable, and it is filed as **F18** rather than forced. **`UNCLASSIFIED` survives with its meaning CHANGED**: it now means *"this tag's KIND was never ruled on"*, is excluded from the denominator, and is named in the report — so the forcing function this row was created to protect is intact, aimed at the question that actually needs deciding. `direction_of()` returning `None` (ruled, no direction) and `UNCLASSIFIED` (a decision is owed) are **two different answers that must not collapse**, and a test pins that. **DONE** *(original entry follows, left as written)* **PARTIALLY EXECUTED v0.48, scoped deliberately.** `action_not_in_taxonomy` is now classified **INCOMPLETENESS** — added in this batch *because* F8 and F11 apply that tag, so shipping them alone would have widened the gap while claiming to close a taxonomy one. **The remaining five live-use tags stay `UNCLASSIFIED` and `report.py` now names each and says why** (`corpus_artifact_in_span`, `shared_subject_split`, `redacted_value`, `within_preposition`, `relative_trigger_preposition`): each turns on **F9**'s `kind`-axis question, and assigning a direction now would be the very masquerade the reviewer filed F10 separately to prevent. **STILL OPEN for those five** | no | v0.46; §9.1, `report.py` G6 |
| **F12** | whole set | **§3.6.1 tests the `action` SLOT VALUE only, not `action_accept_set`** — its v0.44 screen swept `action`, `obligor`, `obligee` and `obligor_accept_set`, and the action accept-set was never in it. The co-variance argument that makes §3.6.1 a *correction* runs through the accept-sets, since §5 clause 2 tests **membership**, not slot equality. **Measured at v0.48: exactly ONE instance across the 32, and it is the same item before and after F3** — `C04-04`'s old slot `self_compliant_use` restated its accept-set member `COMPLY` (via `compliant`) just as its new slot does (via `compliance`), so exposure was **1 → 1** and F3 inherited the hazard rather than creating it. **A first pass reported zero; that was a stemmer miss (`complyance` ≠ `compliance`), the third nominalisation miss by that screen in one session.** **RULED v0.58 — §3.6.1 DOES EXTEND, widening-only, at §3.6.2. Retroactive, and COST IS ZERO: 35 of 36 items already satisfy the extended set rule, no item restamped, no cassette staled, no member removed, no published figure moved (`3/9 = 33.3%` before and after, by a real run).** The extension is the coherent scope, because clause 2 tests membership and the co-variance argument that makes §3.6.1 a *correction* therefore runs through the accept-set. **Exposure is THREE items, not one — the row's "exactly ONE" was scope-correct but incomplete**: it filled the slot × accept-set-verb cell (`C04-04`, which reproduces exactly) and the member × accept-set-verb cell had never been measured — `C04-01`'s `royalty_payment` and `C14-01`'s `payment_deduction` both restate `PAY`. **A FOURTH nominalisation miss surfaced and is recorded rather than folded in: `C22-01`'s slot `notice` restates its own `action = NOTIFY`, inside the v0.44 screen's own scope, and `notify → notice` is SUPPLETIVE — a different family from the three `y`/`e`-boundary misses, which no stemmer reaches.** It is adjudicated explicitly at §3.6.2 and **clears under carve-out 1** (the span names the thing *"notice"* twice). **The cognate-object co-variance it exposes is ACCEPTED as irreducible, not designed around** — §3.6.1 bounds the defect, it does not eliminate it. **DONE** | mixed | v0.48 F3 ruling; §3.6.1 |
| **F11** | `C10-01` | **EXECUTED v0.48 — §8.8.2.** `defend` is ruled **NOT** defensibly mappable to `INDEMNIFY`, on corpus evidence: 33 sentences use it with no `indemnify`; `C03` disjoins *"failed to defend or indemnify"*; `C03` §(c) owes the defence *"whether or not … the allegations are meritorious"*; `C11` converts a failed defence duty into a payment duty. Branch 3 fires; `C10-01` restamped to three tags. `hold harmless`→`INDEMNIFY` untouched — **the two non-member verbs of one triplet land on opposite sides of the limb**, which is the first real exercise of §8.3's v0.47 non-mappability test. **DONE** | **NO — see the cassette correction below** | §8.3.2's re-check |
| **F13** | whole set (1 locked item today: `C17-02`) | **RESOLVED v0.52 — §8.9's treatment governs; §8.6 is amended at §8.6.1, RETROACTIVE, and `C17-02` is restamped to the `WITHIN` form.** Ruled on the *representable-vs-reachable* principle rather than by counting sections: `temporal: null` marks what the IR cannot REPRESENT (a bare vague qualifier, §15.2), never what the classifier cannot REACH. Two further sections were found siding against §8.6 beyond the two first filed — **§11 decision 1 (v0.8), on `_WITHIN_RE` itself**, and **§15.5 (v0.28)**, whose existing `C11-01` treatment is CONFIRMED rather than changed. §10 re-check logged: a screen validated on a known answer plus a loose sweep for any `within` in any locked span finds **exactly 2 hits**, of which one (`C11-01`) already conforms — **exposure is 1 item**. **Criterion 2 unmoved on both denominators (`3/9 = 33.3%`)**, measured: the model quotes the rejected preposition on 3/3 runs and no candidate survives compile. `K` unchanged at 14/32; the published clause profile moves `6_temporal` **2 → 3 of 23** (§3.6.1's dual-predicate disclosure). **Under the IN-FORCE predicate the effect is ZERO** — §5.1 A1 marks `C17-02` `NON_CONFORMING` (cold's `action` slot `OBTAIN` is off-taxonomy), so it sits outside both `A`'s numerator and denominator and **`A` holds at `7/27`**; the `14/32` movement is to the *legacy* pre-§5.1 published run, which `tests/evals/test_harness_annotator_agreement.py` still reproduces exactly via its `PRE_RESTAMP` map, **extended by this ruling rather than relaxed**. `C17-066`'s 3 cassettes go stale; **the re-record is DEFERRED to the freeze pass** — zero criterion-2 effect either way, so it rides along rather than earning its own live-spend session. **DONE.** *Original entry follows, left as written:* **§8.6 and §8.9 give OPPOSITE instructions for the same structural problem, and §3.7's general rule sides against §8.6.** Both gaps are *a preposition the production regex does not accept* — §8.6 is `_WITHIN_RE` wanting `of`, §8.9 is `_RELATIVE_RE` wanting `before`/`after` — yet §8.6 rules **`temporal: null`** while §8.9 rules **annotate the form + trigger verbatim**, and §3.7 says *"Known-gap forms (§8) are annotated **normally**. Do not avoid them."* §8.6 is the outlier against both. It also makes gold assert `temporal: null` where the text plainly carries a timing phrase, which §3.7 permits *"only when the obligation genuinely carries no timing phrase"*. **The inconsistency is in the GUIDELINE, not in the annotation** — measured, both annotators follow each section literally and consistently: `within_preposition` → `null` (gold `C17-02`; cold `C17-066`, `C11-094`) and `relative_trigger_preposition` → the form (gold `C13-03`, `C22-02`; cold ×5). §8.9 (v0.28) was written explicitly as §8.6's sibling (*"Why its own tag rather than §8.6's"*) and never reconciled it. **Exposure: §8.6's own measurement — the word after `within N <unit>` is `of` 40 vs `after` 34 / `from` 17 / `following` 8, so 59 pool-wide occurrences sit on the rejected side.** Decide which treatment governs; if §8.9's, §8.6's rule line and `C17-02` both move. **NOT a prerequisite for any escalation** — surfaced by the cold annotator, who flagged the tension in `C11-094` item 2's notes, resolved it per §8.6 as literally written, and applied that resolution to `C17-066` too for consistency | yes (`C17-066`, `C11-094` both cassette-covered) | 2026-09-05 escalation re-read; `holdout/C14_076_INVESTIGATION.md` §7.4 |
| **F14** | whole set (13 locked items carry an `ABSENT` slot today: **2 on the obligor slot** — `C04-03`, `C14-05` — and 11 on the obligee slot) | **THE PROMPT NEVER STATES THAT AN EMPTY ALIAS IS PERMITTED, AND §5 CLAUSE 3 IS MEASURING THAT OMISSION RATHER THAN EXTRACTION QUALITY.** §5 encodes "this party is absent" as an `UnresolvedParty` carrying an empty alias (`score.py`'s ABSENT branch requires `norm(pred.alias) == ""`), but `prompts/extraction/v3.yaml` states **no rule permitting an empty alias anywhere**. Its only signal is one worked example carrying `"obligee_alias": ""`, with **no obligor counterpart** — and the emission split follows exactly: across all 81 candidates in the 35 gold cassettes, `obligee_alias` is empty **40/81 (49.4%)** and `obligor_alias` is empty **0/81 (0.0%)**, Wilson₉₅ upper bound **4.53%**. §3.5 already called the empty-obligee behaviour *"undesigned behavior, not a chosen rule"*; the measurement shows the undesign is **one-sided**. **Not a capability gap — verified by execution:** a both-`ABSENT` candidate grounds (`_is_grounded_substring` returns `True` on an empty needle, by design), compiles to `MUST "" PAY "" …`, and parses to `UnresolvedParty(alias='')` on both slots, so the ABSENT branch is reachable and the 0/81 is **behavioural**. Decide whether the prompt gains an explicit empty-alias instruction and an obligor worked example. **Tier C — a `prompt_version` bump stales all 35 gold cassettes at once and `C17-021` run 3 is unobtainable (§6.1) — so it is bundled with the already-approved-and-never-run `v4` `condition_raws` probe rather than taken alone**; whether the wording moves the 0/81 is a fact about `openai/gpt-oss-120b`, settleable only live. **NOT a prerequisite for `C14-076`'s band-eligibility ruling, nor for candidate 2's field assignment**, which §3.5.3's rule text decides regardless of how this resolves  **RULED 2026-10-10 — THIS REMAINS A PROMPT ROW AND THE CAVEAT-EXCLUSION IS NOT ADOPTED, so `6/16 = 37.5%` is a DATED READING ONLY (§10.4). The measurement that matters cuts AGAINST this row's apparent value and is recorded against interest: FIXING F14 IS WORTH ZERO ON THE NUMERATOR.** It bites on **two** in-force items rather than one — `C04-03` as well as `C14-09` — and on **neither** can the fix move criterion 2, for two different upstream reasons established by the quarantine investigation: `C04-03` is `EXTRACTED_THEN_QUARANTINED` at IoU 0.988 on 3 of 3, and `C14-09` is `NOT_EXTRACTED` on 2 of 3. In both the candidate never becomes a prediction, so the party-slot convention this row describes is **never reached**. The row's own measurement (`obligor_alias` empty in **0 of 81** emitted candidates) is untouched and still correct; what is now measured is that repairing it buys no numerator on the current cassettes. **F14 and `v4` BUNDLE INTO ONE CANDIDATE AND ONE RE-RECORD** (F34), so the Tier C staling event is spent once rather than twice. **RULED 2026-12-07 — F14 = B: DRAFT `v5` WORDING, THEN PROBE. NEW DATED TEXT; NOTHING ABOVE IS REWRITTEN.** **(1) Ruling.** `v5` is a NEW prompt version, never an in-place edit; `v4.yaml` stays byte-unchanged and `registry.yaml` stays at `extraction: default: v3`; the candidate is `v4` plus the F14 change only. The F34 REFUTED verdict was measured on `v4` and does NOT transfer: the temporal targets (`C04-017`, `C17-006`) and the `C11-094` control get re-run on `v5` under the committed predicate. Pre-registration (exact wording, predicted effect on `C14-095` clause 3 on both party slots, a negative control where the obligor must stay populated, buckets, a cap equal to the structural ceiling, and a halt) is committed ONLY after the reviewer has read the wording; no second wording; no tuning after seeing `C14-095`. One segment shows achievability, not generality. NO calls until the reviewer confirms the sized budget. **(2) Finding — no bundled F14 + `v4` candidate exists as an artifact.** Verified against the files: `v4.yaml`'s `obligor_alias`/`obligee_alias` field descriptions (lines 130-135) are byte-identical to `v3.yaml`'s (lines 123-128), and line 199's `"obligee_alias": ""` is still the sole empty-alias worked example, with no `"obligor_alias": ""` anywhere in the file. The row's earlier phrase 'F14 and `v4` BUNDLE INTO ONE CANDIDATE' therefore described an intention, not an artifact. **(3) Measurement, re-derived from the cassettes by script on 2026-12-07.** Both-empty alias candidates: **0 of 105** (`v3` n=81, the 35 gold cassettes recorded on or before 2026-09-03; `v4` n=24, the 12 cassettes under `evals/probes/{conditions_v4,temporal_v4}/v4/`). The 81 reproduces the row's own figure (`obligee_alias` empty 40/81, `obligor_alias` empty 0/81). Empty-obligor in `v4`: **1/24**, `E02-010` run 2 (`Payment shall be by either check, ACH debit or wire transfer only to MedQuist.`). Scope limit: 1/24 sits inside `v3`'s own Wilson upper bound (<= 4.53%), so it is NOT evidence that `v4` changed anything — and the `v3` probe cassette `conditions_v4/v3/E02-010/run3.json` carries the same empty obligor on the same sentence (1 of 7 candidates), which is a `v3` occurrence the 0/81 did not cover because that cassette is outside the 35. Also measured and not folded in: `evals/cassettes/gold/` now holds 66 `v3` cassettes with 137 candidates (obligor empty 0/137, obligee empty 65/137, both-empty 0), so the 0/81 above is the original 35-cassette population, not the current directory. **(4) Correction — a flip stales 66 cassettes over 23 segments, about 132 calls at 2.00 calls per invocation, NOT 'all 35'.** Re-counted from `evals/cassettes/gold/`: 66 files, 23 segment directories, 132 recorded responses (mean 2.00 per file). The row's 'yes (all 35 stale on any bump)' and F34's '35' are dated figures from before the 2026-10-09 recording pass. **(5) F14's numerator value is still 0** (see the 2026-10-10 ruling above); B is bought for INSTRUMENT VALIDITY, not for criterion 2. **(6) Terminus:** `4838526` has no CI run of its own (`gh api ...?head_sha=` `total_count: 0`; `ci-brain.yml` does not fire on feature-branch pushes and the commit is `CLAUDE.md`-only); it is the terminus for run `39653989114`, which is `success` (`workflow_dispatch`, `headSha` `7504f5d6bcf9fc564febacf25d71e874800179f8`). No version bump: the guideline stays v0.68. **RECORDED 2026-12-08: `v5` PROBE OUTCOME, AND RULING N1. NEW DATED TEXT; NOTHING ABOVE IS REWRITTEN.** **(1) Outcome.** The `v5` probe ran once, live, 2026-12-07 19:57:45Z to 20:04:21Z UTC, against the pre-registration committed before any call (`f3fe775`) and its Amendment A (`d93eeaa`). **The `C03-192` negative control FAILS by the pre-registered predicate**: 3 of 12 candidates carry an empty `obligor_alias`, one per run on all 3 runs. **The probe halted there, at 9 of the 45 approved calls**, all on `C03-192`. **The F14 arm (`C14-095`) and the temporal arms (`C11-094`, `C17-006`, `C04-017`) were never reached (0 runs).** So there is NO statement about whether `v5` achieves F14 at `C14-095`, and the F34 REFUTED verdict stays measured on `v4` only. **(2) What was observed, stated as fact.** All 3 empties sit on one sentence: *Field Service and technical support, including emergency support (service affecting), will be available on call twenty-four (24) hours a day.* It is a fourth candidate, absent from the `v3` candidates for the same segment, with both aliases empty, and it aligns with no gold item. So the `v5` rule changed which sentences were extracted on this segment. Calls per run on it rose from 1, 1, 1 (`v3` cassettes) to 3, 3, 3, because that candidate's temporal drew both repair calls. Gold-aligned obligors stayed `Vendor` on 9 of 9; that is context, not a verdict. Whether the failing candidate is over-application or a defect was NOT ruled. **(3) Limits.** Three runs on one segment. `v3`-versus-`v5` is not like-for-like because `v5` carries `v4`'s leaked changelog (F42). So this is a cost signal, not a rate. **(4) Ruling N1 (reviewer, 2026-12-08).** The verdict stands as pre-registered. **`v5` is NOT validated and NOT adopted; `registry.yaml` stays at `extraction: default: v3`.** F14 stays an OPEN prompt row. No resume, no second wording, no new probe. **F14's numerator value is still 0.** No version bump: the guideline stays v0.68. Full record: `apps/brain/evals/probes/f14_v5/RESULTS.md`. | yes (all 35 stale on any bump) | 2026-09-05 §5 both-`ABSENT` investigation; `holdout/C14_076_INVESTIGATION.md` §8.2 |
| **F15** | whole set | **§5 EXCLUDES `missing_fields` FROM THE PREDICATE WHILE SCORING `underspecified`, WHICH §3.9 STATES *IS* `bool(missing_fields)`.** §5's own closing line reads *"`missing_fields` is **reported but excluded** from the predicate"*, and §3.9 states *"`typecheck.py` computes `underspecified = bool(missing_fields)`"* — so clause 8 scores the boolean of the field clause-by-clause scoring deliberately drops. **Measured, not argued: across the 24 locked items whose documents carry a committed §21 R3 registry, `underspecified` is predicted with ZERO mismatches by *NOT(obligor resolves AND obligee resolves AND temporal is null)*.** Clause 8 is a **function of clauses 3/4/6's inputs**, not an independent eighth check. **Sharpest on a partyless span, where it is not merely dependent but GUARANTEED:** grounding requires each alias to be a substring of the span, no substring of a partyless span can resolve, so `underspecified` is `True` whatever the model emits and clause 8 passes **for any prediction, including a wholly wrong one** — verified against the real `C14` registry. Reaches the **62 partyless agentless performance passives (3.1% of modal-bearing sentences)** measured over the 10 registry-backed documents, and weakly the 19 currently-`underspecified` locked items. **TWO CANDIDATE RESOLUTIONS, NEITHER DECIDED HERE: (i)** keep clause 8 scored and disclose the guarantee at the point of use, the way §9 already discloses the dual denominator — cheapest, changes no number, but leaves a clause that cannot fail on a whole structural class; **(ii)** move clause 8 to reported-not-scored alongside `missing_fields`, making §5 seven scored clauses — internally consistent, but it is a **retroactive change to what `FULLY_CORRECT` means** and would move criterion 2's numerator, so it cannot be taken casually and interacts with §9's in-force denominator. **A first draft of the measuring script tested `ABSENT`-ness instead of resolvability and reported 4 spurious mismatches (`C14-01`, `C14-02`, `C02-04`, `C06-01` — every one a named but unresolvable party under §3.9 trigger 1); the looser predicate was the defect, not the data**, and the correction is preserved in the script rather than only in this row (Standing Principle 7). **NOT a prerequisite for `C14-076`'s band-eligibility ruling** | mixed | 2026-09-05 §5 both-`ABSENT` investigation; `holdout/C14_076_INVESTIGATION.md` §8.4; §5, §3.9 |
| **F16** | **whole set — RESOLVED 2026-09-16** | **RESOLVED 2026-09-16, commit `94a2daa`, CI run [35087036051](https://github.com/Arrkkkk/obligo/actions/runs/35087036051) green (562 passed, 5 skipped, 0 failed) against headSha `94a2daa6400bf362c5cb167a784febe16fc73c6a`.** The fix taken is the **first** of the three candidate resolutions this row named and pre-selected none of: **a per-item, not per-run, `guideline_version` comparison.** `cassette.StaleCassette` now carries WHICH dimension(s) mismatched (`.dimensions`); `run_scoring.runs_for_item()` checks each locked item's OWN `guideline_version` stamp against its segment's cassette, so a segment shared by items stamped at different versions (§22.3's validity-transfer case, `C04-117`) correctly scores the matching item and correctly, LOUDLY excludes the mismatched sibling — disclosed by item id and reason (`report.py`'s new G8 section), never a crash. Every OTHER staleness dimension (segment_text, model_id, prompt_version) is checked exactly as before and is still fatal for the whole segment — **§22.1's staleness dimension itself is untouched, nothing is restamped, no cassette is weakened.** A second, previously-latent blocker of the identical shape was found getting the fix to actually complete — R5's self-check and the segment loop both assumed a committed §21 R1-R3 scoring registry for every locked item's document, which batch 3's never-spent documents don't have; `registry_backed_items()` applies the same never-spent-→-disclosed-unscoreable treatment there, not a new judgment call. **Confirmed by a real run, not merely by the fix compiling:** 17/32 locked items disclosed cassette-unscoreable — exactly the 3 already-named known-stale items (`C04-01`, `E01-01`, `C17-02`) plus batch 3's 14 items, no more, no fewer — 15 scored, and **in-force criterion 2 reproduces `3/9 = 33.3%` by a run for the first time since v0.48**, matching the hand-computed figure §9.2 already carried. Real tests added, including planted defects distinguishing a guideline-only `StaleCassette` from a structural one and an overlap-rejection invariant (an item cannot be both scored and disclosed-unscoreable). **No annotation rule changed, no item restamped, no guideline-version bump** — this is a harness/tooling fix, not an annotation decision, so it does not move the guideline's own version number. *Original entry follows, left as written:* **THE SCORER CANNOT RUN END TO END AGAINST THE COMMITTED GOLD SET AT ANY `guideline_version`. This is a broken invariant, not a design question — which is why it is ranked above the five open design entries rather than queued behind them.** `Cassette.verify()` tests `guideline_version` by exact string equality against **one run-level value** (`run_scoring.run()` passes a single `guideline_version` to every `available_runs()` call), and a stale cassette **propagates by design** — `available_runs`' own docstring: *"A stale cassette is not silently treated as a missing run -- it propagates, because replaying it would answer a question that was never asked."* **Verified by execution against the committed artifacts, not inferred:** cassettes stand at `v0.28 ×32` / `v0.48 ×3`, so at **`v0.28`** the run dies on `C04-117` (all 3 cassettes `StaleCassette`) and at **`v0.48`** it dies on **11 segments**; separately, all **10 batch-3 segments have no cassette at all**, which raises `"segment <id> has no usable cassette; cannot score it"`. **Cause, and it is on the record rather than mysterious: the v0.48 freeze-pass batch restamped `C04-02` and `E01-01` ALONE, which is exactly the move §22.1's own "what must NOT happen" list forbids** — *"conforming `C14-02` alone (it yields mixed stamps and the scorer will refuse to run)"*. §9.2 and the v0.49 changelog disclose the resulting mixed-stamp **population** and caveat the `3/9` figure accordingly; **neither states that the entry point itself no longer executes**, so the breakage has been carried as a caveat about a number rather than as a defect in the instrument. **Consequence, stated precisely: every criterion-2 figure since v0.48 has been produced by a scoped or per-segment path, not by `run_scoring.run()` over the committed set, and no session record says which.** That is a reproducibility gap on this phase's own headline acceptance figure. **It also blocks live measurement of both v0.52 rulings' stated costs** — §8.6.1's zero-effect claim and Decision 3's denominator arithmetic are each computed by hand here and cannot currently be confirmed by a run. **NOT a licence to weaken a staleness dimension**: §22.1 rejected exactly that and its reasoning is untouched. The candidate resolutions — a per-item rather than per-run `guideline_version` comparison; an explicit scoped-subset entry point that names which items it scored; or a full §10 conform that restores a single stamp — are a real choice and this row does not pre-select one. **Decide before executing the freeze pass, because the freeze pass is the thing that would otherwise hide it.** | yes (diagnosis is over the cassette directory) | 2026-09-05 F13 / decision-3 ruling session; §22.1, §9.2 |
| **F20** | the `G` instrument's real-data reproduction | **SHOULD A FUTURE §7 RUN SEAL `known_gaps` INTO ITS OWN ARTIFACT, SO OVERRIDE MAPS BECOME UNNECESSARY?** Surfaced while pricing F19's cost against `G` and deliberately **not** folded into it. `comparison.json` seals the population and K's per-clause fails but **NOT** `known_gaps` — `G` did not exist when it was written — so the only way to reproduce a published `G` is a hand-maintained `PRE_TAG` override map, which is a standing maintenance burden and a silent-failure surface of its own (a stale entry rewrites an item that never moved). **The immediate defect is CLOSED, not deferred**: the population is now derived from the sealed artifact, `PRE_TAG` holds the four drifted items' sealed tags (`C04-02`/F7, `C10-01`/F11, `E01-01`/F8, `E03-01`/F19), a genuine historical reproduction sits alongside the live-set one, and tests pin both that they disagree and that no `PRE_TAG` entry has gone inert. **What is open is only the forward design question.** Worth stating because it is the finding that motivated it: the published `G = 6/31` survived the first three drifts **by coincidence** — `C04-02` leaving `swing` and `C10-01` joining `superset` cancelled exactly — so live and sealed agreed on `G` while disagreeing on `G_swing` (1 vs 2) and the band ((16,17) vs (15,17)), and nothing could tell a reproduction from a coincidence. **Bears on F17**, which is a kind-scoped band over this same instrument | yes (measured at seal commit `628f67c`) | v0.61 §8.11 (F19) ruling; §7.1, F17 |
| **F21** | the `temporal_composition` tag; the direction axis generally | **IS `direction` A PROPERTY OF THE TAG OR OF THE ITEM? OPENED v0.63 BY §8.12's RULING, AND DELIBERATELY NOT ANSWERED THERE.** `temporal_composition`'s direction **varies by instance and within a single item**: dropping a NARROWING bound (`during the Term`, `until an alternate source is secured`) leaves the IR claiming MORE than the contract, dropping an ADDITIVE deadline (`thereafter by 31 December of each Calendar Year`) leaves it claiming LESS, and **`C04-08` drops one of each**. Every other direction-bearing tag has been uniform across its members, so the axis has never been asked this. **An OVERSTATING assignment was drafted and REJECTED** — attested 2 of 2 instances, matching `unless_unsupported`'s own carve-out ground, and forced in instance one where gold's narrowing bounds are exactly the unrepresentable ones — because winning on instance count is not describing the class, and a tag-level value would certify a direction that does not describe a specific item (§9.1 ground 2's own failure). **Candidate resolutions, none pre-selected:** (a) keep direction per-tag and accept that a mixed tag simply cannot carry one, leaving `DIRECTION_DEFERRED` permanent for such tags; (b) make direction a per-ITEM field on `known_gaps`, which is a schema change reaching every item and every consumer of G6; (c) split the tag by polarity (`temporal_composition_narrowing` / `_additive`), which is cheap in the vocabulary and pushes the judgment onto the annotator per element — and would have to say what `C04-08`, which is both, carries. **COST TODAY IS ZERO and that is why deferring is available**: §9.1's denominator reads KIND, and `REPRESENTATIONAL` excludes on its own. **OPEN** | not cassette-backed (no item restamped) | v0.63 §8.12 |
| **F22** | `C10-02`, `C14-04`, `E08-04` (logged); the whole 8-item `action_not_in_taxonomy` class | **RULED v0.64 (§8.8.5) — §8.8's SUB-CHOICE IS CONFIRMED AND ITS *"pending confirmation"* FLAG IS DISCHARGED.** The §8.8-vs-§14.3 tension is a **routing error at §14.1**, not a clash of live rules: §14.3's precondition is *sentence* ambiguity, a genuine gap is *encoding* uncertainty (§14.1's `UNCERTAIN` → §14.4), and all three logged items in fact took §14.4 (`adjudicated_by: reviewer`). Independent second ground: §14.3's remedy presupposes each reading is REPRESENTABLE, so widening here would encode indecision among known-wrong answers — §14.2's prohibition at clause 2. **The narrow fix is REJECTED on a measurement**: across 4 of 4 items that recorded a runner-up it admits NOTHING (the runner-up is a competitor to the nearest verb, not a synonym of it; `E03-03`'s genuine synonyms are all off-taxonomy), and it has no mechanical test — §8.3.2's own objection. **The empty-set alternative is RE-PRICED with v0.59's kind-scoping and still rejected**, on the narrower ground that both figures are recoverable from the committed data either way. **Class is EIGHT items (16.7% of 48), not three** — inside §8.8's sampled 23% CI, which is NOT restated. **`E08-04`'s provisional disposition is DISCHARGED, not changed**: no field moves, no restamp (v0.54 precedent). **Added: a G9 report disclosure** naming clause 2 on these items a forced-choice agreement check rather than an action-identification measurement. **No published figure moves, and a widening could not have moved one either** — four independent grounds, each verified by execution. **CLOSED** | not cassette-backed (no item restamped; all 8 are cassette-unscoreable today) | v0.64 §8.8.5 |
| **F23** | the `calendar days` / unit-modifier gap in `_WITHIN_RE`; `E02-02` today | **IS THE UNIT-MODIFIER GAP ITS OWN TAG, OR NOTHING AT ALL? OPENED v0.65 BY §8.13's RULING AND DELIBERATELY NOT ANSWERED THERE.** `_UNIT_ALTERNATION` has no entry for `calendar days`, so it is a THIRD `_WITHIN_RE` reachability defect, mechanistically distinct from the numeral and the preposition (a different sub-pattern, and a trivially different fix — a one-word alternation widening against genuine numeral parsing). **It is not minted, on a measurement: 8 instances across 6 documents (`calendar days` ×7, `continuous months` ×1) and ZERO occur WITHOUT the numeral gap** — there is no `unit` or `unit+preposition` cell in the 179-deadline decomposition at all, so a separate tag could never fire alone and repairing the unit alternation alone would fix ZERO phrases in this corpus. §22.1's discipline applies: a kind is not ruled on a sample of one. **FORCING FUNCTION: a second independent instance, or — far more informative — an instance where the unit gap occurs WITHOUT the numeral gap.** **A SEPARATE, REPORTED-NOT-FIXED DEFECT TRAVELS WITH THIS ROW: `corpus.py`'s `classify_within()` silently buckets all 8 unit instances as parenthetical**, so the published `within_parenthetical` statistic is inflated by 8/159 (5.0%) and §11's still-open `_WITHIN_RE` widening decision is made against that number — §8.6's own objection to folding differently-caused classes together, arriving from the other side. A test pins that no unit tag exists in either vocabulary, so minting one later is a visible decision. **Cost today is ZERO**: `E02-02` files `within_parenthetical` under §8.6's two-gaps-one-tag practice either way, and it is cassette-unscoreable regardless. **OPEN** | not cassette-backed (`E02-006` has no cassette) | v0.65 §8.13 |
| **F24** | `E03-046`'s excluded clause C2 (the ruling itself); §2's cross-reference row and its own v0.28 verbatim-quotation carve-in | **DOES THE CONDITION-TRUTH-VALUE DISCRIMINATOR BECOME A §2 AMENDMENT, OR STAY CASE-LAW? OPENED 2026-09-24 BY `E03-046`'s EXCLUSION AND DELIBERATELY NOT ANSWERED THERE.** **The discriminator is APPLIED AND SETTLED for `E03-046` itself — that half is closed, not queued.** Reviewer-ruled: *does the out-of-corpus reference define a term the condition's **TRUTH VALUE** depends on, or does it merely supply **PROCEDURAL MECHANICS** once the condition is already known to hold?* — truth value → exclude; mechanics only → the verbatim carve-in governs and the item is annotated. **This REFINES `C11-079`'s *"operative content lives outside"* test rather than applying it**: "operative content" is satisfied by almost any substantive reference, including purely procedural ones, so it cannot separate `C11-079` from `C03-01` item 4 without a further judgment it does not supply — which is exactly why those two precedents have sat side by side as *"operative content"* versus *"scope detail"* with **no stated axis between them**. `C11-079` passes the sharper test too, so nothing is overturned. **APPLIED ON A MEASUREMENT, not an assertion: `"cure"`/`"uncured"` occurs EXACTLY ONCE in all 54,541 characters of `E03` — in the excluded sentence itself — and `"Section 13.2.1"` likewise occurs exactly once, inside the reference**, so the condition's entire content sits in an agreement absent from this corpus. **THE CONTRAST PAIR IS A LOCKED ITEM, which is what makes the axis real rather than invented for one segment: `C13-03`** — same construction, same `MAY`, same `TERMINATE`, same `object_class: agreement` — **is annotated**, because its gating event (*"becomes insolvent"*, *"bankruptcy or insolvency proceedings are instituted"*) is fully stated and externally evaluable in-span. **WHAT IS OPEN IS ONLY WHETHER THIS BECOMES A FORMAL §2 AMENDMENT.** It is currently **forward guidance inside the exclusion's own log entry**, on `C14-139`'s established precedent for a well-reasoned ruling with a single instance (§14.4: *repeated* uncertainty is a missing rule; one instance is a logged ruling). **FORCING FUNCTION: PARTIALLY MET 2026-10-04 by `C04-10` — a keeping-side instance, but a CLOSE CALL, so the axis is NOT settled on two clean points.** `C04-144` sentence A's gate quotes *"breach of Miltenyi's warranties **in Section 11.2**"* inside a verbatim `conditions` entry and was ruled KEEP: the sentence states the triggering circumstance in full (*"due to an actual or alleged infringement of a Third Party's Intellectual Property Rights due to Miltenyi's manufacture or sale, or Bellicum's import, export or use"*), so a monitor can evaluate it without leaving the span, and §11.2 **identifies which warranties** rather than supplying the circumstance. **THE COUNTER-READING IS RECORDED RATHER THAN DISMISSED**: *"breach of … warranties"* is strictly a **legal conclusion** that does depend on §11.2's text, and this item sits closer to the line than the cleaner keeping-side reference, **`C03-01` item 4**'s *"as set forth in the terms of the Maintenance Addendum"* (reviewer-confirmed as scope detail only, with no legal-conclusion term in it). **STILL WANTED: a CLEAN keeping-side instance**, so the axis rests on two uncontested points rather than one plus a close call. **Costs nothing to leave open and moves no published figure either way** — an exclusion adds no item, stales no cassette, and touches no scored clause. | no — the segment is excluded whole, so nothing was ever recorded | `evals/goldens/batch05/exclusions.json`, entry `E03-046`, observation `E03-046#condition-truth-value-vs-procedural-mechanics` |
| **F25** | the EVENT-BOUNDED INTERVAL temporal class; `C10-03` today  **COST NOTE ADDED 2026-10-07, AND IT IS NOW DOUBLED: TWO locked items sit in §9.1's in-force denominator carrying an UNTAGGED, UNREPRESENTABLE `DURING`-family temporal — `C10-03` and `C04-15`.** **UPDATED 2026-10-08 — THE COUNT IS NOW THREE: `C17-03` joins them** (`C17-006`, *"During the applicable Term of any Service"*, `_classify_temporal()` → `None`, unrepresentable on slot arity, `known_gaps` empty so it enters the denominator). **`C17-03` is also the first of the three seated there by TWO untagged structural gaps at once** — this one and §10.1 F28's disjunctive-obligation gap — which is worth stating because it means a single item can accumulate denominator-seated unrepresentability from independent rows, and neither row's own count captures that. **The sub-class caveat above applies unchanged and is NOT weakened by the third instance: `C17-03`'s temporal is a DEFINED-TERM PERIOD like `C04-15`'s, governed by §8's separate `during the Term` row, NOT this row's event-bounded class — so this row's forcing function remains undischarged at three items.** All three are still latent, none of the three segments being cassette-backed. Both have `known_gaps` EMPTY, so nothing excludes either from the headline denominator, and both carry a temporal v1 provably cannot represent; measured from the real `Report` rather than inferred, `C04-15`'s arrival moves the legacy denominator `25 → 26` and the kind-scoped one `31 → 32`, **both `+1` and both `C04-15` alone** (its sibling `C04-14` carries `compound_action`, a `REPRESENTATIONAL` tag, and is excluded from both). **BOTH REMAIN LATENT: neither `C10-025` nor `C04-017` has a cassette**, so no published figure moves today — in-force criterion 2 holds at `5/10 = 50.0%`. **THE TWO ARE NOT THE SAME SUB-CLASS, AND CONFLATING THEM WOULD UNDO THE v0.68 RULING THAT SEPARATED THEM — stated here because the cost is shared and the class is not.** `C10-03` is **this row's own** event-bounded case (*"during the pendency of such challenge"*). `C04-15`'s is *"during the Term of this Agreement"*, a **defined-term period** governed by §8's own separate `during the Term` row, and `C04-14`'s `annotator_notes` record in full why it was **deliberately NOT filed as F25 instance two**: the mechanism differs on the axis this row rests on. **SO THIS ROW'S FORCING FUNCTION IS NOT DISCHARGED BY `C04-15`** — it asks for *"a second independent instance, most informatively one in a CASSETTE-BACKED segment"* of the **event-bounded** class, and `C04-15` is neither event-bounded nor cassette-backed. What `C04-15` does establish is that **the COST this row prices is attested across TWO sub-classes rather than two instances of one**, which makes the cost argument stronger and the class argument no broader. **A SECOND, SHARPER FINDING FALLS OUT OF THE v0.68 EXECUTION AND IS FLAGGED FOR WHOEVER RULES THIS ROW: this row's stated mechanism is itself overstated.** It says an event-bounded interval *"has no slot in it at any surface form"* — but `obligation.lark` reads `datetime_ref: DATE | ALIAS`, and `DURING "the Effective Date".."the expiry of the Term"` **PARSES**, yielding `UnresolvedDate` on both bounds. So *"the pendency of such challenge"* would fill an `UnresolvedDate` slot perfectly well, and the real obstacle for **both** sub-classes is **slot ARITY** (one named interval against a mandatory two-slot `interval` production) rather than slot TYPE. Verified by execution with a known-answer gate; a single-slot `DURING "X"` is rejected, and `DURING "X".."X"` parses but asserts start = end and is refused as §9.1 ground 2's knowing unfaithfulness. **NOT acted on here** — this row's classification and its 16-sentence population are a dated record, and re-ruling them is this row's own work.| **IS AN EVENT-BOUNDED INTERVAL ITS OWN TAG? OPENED 2026-09-24 BY `C10-025`'s ANNOTATION AND DELIBERATELY NOT ANSWERED THERE.** *"during the pendency of such challenge"* has **no v1 temporal form at all** — established by reading `ast.py` rather than the regex: **`DuringTemporal` is `{start: DateRef, end: DateRef}`, a DATE PAIR**, and an interval bounded by the pendency of an event has no slot in it at any surface form. Confirmed by execution through the production `_classify_temporal()` (gated on a known accept and a known reject first): `None`. **REPRESENTATIONAL, not REACHABILITY**, on §8.6.1's test — this is not a surface pattern rejecting input the IR could hold, which is what `within_parenthetical`/`within_preposition` are — so `temporal: null` is the null §8.6.1 licenses. **DISTINCT FROM BOTH EXISTING TEMPORAL TAGS, checked against each rather than assumed novel: NOT `temporal_composition`** (§8.12 — a SLOT gap, several elements against one field; here there is exactly **one** element, so it is a FORM gap) **and NOT `lead_time_unrepresentable`** (§8.11 — a duration paired with a direction; here there is **neither**). §8.11 is its nearest sibling, both being single-form expressiveness failures. **NOT MINTED, on §22.1's discipline and F23's direct precedent** — a kind is not ruled on a sample of one — **and deliberately NOT measured pool-wide either**, since a corpus sweep is §10 investigation work that belongs in its own session rather than bundled into an item's drafting. **THE COST RUNS THE OPPOSITE WAY TO MOST UNTAGGED GAPS AND IS PRICED HERE SO IT IS NOT RE-ARGUED: with `known_gaps` EMPTY, `C10-03` ENTERS §9.1's in-force criterion-2 denominator** — an untagged item is a scoreable item — **while carrying a temporal v1 provably cannot represent**, so it is likely a guaranteed failure in the headline denominator (an extractor quoting the phrase into `temporal_raw` gets `UNMAPPABLE_TEMPORAL` and the whole candidate is rejected — §15.3's LOUD side). Latent only because `C10-025` has no cassette. **FORCING FUNCTION: a second independent instance — most informatively one in a CASSETTE-BACKED segment**, which would convert that cost from latent to measured. **SIZED POOL-WIDE 2026-10-06 (§10.3.4), STILL NOT MINTED: 16 sentences / 16 segments / 11 documents** — 0.5% of the 3,066 modal-bearing pool sentences — overwhelmingly force-majeure and state-suspension language (`for so long as` ×6, `for the duration of` ×5, `during the pendency of` ×2), so it is an ordinary corpus construction rather than a `C10` peculiarity. One hand override is published rather than patched away (**1/17 = 5.9%**): `C14-133`'s *"for the duration of the Warranty Period"* bounds the interval by a **defined period**, which a resolved date pair could hold, so it is §8.12's `during the Term` family. **A METHOD FINDING THAT CONSTRAINS THIS ROW'S EVENTUAL KIND RULING: `_DURING_RE` accepts ONLY `during <ISO>..<ISO>`, so no natural-language `during` matches it — event-bounded and date-bounded alike** (verified by execution). So `_classify_temporal() is None` **cannot** discriminate this row's representational gap from a reachability one, and an event-bounded `during` in fact trips **both** at once; this row's `REPRESENTATIONAL` classification stands because it rests on the AST's date-pair shape rather than on the classifier's output, and that is now the only ground available for it. **An ADJACENT class is reported separately and NOT folded in — `until <terminus>`, 73 segments (4.7%), which is ALREADY RULED by §8.9 as `RELATIVE_TO_TRIGGER(before, X)` and is a REACHABILITY sibling of §8.6/§8.9/§8.13 rather than of this row.** §10.3.4 records that this pass's own first draft mis-filed it as an end-only `DuringTemporal` gap and a sibling of this row, and why that is wrong; what survives as open is narrower and is **F33** (does §8.9's `before` reading stay faithful for a *continuing* duty?). The forcing function above is **unchanged and still unmet**: a pool size is not a cassette-backed instance. **OPEN**  **RULED 2026-10-10 — NARROW, NO TAG MINTED, and the row's own cost note is now MEASURED rather than priced: with the batches 5-6 cassettes in place, `C04-15` and `C17-03` are BOTH cassette-backed and BOTH score `MISSED` on 3 of 3 with an EMPTY failed-clause list, so this row's latent cost is realised.** Broadening to the slot-arity reading would move **2 in-force items** and read `6/16 = 37.5%` (§10.4); staying narrow moves **0**, because this row's own instance `C10-03` remains unscoreable for want of a `C10` registry. **Narrow is the ruling, so this row's forcing function is UNCHANGED and still unmet** — a cassette-backed EVENT-BOUNDED instance. **The DEFINED-TERM `DURING` class is queued SEPARATELY for ZERO-SPEND pool sizing at the freeze pass**, which keeps the two sub-classes apart exactly as this row has insisted since v0.68 rather than merging them to make one number. **What the 2026-10-10 quarantine investigation adds is the mechanism, verified by execution through the production classifier with a two-sided known-answer gate: `'During the Term of this Agreement'`, `'During the applicable Term of any Service'` and — after TWO repair calls narrowed it — `'During the applicable Term'` ALL return `None`, while `'during 2026-01-01..2026-12-31'` classifies.** So narrowing is not a path, and the repair loop spending its budget on one (`C17-03` run 3, `attempts=2`, `repair_calls=[1, 2]`) is the same unsatisfiable-instruction shape already tracked for the `within` class, now attested for `DURING`. **CROSS-REFERENCE 2026-12-22 (pointer only; no ruling):** the untagged-quarantine finding for `C02-06`, `C04-18`, `C14-04`, `C14-10` and `C14-11`, two of them in force, is recorded at the end of row F41 and in `docs/TECH_DEBT.md` (2026-12-22). This row's named items are unchanged. | no — `C10-025` has no cassette | `evals/goldens/batch05/segments/C10-025.json`, observation `C10-025#event-bounded-interval`; `evals/goldens/batch05/items/C10-03.json` |
| **F26** | `E03-04`/`E03-05` (the ruling itself); §2's agreement-to-agree treatment; `C05-043`/`C04-101` against `C04-02` | **DOES THE AGREEMENT-TO-AGREE DISCRIMINATOR BECOME A §2 AMENDMENT, OR STAY CASE-LAW? OPENED 2026-09-25 BY `E03-022`'s ANNOTATION AND DELIBERATELY NOT ANSWERED THERE.** **The discriminator is APPLIED AND SETTLED for `E03-022` — that half is closed, not queued.** Two committed precedents pointed OPPOSITE WAYS and had **never been distinguished from each other**: `C05-043` + `C04-101` EXCLUDED as agreements-to-agree (*"its content is not readable at segment scope until a separate agreement exists"*, ratified at B4), against **locked item `C04-02`**, an agreement-to-agree with an equally undetermined outcome, ANNOTATED with `action: NEGOTIATE`. Reviewer-ruled: **is the duty ITSELF the act of reaching agreement** (annotatable — `action`, `obligor` and `object_class` are all fully readable from the span even though the eventual agreement's CONTENT is not), **or is some OTHER, SEPARATE duty conditioned on a future agreement existing** (excluded — the qualifier sits on top of a different obligation and makes THAT obligation's own content unreadable, which is `C05-043`'s *"as mutually agreed by the parties"* shape)? **It is sharper than *"is the duty's content readable"*, because BOTH sides have indeterminate outcomes** — which is precisely why the two precedents had coexisted unreconciled. **WHAT IS OPEN IS ONLY WHETHER THIS BECOMES A FORMAL §2 AMENDMENT**; it is currently forward guidance in `E03-04`/`E03-05`'s notes, on `C14-139`'s precedent for a ruling with a single instance. **FORCING FUNCTION: a second instance, most informatively one on the EXCLUDING side**, which would give the axis both cells — the identical shape F24 carries. **THIS IS THE SECOND PREVIOUSLY-UNDRAWN DISTINCTION BETWEEN TWO COMMITTED PRECEDENTS FOUND IN ONE BATCH** (F24 is the first, `C11-079` against `C03-01` item 4), and that pattern is itself worth noticing: both were pairs cited for years as *"operative content"* versus *"scope detail"*, or as exclude-versus-annotate, **with no stated axis between them**. A third occurrence should prompt asking whether §2's exclusion rows generally need their discriminating axes written down rather than inferred per item. | no — `E03-022` has no cassette | `evals/goldens/batch05/items/E03-04.json` and `E03-05.json` (`annotator_notes`); `evals/goldens/batch05/segments/E03-022.json` |
| **F27** | `corpus.split_sentences()`, and therefore every §2.7 per-sentence disposition; `C04-144` today | **`split_sentences()` OVER-SPLITS, AND THE POOL IT FEEDS IS THE KNOWN-ANSWER GATE EVERY SCREEN IN THIS REPOSITORY DEPENDS ON. FOUND 2026-09-26 WHILE DISPOSITIONING `C04-144`; MEASURED, NOT FIXED.** A `[...***...]` confidential-treatment redaction ends in `.` followed by `]`, which the splitter reads as a sentence boundary — so a sentence containing one is returned as two fragments. **MEASURED under a two-sided gate** (known positive `C04-144` → 2 fragments; 3 redaction-bearing segments → 0, proving the detector discriminates rather than firing on any redaction): **32 of the 35 redaction-bearing pool segments split this way — 91.4%, ALL in `C04`.** `C04-144` itself reports 5 fragments where the truth is **3**. **THE DEFECT HAS AT LEAST TWO INDEPENDENT CAUSES, which is why a redaction-scoped fix would be incomplete: `C04-072` ALSO yields a fragment ending `"i.e."`** — an abbreviation break with nothing to do with redaction, found incidentally in the same run. **NO LOCKED ARTIFACT IS WRONG, verified rather than assumed.** Exactly one locked segment is affected — `C04-072`, backing `C04-08` — and the splitter yields **8** fragments there while its committed §2.7 disposition records **`sentences_total: 5`**: the batch-4 annotator silently ignored the over-split. **All seven segments dispositioned in batch 5** (`E02-006`, `E03-037`, `E03-046`, `C04-174`, `C10-025`, `E03-022`, `E01-004`) were checked individually and carry **zero** redaction splits and **zero** abbreviations. So this is a TOOLING hazard, not a data defect. **THE REASON `corpus.py` IS NOT TOUCHED, and it is not caution for its own sake:** `enumerate_pool()` feeds `build_pool()`, whose **1,547-segment count is the known-answer gate** that `§8.8.4`'s `responsible_for_rule.py`, `§8.12`'s `temporal_composition/screen.py`, `§8.13`'s `within_parenthetical/screen.py`, `band_risk/`'s scripts and every corpus measurement in §8 assert before reading any count off themselves. **Changing the splitter moves that number, silently invalidating every published corpus figure at once** — including the 179-deadline decomposition, the 121-sentence `responsible for` census and the 1,547 gate itself. A fix therefore needs its own dedicated session with a **full re-verification of every existing screen**, and must never be bundled into an annotation pass. **A STANDING PRINCIPLE 7 CASE AGAINST THE ANNOTATOR'S OWN METHOD, recorded because that is the reusable half:** this session gated the splitter against locked `E02-006` and reported "GATE PASSED" seven times — but `E02-006` contains no redaction and no abbreviation, so **the gate exercised surface form and could never reach the failure mode**. Principle 6's complaint about generators that vary only surface form, arrived at through a *gate* instead. **FORCING FUNCTION: a segment where the over-split would actually change a §2.7 clause count or a §2 band decision** — `C04-072` did not, because its annotator overrode the tool by hand. **THE BLAST RADIUS IS WIDER THAN THIS ROW RECORDED, MEASURED 2026-10-06 AT §10.3.4: THIS DEFECT SILENTLY SUPPRESSES ANOTHER QUEUE ROW'S OWN FOUNDING INSTANCE FROM A POOL SWEEP.** `split_sentences()` breaks `C04-144` at its `[...***...]` redaction and the two halves land on opposite sides of a modal-sentence filter: the fragment carrying `shall at its option` has **no disjunction**, and the fragment carrying *"either … negotiate … or modify"* has **NO MODAL** and is therefore discarded before any detector sees it — so **F28's class is invisible at its own instance** to any modal-sentence-scoped measurement, and systematically so in `C04`, the largest hard-stratum document and the one where this row already measured 32 of 35 redaction-bearing segments splitting. **Every sentence-scoped corpus figure this project publishes over `C04` is a lower bound for that reason.** Gated in BOTH directions in `holdout/consolidation/class_sizes.py` (`C04-144` must be absent at sentence granularity and present at segment granularity), so a future fix to this row forces §10.3.4 to be re-read rather than silently changing a number. **This does NOT discharge the forcing function above**, which asks for a §2.7 clause count or §2 band decision to move — a different consequence from a measurement being suppressed. **OPEN** | no — `C04-144` has no cassette | `evals/goldens/batch05/segments/C04-144.json` (observation, when that segment is dispositioned); measured by `holdout/` screen re-run 2026-09-26 |
| **F28** | the DISJUNCTIVE-OBLIGATION class; `C04-144` sentence A today | **IS A DISJUNCTIVE OBLIGATION ITS OWN TAG? OPENED 2026-09-26 BY `C04-144`'s ANNOTATION AND DELIBERATELY NOT ANSWERED THERE.** *"Miltenyi shall at its option use `[...***...]` **to either** promptly and diligently **negotiate a license** … **or modify** the relevant Miltenyi Product(s)"* is **one duty with two alternative performances and the obligor choosing between them**. **`ast.Obligation` has ONE `action` field and no alternation**, so whichever limb is annotated, the IR asserts a duty the contract does not impose — Miltenyi is obliged neither to negotiate nor to modify, only to do one of them. Direction **`OVERSTATING`** on §8.10.1's test, the same shape as `exception_unsupported`: dropping the alternative narrows the obligor's lawful options exactly as dropping a carve-out does. **CHECKED AGAINST EACH EXISTING RULE AND COVERED BY NONE: not §8.3** (its one-item branch is for verbs that are *aspects of one indivisible performance*; these are alternatives, and its two-item branch is for verbs **both** owed); **not §4.3** (which splits on **independent breachability** — failing to negotiate is not a breach if you modified instead, so splitting would assert two duties where the contract imposes one); **not §8.8** (nothing is missing from `ACTIONS` *because of the disjunction* — the gap is structural). **NOT MINTED, on §22.1's discipline and F23/F25's precedent** — a kind is not ruled on a sample of one — and **deliberately NOT measured pool-wide**, which is §10 work for its own session. **F28 IS DELIBERATELY SEPARATE FROM F25 AND MUST NOT BE FOLDED INTO IT.** Both are structural gaps carried untagged, and both sit on `C04`/`C10` segments, which makes conflation easy — but F25 is an **event-bounded interval**, a *temporal-form* gap in `DuringTemporal`'s `{start: DateRef, end: DateRef}` shape, while this is an *action-slot* gap in `Obligation.action`. **Different field, different mechanism, different fix**; a future pool-wide measurement session must size them separately or it will report one number for two populations. **THE COST, and it runs the same way as F25's: with `known_gaps` untagged the item ENTERS §9.1's in-force denominator** carrying a structure v1 cannot represent. **FORCING FUNCTION: PARTIALLY MET 2026-10-05 BY `C04-12` — A SECOND INSTANCE ARRIVED, BUT NOT THE ONE THIS ROW ASKED FOR, AND IT RAISED A THIRD STATE THE ROW DID NOT ANTICIPATE.** `C04-033`'s main right is disjunctive — *"Bellicum shall have the right to **transfer** Miltenyi Product(s) …, **or to request** from Miltenyi … that Miltenyi **Deliver** any Miltenyi Product(s)"* — and **NEITHER LIMB CARRIES A PRIMACY SIGNAL AT ALL**: no performance adverb attaches to either, verified by execution rather than by eye. So `C04-10`'s textual-primacy test, which decided that item on *"promptly and diligently"* attaching to one limb, **has no input here**, and **no signal was invented** — the absence is the finding. **RULED INSTEAD, ON A STRUCTURAL GROUND: annotate the limb whose PERFORMANCE IS THE OBLIGOR'S OWN.** Limb 1 is Bellicum transferring, so obligor and performance align; limb 2's substantive performance is **Miltenyi's**, with Bellicum's own act being only *requesting*, so annotating it would seat a requester in the obligor slot against another party's act — which a single `obligor`/`action` pair misdescribes. That is a fact about the IR's own fields rather than a reading of the text's emphasis, which is **why it survives the absence of a signal** and why it is a genuine second rule rather than a fallback. **STATED AGAINST INTEREST, as `C04-10`'s own disclosure requires: the principle HAPPENS to select the limb whose verb is a taxonomy member** (`TRANSFER` is in `ACTIONS`; `request` is in §8.8's own named genuine-gap list), **and that alignment is COINCIDENTAL, not the reasoning** — had limb 2 been the obligor's-own-performance limb, this principle would have selected it and the item would have carried `action_not_in_taxonomy`. **STILL WANTED, so the row stays open: the case this forcing function originally asked for — one where the TEXTUALLY PRIMARY limb is the OFF-TAXONOMY one**, which is the only configuration that tests whether `C04-10`'s primacy test is real or merely convenient. **THIRD INSTANCE ADDED 2026-10-08, OPENED BY `C17-006`, AND IT STILL IS NOT THE WANTED CASE — the forcing-function wording above is CHECKED AND LEFT UNCHANGED.** `C17-006` is *"**Company shall provide, OR shall cause** its Affiliates or, subject to Section 2.2, third parties **to provide**, to RGHI …, the services described on Exhibit B"* — one duty, two alternative modes, the obligor choosing, which is this row's class exactly. **It does NOT discharge the wanted case: BOTH limbs are on-taxonomy**, verified against `ACTIONS` rather than assumed — limb 1 `provide` → `PROVIDE`, limb 2's own act `cause` → `ENSURE`/`PROCURE` — so the off-taxonomy-primary configuration does not arise and the row stays open. **AND IT IS THE SECOND CONSECUTIVE INSTANCE WITH NO PRIMACY SIGNAL**: no performance adverb attaches to either limb, so `C04-10`'s textual-primacy test again has no input, and `C04-12`'s **structural** rule decided it — limb 1 is annotated because its performance is the **obligor's own**, limb 2's substantive performance belonging to the Affiliates or third parties with Company's own act being only *causing*. **SO 2 OF 3 INSTANCES GIVE THE PRIMACY TEST NO INPUT AT ALL, which is evidence worth having on this row: it does NOT falsify that test — `C04-10`'s own signal was real — but the structural rule is doing most of the work in practice, and a row whose first rule has been inapplicable twice running should say so.** **COST: `C17-03` carries `known_gaps` EMPTY and therefore ENTERS §9.1's in-force denominator** while the IR asserts a duty to `PROVIDE` where the contract permits discharge by causing another to provide — this row's own `OVERSTATING` direction, now attested on a **second** denominator-seated item. Latent: `C17-006` has no cassette. **This item also carries the F25-shaped untagged temporal, so it is the first item seated in that denominator by TWO untagged structural gaps at once** — recorded at F25's cost note as well, and deliberately not folded into either row. Two instances now exist and **neither** is that case: `C04-10` had a signal pointing at the taxonomy-member limb, `C04-12` had no signal at all. **SIZED POOL-WIDE 2026-10-06 (§10.3.4), STILL NOT MINTED: 5 segments across 4 documents — `C03-140`, `C04-033`, `C04-144`, `C05-059`, `E03-018`.** The smallest of the three classes sized in that pass, and the one whose measurement was nearly wrong twice. **(i) THE SENTENCE-SCOPED FIGURE IS 4 AND MISSES `C04-144`, THIS ROW'S OWN FOUNDING INSTANCE** — F27's splitter defect, recorded in full in that row and gated two-sided; segment granularity is therefore the load-bearing unit here and every sentence-scoped figure is a lower bound. **(ii) THE DETECTOR NEEDED A THIRD ANCHOR BECAUSE THE FIRST TWO MISS `C04-033`** — *"the right to transfer …, or to request"* carries neither `either` nor `at its option`, and a first draft's single uniform pattern **failed the known-answer gate** because a `… or to \w+` anchor consumes the very `or` the limb split needs. **6 of 11 flags are hand overrides, each published with its reason** (§8.8.4's discipline): an alternation inside the **object** noun phrase (`C02-048`), inside an indemnity **trigger** (`C04-057`), inside a **condition** (`C17-044`), an `and/or` **compound action** that is §8.3's (`C14-138`), and **two NEGATED** constructions where the limbs are a conjunction under negation so nothing is chosen between (`C17-023`, `C12-003`) — polarity, the axis §8.8.1/§8.8.4 already made load-bearing, arriving from the disjunction side. **The forcing function above is unchanged and still unmet**: none of the three new instances has a textually-primary OFF-TAXONOMY limb, which remains the only configuration that tests `C04-10`'s primacy rule. **OPEN**  **RULED 2026-10-10 — NO TAG MINTED; this remains an UNTAGGED COST NOTE, with its cost now MEASURED rather than argued: 3 in-force items** (`C04-10`, `C04-12`, `C17-03`), which minting would remove from §9.1's denominator for a reading of `6/15 = 40.0%` (§10.4). Worth stating because it changes what this row is waiting for rather than what it claims: the cost argument is now **stronger** (three cassette-backed denominator-seated items, not a latent one) while the **class** argument is unchanged, and the forcing function — a textually-primary OFF-TAXONOMY limb — is still the only configuration that tests `C04-10`'s primacy rule and is still unmet. | no — `C04-144` has no cassette | `evals/goldens/batch05/items/C04-10.json`; `evals/goldens/batch05/segments/C04-144.json` |
| **F29** | IR v1's field set; `C04-144` sentence A today | **IR v1 HAS NO REPRESENTATIONAL SLOT FOR AN EFFORTS / PERFORMANCE STANDARD AT ALL. OPENED 2026-09-26 BY `C04-144`'s ANNOTATION AND DELIBERATELY NOT ANSWERED THERE.** *"Miltenyi shall at its option use `[...***...]` to either promptly and diligently negotiate a license…"* — the redaction occupies the slot where an efforts standard belongs (*"commercially reasonable efforts"* or similar), and **`ast.Obligation` has no field for it, redacted or legible.** §16 governs efforts qualifiers **only for their effect on `modality`** (*"shall use reasonable efforts"* is `MUST`, not `SHOULD`) and is silent on representing the standard itself. **THE REDACTION IS NOT TAGGED `redacted_value`, AND THAT IS A RULING RATHER THAN AN OMISSION (reviewer, 2026-09-26): the tag would MISREPRESENT THE MECHANISM.** §8.1's procedure nulls *a scored field's value* and names it in `missing_fields`; here **no scored field's value is missing**, because no field exists to hold it. Tagging would assert a withheld *value* where the real gap is a missing *field type*, and §3.9/`typecheck.py` paths are checked against real IR paths (the `temporal.of` vs `temporal.trigger` litigation), so there is nothing legitimate to name. **The redaction's existence and position are recorded in the item's `annotator_notes` instead** — unscored, so it costs nothing and commits no category error, and the provenance is preserved without borrowing a tag whose semantics do not fit. **SIBLING TO F25 AND F28 AND DISTINCT FROM BOTH, which is why it is queued separately rather than folded in:** F25 is an unrepresentable **interval** (a temporal *form* gap), F28 is a missing **action alternative** (an action-*slot* gap), and this is **a missing FIELD TYPE** — the IR has no place for the concept whatsoever, so unlike the other two there is no slot to annotate badly. Three different mechanisms; a pool-wide session must size them separately. **FORCING FUNCTION: a second instance, most informatively one where the standard is LEGIBLE rather than redacted** — which would prove the gap is about the missing field type and not about the redaction, the distinction this row turns on. **FORCING FUNCTION MET — AND IT WAS ALREADY MET WHEN THIS ROW WAS FILED, FOUR TIMES OVER, BY LOCKED ITEMS. MEASURED 2026-10-06 (§10.3.4) AND STATED AGAINST INTEREST.** Pool-wide the class is **71 sentences / 66 segments / 16 documents** (2.3% of modal sentences; `commercially reasonable efforts` ×27, `best efforts` ×13, `reasonable commercial efforts` ×12, `reasonable efforts` ×7, `good faith efforts` ×4, `diligent efforts` ×4, `all reasonable efforts` ×2, `commercial efforts` ×2). Against the committed gold set, **7 locked items sit on a segment carrying a qualified standard and 4 carry one INSIDE THEIR OWN SPAN**: `C11-03` (`best efforts`), `C14-04` (`reasonable commercial efforts`), `C17-01` and `C17-02` (`commercially reasonable efforts`). All four are **legible**, none is tagged, and `C11-03` was locked at **v0.55, three weeks before this row was opened** — its own `annotator_notes` apply §16.3 (an efforts qualifier belongs to the action, never the deontic force, and does not affect `underspecified`) and record **no missing field**, which is this row's point reached from the other side. **So the distinction this row turns on IS SETTLED: the gap is the missing FIELD TYPE, not the redaction.** Whether the class earns a tag is **not** settled and stays here. **A SEQUENCING CONSEQUENCE, MEASURED AND DELIBERATELY NOT ACTED ON: this is the one of F25 / F28 / F29 that is NOT cost-free.** Three of the four in-span items are locked and untagged today, so minting the class as `REPRESENTATIONAL` would **REMOVE** items from §9.1's in-force denominator — the direction §3.6's monotone-widening hazard watches, and the opposite of F25's and F28's latent-only cost. **OPEN** | no — `C04-144` has no cassette | `evals/goldens/batch05/items/C04-10.json` (`annotator_notes`); `evals/goldens/batch05/segments/C04-144.json` |
| **F30** | F24's own scope wording; the `E03-046` exclusion-log observation's gloss | **F24's DISCRIMINATOR GOVERNS OUT-OF-SEGMENT REFERENCES ONLY. AN IN-SEGMENT REFERENT NEVER REACHES IT, AND IS DECIDED BY §2, §2.6/`C13-017`. FOUND 2026-10-04 AT `C04-144` SENTENCE B; THE WORDING FIX IS DEFERRED, NOT TAKEN.** B's first condition — *"If Miltenyi fails to negotiate **such license** or modify the applicable Miltenyi Product"* — refers back to **sentence A, one sentence earlier in the SAME SEGMENT** but outside B's own span `[605:1517]`. **That is the first case where span-scope and segment-scope come apart.** At `E03-046` they failed together — `"uncured"` was defined nowhere in E03 and `"13.2.1"` pointed at a different agreement — so the distinction never had to be drawn. **THREE SOURCES PUT THE SCOPE AT THE SEGMENT, and all three predate this session:** §2's eligibility test says it in terms (*"readable without following a cross-reference **out of the segment**"*); §2.6's `C13-017` resolves *"such a situation"* from item (h)'s own label, *"both present in the same segment"*; and **`C10-03` is a LOCKED item relying on it twice** — its `conditions` entry *"If such party elects to challenge the disclosure"* resolves `such party` to **S1b**, a span that was itself **EXCLUDED** as a savings provision, which is strictly the harder case than B's (whose antecedent is an annotated item). **THE DISCREPANCY, VERIFIED AGAINST BOTH ARTIFACTS RATHER THAN ASSUMED: THE QUEUE ROW IS CLEAN AND THE EXCLUSION-LOG GLOSS IS NOT.** F24's row states its test as *"does the **out-of-corpus reference** …"* — correctly scoped. But `E03-046`'s observation, while its headline test also says *"OUT-OF-CORPUS REFERENCE"*, glosses it **three times** in span terms: *"IS THE CONDITION'S TRUTH-CONDITION RESOLVABLE FROM THE SPAN?"* and *"at span scope"* twice. **Read literally, that gloss would have excluded `C10-03`** — a locked, reviewer-approved item — **and would exclude `C04-144` B.** Provenance stated plainly: the span phrasing originated in the reviewer's ruling message and was propagated by the drafter into the committed gloss, so the artifact's wording is the drafter's. **THE FIX IS DEFERRED DELIBERATELY, AND THE REASON IS THE CONFLICT OF INTEREST:** amending F24's scope in the same pass where the looser reading admits this session's own item is the motivated-reasoning shape §3.4's justification test and F1's sequencing rule both distrust, and the one the reviewer already caught at the savings-provision ruling. Recording the finding costs nothing and leaves the wording change to a session with no stake in it. **NOTHING TURNS ON IT TODAY**: B proceeds with one verbatim `conditions` entry on §2/§2.6's segment-scoped ground, no tag, dependency recorded in `annotator_notes`. **FORCING FUNCTION: the next out-of-SEGMENT-but-in-CORPUS reference** — a condition pointing at another section of the SAME document, which is neither `E03-046`'s out-of-corpus case nor this in-segment one, and which is the cell that would actually test whether "segment" or "document" is the boundary. | no — `C04-144` has no cassette | `evals/goldens/batch05/exclusions.json` entry `E03-046`, observation gloss; `evals/goldens/batch05/items/C10-03.json`; `C04-144`'s sentence-B item |
| **F31** | the draw itself; §7's REDESIGN precondition (2); F25/F28/F29's unmeasured classes | **NO NEW BATCH IS DRAWN UNTIL THIS ROW IS DISCHARGED. REVIEWER-DECIDED 2026-10-06, recorded here so the next session inherits the sequencing rather than re-deriving it.** Batch 5 closed at **12 items** with the hard queue of seed `20260919` **exhausted** and its standard queue **deliberately unopened**. **FOUR DECISIONS, in order:** **(1) §7's REDESIGN precondition (2) IS THE GATE** — §3.8.2's Rules A and B were written at **v0.33, four months BEFORE the 2026-08-29 §7 run**, and §3.8.2 still says of itself that *"neither rule is validated against model behaviour"* and *"neither may be assumed to fix anything"*. **The Tier-B `v4` probe must run — its own live-spend session — before any further conditions-heavy annotation.** Batch 5 applied both rules throughout and disclosed the exposure each time (`C11-094`'s adverse 2:1 on byte-identical input), but applying an unvalidated convention repeatedly is not the same as validating it. **(2) THE NEXT SESSION IS CONSOLIDATION, NOT ANNOTATION**: pool-wide measurement for **F25** (event-bounded interval), **F28** (disjunctive obligation) and **F29** (no slot for an efforts/performance standard), **SIZED SEPARATELY** — each row already states why it must not be folded into the others (a temporal FORM gap, an action SLOT gap, and a missing FIELD TYPE), and a single sweep reporting one number over three populations is the specific failure those rows were written to prevent. **(3) WHETHER THE F24–F30 RATE IS A HARD-STRATUM ARTIFACT is part of that session**, and the prima-facie case is real: **batch 5 is 12 of 12 HARD, against the set's even 30/30 split**, and it opened **7 of the queue's 34 rows**. **THE QUESTION IS ANSWERABLE WITHOUT DRAWING ANYTHING** — attribute each existing row to the stratum of the item or segment that opened it and compare the per-stratum rates, since batches 1–4 drew both strata. Doing it that way matters, because the obvious alternative (draw standard items and compare) would make the measurement depend on the very draw this row withholds. **(4) SEED AND STRATUM SPLIT COME FROM THE REVIEWER AFTER THAT, and no seed has been issued** — §2.1 step 3 reserves the draw to the reviewer, and `20260919` must not be reused on the hard side. §2.2's hard-stratum floor and the hard/standard ratio are to be set deliberately rather than inherited from batch 5's hard-only shape. **WHY THE PAUSE IS ITS OWN DECISION RATHER THAN A DELAY: §19.2 measured rule-discovery as "NOT tapering", and batch 5 is consistent with that at seven open questions per twelve items.** A set that generates rules faster than it generates items is accumulating unmeasured classes, which is a reason to consolidate **before** adding items rather than after — the opposite of the instinct to keep the item count moving.  **DESIGN FIXED 2026-10-06 BEFORE ANY ROW WAS LOOKED AT, reviewer-decided. (a) THE VERDICT IS BATCHES 1–4 ONLY, with all-five reported alongside and labelled NOT the verdict** — batch 5 is **12 of 12 hard**, so including it biases the hard denominator with the very draw under test. **The scope change is not cosmetic: H₀'s expected hard share moves `0.512` → `0.452`**, measured. **(b) DENOMINATORS, computed first and gated** (pool rebuilds to 1,547; the five composite `segment_id` entries resolve once `#suffix` is stripped — see F32): batches 1–4 touch **33 hard / 40 standard = 73** segments (18/30 items); all five touch **42 / 40 = 82** (30/30). **(c) H₀: queue rows arise at the same rate per TOUCHED segment in both strata, predicting a hard share of `0.452`.** **BANDS AS SHARES OF ATTRIBUTABLE ROWS, not counts, so they do not move with however many rows turn out attributable: deviation ≤0.10 → H₀ HOLDS** (the F24–F30 cluster is a timing coincidence, not a stratum effect); **0.10 < dev ≤ 0.20 → SUGGESTIVE, report and do not act**; **dev > 0.20 → REAL STRATUM EFFECT**, and the hard/standard ratio becomes a live design variable for the seed. **(d) NUMERATOR AND DENOMINATOR MUST SHARE SCOPE, and getting this wrong would invalidate the test: for the batches-1–4 verdict, ONLY rows opened by batches-1–4 segments count** — F24–F31 were opened by batch-5 segments and belong to the all-five figure alone. Counting batch-5 rows against a batches-1–4 denominator is the specific error this clause exists to prevent. **(e) UNATTRIBUTABLE ROWS ARE BUCKETED, NEVER FORCED INTO A STRATUM** — F17, F20 and F21 are instrument questions opened by reasoning over the whole set, not by a segment. **The count is stated BEFORE the split is computed**, with thresholds fixed now: **≤6 proceed; 7–10 proceed with an explicit caveat; >10 → "NOT MEASURABLE FROM THIS SET"**, which is a legitimate verdict and not a failure to reach one. **DISCHARGED 2026-10-06 — THE PASS IS EXECUTED AT §10.3, DECISIONS (2) AND (3) ARE ANSWERED, AND THE VERDICT IS `NOT MEASURABLE FROM THIS SET`.** The unattributable count was computed and reported **before** any split, as (e) requires, and the gate fires under **both** defensible readings of this row's own attribution criterion: **14 of 32** by item/segment locus and **22 of 32** by the stricter *opened-by-drafting-work* test, against a `> 10` threshold fixed before the count was known. **A second, independent ground is stronger than the gate: the two readings disagree on the SIGN of the batches-1–4 deviation** — hard share `7/10 = 0.700` (`+0.248`) against `0/3 = 0.000` (`−0.452`), both outside (c)'s ≤0.20 band and in opposite directions, so a hard excess under one reading and a total hard absence under the other. **THE CONFOUND IS NAMED: THE EXPLICIT `OPENED <date> BY <segment>` CONVENTION BEGAN WITH BATCH 5.** Every row from F24 on carries it; not one of F1–F23 does, and their origins reconstruct to screens, rulings, audits and reviews because that is the work those sessions did — so *"opened by a hard segment?"* is inseparable from *"opened by annotation work at all?"*, and the one stratum whose batch was pure annotation is the one under test. **(b)'s denominators and (c)'s H₀ shares reproduce EXACTLY** and were used as the gate rather than recomputed as an output. **(2) IS DONE: F25, F28 and F29 are sized separately and never summed** (16/16/11; 5 segments / 4 documents; 71/66/16), with each row updated in place, two cross-row findings recorded (F27 suppressing F28's own instance; F29's forcing function already met) and one new row opened (**F33**). **(3) IS ANSWERED AS UNDECIDED**, which is the answer rather than its absence: the prima-facie case stands unchanged, and the instrument this row specified cannot separate the stratum from the era. **(1) AND (4) ARE UNTOUCHED AND STILL BINDING** — the Tier-B `v4` probe remains the gate on further conditions-heavy annotation, **no batch was drawn**, and seed and stratum split remain the reviewer's, with **no ratio supplied here to inherit**. **(1) IS NOW DISCHARGED, 2026-10-06 (v0.67): THE PROBE HAS RUN** — 21 of 36 approved calls, no halt, Rule B **validated at 3/3 on every pair including a hold-out whose own `v3` baseline fails**, Rule A answered at **zero spend** and found mis-scoped (the model already conforms 3/3; it is **gold** that does not). **The gate on conditions-heavy annotation is therefore lifted**, and §3.8.2's *"neither rule is validated"* paragraph is corrected there as new text. **(4) STILL BINDS: no batch was drawn and no ratio is supplied to inherit.** A registry flip is NOT licensed — Tier C, and now with a second measured precondition at **F34**. **What would make (3) measurable is forward record-keeping, not a re-reading**: the `OPENED BY` convention applied prospectively to BOTH strata for a batch drawn with both. **TWO ARITHMETIC CORRECTIONS TO THIS ROW'S OWN TEXT, counted from the table rather than inherited: the queue holds 32 LIVE ROWS, NOT 34** (33 physical including one struck-through superseded F9; 31 when this row was authored) — the gate is unaffected because (e)'s thresholds are absolute counts rather than shares, which is itself why they were specified that way — **and (3)'s "7" disagrees with (d)'s "F24–F31"**, which is 8 and includes this row itself, a reviewer sequencing decision no segment opened. **(3)'s 7 is correct** and is what the pass gates on; (d)'s load-bearing instruction, that a batches-1–4 denominator may only be paired with batches-1–4-opened rows, is untouched and was followed. **DISCHARGED** | | reviewer decision 2026-10-06; batch 5's close-out; §7.1's REDESIGN scope list; §19.2 |
| **F32** | `exclusions.json`'s `segment_id` field, batches 1 and 3 against 4 and 5 | **THE `segment_id` FIELD CONVENTION DRIFTED BETWEEN BATCHES, AND IT ALREADY PRODUCED A FALSE MEASUREMENT. FOUND 2026-10-06 while computing F31's denominators.** For a **sub-sentence** exclusion, **batches 1 and 3 store the COMPOSITE id in `segment_id`** (`E03-005#itemize`, `E03-005#discuss`, `E07-010#sentence2`, `E07-010#sentence3`, `C14-044#S1`), while **batches 4 and 5 keep `segment_id` BARE and put the composite in `exclusion_log_id`** (`C04-051#continue-supply`, `C10-025#savings-proviso`, `E03-022#amendment-proviso`). **Five entries affected, all in batches 1 and 3.** **THE COST IS NOT HYPOTHETICAL: a first pass at F31's denominators reported 5 exclusion entries as `?`-stratum**, because joining `segment_id` against the pool fails on a composite. **That was the SCRIPT's artifact, not a data gap** — all five resolve once `#suffix` is stripped, and the corrected run has **zero** unresolved ids. Standing Principle 7's family, reached through a **hand-maintained field convention** rather than a regex: the join silently produced a plausible-looking bucket for input it did not handle. **ANY CONSUMER JOINING `segment_id` ACROSS BATCHES IS EXPOSED**, which includes every future per-stratum or per-document measurement over the exclusion logs. **NOT FIXED HERE, and the choice is real rather than obvious:** normalising batches 1 and 3 edits committed exclusion logs (the corrections-are-new-text discipline cuts against silent edits to a record), while leaving them means every consumer must strip `#` defensively and the convention stays split. **A third option — adding a bare `segment_id` alongside the composite rather than replacing it — preserves the record and fixes the join, and is probably right, but it is a schema change to a committed artifact and gets its own decision.** **Nothing depends on it today**: F31's denominators are computed with the strip applied and the gate asserts all five resolve. | no | F31's denominator computation, 2026-10-06 |
| **F33** | §8.9's `before` reading of `until`; `C04-06` is the only adjudicated instance | **DOES §8.9's `before` READING STAY FAITHFUL FOR A *CONTINUING* DUTY? OPENED 2026-10-06 BY F31's CONSOLIDATION PASS (§10.3.4) AND DELIBERATELY NOT ANSWERED THERE.** §8.9 already rules the `until` class and this row does **not** reopen that: `until <X>` expresses a `before` direction, is annotated `RELATIVE_TO_TRIGGER(before, X)`, carries `relative_trigger_preposition`, and **locked item `C04-06` does exactly that** — *"reserves the right to defer the inclusion … **until** the Parties have reached agreement on this matter"* → `{RELATIVE_TO_TRIGGER, before, "the Parties have reached agreement on this matter"}`. **WHAT §8.9 RULES IS THE DIRECTION; WHAT IT DOES NOT REACH IS FIDELITY.** `until` marks a **terminus of a continuing state**, and `before <X>` marks a **deadline**. For a terminus duty the two coincide, which is why `C04-06` reads naturally — the deferral simply ends when agreement is reached. For a **continuing** duty (*"shall maintain insurance until termination"*) `before termination` loses the obligation's **continuity**: it asserts a duty due at some point before the terminus where the contract imposes one holding **throughout**. That is an `OVERSTATING`/`INCOMPLETENESS` question about an encoding already in use on a locked item, not a new gap, and §8.9's rule text does not distinguish the two shapes. **THE TERMINUS-VERSUS-CONTINUING SPLIT IS DELIBERATELY NOT MEASURED HERE**, on the same ground §10.3.4 refuses the event/date split: it needs a hand pass over 73 segments with a judgment in each, which is its own work, and a count produced any faster would be one reading's opinion offered as a census. **NOT A NEW CLASS, AND MY OWN FIRST FRAMING OF IT WAS WRONG — recorded because the wrong version is the one a reader would reach independently.** §10.3.4's draft filed this as an END-ONLY `DuringTemporal` gap (*"a pair with no end-only slot, so `until 1 July 2002` fails too"*). **The mechanics of that are true and the conclusion does not follow**: the governing slot is `RelativeToTriggerTemporal`, not `DuringTemporal`, so the IR **can** hold the form and the failure is §8.9's REACHABILITY one (`_RELATIVE_RE` wants a literal `before`/`after`), not an expressiveness gap. Verified by execution: `until the Parties have reached agreement…` → `None`, while `before …` → `BEFORE "the Parties have reached agreement…"`. **So this row is a sibling of §8.6/§8.9/§8.13, NOT of F25 or §8.11** — the opposite of how it was first drafted — and the error was caught by checking a claim this row originally asserted without checking (*"no locked item carries one"*, which `C04-06` falsifies). **MEASUREMENT, AND IT INDEPENDENTLY REPRODUCES §8.9's OWN v0.34 CORRECTION, which is why it is reported rather than dropped: 73 segments, 4.7% of the pool** against §8.9's *"72 (4.7%) for `until <anything>`, every one carrying a modal"* — **off by one, identical percentage**, from an independently written sweep over the same rebuilt 1,547-segment pool. The delta is not chased; it is disclosed. (Modal-**sentence** scoped the same sweep gives 69 sentences / 68 segments, 5 segments short, which is the `split_sentences()`-and-modal-filter difference F27 and §10.3.4 both describe.) **COST TODAY: exactly ONE locked item, `C04-06`, and it is a TERMINUS case where the reading holds**, so the fidelity question costs nothing until a continuing-duty instance is annotated. `C04-06` **already carries §8.9's own `relative_trigger_preposition` tag** (alongside `action_not_in_taxonomy`), so the class is not merely ruled but applied, tagged and locked — and it is outside §9.1's in-force denominator on either tag. **THIS ROW'S OWN ARTIFACT CLAIMS WERE RE-DERIVED AT EXECUTION TIME RATHER THAN TRUSTED, AND ITS FIRST DRAFT GOT THEM WRONG TWICE** — it placed `C04-06` in batch 5 (it is **batch 2**) and gave its segment as `C04-144` (it is **`C04-117`**, which **is** cassette-backed with 3 runs), both corrected from the files; this is §10.1's own standing rule about rows asserting artifact properties, applied to a row as it was being written. **FORCING FUNCTION: a gold item whose span carries an `until` terminating a CONTINUING duty**, which is the only configuration that makes the fidelity question bite. **OPEN** | **yes, with a caveat re-derived from the run's own G8 list rather than the directory**: `C04-117` carries 3 runs, but `C04-06` is cassette-**unscoreable** on a §22.3 guideline-version mismatch (cassette `v0.48`, item `v0.53`) | §10.3.4; §8.9's v0.34 data correction; `evals/goldens/batch02/items/C04-06.json` |
| **F34** | `prompts/extraction/v4.yaml`'s activation; `temporal_raw` generally | **`v4` IS NOT SIDE-EFFECT-FREE, AND THE SIDE EFFECT IS ON A FIELD ITS TEXT NEVER MENTIONS. OPENED 2026-10-06 BY THE F31(1) PROBE AND DELIBERATELY NOT ANSWERED THERE.** `v4` achieves Rule B completely (3/3 on all three pairs, negative control intact) and **span selection is completely unaffected** — across both probe segments the set of distinct `span_text` values is **byte-identical** between arms, zero `v4`-only and zero `v3`-only, with `modality`, `action` and `object_class` matching on every shared candidate. **But `temporal_raw` nulls rise from 1 of 14 candidates (7.1%) under `v3` to 4 of 15 (26.7%) under `v4`, BY TWO DIFFERENT MECHANISMS, which is why they are not reported as one number:** at `E02-010` the `MAY`/`CHARGE` candidate's `until paid in full` goes from 3/3 to 1/3 and **VANISHES** when lost (`temporal_raw: null` *and* `condition_raws: []`, so it is not relocated); at `C11-094` the `MAY`/`PURCHASE` candidate's timing phrase is instead **ABSORBED into the condition entry**. A drop loses a stated timing phrase outright — §8.6.1's named correctness-bug direction for a compliance tool — while an absorption keeps the words under the wrong field. **SCOPE LIMITS THAT CUT THE OTHER WAY, STATED SO THE FINDING IS NOT INFLATED: the effect touches NO target candidate.** The two `MUST`/`TRANSFER` duties at `C11-094` keep their `temporal_raw` byte-identically in **6 of 6** candidate-runs across both arms, and every affected candidate is an adjacent **`MAY`** clause — a right, not a duty. **ATTRIBUTION IS SUGGESTIVE, NOT ESTABLISHED**: n is 14 and 15, temperature-0 non-determinism is documented here since the eval pilot, and candidate counts are unstable in **both** arms, so instability is pre-existing rather than introduced. A plausible mechanism is recorded and **not** confirmed — `v4` names `upon`, `in the event of`, `where`, `subject to` and `to the extent` as condition markers, which may pull timing-ish phrases away from `temporal_raw`; the absorption fits that and the outright drop does not. **THE PRACTICAL CONSEQUENCE, AND THE REASON THIS IS A ROW RATHER THAN A PARAGRAPH IN THE PROBE'S OWN RECORD: the §10 freeze pass must measure `temporal_raw` as well as `conditions` before flipping `v4`**, so a Tier C change that stales all 35 gold cassettes is not made on a conditions-only pass. **FORCING FUNCTION: the freeze-pass re-record itself**, which recomputes every field for every segment and would settle attribution at n=35 rather than n=15. **OPEN**  **RULED 2026-10-10 — THE `v4` FLIP IS NOT SCHEDULED, AND THE REASON IS A NEW INTERACTION RATHER THAN THIS ROW'S OWN OPEN QUESTION.** §10.4.4: `score.py` computes clause 6 as `g_t == p_t`, so **`None == None` PASSES**; `C04-15` and `C17-03` carry gold `temporal: null` and are quarantined by `UNMAPPABLE_TEMPORAL` on precisely the phrase gold omits — so **this row's measured `temporal_raw` DROP could convert those quarantines into PASSES**, raising criterion 2 by having the pipeline silently discard a stated period, which is §8.6.1's named correctness-bug direction. **That interaction must be MEASURED FIRST, by a PRE-REGISTERED probe on the NULL-GOLD QUARANTINED SEGMENTS (`C04-017`, `C17-006`), with a stated CAP and a HALT for reviewer approval, and NO CALLS BEFORE THAT APPROVAL.** **F14 bundles into the same candidate and the same re-record.** Stated so the hazard is not inflated: **this row's regression has essentially no exposure among the 18 in-force items** — only `C04-03` and `C11-01` carry a non-null gold temporal, `C11-01` is one of the two `MUST`/`TRANSFER` duties this probe already measured byte-identical in **6 of 6** candidate-runs across both arms, and `C04-03` is quarantined on 3 of 3 so no clause of its is scored; the exposure is bounded by **gold**, not by probe coverage. **And this row's own value is now attested at the ITEM level rather than projected: `C11-01` IS the probe's pair 1** — its gold `conditions` is byte-identical to the pre-registration's, `v4` conformed 3/3 where `v3` `MERGED` 2/3 — so the flip is worth **`7/18 = 38.9%`** probe-attested, `8/18 = 44.4%` if it generalises to `E07-01`'s identical two-entry `upon`-headed shape, which was **never probed**. **MEASURED 2026-10-21 — THE PRE-REGISTERED PROBE HAS RUN AND §10.4.4's INTERACTION IS REFUTED. NO FLIP DECISION IS MADE HERE AND THIS ROW STAYS OPEN.** `apps/brain/evals/probes/temporal_v4/` (pre-registered `d49378d`, cap revised to 18 `adabe90`, both pushed before any call). **12 of 18 approved calls**, no halt, no 400, no 429, no parameter change, teardown clean; both `v3` baselines and the whole control arm are committed cassettes at zero spend. **Targets: `QUARANTINED_SAME` modal on BOTH — `v4 × C17-006` 3/3 and `v4 × C04-017` 3/3 — which is §4's REFUTED condition exactly.** The mechanism this row feared does not occur: `v4` quotes the `During …` phrase on **6 of 6** target runs **byte-identically to `v3`** (`During the applicable Term of any Service`; `During the Term of this Agreement`), so the candidate still hits `UNMAPPABLE_TEMPORAL`, is still quarantined, and **never reaches the `None == None` clause-6 pass** by which a dropped period would have raised criterion 2 while the pipeline silently discarded a stated timing phrase. **CONTROL HOLDS** (§5): `C11-01` at IoU 1.000 on 3/3, `temporal_raw` byte-identical across arms, clause 6 True on all six runs — and the **control-first gate earned its place at zero spend by catching a defect in the scorer**, whose first version pushed the control through §3's *target* buckets and returned `OTHER` 3/3 for a candidate that had compiled with its temporal intact. **SCOPE, STATED SO THE RESULT IS NOT OVERSOLD: two segments at n=3, selected BECAUSE they are the null-gold quarantined ones — an observation, not a rate, and not a safety claim about `v4` generally.** `INDETERMINATE` was a real available outcome under §4 and did not occur; no second wording was drafted. **F14 REMAINS UNPROBED** — no segment here exercises it, the only cassette-backed segment with a gold `obligor: ABSENT` item being `C14-095`, deliberately out of scope — so the bundled F14 + `v4` candidate would still ship that half unvalidated unless `C14-095` is probed or it is accepted unprobed; F14's measured numerator value is **zero** (§10.4.3 finding 2), and zero value is not zero risk. **Incidental, n=3 and NOT this probe's question:** `C04-017` is *more* stable under `v4` (3/3 against `v3`'s 2/3 with a `SPAN_NOT_FOUND` on run 2), and `C17-006` no longer narrows to `During the applicable Term` as `v3` run 3 did after two repair calls. **NOTHING MOVED: `registry.yaml` byte-unchanged at `extraction: default: v3` (`v4` is INJECTED, not activated), no gold cassette written or staled (gold root 66), no item restamped, no tag minted, in-force criterion 2 `6/18 = 33.3%` and all-items `9/33 = 27.3%`.** The flip stays **Tier C** and unapproved; **THE ROW'S FORCING FUNCTION IS UNCHANGED — the freeze-pass re-record still settles `temporal_raw` attribution at n=35 rather than n=15**, which two segments cannot. Full record: `evals/probes/temporal_v4/RESULTS.md`. | the probe's 9 cassettes are committed under `evals/probes/conditions_v4/`; no gold cassette is involved | the F31(1) probe, 2026-10-06; `evals/probes/conditions_v4/RESULTS.md` §3 |
| **F35** | §2.8's forward guidance; the 8 unruled instances of the forum-allocation class | **DOES §2.8's EXCLUSION HOLD FOR AN ARBITRATION SEAT THAT CARRIES AN ANCILLARY PERFORMANCE? OPENED 2026-10-06 BY `C04-172` (hard stratum, batch 6) AND DELIBERATELY NOT ANSWERED THERE.** §2.8 rules the class on the ground that a forum allocation **owes no counterparty performance**, and `C04-172` is a pure allocation — it names a court and nothing else. **Several of the 8 other instances are NOT pure.** `C03-161` and `C12-016` adopt a named institution's rules (*"administered by the American Arbitration Association under its Commercial Arbitration Rules then in effect"*), `C13-047` fixes an arbitrator count and a city, and `E08-041` reads *"final, binding arbitration ad[ministered]"*. **The open question is whether adopting a procedural regime, or a step inside it (appointing an arbitrator, sharing a fee, producing documents), is a counterparty performance that §2.8's ground does not reach** — in which case the class splits rather than excluding uniformly, and §2.8's table is a list of candidates rather than a list of exclusions. **NOT A CHALLENGE TO §2.8, and the distinction is the point:** §2.8's ruling on `C04-172` stands on its own facts and is not contingent on this row, because a clause naming only a court has no ancillary step to argue about. What is open is the **reach** of the ground, not its correctness. **DELIBERATELY NOT MEASURED HERE**: separating a procedural-regime adoption from a genuine ancillary duty needs a hand reading of each of the 8 instances with a judgment in each, which is its own work, and a count produced any faster would be one reading's opinion offered as a census — the same refusal §10.3.4 and F33 both make. **COST TODAY: ZERO.** No locked item is in the class, `C04-172` is excluded on a ground this row does not touch, and no published figure depends on it. **FORCING FUNCTION: the next draw that lands on an arbitration-seat segment carrying an ancillary step** — most likely `C03-161`, `C12-016`, `C13-047` or `E08-041`, all four of which are pool-eligible and none of which has been drawn. **OPEN** | no — `C04-172` is excluded, not annotated, and none of the other 8 instances is a gold segment | §2.8; `C04-172`'s exclusion entry in `evals/goldens/batch06/exclusions.json`; the screen at `holdout/forum_allocation/screen.py` |
| **F36** | §3.8's removal test, which is a BINARY; `C04-017`'s *"subject to the terms and conditions hereof"* | **A VACUOUS SELF-REFERENTIAL QUALIFIER IS NEITHER A CONDITION NOR OBJECT SCOPE, AND §3.8's TEST HAS NO CELL FOR IT. OPENED 2026-10-07 BY `C04-017` (hard stratum, batch 6) AND RULED FOR THAT ITEM AS CASE-LAW ONLY — NOT a §10 amendment.** §3.8's removal test is stated as a two-way choice: *"If the **duty** now applies in circumstances it previously did not → **condition**. If the duty is unchanged and only the **set of things it covers** is broader → **object scope**."* `C04-017`'s *"subject to the terms and conditions hereof"* answers **neither**: deleting it changes nothing at all, because the duty is subject to the agreement's terms regardless — it **is** a term of the agreement. The phrase is a self-referential pointer asserting nothing the surrounding document does not already establish. **THE ANSWER IS SETTLED AND ONLY THE RULE'S FORM IS OPEN:** it is not a `conditions` entry, which follows from the test as written (a phrase that fails the condition limb is not an entry), so no item is mis-annotated while this row is open. What is open is whether §3.8 should gain an explicit **third outcome** — *vacuous, excluded on its own ground* — or whether the binary's fall-through is adequate. **THE NEAREST SIBLING IS v0.54's REVIEWABLE-STANDARD RULE**, which also excludes a phrase from `conditions` on a ground that is neither limb (*"acting reasonably"* governs **how** a right is exercised, not **whether** the obligation applies) — so the guideline already has one third-ground exclusion and declined to generalise it either, which is evidence that the binary's fall-through may simply be how this test works. **MEASURED, gated on `C04-017` being flagged before any count was read off it: 10 segments across 6 documents (0.6% of the 1,547-segment pool)** — `C03-001`, `C04-017`, `C05-044`, `C06-001`, `C06-117`, `C14-014`, `C14-038`, `C14-054`, `C14-057`, `E01-013` — the shapes being *subject to the terms and conditions of this Agreement*, *subject to the terms hereof*, *subject to this Agreement* and *subject to the provisions of the Agreement*. **AND THE REASON IT IS CASE-LAW RATHER THAN AN AMENDMENT IS MEASURED TOO: NO LOCKED ITEM HAS EVER HAD TO DISPOSE OF ONE** — checked across all 60 items' `span_text`, zero hits — so `C04-14` is the FIRST instance and a rule drafted from one instance is what §22.1 and F23's precedent both refuse. **COST TODAY: ZERO.** The phrase is excluded either way, `C04-14` carries `compound_action` so §9.1 excludes it from the in-force denominator regardless, and no published figure depends on it. **DO NOT confuse this with F24/F30**, which govern whether an out-of-segment **reference** disqualifies a segment on scored-field dependence; this row is about a phrase that resolves to nothing substantive at all and disqualifies nothing. **FORCING FUNCTION: a second instance where the vacuous phrase sits in a span whose item is otherwise in the in-force denominator** **NEAR-MISS EXAMINED AND THE FORCING FUNCTION NOT DISCHARGED — ADDED 2026-10-08, OPENED BY `C03-125`.** That segment's only obligation opens *"**Except as expressly provided in this Agreement**, each Party shall bear its own fees and expenses…"*, which **reaches this row's test and fails it on framing**: delete the phrase and other provisions of the Agreement still govern where they conflict, by ordinary construction, so on the removal test alone it looks exactly like this row's *"subject to the terms and conditions hereof"*. **REVIEWER-RULED THAT IT IS NOT THIS CLASS: the EXCEPTION framing distinguishes it, and the ruling was expressly NOT made on the denominator effect** — recorded that way so the basis cannot later be reconstructed as a figure-driven choice. `C03-04` therefore carries `exception_unsupported` (§8.2) and stays out of both criterion-2 denominators, where the F36 reading would have put it in with `known_gaps` empty. **SO THIS ROW'S FORCING FUNCTION IS STILL OPEN**: it asks for a second instance of the **vacuous-subordination** shape in a span otherwise in the in-force denominator, and this was a **carve-out** shape that the ruling removed from the class. **FORCING FUNCTION MET 2026-10-08 BY `C17-006`, AND IT IS THE SHAPE THIS ROW ASKED FOR RATHER THAN another near-miss.** The phrase is *"**in accordance with the terms and conditions of this Agreement**"*, which asserts **CONFORMITY** — subordination's grammatical work, not a carve-out's — so it falls on this row's side of the boundary drawn immediately above, and §3.8's removal test returns nothing (delete it and the duty is still governed by the agreement's terms, it **being** a term of the agreement). **AND IT SITS IN A SPAN WHOSE ITEM IS IN THE IN-FORCE DENOMINATOR: `C17-03`'s `known_gaps` is EMPTY**, which is the configuration this row named and the reason the near-miss at `C03-125` did not count. **REVIEWER-RULED THAT NO AMENDMENT FOLLOWS NOW**, and the ground is that nothing about the ANSWER changed: the phrase is not a `conditions` entry under either reading, so the second instance confirms the disposition rather than forcing a rule. **What stays open is only the narrower drafting question** — whether §3.8's binary should gain an explicit **third outcome** (*vacuous, excluded on its own ground*) or whether the fall-through is adequate, with v0.54's reviewable-standard rule standing as precedent that the guideline has already declined to generalise one such ground. **So the row moves from "forcing function open" to "forcing function met, amendment deliberately deferred"** — a materially different state, and one a future session should not mistake for the row being closed. **WHAT THE NEAR-MISS DOES ESTABLISH, and it narrows this row usefully: the boundary is the PHRASE'S GRAMMATICAL WORK, not its vacuity.** *"Subject to the terms … hereof"* asserts **subordination** and is vacuous because every clause is already subordinate; *"Except as expressly provided in this Agreement"* asserts a **carve-out** for contrary provisions. Both are self-referential and both survive the removal test unchanged, so **vacuity alone does not decide membership** — which is a sharper statement of this row's scope than it had when it was opened, and it means a future candidate must be tested on its grammatical work rather than on whether deleting it changes anything. **MEASURED WHILE RULING IT, and it cuts against the easy reading: NONE of the five pre-existing `exception_unsupported` items has a self-referential carve-out** — all five read from their JSON, the three with a literal `Except…` being substantive factual conditions (`C02-04` *"Except where AMAG is required by Applicable Law"*, `C10-01` *"except to the extent … wilful misconduct"*, `C13-02` *"except to the extent … negligence"*) and `C14-01`/`E01-01` carrying the tag with no literal `Except` in span at all. **`C03-04` is therefore the FIRST `exception_unsupported` item whose carve-out points at the agreement itself**, so the ruling extends that tag to a sub-shape it had no precedent for — a fact about §8.2's population that this row's adjudication produced and that belongs on record even though it is not this row's own question., which is the only configuration where mis-filing it as a condition would move a figure. **OPEN** | no — `C04-017` is cassette-less (never recorded), and none of the other 9 instances is a gold segment | §3.8's removal test; §3.8's v0.54 reviewable-standard rule; `C04-14`'s `annotator_notes`; the screen at `holdout/forum_allocation/screen.py` is a DIFFERENT class and is not evidence for this one |
| **F37** | §4.2's v0.36 content-based tie-break; `align()` versus `annotator_agreement.py` | **§4.2's CONTENT TIE-BREAK IS IMPLEMENTED IN THE ANNOTATOR INSTRUMENT AND ABSENT FROM THE PIPELINE SCORER, SO BYTE-IDENTICAL GOLD SPANS PAIR ON LEXICOGRAPHIC `item_id` IN THE INSTRUMENT THAT PRODUCES CRITERION 2. OPENED 2026-10-07 BY `C04-017` (hard stratum, batch 6) AND DELIBERATELY NOT FIXED — case-law only.** §4.2 was amended at v0.36 precisely because `C04-139`'s shared trailing object left two gold items with byte-identical spans, breaking IoU's ability to discriminate between them, and a **content-based tie-break on `action_accept_set` membership** was added, *"falling through to ascending `item_id` when the tie-break itself is inconclusive"*. **THAT RULE EXISTS IN EXACTLY ONE PLACE.** `annotator_agreement.py` implements it in full: it builds a `tied` set of byte-identical gold spans and, for a tied group, sets `preferred = -1` for the gold item whose `action_accept_set` **uniquely** covers the other annotator's `action` (`len(hits) == 1 and hits[0] == gi`), falling through to `(-iou, item_id, pred_start)`. **`align.py` — the function `run_scoring` uses — does NOT.** Verified by reading AND by execution, with a gate confirming `align()` pairs on IoU in the non-tied case first: it sorts on `(-iou, gold_id, pred_start)`, and **its signature takes no item content at all** (`gold_spans`, `pred_spans`, `gold_ids`, `not_annotatable`, `threshold`), so it is structurally incapable of consulting an accept-set. Given two byte-identical gold spans and one candidate, the pair goes to the lexicographically-first `item_id` **regardless of input order and regardless of content**. **THE CONSEQUENCE, stated plainly: a model emitting only the SECOND item's candidate is scored against the FIRST item's gold fields** — failing clauses 2/3/4 on a pairing accident — **while the real match is reported `MISSED`. Both items penalised for one wrong pairing**, which is exactly the failure v0.36 was written to prevent. **EXPOSURE IS MEASURED AND LATENT, NOT ASSERTED: exactly ONE byte-identical gold-span group exists today** — `C04-139`'s `C04-04`/`C04-05` at `[4:207]`, accept-sets `{ENSURE, PROCURE}` against `{USE, COMPLY}`, **disjoint** — **and `C04-139` HAS NO CASSETTE**, so nothing is mis-scored now. `C04-017` becomes the second group once `C04-15` lands, with `{PROVIDE, TRANSFER, DELIVER}` against `{PROCURE}`, also disjoint, and **it has no cassette either**. **So the gap has been latent since batch 3 and is latent ONLY because neither identical-span segment is cassette-backed** — a property of the draw, not a safeguard. **WHY CASE-LAW AND NOT A FIX: porting the tie-break into `align()` CHANGES THE SCORING INSTRUMENT**, which is its own decision with its own verification and must not ride along inside an annotation commit — the same discipline §22.1 applies to a staleness dimension. It is also not obviously a pure port: `align()` is deliberately content-free, and threading gold items through it would couple the alignment layer to the field schema. **A SECOND, CHEAPER OPTION EXISTS AND IS NAMED RATHER THAN CHOSEN**: leave `align()` alone and have the caller disclose, per segment, when it aligned against a byte-identical gold group — turning a silent mis-pairing into a reported one without touching the instrument. **FORCING FUNCTION: the first cassette recorded for ANY segment carrying two byte-identical gold spans**, which converts this from latent to measured and is the only configuration in which it can move a published figure. Today that is `C04-139` or `C04-017`. **NOT a challenge to §4.2's rule, which is correct as written** — what is open is that one of its two consumers never received it. **OPEN** **RECORDED 2026-12-08: THE REVIEWER'S F37 RULING, AND A CORRECTION TO THIS ROW'S CASSETTE STATEMENT. NEW DATED TEXT; NOTHING ABOVE IS REWRITTEN; OPENED BY (`C04-017`) UNCHANGED.** **Ruling: F37 STAYS OPEN, CASE-LAW ONLY.** `align()` and the scorer are unchanged, and NEITHER listed option is taken — no port of the tie-break into `align()` and no per-segment disclosure change. **Facts, re-derived by script from the committed cassettes and a real `run_scoring.run()` replay (placeholder key, no model call):** (a) segment `C04-017` HAS 3 recorded runs, all at guideline `v0.68`, model `openai/gpt-oss-120b`, prompt `v3`, recorded 2026-10-09 at 08:17:47Z, 08:24:23Z and 08:32:07Z UTC. (b) Its byte-identical-span gold items are `C04-14` and `C04-15` (`[23:363]`); both score `MISSED` on 3 of 3 runs with an EMPTY failed-clause list, and **on every run ZERO typechecked candidates reached `align()`, so no candidate aligned to either gold span**: runs 1 and 3 each quarantined 2 candidates on `UNMAPPABLE_TEMPORAL` (*"temporal_raw 'During the Term of this Agreement' matches none of the 5 frozen Temporal forms"*, cause `REPAIR_MADE_NO_PROGRESS`), and run 2 rejected both of its 2 candidates at grounding with `SPAN_NOT_FOUND`. (c) The other byte-identical group, `C04-139` (`C04-04`/`C04-05`, `[4:207]`), still has NO cassette. (d) The statement above that `C04-017` *"has no cassette either"* was SUPERSEDED by the 2026-10-09 recording. **Consequence, stated as fact: the pairing accident was NOT EXERCISED at `C04-017`**, because no candidate aligned to either of its gold items, so this row's consequence is still UNOBSERVED. **The forcing function is unchanged in substance — the first recorded segment where a candidate actually ALIGNS to one item of a byte-identical gold group** — and `C04-139` is still unrecorded. No version bump. **RECORDED 2026-12-09: `C04-139` IS NOW RECORDED; DATED FACT TEXT ONLY. NOTHING ABOVE IS REWRITTEN; NO RULING; NO VERSION BUMP.** **Facts, re-derived by script from the committed cassettes and a real `run_scoring.run()` replay (placeholder key, `OPENAI_API_KEY` unset, an in-memory observing wrapper around `align()`, no repo change, no model call):** (a) segment `C04-139` HAS 3 recorded runs, all at guideline `v0.48`, model `openai/gpt-oss-120b`, prompt `v3`, 1 model call each, recorded 2026-12-08 at 18:32:15Z, 18:32:50Z and 18:33:26Z UTC (the batch-07 session-3 records date them 2026-12-09, the local date). (b) On every run EXACTLY ONE typechecked candidate reached `align()`: span `[0:207]`, action `USE`, modality `MUST`. (c) It overlaps both members of the byte-identical gold group, `C04-04` and `C04-05` (gold span `[4:207]`), at IoU 0.9807 each, and `align()` paired it to `C04-04` by the `gold_id` tie-break. (d) `C04-04` scores `FULLY_CORRECT` on 3 of 3 runs; `C04-05` scores `MISSED` on 3 of 3 runs with an empty failed-clause list. (e) Under the batch-07 pre-registration's terms (`recordings/batch07/PREREGISTRATION.md:121-125`) every run is **EXERCISED BENIGNLY** (3/3): the candidate paired to `C04-04` has `USE`, in `C04-04`'s accept set `{USE, COMPLY}`. The harmful variant (a candidate paired to `C04-04` whose action is in `C04-05`'s accept set `{ENSURE, PROCURE}` and not `C04-04`'s) was **NOT OBSERVED**. **Consequence, stated as fact: this is the first recorded segment where a candidate aligned to a member of a byte-identical gold group, so this row's stated forcing function has now been observed once, benignly; the harmful pairing remains unobserved.** F37 remains **OPEN, case-law only**; `align()` and the scorer are unchanged. | no — neither `C04-139` nor `C04-017` is cassette-backed, so no scored item is affected today | §4.2's v0.36 amendment; `evals/harness/align.py`'s sort key and signature; `evals/harness/annotator_agreement.py`'s `sort_key`; `C04-14`'s `annotator_notes` |
| **F38** | §3.5's non-party-subject filter; the notice-form duty's two drafting styles | **OBSERVATION ROW — A RECALL DISCLOSURE, NOT A RULE QUESTION. NO RULE CHANGE IS PROPOSED AND NONE FOLLOWS. OPENED 2026-10-08 BY `C02-079`.** §3.5's span-scoped positional test and §8.8's copular excluded class are both deliberate and are **not** in question. What is recorded is that this corpus writes the **same substantive requirement** — a notice must be in writing / in a given form — in **two drafting styles**, and the IR captures one and not the other. **THE CONTRAST PAIR IS A LOCKED ITEM AGAINST AN EXCLUDED SEGMENT, which is what makes it concrete rather than theoretical:** `C22-01` is **locked** on *"**Each party** giving any notice required or permitted under this IP Agreement will give the notice **in writing**"* → `NOTIFY`, `known_gaps: []`; `C02-079` is **excluded whole at zero clauses** on *"**All notices** and other communications hereunder shall be in writing…"*. Same requirement, opposite dispositions, and the only difference is whether the drafter made the **party** or the **notice** the grammatical subject. **MEASURED AND HAND-ADJUDICATED, with raw and adjudicated published SEPARATELY because the raw count is not the finding: 8 raw notice-subject segments, of which 6 GENUINELY fall to zero obligation-bearing clauses on this mechanism — `C02-079`, `C05-077`, `C11-123`, `C11-124`, `C13-045`, `C17-058`, across 5 documents — against 5 party-subject notice duties the IR DOES capture. Override rate 2 of 8 = 25%.** The two rejections are published with reasons and **both make the cost SMALLER**, which is the direction a disclosure must not round in its own favour: `E03-052` carries an **embedded party-subject modal** (*"at any address such **Party may designate** by prior written notice"*), so it does not fall to zero on this mechanism — whether that embedded clause is itself annotatable is §3.2's main-predicate question and is **not** decided here; and `E05-028`'s zero is **over-determined by a different rule**, its first fragment being an **orphan** with no subject in the segment at all (*"may change its address by providing written notice…"*), which fails §2's self-containment independently (§2.6, `C04-024`/`C22-025`) and whose implied subject **is** a party, so its zero is not attributable here. **THE SCREEN IS PRESERVED AND ITS GATE IS FOUR-SIDED** (`holdout/notice_subject/screen.py`): `C02-079` must flag notice-subject **and NOT** party-subject, `C22-048` must flag party-subject **and NOT** notice-subject — a one-sided gate would measure a pattern rather than a contrast. **THE GATE EARNED ITS KEEP THREE TIMES, and each failure is recorded in the file rather than tidied away:** it caught a **wrong segment id** written from memory (`C22-013` for `C22-048`); then an **unanchored `NOTICE_SUBJECT`** that matched `C22-048`'s *"any notice … will"*, where `any notice` is the **object** of *giving*; then — by cross-checking the screen against an independently verified fact rather than by the gate — an **unanchored `PARTY_SUBJECT`** that matched `C02-079`'s *"for a Party as shall be specified"*, **reporting a party duty in the very segment whose exclusion rests on there being none**. A fourth gate assertion now pins that absence. **BOTH PATTERNS ARE NOW ANCHORED AT CLAUSE START, WHICH MAKES THE SCREEN CONSERVATIVE AND IS STATED AS SUCH: a true notice-subject clause buried after a construction the anchor does not list is MISSED, so 8 is a LOWER BOUND** — the right direction for a disclosure, and not a census. **A FIGURE REPORTED IN SESSION WAS WRONG AND IS CORRECTED RATHER THAN DROPPED: the contrast was first put at 10 party-subject against 8 notice-subject, from the unanchored patterns. Anchored it is 5 against 8, so the error INFLATED the party-subject side — it made the IR's coverage look BETTER than it is, and the correction moves the disclosure against interest.** **COST TODAY: ZERO.** No locked item is affected, no rule moves, and `C02-079` is excluded on its own ground (no party conduct commanded) rather than on anything this row decides. **FORCING FUNCTION: none — this is an observation row.** It would become a rule question only if a future §7 run showed annotator disagreement clustering on thing-subject form clauses, or if criterion 1b's compile-success measurement came to depend on notice provisions specifically. **OPEN (observation)** | no — `C02-079` is excluded, not annotated, and none of the other 7 is a gold segment | §3.5; §8.8; `C22-01` (locked) against `C02-079` (excluded); the preserved screen at `holdout/notice_subject/screen.py` |
| **F39** | the ORPHAN QUALITY-WARRANTY sub-shape (4 pool segments / 3 documents: `C03-131`, `C22-023`, `C22-035`, `E03-041`); the 22-segment / 9-document warranting-stem class generally | **DOES AN ORPHAN WARRANTY ITEM BECOME A §2 AMENDMENT, OR STAY CASE-LAW? OPENED 2026-10-08 BY `C03-131` AND DELIBERATELY NOT ANSWERED THERE.** `C03-131` was excluded WHOLE on §3.5's span-scoped strictness: the promissory stem that makes it a warranty, together with its obligor and its obligee, sits in the PRECEDING segment (`C03-130` ends *"For the duration of such warranty period, **Vendor represents and warrants to AT&T** as follows:"*, asserted at write time), so the span cannot supply either party on any reading. **The ruling is expressly NOT that warranties are not promises** — it is that this span lacks the means to annotate the promise, which is why the question of reach is open rather than settled. **`E03-03` is the contrast and it is a LOCKED item**: *"Each Party hereby guarantees the performance by its Affiliates…"* → `MUST`/`ENSURE`/`action_not_in_taxonomy`, reviewer-ruled obligation-bearing, with the promissory verb AND its obligor INSIDE the span. So the axis on offer is **span-internal availability of the promissory verb**, and nothing in `E03-03`'s ruling is narrowed. **FORCING FUNCTION: a warranty segment whose OWN SPAN carries the warranting verb** — that is the instance that would test the axis from the keeping side and show whether a rule is owed, and the 22-segment stem figure says such segments are common even though none has yet been drawn. **Measured, and the two figures are NOT summable**: the warranting stem occurs in 22 segments across 9 documents (`C02` `C03` `C13` `C14` `C15` `C20` `C22` `E03` `E08`) — universal boilerplate — while the orphan sub-shape this ruling actually decides is 4 segments across 3 documents. **Why a row and not an amendment**: the 22 are overwhelmingly stem-inside segments this ruling says nothing about, and drafting a rule from one instance of a 4-segment class is what §22.1 refused; so the ruling stays case-law in the exclusion's own log entry on `C14-139`'s precedent. **`C03-132` is reported as a CONTRAST and NOT RULED** — item (ii) of the same list, *"(ii) Services provided hereunder will be **performed**…"*, is an agentless performance PASSIVE (§3.5.3's shape, which `C04-03`/`C14-05` are locked on), not a copular quality predicate, so the sibling does not corroborate the exclusion and its own disposition is untouched. **Costs nothing to leave open and moves no published figure either way** — an exclusion adds no item, stales no cassette and touches no scored clause. **RECORDED 2026-12-08: THE REVIEWER'S F39 RULING ON `C14-080`. NEW DATED TEXT; NOTHING ABOVE IS REWRITTEN.** TOUCHED BY `C14-080` (OPENED BY batch 7's draw, standard-queue position 3, HELD at the batch-7 lock as escalation 2 of 2); this row's own OPENED BY (`C03-131`, 2026-10-08) is unchanged. **Ruling: COUNT IT, CASE-LAW ONLY.** The warranty in `C14-080`, whose OWN span carries the warranting verb with obligor `Contractor` and obligee `NICE` inside it, is an obligation-bearing clause. **This is a ruling on THAT SPAN ONLY. It is NOT a §2 amendment**: no rule text is added or changed, the guideline stays v0.68, and no new row is opened. This row's caveat stands — the `C03-131` ruling is NOT that warranties are not promises. **The other promissory-stem matches in the pool are NOT decided** (21 or 23, depending on how the two negated disclaimers `C15-061` and `C20-009` are treated). **Reopen triggers:** this is to be reopened as a §2 amendment if a second warranty segment is drawn, or at the freeze pass, whichever comes first. **Locked:** `C14-11` [23:321], `MUST` / `REPRESENT` (in taxonomy, no `action_not_in_taxonomy` tag) / `Contractor` → `NICE`; and `C14-12` [705:749], *"and Contractor shall notify NICE accordingly"*, `MUST` / `NOTIFY` / `Contractor` → `NICE`. **Facts recorded, no recommendation:** (i) `C14-11`'s temporal is `null` with NO tag, on the `C04-14` / `C04-15` / `C17-03` precedent — *"for the Warranty Period"* is a single named period, §3.7's `DURING` needs two bounds, and NO NEW ENCODING WAS RULED; the phrase is recorded in the item's notes. (ii) `C14-12`'s if-clause, *"if Contractor cannot obtain warranty service for same from the supplier"* (offset 632), lies OUTSIDE its span and is recorded in notes only, per §3.8's within-span requirement; `conditions` is `[]`. (iii) **A disclosed cost, with no ruling:** of those precedents, `C04-15` and `C17-03` were pre-registered Tier-1 BY-DESIGN ZEROS — in this guideline's own words, *"**`C04-15`** and **`C17-03`** are `MISSED` on 3/3 with an **EMPTY failed-clause list**, and that absence IS the predicted mechanism — `UNMAPPABLE_TEMPORAL` rejects the WHOLE candidate, so nothing aligns and there are no clause-level failures to report"* — so `C14-11` may join that class when it is eventually recorded. **Recording:** none; no cassette exists for `C14-080` (deferred to the freeze-pass re-record by ruling), so both items are cassette-unscoreable and no criterion-2 figure moves (`6/18`, `9/33` unchanged; cassette-unscoreable 44/77 → 46/79). The fourth cell below still reads as written on 2026-10-08 for `C03-131` and is not edited. | no — the segment is excluded whole, so nothing was ever recorded | `evals/goldens/batch06/exclusions.json`, entry `C03-131` |
| **F40** | §6.1's run-count rule at **n = 1**, and the reasoning-token margin that produces it; the single-run items `C04-10` and `C04-11` | **DOES A SINGLE-RUN ITEM COUNT AS UNSTABLE? OPENED 2026-10-09 BY `C04-144` AS AN OBSERVATION, AND DELIBERATELY NOT ANSWERED — NO SCORER CHANGE IS MADE HERE.** §6.1 says such an item *"is always counted unstable"*, but `report.modal_outcome()` computes `unstable = len(set(outcomes)) > 1`, so at n = 1 it returns **`unstable=False`** — verified by execution (`n=1 -> False`; `n=2` split `-> True`). `C04-10` and `C04-11` are therefore reported **STABLE off a single run**, which asserts more than the evidence supports and **rounds in the pipeline's favour, the one direction §6.1 says not to round in**. **NOT a violation of the rule as written**: that clause is textually bound to §6.1's own n = 2 tie-break sentence (*"Tie-breaking is unavailable at n=2 by construction"*), and G2's worst-outcome rule correctly does NOT fire at n = 1 because there is no tie. **§6.1 simply never contemplated n = 1** — its worked instance is `C17-021` at n = 2, and `cassette.load()`'s own error text says a stability number *"must never be produced from fewer"* than three runs. **WHY THIS IS AN OBSERVATION ROW AND NOT A FIX: `modal_outcome` is the SCORING INSTRUMENT**, shared by criterion 2 and by `unstable_count`, so changing it retroactively alters what every published stability figure meant — F37's posture exactly, where §4.2's rule was correct and one of its two consumers had never received it. **THE MECHANISM BEHIND THE SHORT RUN IS MEASURED, not inferred**, from `C04-144`'s own successful run-1 cassette: `completion_tokens` **3072** — the PROVIDER DEFAULT, since `groq.complete()` sends no `max_tokens` at all — of which `reasoning_tokens` **2749 = 89.5%**, leaving **323 for content, a 10.5% margin**. Run 2's reasoning trace consumed the whole budget, which is what an empty `failed_generation` reports. The segment is at the **97.4th percentile** of pool length (1,787 chars against a median of 563) and carries 3 redaction markers. **THIS INVERTS THE `C17-021` READING AND THAT IS THE SUBSTANTIVE HALF**: there, runs 1-2 succeeded and run 3 failed three times, so the failure looked stochastic; here **two consecutive 400s on a byte-identical request** say the failure is the NORMAL outcome and **run 1 was the lucky draw** — so §6.1's class now holds one stochastic instance and one structural one, and a future reader must not assume a retry would have helped. **FORCING FUNCTION: a second item scored at n = 1**, or any decision that would publish a stability figure over single-run items. **Costs nothing to leave open today**: both items are `MISSED` on their one run, so no stability claim rests on the `unstable=False` value, and §6.1's disclosure (G5) names both by id with the reason inline.  **RULED 2026-10-10 — REPORT-ONLY. `modal_outcome` IS NOT CHANGED**, so every published stability figure keeps meaning what it meant, and this row's own reason for being an observation rather than a fix is adopted as the ruling rather than merely noted. The strict reading it implies is **published as a disclosed reading in the dated Status line**: requiring `FULLY_CORRECT` on 3 of 3 runs rather than a modal majority reads **`3/18 = 16.7%`** — the three members lost being `C02-01`/`C02-02`/`C02-03`, all `MISS/FULL/FULL` and all on ONE segment. **It is the only lever that moves the figure DOWNWARD and the largest single mover, which is why it is disclosed rather than left to be rediscovered**, and it is explicitly NOT the criterion. Holding n = 1 out of scoring instead would read `6/17 = 35.3%`, also a dated reading only. | yes — 1 of 3 runs; run 3 NOT attempted, no request parameter changed (§6.1) | `evals/harness/run_scoring.py` `SHORT_RUN_REASONS['C04-144']`; `evals/recordings/batch0506/RESULTS.md` findings 2b-2c |
| **F41** | `C04-03`'s gold temporal against §8.9's own `on` row; the unnamed `_BY_RE` preposition gap | **IS `C04-03`'s `BY` ANNOTATION CONFORMING, AND IF SO WHAT NAMES THE GAP THAT QUARANTINES IT? OPENED 2026-10-10 BY THE QUARANTINE INVESTIGATION AND DELIBERATELY NOT ANSWERED THERE. THIS IS A CONFORMANCE QUESTION ABOUT AN EXISTING TAG, NOT A REQUEST TO MINT ONE**, so it is compatible with the same session's ruling that no tag is minted. The contract writes **`on the Delivery Date ("Delivery")`** — verbatim, grounded at tier `EXACT` on 3 of 3 runs — and gold annotates **`BY` + alias `"the Delivery Date"`** with **no tag at all** (its only tag is `corpus_artifact_in_span`, a `CORPUS_DEFECT`, which ENTERS §9.1's denominator). **Verified by execution through the production classifier with a two-sided known-answer gate: `on the Delivery Date` → `None`, while `by the Delivery Date` → `BY "the Delivery Date"`. So gold's own form is REPRESENTABLE and ONE PREPOSITION blocks it** — §8.6/§8.9/§8.13's reachability family, not F25's representational one. **THREE READINGS, NONE SELECTED.** (1) `BY` is right and the gap is **unnamed**: *"the Delivery Date"* is a defined **date**, not an event trigger, so §8.9 — whose rule and whose gap-table row are both about **triggers** — does not govern, and what blocks the item is an unnamed `_BY_RE` preposition gap, a sibling of `within_preposition`. (2) §8's gap table governs on its literal terms (it lists `on` among the rejected prepositions) and §8.9 maps `on` → `after`, so gold is **non-conforming** and the item owes `relative_trigger_preposition` — a `REACHABILITY`, i.e. **excluding**, kind, so the item would leave the in-force denominator for a reading of **`6/17 = 35.3%`**, MEASURED by a real run rather than projected. (3) Neither: `BY` means *no later than* where the contract says *on*, so recording it as `BY` **widens** the permitted window, which is §9.1 ground 2's unfaithfulness shape rather than any gap at all. **COST STATED BOTH WAYS so the row cannot be read as cost-free: leaving it moves nothing today (the figure already counts the item as a failure in the denominator), and ruling (2) LOWERS the denominator by one, which is the §3.6 monotone-widening direction a ruling must not take silently.** **FORCING FUNCTION: a second locked item whose temporal is a defined DATE reached by a preposition `_BY_RE` rejects** — which would separate reading (1)'s unnamed-gap claim from reading (2)'s non-conformance claim, since one instance cannot. Deliberately **not sized pool-wide**: a corpus sweep is §10 work for its own session, and this row joins the zero-spend sizing already queued for the freeze pass. **OPEN**  **RULED 2026-10-19 — THE ROW STAYS OPEN: NO TAG IS MINTED AND THE ITEM IS NOT RESTAMPED. The conform path is now MEASURED rather than argued, on a scratch copy of the goldens against the real cassettes and a real database with the repo untouched, and the two mechanisms SEPARATE CLEANLY — which the row's reading (2) did not distinguish.** **Tag only, stamp HELD:** in-force criterion 2 `6/18 = 33.3%` → **`6/17 = 35.3%`**, all-items **`9/33 = 27.3%` UNCHANGED**, and the item is **still scored** (33 scored / 36 cassette-unscoreable). **Tag PLUS restamp:** in-force **`6/17 = 35.3%`** — the same figure — but all-items moves **`9/33 = 27.3%` → `9/32 = 28.1%`** and the item **leaves the scored population entirely** (32 scored / 37 unscoreable). **So the restamp buys NOTHING on the in-force criterion and costs an all-items movement earned purely by dropping a FAILURE out of the denominator** — a figure improving for no improvement, which is the shape F19 and F1 both refused. **CONSEQUENCE FOR WHOEVER RULES THIS ROW: if reading (2) is ever adopted, the precedent-consistent form is TAG WITHOUT RESTAMP** (`C11-01` v0.52's record-only correction; `C11-02`/`C04-06` v0.54 keeping `v0.53`), **and that is affordable here in a way it usually is not** — `C04-087` backs **only** `C04-03`, verified by enumerating the committed items rather than assumed, so there is no §22.3 validity transfer to a sibling and a restamp would stale 3 cassettes for one item. **WHY IT STAYS OPEN ANYWAY, stated so the measurement is not mistaken for a ruling:** the forcing function above is unmet, §22.1 forbids ruling a kind on a sample of one, the conform direction LOWERS the denominator (§3.6's monotone-widening hazard), and **reading (3) is live and unexamined** — `BY` means *no later than* where the contract says *on*, so gold may be UNFAITHFUL rather than merely untagged, a question that outranks the tagging one and that neither reading (1) nor (2) addresses. **RECORDED 2026-12-22: FACTS FROM A READ-ONLY REPLAY. NOTHING ABOVE IS REWRITTEN; NO RULING; NO TAG ADDED; NO VERSION BUMP.** A real `run_scoring.run()` replay (placeholder key, no model call; it reproduces in-force `9/28` and all-items `12/55`) read every quarantine record in the 13-segment recording pass. **Eight items miss on 3 of 3 runs for one compile-stage reason:** the candidate was extracted at IoU ≥ 0.94 and then quarantined with `failure_reason` `UNMAPPABLE_TEMPORAL` (all 24 records; the loops ended `REPAIR_MADE_NO_PROGRESS` or `REPAIR_BUDGET_EXHAUSTED`). **Five of the eight carry no temporal gap tag: `C02-06`, `C04-18`, `C14-04`, `C14-10`, `C14-11`.** Only `C14-10` and `C14-11` are in §9.1's in-force denominator. (`C14-04`'s gold temporal is `BY "the new requested Due Date"`, this row's shape; its quarantined `temporal_raw` reads `'Due Date'` or `'at the new requested Due Date'`.) The other three (`C02-07`, `C04-08`, `C22-02`) already carry a temporal tag. **Whether to tag the five is a QUESTION QUEUED FOR THE FREEZE PASS, not decided here.** Tagging would move §9.1's in-force denominator by kind, so the question carries §3.6's monotone-widening hazard. Full record: `docs/TECH_DEBT.md` (2026-12-22). | yes — `C04-087`, 3 of 3 runs, all `EXTRACTED_THEN_QUARANTINED` at IoU 0.988 | `evals/goldens/holdout/quarantine/README.md` §2a and §4; `apps/brain/tests/evals/test_quarantine_investigation.py` |
| **F42** | `prompts/extraction/v4.yaml`'s `user_template` (and any future prompt version derived from it) | **STRIP CHANGELOG / NON-INSTRUCTION TEXT OUT OF `user_template` BEFORE ANY REGISTRY FLIP. OPENED 2026-12-07; NEW ROW, NO OTHER ROW EDITED, NO VERSION BUMP.** `v4.yaml` lines 227-235 (`- version: v4` … `NOT activated in registry.yaml.`, 438 bytes) are indented inside the `user_template: |` block scalar, so `yaml.safe_load` makes them part of the user message on every `v4` call. This is established by parse plus the loader code path, NOT by recorded requests, because cassettes do not store requests: `registry.load()` reads `data["user_template"]` (`registry.py:79`) and `render()` formats it (`registry.py:115`), and both probe injectors do the same. `v1`-`v3` and both repair prompts are clean. **A cleaned candidate is a NEW prompt version and needs its own validity ruling (§22.3)**, because removing the text changes the prompt as sent, and evidence measured on `v4` (the conditions probe and the F34 temporal probe) was measured WITH it. **NOT a prerequisite for the F14 `v5` probe:** `v5` deliberately retains the text byte-identically, by reviewer ruling, so that `v5` stays `v4` + F14 only. **OPEN** | no gold cassette is involved (all gold cassettes are `v3`, which is clean); `v4`/`v5` probe cassettes were and would be recorded with the text | 2026-12-07 F14 `v5` review; `docs/TECH_DEBT.md` 2026-12-07 user_template entry |

**PRECEDENCE, set at v0.52 and stated here rather than left to the row order: F16 outranks
every other open entry, including F5, F6, F9, F10 and F12.** Those five are genuine two-sided
design questions — a breadth audit, a depth convention, a tag `kind` axis, a reporting
classification, an accept-set scope — and each may legitimately take a session to think about.
**F16 is not a design question. It is a broken invariant with a reproducible failure**, and
until it is resolved no figure this queue produces can be confirmed by running the harness,
including the figures the other entries' rulings would move. A queue whose entries cannot be
measured is back to *"it is mentioned somewhere"*, which is the condition §10.1 was created to
end.

**F5 AND F12 RULED 2026-09-18 (v0.58) — two of those five are now closed, and both were closed
using exactly the capability F16 restored**: F12's zero-cost claim and F5's `3/9 → 5/9` are each
confirmed by a real `run_scoring.run()` rather than computed by hand, which is the first time a
queue ruling's cost has been measured rather than argued. **Three genuine design questions
remain open: F6, F9, F10.**

**F9 AND F10 RULED 2026-09-18 (v0.59, §8.10) — of the five design questions that stood open at
v0.52, ONE remains: F6.** F9's cost was likewise confirmed by a real `run_scoring.run()` before
and after (`3/9 = 33.3%` → `3/10 = 30.0%`), so every queue ruling since F16's fix has been
measured rather than argued. **The queue did not shrink by two, though, and saying so plainly
matters more than the tally: F9 opened F17 and F18**, both of them real and both filed with
their numbers already measured rather than as vague follow-ups. F6 stays blocked on §9.4's
missing anchor field, which is unchanged by this ruling.

**F16 RESOLVED 2026-09-16 (see the F16 row above for the fix and the real-run confirmation).**
Every other entry in this table can now be measured by running the harness rather than computed
by hand — this precedence note stays as written above because it correctly described the state
between 2026-09-05 and 2026-09-16, not because it is still true.

**Ordering note — SUPERSEDED v0.48, and its factual error is corrected below rather than edited
away.** It read: *"F3 is the only entry that is both cassette-backed and a rule conflict rather
than an item fix… F3, F7, F8 and F11 form one cassette-backed freeze-pass batch — their items
(`C04-139`, `C04-117`, `E01-047`, `C10-016`) restamp on any outcome that changes a field or a tag,
so §22's blocker attaches to each."* **Two of those four segments were never recorded.** It also
correctly noted that F7 and F8 were RULED (v0.47) with only the restamp outstanding while F3 and
F11 were not ruled at all — that distinction was right, and all four are now ruled and executed.

#### CASSETTE-BACKED TABLE CORRECTION (v0.48) — checked against the directory, not against this table

`apps/brain/evals/cassettes/gold/` holds **12 segments**: `C02-021`, `C03-192`, `C04-087`,
`C04-117`, `C11-094`, `C14-076`, `C17-021`, `C17-066`, `C22-048`, `E01-047`, `E03-005`, `E07-010`.
These are **exactly the 12 segments of the 18 v0.28 batch-1/batch-2 items**. **No batch-3 item has
a cassette.**

| entry | item(s) | segment | table said | actually |
| :--- | :--- | :--- | :--- | :--- |
| **F3** | `C04-04`, `C04-05` | `C04-139` | cassette-backed **yes** | **NO** — never recorded |
| **F7** | `C04-02` | `C04-117` | yes | **yes** ✓ |
| **F8** | `E01-01` | `E01-047` | yes | **yes** ✓ |
| **F11** | `C10-01` | `C10-016` | cassette-backed **yes** | **NO** — never recorded |

**This table contradicted a live rule section for two versions.** §3.6.1's own v0.44 text already
says, in terms, *"For `C10-01` and `C10-02` there is no prediction in existence — `C10-016` was
never recorded."* The queue was written from the session record rather than from the artifact, and
the artifact was right. **Consequence for how the batch was executed: §22's conforming blocker
attaches to F7 and F8 ONLY.** F3 and F11 were free — the same footing as F2 and F6 — and were run
first for that reason, so that the two genuinely blocked entries were the only ones staling
anything.

**A general lesson worth more than the correction, and it is Standing Principle 7's shape applied
to a document rather than to a detector.** §10.1 exists because *"it is mentioned somewhere"* is
not tracking — and this table, the fix for that, then carried a wrong fact about its own items for
two versions because nobody listed the directory. **Whenever a queue row asserts a property of an
artifact (`cassette-backed?`, run counts, stamps), that property is re-derived from the artifact at
execution time, never trusted from the row.** Both corrections in this batch — this one and F8's
two-tags-not-one — were found that way and by no other means.

**Execution order used (v0.48): F3 → F11 (free) → F8 → F7 (cassette-backed).** F10's
`action_not_in_taxonomy` classification landed with F8/F11 rather than after them, so that the two
rulings applying that tag never shipped into an unclassified reporting slot.

**Why F7–F10 exist as queue entries at all (added v0.46).** The §8 tag-vocabulary review was
triggered by `GAP_AGREEMENT_DESIGN.md` §4's `G = 6/31 → REDESIGN` band. **That trigger no longer
holds**: §5.1's two-predicate ruling recomputed `G` at **4/26 → DIAGNOSE**, so the review runs at
DIAGNOSE strength — *"§8's tag vocabulary needs review"* — and not at the REDESIGN strength it was
scoped under. The de-escalation is recorded rather than assumed, and it is the band that moved,
not the appetite. The review's one immediately-actionable finding is already closed in §8.2 above;
what remains is queued here instead of being decided in the same pass, because F7 and F8 are
reviewer rulings on genuinely two-sided criteria and F9 is a design question about the vocabulary
as a whole.

#### 10.1.1 F3 — §3.6.1 conflicts with §4.3.2's shared-root naming convention (found 2026-09-01, NOT resolved)

**The conflict, stated as a contradiction rather than as a defect in either rule.** `C04-04`
holds `action = USE` and `object_class = self_compliant_use`.

- **§3.6.1 (v0.44, RETROACTIVE)** forbids `object_class` carrying material whose content is
  already the value of clause 2. `use` is `USE`. The label violates it.
- **§4.3.2 (v0.37)** *requires* the `self_` / `third_party_` prefixes over a **shared root** so
  flow-down splits land on visibly parallel labels, and `OBJECT_CLASS_INVESTIGATION.md` §9.5
  leans on this very pair as the distinction head-only matching would destroy.

Both are live rules, both are cited by the item, and they cannot both be satisfied.

**It is asymmetric, and that is the diagnostic detail rather than a curiosity.** The sibling
`C04-05` holds `action = ENSURE` against `third_party_compliant_use` and is clean, because `use`
is not `ensure`. So §4.3.2's shared root collides with §3.6.1 on **exactly one half of a split
pair** — whichever half's own action verb happens to equal the root. **This is not specific to
`C04-04`: any future §4.3.2 split whose root is a taxonomy verb reproduces it**, which is why
this is filed as a rule conflict rather than as one item's label.

**Why the v0.44 §10 re-check did not catch it, consistent with its own caveat.** That screen
already carries a Standing Principle 7 note calling itself *"a lower bound, not a census"* after
missing `C10-02`'s `_listing`. This is a **second** miss by a different mechanism: the screen
looked for *restated material*, and `self_compliant_use` reads as a purpose-built §4.3.2 label
rather than as a restatement. Two independent misses by one screen is the stronger signal — the
screen's stated limitation is real and should not be relied on for the freeze pass.

**Three options, none pre-selected, and their costs differ enough that the choice is real.**

1. **Narrow §3.6.1 to exempt a root that §4.3.2 mandates.** Cheapest — no item changes, no
   cassette stales. But it puts a named exception into a rule whose whole force is that it is
   categorical, and §3.4's history with exactly that move is on record.
2. **Amend §4.3.2 to require a root that is not a taxonomy verb.** Keeps §3.6.1 categorical and
   fixes the class rather than the instance, but it is a **forward** rule that leaves `C04-04`
   needing a restamp anyway, and it constrains label choice on a field §3.6 otherwise leaves open.
3. **Restamp `C04-04` alone.** Treats it as one bad label — but the asymmetry argument above says
   it is not, so this is the option most likely to be re-litigated at the next flow-down split.

**Do not resolve this outside the freeze pass.** `C04-139` **is** cassette-backed, so an item
change here is a conforming event with §22's blocker attached.

#### RESOLVED v0.48 — ruled as option 2, with option 3 subsumed; and TWO factual errors above are corrected

**Ruling: §3.6.1 does not yield. §4.3.2's root choice does.** The amendment, both restamps and the
full reasoning live in **§4.3.2**, because what changed is that section's naming convention and
not §3.6.1. In short: §3.6.1 is a categorical correction of an *instrument* defect and stays
categorical — option 1 was refused because exempting the split half would bless the double-scoring
rather than remove it, and §3.4's history with named exceptions is on record. Option 3 is
subsumed: this section already observed that option 2 *"leaves `C04-04` needing a restamp anyway."*

**Error 1 — §4.3.2 does not *require* the shared root; it RECOMMENDS it.** The paragraph above
says *"§4.3.2 (v0.37) **requires** the `self_` / `third_party_` prefixes over a **shared root**"*.
§4.3.2's own heading reads *RECOMMENDED, not mandatory*, and its closing sentence repeats it.
`OBJECT_CLASS_INVESTIGATION.md` §11 carries the identical misstatement. **A recommendation cannot
contradict a categorical rule — it yields by construction — so the conflict was never between two
mandates**, but between §3.6.1 and one *root choice*. The substance survived the correction; the
framing did not.

**Error 2 — the option costs were stated against a false premise about cassettes.** *"`C04-139` is
cassette-backed"* is **wrong**: the segment was never recorded (see the cassette-backed table
correction in §10.1). F3 was therefore free, and was executed before the two genuinely
cassette-backed entries for exactly that reason.

**The asymmetry argument above is CONFIRMED, not weakened, and the class stays real at one
member.** A screen over all 32 locked items — validated against 12 known answers first, and
corrected twice before it was trusted — finds `C04-04` to be the **only** §3.6.1 slot violation in
the set. But the set's *other* live §4.3.2 application very nearly reproduced it: `C22-02` reduces
to one item only because §3.2.1 excludes its self-performance half, and `GRANT` **is** a taxonomy
verb, so had that half survived, `self_…_grant` / `third_party_…_grant` would have collided
identically. Filed as a rule, on one instance, for that reason.

**And a finding that made the ruling cheap.** `C22-02` was annotated at `v0.38` — *after* the v0.37
convention — with **no prefix, no shared root, and no citation of the convention at all** — and is
`reviewer_status: APPROVED`. The one other application of §4.3.2 declined its naming convention
outright and passed review. That is direct evidence the convention is optional in practice, which
is what a ruling making it yield needs.


### 10.3 F31's consolidation pass — the stratum-artifact verdict is NOT MEASURABLE, and three class sizes (v0.66)

Executed to F31's design, which was **fixed before any row was looked at**. No item is added,
restamped or re-authored; no cassette is staled; no annotation rule changes; and no published
figure moves — in-force criterion 2 holds at `5/10 = 50.0%`, all-items at `7/15 = 46.7%`,
`K` at `14/32`, `A` at `7/27`, confirmed by a real `run_scoring.run()` before and after rather
than hand-computed. The two screens are preserved at
`apps/brain/evals/goldens/holdout/consolidation/`.

**F31's own denominators and H₀ shares REPRODUCE EXACTLY and are the gate, not an output**:
batches 1–4 touch **33 hard / 40 standard = 73** segments (H₀ hard share `0.452`), all five touch
**42 / 40 = 82** (`0.512`). Stratum is read as a **document** property (`xref_pct ≥ 20`), the way
`corpus.build_pool()` reads it, and cross-checked against all 200 draw-queue entries with **zero**
disagreements. F32's five composite `segment_id`s are gated **two-sided** — all five resolve
stripped, none resolves unstripped — so the defect F32 records cannot silently return.

#### 10.3.1 THE UNATTRIBUTABLE COUNT, REPORTED BEFORE ANY SPLIT (F31(e))

F31 names only **F17, F20 and F21** as unattributable and leaves the general criterion to be
stated. Two readings of *"the stratum of the item or segment that opened it"* are defensible from
F31's own text, and **they are not nested** — F13 is attributable under one and not the other, so
neither is a loosening of the other:

- **LOCUS** — attribute when the row's own `item(s)` column names a specific gold item or segment,
  or several all in one stratum. *"Whole set"*, a bare instrument/reporting layer, and a locus
  spanning **both** strata are unattributable (F31(e) forbids forcing a mixed locus into one).
- **STRICT** — attribute only when the question was raised **by drafting work on a segment**: its
  annotation, exclusion or §2.7 disposition. A row raised by a screen, a ruling on another row, a
  scoring run, a report layer, the harness, a review of this document's own rule text or tag
  vocabulary, or a reviewer sequencing decision is unattributable. **This is the reading F31
  itself applies**, in both directions: F21 (*"OPENED v0.63 BY §8.12's RULING"*) is named
  unattributable, while F27 — a pure **tooling** defect — is counted among batch 5's rows because
  it was *"FOUND WHILE DISPOSITIONING `C04-144`"*.

| rule | unattributable | of | F31's gate |
| :--- | :--- | :--- | :--- |
| LOCUS | **14** | 32 | **> 10 → NOT MEASURABLE FROM THIS SET** |
| STRICT | **22** | 32 | **> 10 → NOT MEASURABLE FROM THIS SET** |

**THE MEASURED POPULATION IS THE QUEUE AS IT STOOD WHEN THE PASS RAN — F1–F32 — AND F33 IS
EXCLUDED AS THIS PASS'S OWN OUTPUT.** Counting a row the pass itself opened in the pass's own
denominator is circular, and it is the same discipline F31(d) states one level up for the
batches-1–4 scope. The exclusion is **declared in code** (`OPENED_BY_THIS_PASS`) and gated, so the
coverage check still fails loudly if a row is added to §10.1 without being either classified or
declared — which is how F33 was caught trying to enter its own denominator.

**THE VERDICT IS THEREFORE `NOT MEASURABLE FROM THIS SET`, and it does not depend on where the
line between the two readings is drawn** — both exceed F31's threshold, which was fixed in advance
precisely so it could not be tuned after the count was known. F31 states that this *"is a
legitimate verdict and not a failure to reach one."*

**A SECOND, INDEPENDENT GROUND, and it is the stronger of the two: the two readings disagree on
the DIRECTION of the batches-1–4 deviation.** Under LOCUS the hard share is `7/10 = 0.700`
(deviation `0.248` **above** H₀); under STRICT it is `0/3 = 0.000` (deviation `0.452` **below**).
Both land outside F31(c)'s ≤0.20 band, in **opposite directions** — a hard excess under one reading
and a total hard absence under the other. A measurement whose sign flips with a defensible
re-reading of its own attribution criterion is not measuring the thing it was built to measure,
and that holds even if the unattributable count had come in under the gate.

**WHY THE ATTRIBUTION IS CONFOUNDED WITH THE ERA, WHICH IS THE SUBSTANTIVE FINDING UNDERNEATH BOTH
GROUNDS: the explicit `OPENED <date> BY <segment>` convention BEGAN WITH BATCH 5.** Every row from
F24 on carries it; **not one** of F1–F23 does, and their origins have to be reconstructed from
their cited sources — which are overwhelmingly screens, rulings, audits and reviews, because that
is the kind of work those sessions did. So *"was this row opened by a hard segment?"* cannot be
separated from *"was this row opened by annotation work at all?"*, and the one stratum whose
batch was pure annotation is exactly the one under test. **This is a property of the record, not
of the strata**, and no re-reading of the existing rows can remove it.

**WHAT WOULD MAKE IT MEASURABLE, so a future session does not re-run an instrument that cannot
answer**: the `OPENED BY` convention applied prospectively, to **both** strata, for a batch drawn
with both. That is a forward record-keeping change, not a re-reading — and, per F31(4), it does
not licence a draw.

#### 10.3.2 Per-row attribution

Reported in full so any single row can be falsified without re-deriving the rest.
`segments appearing in more than one batch` are listed once, against the batch that consumed them.

| row | LOCUS | STRICT | batch | basis |
| :--- | :--- | :--- | :--- | :--- |
| F1 | standard | — | b01/b02 | column names 3 items; opened by the v0.33 failure-driver SCORING RUN |
| F2 | hard | — | b03 | column names 1 item; opened by the v0.45 re-validation SCREEN |
| F3 | hard | — | b03 | column names 2 items (one segment); same screen |
| F4 | standard | — | b02 | column names 1 item; opened by §22.1's cassette-staleness DECISION |
| F5 | — | — | — | *"whole set"*; `OBJECT_CLASS_INVESTIGATION`'s set-wide AUDIT |
| F6 | standard | — | b02/b03 | column names 3 items; §3.6's v0.45 depth-convention REVIEW |
| F7 | hard | — | b02 | column names 1 item; the v0.46 §8 REVIEW |
| F8 | hard | — | b01 | column names 1 item; the v0.46 §8 REVIEW |
| F9 | — | — | — | *"whole set"*; the v0.46 TAG-VOCABULARY REVIEW |
| F10 | — | — | — | *"n/a — reporting layer"* |
| F11 | hard | — | b03 | column names 1 item; §8.3.2's RE-CHECK |
| F12 | — | — | — | *"whole set"*; the v0.48 F3 RULING (a screen's scope) |
| F13 | — | standard | b01 | *"whole set"*, but surfaced BY THE COLD ANNOTATOR in `C11-094` item 2's notes |
| F14 | — | standard | b02 | *"whole set"*; opened during `C14-076` candidate 2's ESCALATION |
| F15 | — | standard | b02 | *"whole set"*; the same escalation |
| F16 | — | — | — | *"whole set"*; a HARNESS defect |
| F17 | — | — | — | instrument layer; **F31(e) names it** |
| F18 | hard | — | b01 | *"`E03-01` today; the `WITHHELD_VALUE` kind generally"*; the v0.59 F9 RULING |
| F19 | hard | — | b01 | column names `E03-01`; the v0.60 F18 RULING |
| F20 | — | — | — | the `G` instrument; **F31(e) names it** |
| F21 | — | — | — | a TAG and an AXIS, no item; the v0.63 §8.12 RULING; **F31(e) names it** |
| F22 | — | — | b03/b04 | its 3 logged items span **both** strata, plus *"the whole 8-item class"* |
| F23 | hard | — | b05 | *"`E02-02` today"*; the v0.65 §8.13 RULING — and **F31(3) does not count it among batch 5's** |
| F24 | hard | hard | b05 | *"OPENED … BY `E03-046`'s EXCLUSION"* |
| F25 | hard | hard | b05 | *"OPENED … BY `C10-025`'s ANNOTATION"* |
| F26 | hard | hard | b05 | *"OPENED … BY `E03-022`'s ANNOTATION"* |
| F27 | hard | hard | b05 | *"FOUND … WHILE DISPOSITIONING `C04-144`"* |
| F28 | hard | hard | b05 | *"OPENED … BY `C04-144`'s ANNOTATION"* |
| F29 | hard | hard | b05 | *"OPENED … BY `C04-144`'s ANNOTATION"* |
| F30 | hard | hard | b05 | *"FOUND … AT `C04-144` SENTENCE B"* |
| F31 | — | — | — | the draw itself; a reviewer SEQUENCING decision |
| F32 | — | — | — | a field CONVENTION spanning batches 1/3/4/5 |

#### 10.3.3 TWO ARITHMETIC CORRECTIONS TO F31'S OWN TEXT

Both are dated records left as written; these are the corrections, and the count was arrived at by
**counting the table**, never by inheriting F31's figure.

1. **The queue holds 32 live rows, not 34.** F31(3) says batch 5 *"opened 7 of the queue's 34
   rows"*. The queue is `F1`–`F32` with no gaps — **32** — plus one struck-through superseded `F9`
   duplicate, so **33 physical rows**; a later 5-column audit sub-table repeats four row labels
   and is not the queue. Neither 32 nor 33 is 34, and at the time F31 was authored `F32` did not
   exist, so the live figure was 31. **The gate is unaffected**, because F31(e)'s thresholds are
   absolute counts rather than shares — which is itself why they were specified that way.
2. **F31(3) and F31(d) disagree with each other about which rows batch 5 opened.** (3) says
   *"7"*; (d) says *"F24–F31 were opened by batch-5 segments"*, which is **8** and includes `F31`
   itself — a reviewer sequencing decision no segment opened, and `F32` was opened by this
   measurement's own denominator computation. **(3)'s count of 7 is the correct one** and is what
   this pass gates on: exactly `F24`–`F30`. (d)'s *"F24–F31"* reads as era shorthand; its
   load-bearing instruction — that a batches-1–4 denominator may only be paired with
   batches-1–4-opened rows — is untouched and was followed.

#### 10.3.4 F25, F28 and F29 SIZED SEPARATELY (F31(2))

Three mechanisms, three sweeps, three numbers, **never summed**. Each detector is gated on named
known answers before any count is read off it, the pool rebuild to 1,547 is its own gate, and
every hand reading override is **published with its error rate** rather than patched into the
pattern (§8.8.4's discipline). The classes are **not disjoint** at segment level and that is
disclosed rather than asserted away: `C17-040` carries both an F25 interval and an F29 standard.

| row | mechanism | adjudicated size | raw / caveat |
| :--- | :--- | :--- | :--- |
| **F25** | temporal **FORM** gap in `DuringTemporal`'s `{start: DateRef, end: DateRef}` | **16 sentences / 16 segments / 11 documents** (0.5% of 3,066 modal-bearing pool sentences) | raw flag 17 at a **1/17 = 5.9%** override rate |
| **F28** | action **SLOT** gap in `Obligation.action` | **5 segments / 4 documents** | raw flag 11 at a **6/11** override rate; the sentence-scoped figure is **4 and misses F28's own founding instance** |
| **F29** | a missing **FIELD TYPE** — no slot at all | **71 sentences / 66 segments / 16 documents** (2.3%) | `commercially reasonable efforts` ×27, `best efforts` ×13, `reasonable commercial efforts` ×12, `reasonable efforts` ×7, `good faith efforts` ×4, `diligent efforts` ×4, `all reasonable efforts` ×2, `commercial efforts` ×2 |

**F25 — AND A METHOD FINDING THAT CONSTRAINS ANY FUTURE KIND RULING FOR IT.** `_DURING_RE` requires
`during <ISO>..<ISO>`, so **no natural-language `during` phrase matches it at all** — date-bounded
and event-bounded alike, verified by execution. So `_classify_temporal() is None` **cannot
discriminate F25's representational gap from a reachability one**, and F25's `REPRESENTATIONAL`
classification rests — correctly — on the AST's date-pair shape rather than on the classifier's
output. The sharper statement is that an event-bounded `during` trips **both** gaps at once, so
whenever F25 is ruled, its kind cannot be read off the symptom. §8's existing
*"`during the Term` | `UNMAPPABLE_TEMPORAL` — `_DURING_RE` needs two ISO dates"* row is correct as
written and is **not** amended.
One hand override, published: **`C14-133`** (*"for the duration of the Warranty Period"*) bounds the
interval by a **defined period**, not an event or state — a resolved date pair could hold it — so it
is §8.12's `during the Term` family. The core class is overwhelmingly force-majeure and
state-suspension language (`for so long as` ×6, `for the duration of` ×5, `during the pendency of`
×2), across 11 documents, so it is an ordinary corpus construction rather than a `C10` peculiarity.

**AN ADJACENT CLASS IS REPORTED SEPARATELY AND DELIBERATELY NOT FOLDED IN: `until <terminus>`,
69 sentences / 68 segments / 18 documents at sentence granularity and **73 segments, 4.7% of the
pool** at segment granularity.** The segment figure **independently reproduces §8.9's own v0.34
data correction** — *"72 (4.7%) for `until <anything>`, every one carrying a modal"* — off by
one, identical percentage, from a separately written sweep over the same rebuilt pool. The delta
is disclosed rather than chased. Its own event/date split is **not measured here**: `until the
expiration or earlier termination of X` is genuinely both, and a count would be one hand pass's
opinion offered as a census.

**A CORRECTION TO THIS SECTION'S OWN FIRST DRAFT, STATED AS NEW TEXT BECAUSE THE WRONG VERSION IS
THE ONE A READER WOULD REACH INDEPENDENTLY.** That draft filed the class as an **end-only
`DuringTemporal`** gap — *"a pair with no end-only slot, so `until 1 July 2002` fails too"* — and
proposed it as a sibling of F25 and §8.11. **The mechanics are true and the conclusion does not
follow.** The governing slot is `RelativeToTriggerTemporal`, not `DuringTemporal`: **§8.9 already
rules this class**, annotating `until <X>` as `RELATIVE_TO_TRIGGER(before, X)` with
`relative_trigger_preposition`, and it measured the class at v0.34. So the IR **can** hold the
form, the failure is §8.9's REACHABILITY one (`_RELATIVE_RE` wants a literal `before`/`after`),
and the class is a sibling of §8.6/§8.9/§8.13 rather than of F25 — **the opposite of the first
framing**. Verified by execution: `until the Parties have reached agreement…` → `None`, while
`before …` → `BEFORE "the Parties have reached agreement…"`.

**THE ERROR WAS CAUGHT BY CHECKING A CLAIM THE DRAFT HAD ASSERTED WITHOUT CHECKING**, which is
the only reason it did not ship: the draft row said *"no locked item carries an `until` temporal
— checked against all 60 items' spans, not assumed"*, and the check **falsified it**. **`C04-06`
carries exactly that construction and annotates it §8.9's way** — *"reserves the right to defer
the inclusion … **until** the Parties have reached agreement on this matter"* →
`{RELATIVE_TO_TRIGGER, before, "the Parties have reached agreement on this matter"}`. A sentence
claiming its own evidence had been verified was the sentence that had not been, which is
Standing Principle 7 turned on a document rather than a detector.

**WHAT SURVIVES AS GENUINELY OPEN IS NARROWER, AND IS WHAT F33 ACTUALLY FILES: §8.9 rules the
DIRECTION, not the FIDELITY.** `until` marks the **terminus of a continuing state**; `before`
marks a **deadline**. For a terminus duty the two coincide, which is why `C04-06` reads
naturally. For a **continuing** duty (*"shall maintain insurance until termination"*) the
`before` reading loses the **continuity**, asserting a duty due at some point before the
terminus where the contract imposes one holding throughout. The terminus-versus-continuing split
across the 73 segments is **not measured here** either, on the same ground as the event/date
split. Cost today is **one locked item, `C04-06`, a terminus case where the reading holds**.

**F28 — THE SIZE IS SMALL AND THE WAY IT WAS NEARLY MIS-MEASURED IS THE FINDING.** F27's
`split_sentences()` defect breaks `C04-144` at its `[...***...]` redaction, and the two halves land
on opposite sides of the sweep's own filter: the fragment carrying `shall at its option` has **no
disjunction**, and the fragment carrying *"either … negotiate … or modify"* has **no modal**, so it
is discarded before any detector sees it. **F28's own founding instance is therefore invisible to a
sentence-scoped pool sweep**, and the effect is systematic in `C04` — F27 measured 32 of the 35
redaction-bearing pool segments splitting this way, all in that document, which is the largest
hard-stratum document in the corpus. Every sentence-scoped figure in this section is a **lower
bound** for that reason, and the interaction is gated in **both** directions (`C04-144` must be
absent at sentence granularity and present at segment granularity) so a future fix to F27 forces
this section to be re-read rather than silently changing a number. **Two of this project's own
queue rows interact, and neither row anticipated it.**
The detector's anchors are three, not one, **because the first two miss `C04-033`** — F28's own
second instance reads *"the right to transfer …, or to request"*, with no `either` and no
`at its option` anywhere. A first draft used one uniform pattern shape and the known-answer gate
**failed**, because a single `… or to \w+` anchor consumes the very `or` the limb split needs. Six
of eleven flags are hand overrides, each published: an alternation inside the **object** noun
phrase (`C02-048`), inside an indemnity **trigger** (`C04-057`), inside a **condition**
(`C17-044`), an `and/or` **compound action** that is §8.3's (`C14-138`), and **two negated**
constructions where the limbs are a conjunction under negation so nothing is being chosen between
(`C17-023`, `C12-003`) — polarity, the axis §8.8.1/§8.8.4 already made load-bearing, arriving from
the disjunction side. **Adjudicated instances: `C03-140`, `C04-033`, `C04-144`, `C05-059`,
`E03-018`.**

**F29 — ITS FORCING FUNCTION IS ALREADY MET, FOUR TIMES OVER, BY ITEMS LOCKED BEFORE THE ROW WAS
FILED. Stated against interest, because it is the one result here that says a queued question was
answerable all along.** F29 asks for *"a second instance, most informatively one where the standard
is LEGIBLE rather than redacted — which would prove the gap is about the missing field type and
not about the redaction, the distinction this row turns on."* Measured against the committed gold
set: **7 locked items sit on a segment carrying a qualified efforts standard, and 4 carry one
inside their own span** — `C11-03` (`best efforts`), `C14-04` (`reasonable commercial efforts`),
`C17-01` and `C17-02` (`commercially reasonable efforts`). All four are legible, none is tagged,
and `C11-03` was locked at v0.55, **three weeks before F29 was opened**. `C11-03`'s own
`annotator_notes` apply §16.3 (an efforts qualifier belongs to the action, not the deontic force,
and does not affect `underspecified`) and record **no missing field**, which is precisely F29's
point reached from the other side. **The distinction F29 turns on is therefore settled: the gap is
the missing field type, not the redaction.** What is *not* settled — and is why this is a sizing
and not a ruling — is whether the class earns a tag; that remains F29's, with the forcing function
now **met** rather than pending.

**A SEQUENCING CONSEQUENCE, NOT A RULING: F29's class is the one of the three whose sizing bears on
a published figure.** Three of its four in-span items (`C11-03`, `C17-01`, `C17-02`) are locked and
untagged today, so if the class were ever minted as `REPRESENTATIONAL` it would **remove** items
from §9.1's in-force denominator. That is the direction §3.6's monotone-widening hazard watches, and
it means F29 is **not** cost-free in the way F25 and F28 are. Measured, not projected, and
deliberately **not acted on here**.

#### 10.3.5 WHETHER THE F24–F30 RATE IS A HARD-STRATUM ARTIFACT (F31(3))

**UNDECIDED, on the verdict above, and that is the answer rather than an absence of one.** The
prima-facie case F31 states is real and unchanged — batch 5 is **12 of 12 hard** against the set's
even 30/30 split, and it opened 7 rows — but the instrument F31 specified to test it cannot
separate the stratum from the era (§10.3.1). **F31(4) is therefore unaffected: the hard/standard
ratio for the next seed is set deliberately by the reviewer, and this pass supplies no number to
inherit.** What it does supply is the forward record-keeping change that would make the question
answerable next time.

**CLOSED 2026-10-06 — commit `7a9e6e7`, CI run
[37397030044](https://github.com/Arrkkkk/obligo/actions/runs/37397030044) green on
`workflow_dispatch`: real pytest summary `689 passed, 16 skipped`, zero `FAILED`/`ERROR` lines
in the whole log, `headSha` confirmed `7a9e6e77804005dd76325878b38435e1bca480cd`, and all 14
steps `success` with the Flyway-apply, migration-drift and "Run tests" steps all genuinely
EXECUTED rather than `skipped`. The count reconciles exactly against the chain's baseline of
`679 passed, 10 skipped` — `679 + 10 = 689` and `10 + 6 = 16` — and was predicted BEFORE the run
from a collected-ID diff across worktrees, which is what makes it evidence rather than a
reading. **So a green CI verifies this pass's arithmetic, its attribution coverage, F31's own
reviewer-supplied answers, and both the `until` and F29 findings against committed gold — but
NOT its 1,547-segment corpus measurements**, which are `skipif`-gated out on the runner and were
checked locally. Same shape as §8.8.4's own close-out note.

---

### 10.4 The consolidation sensitivity table (2026-10-10) — DATED READINGS, NO VERSION BUMP, NO TAG MINTED

Scoping only. **No batch was drawn, no live call was made, no tag was minted, no item was added
or restamped, no cassette was staled, and the guideline version does not move.** Every figure
below is a **disclosed reading alongside the criterion, never a replacement for it**: the
criterion is and remains **in-force `6/18 = 33.3%`**, all-items **`9/33 = 27.3%`**.

Measured by a real `run_scoring.run()` against the real Neon branch and the committed cassettes
(33 scored, 36 cassette-unscoreable, legacy denominator 16, 13 of 33 unstable, teardown clean).
The in-force numerator is `C02-01`, `C02-02`, `C02-03`, `C03-01`, `C03-03`, `E02-01`.

**TWO GATES WERE PASSED BEFORE ANY COUNTERFACTUAL WAS READ OFF THE SCRIPT** (Standing
Principle 7, applied to this pass's own instrument): the status-quo recomputation must reproduce
the real run's `6/18`, and the local `modal()` helper must reproduce **all 33** published modal
outcomes. Both passed. The instrumented run reproduces `6/18` and `9/33` identically to the
uninstrumented one, which is what makes the wrapper transparent rather than merely plausible.

#### 10.4.1 The finding that bounds every lever, stated before any individual one

Of the **12** non-numerator in-force items, only **4** fail at clause level at all — `C04-13`,
`C11-01`, `E01-05`, `E07-01`. The other **8 fail before a single clause is scored**: 3
`EXTRACTED_THEN_QUARANTINED` (`C04-03` at IoU 0.988, `C04-15` at 0.941/1.000, `C17-03` at
**1.000 on 3 of 3**), and 5 `NOT_EXTRACTED` or `BELOW_IOU_THRESHOLD`.

**So every clause-level lever — prompt wording, condition conventions, party conventions —
shares ONE ceiling: `10/18 = 55.6%`**, and no combination of them can exceed it on the current
cassettes. This is why F14's measured value is zero *structurally* rather than incidentally, and
it is independent evidence for the compile-stage bottleneck finding rather than a restatement of
it: `C17-03`'s span is byte-perfect on all three runs and quarantined on all three.

#### 10.4.2 The table

| lever | in-force items it moves | reading | direction |
| :--- | :--- | :--- | :--- |
| — | — | **`6/18 = 33.3%` — THE CRITERION** | — |
| F25 **as scoped** (event-bounded only) | 0 | `6/18 = 33.3%` | none |
| F25 broadened to its own slot-arity reading | 2 — `C04-15`, `C17-03` | `6/16 = 37.5%` | ↑ |
| F28 minted | 3 — `C04-10`, `C04-12`, `C17-03` | `6/15 = 40.0%` | ↑ |
| F25-broad **+** F28 | 4 | `6/14 = 42.9%` | ↑ |
| F14 as a caveat-exclusion | 2 — `C04-03`, `C14-09` | `6/16 = 37.5%` | ↑ |
| **F14 FIXED, scoped to where it bites** | **0** | **`6/18 = 33.3%`** | **none** |
| F34 **probe-attested** (`C11-01`) | +1 numerator | `7/18 = 38.9%` | ↑ |
| F34 + generalisation (`E07-01`) | +2 numerator | `8/18 = 44.4%` | ↑ |
| F40 as an observation row | 0 | `6/18 = 33.3%` | none |
| F40 with n = 1 held out | 1 — `C04-10` | `6/17 = 35.3%` | ↑ |
| **instability: `FULLY_CORRECT` requires 3/3** | **−3 numerator** | **`3/18 = 16.7%`** | **↓** |
| the Tier-1 trio excluded (`C04-15`/`C17-03`/`C14-09`) | 3 | `6/15 = 40.0%` | ↑ |
| F25-broad + F28 + F14 all excluded | 6 | `6/12 = 50.0%` | ↑ |
| ceiling for ALL clause-level levers combined | +4 numerator | `10/18 = 55.6%` | ↑ |

**THE TIER-1 TRIO IS A STRICT SUBSET OF THE STRUCTURAL-GAP UNION, AND THE GAP BETWEEN THEM IS
EXACTLY THREE ITEMS THE PRE-REGISTRATION DID NOT NAME** — `C04-03`, `C04-10`, `C04-12`. The
pre-registration was scoped to items whose failure was *predicted*; these three were Tier 2 or
already-tagged. So `6/15 = 40.0%` understates the full exclusion by three items, and the two
figures must not be quoted as the same reading.

#### 10.4.3 Four findings behind the table

1. **F25 as currently scoped moves nothing.** Its forcing function asks for a cassette-backed
   **event-bounded** instance; this pass delivered two **defined-term-period** instances, which
   the row itself insists are a different sub-class, and F25's own instance `C10-03` is still
   unscoreable for want of a `C10` registry. So the row's choice is *broaden* (worth 2) or
   *stay narrow and keep waiting* (worth 0) — and it is **ruled NARROW**, with the defined-term
   class queued for zero-spend sizing at the freeze pass.
2. **F14 is worth ZERO on the numerator, measured, and it bites on TWO in-force items rather
   than one** — `C04-03` as well as `C14-09`. On neither can fixing it move criterion 2:
   `C04-03` is quarantined at IoU 0.988 on 3 of 3, and `C14-09` is `NOT_EXTRACTED` on 2 of 3.
   Both failures sit upstream of clause scoring, so the party-slot convention is never reached.
3. **F34 is the ONLY lever that moves the NUMERATOR — and its one probe-attested gain is the
   `v4` probe's own pair 1.** `C11-01` sits on `C11-094` and its gold `conditions` is
   byte-identical to the pre-registration's pair 1; `v4` conformed **3/3** there against `v3`'s
   `MERGED` 2/3. `E07-01` is the same two-entry `upon`-headed shape and was **never probed**, so
   the second `+1` is generalisation, not attestation, and the two are tabulated apart.
4. **Instability is the only DOWNWARD lever and the largest single mover.** All three lost
   numerator members are `C02-01`/`C02-02`/`C02-03`, all `MISS/FULL/FULL`, all on **one
   segment**. The in-force numerator is **6 items over 3 segments**, so half of it rests on one
   segment's run-2/run-3 agreement.

#### 10.4.4 A cross-lever interaction, HYPOTHESIS ONLY, and the reason the `v4` flip is not scheduled

`score.py` computes clause 6 as `g_t == p_t`, so **`None == None` PASSES**. `C04-15` and
`C17-03` carry gold `temporal: null` and are quarantined by `UNMAPPABLE_TEMPORAL` on the very
phrase gold deliberately omits. So `v4`'s **measured `temporal_raw` drop** could convert exactly
those quarantines into passes — raising criterion 2 by having the pipeline silently discard a
stated period, which is §8.6.1's named correctness-bug direction. **Unmeasured: neither
`C04-017` nor `C17-006` was probed**, and this is a mechanism, not a result.

**Cutting the other way, and stated so the hazard is not inflated: `v4`'s measured temporal
regression has essentially no exposure among the 18.** Only `C04-03` and `C11-01` carry a
non-null gold temporal at all; `C11-01` is one of the two `MUST`/`TRANSFER` duties the probe
measured **byte-identical in 6 of 6** candidate-runs across both arms; and `C04-03` is
quarantined on 3 of 3, so no clause of its is ever scored. The structural exposure is bounded by
**gold**, not by the probe's coverage.

#### 10.4.5 The rulings (reviewer, 2026-10-10)

| row | ruling |
| :--- | :--- |
| **F25** | **NARROW — no tag minted.** The defined-term `DURING` class is **queued for zero-spend sizing at the freeze pass**, separately from this row's event-bounded class. |
| **F28** | **No tag minted — remains an untagged cost note**, now with its cost measured at 3 in-force items rather than argued. |
| **F14** | **Remains a prompt row. The caveat-exclusion is NOT adopted**, so `6/16` is a dated reading only. |
| **F34** | **The `v4` flip is NOT scheduled.** §10.4.4's interaction is **measured first**, via a **pre-registered probe on the null-gold quarantined segments**, with a **cap and a halt for reviewer approval, and no calls before that approval**. **F14 and `v4` bundle into ONE candidate and ONE re-record**, so a Tier C staling event is spent once. |
| **F40 / instability** | **Report-only. `modal_outcome` is NOT changed.** The strict `3/18 = 16.7%` reading is published as a **disclosed reading in the dated Status line**, never as the criterion. |

**Batch 7 is HELD**; seed and stratum split remain the reviewer's.

---

## 11. Decisions (formerly open questions)

**RESOLVED v0.8 — 1. The parenthetical-numeral finding (§8).** Decided as **(c)**:
annotate, measure both ways, and only then consider a code change. The figure was deferred
pending verification and **was independently verified** (§18): 74% by the original
measurement, 84% by a second, differently-defined measurement taken against `_WITHIN_RE`
itself. The finding is real at either number.

**The rule this fixes, binding on every batch:**

- Parenthetical-form `WITHIN` items are **annotated honestly**, exactly as the document
  writes them. The annotator records what the contract says; the expected v1 outcome is
  `UNMAPPABLE_TEMPORAL` under the current grammar, and that is a **measurement, not an
  annotation error** (§8's standing rule, unchanged).
- **Criterion 1b is reported twice**: over all items, and excluding known-gap items. Both
  numbers are published together. Neither is presented alone, in either direction — the
  with-gap number is not buried, and the without-gap number is not quoted as if it were
  the headline compile rate.
- Every such item is tagged `known_gaps: ["within_parenthetical"]` so the two denominators
  are computed mechanically rather than reconstructed by hand afterward.

  > **CORRECTION IN PLACE (v0.65) — this instruction named a tag that DID NOT EXIST IN CODE for
  > seventeen versions, and no item could have followed it without failing a test.** Verified by
  > execution, not by reading: `within_parenthetical` was absent from `gap_kinds.GAP_KIND` and from
  > `annotator_agreement.SECTION_8_TAGS`, and carried by zero of the 48 locked items — so §8.10's
  > forcing function would have failed the first item that used it, for want of a ruled `kind`.
  > **It is minted at §8.13, kind `REACHABILITY`**, and `E02-02` is its first carrier. The line
  > above is left as written because it was right about what should happen; what was missing was
  > the implementation. **§8.6's "two gaps, one tag" practice is reconciled with this line at
  > §8.13 rather than silently merged** — the two contradicted each other, in the same shape as
  > F13's original conflict, and CLAUDE.md's `C11-03` entry records the premise §8.6 was operating
  > on (*"the numeral gap has no tag"*), which was true of the code and false of this section.
  > **`C11-03` keeps `within_preposition` alone and is not restamped.**
- **Widening `_WITHIN_RE` is deferred, not rejected.** Revisit only once the paired
  numbers exist. Changing the classifier first would tune the compiler to the corpus it is
  about to be graded on, and would destroy the baseline that makes the widening's value
  measurable at all.

Rejected alternatives, recorded so they are not relitigated: **(a)** absorb the loss into
a single 1b number — honest but discards the diagnostic split for free; **(b)** widen
`_WITHIN_RE` before measuring — the tuning-to-the-corpus objection above.

**RESOLVED v0.7 — 2. Absent-obligee rule (§3.5).** Confirmed: carried as underspecification
(`missing_fields: ["obligee"]`), not a compile failure. The basis is that the extraction
prompt's own worked example already emits an empty `obligee_alias` as undesigned behavior
rather than a chosen rule, so treating it as a failure would penalise the pipeline for
faithfully representing what the document says.

**RESOLVED v0.7 — 3. Synthetic items.** Confirmed **OUT**. The gold set is 100% real
across the corpus. Synthetic items probing the `DURING`/`EVERY`/`BY` forms may be kept as
a separate probe set, but are **excluded from every reported and headline number**.

**RESOLVED v0.7 — 4. Held-out mechanism.** Confirmed: fresh subagent on all 20, reviewer
adjudicates disagreements plus a 5-item spot-check. Its correlated-error limitation is
recorded in §7 and must be stated wherever K is published.

---

## 12. Sources

- CUAD v1 — The Atticus Project, **CC BY 4.0**, 510 contracts / 13k expert clause labels.
- SEC EDGAR — public filings, retrieved via EDGAR full-text search.
- Per-document URLs, SHA-256 hashes, and measured density: `docs/eval/corpus_manifest.json`.

**Corpus v0.2: 28 documents** — 22 CUAD + 6 EDGAR. 3,760 obligation-bearing sentences,
242 with temporal phrases, 475 with a fronted subordinate clause.

### 12.1 EDGAR sourcing method — binding for all future draws (v0.11)

The original method (§13) was "seeded random from full hit lists" of an EDGAR full-text
keyword search. **That method is not sufficient on its own and must never be used alone
again**, because a full-text query for a contract type matches every contract that merely
*mentions* that type. Measured over a 28-document unique sample of a `"MAINTENANCE
AGREEMENT"` hit list: **21% had that type as their own title, 75% were other contract types
mentioning it in the body, and 3% were whole SEC forms.**

**Every EDGAR document entering this corpus must pass all four steps:**

1. EDGAR full-text search for the contract type, seeded-random over the hit list (§13).
2. Filter to exhibit-shaped filenames (`ex-10`, `exv10`, …).
3. **Fetch the document and require the type term in its own title** — the
   `<DESCRIPTION>` field *and* the document body's own heading. Body frequency is not
   evidence of document type; only the title is.
4. Reject whole SEC forms (a `10-K`/`10-Q`/`8-K`/`S-1` header) and anything failing a
   contract-shape floor: ≥15 KB, ≥20 `shall`, and at least one of `by and between` /
   `WHEREAS`.

Step 3 is the step whose absence produced both defects below. It was validated in use: the
first pass of E07's own redraw selected an *LLC Membership Interest Purchase Agreement*
that mentions maintenance agreements 24 times — E06's failure mode reproduced inside the
fix for it, and caught by step 3.

**Audit of the five originally-sourced EDGAR documents (v0.11).** Run because all six were
sourced by the pre-step-3 method, so all six carried the same risk:

| id | claimed type | `shall` | `by and between` / `WHEREAS` | verdict |
| :--- | :--- | ---: | :--- | :--- |
| E01 | data_processing | 105 | 1 / 3 | **CONTRACT** |
| E02 | service_level | 39 | 3 / 2 | **CONTRACT** |
| E03 | supply | 157 | 1 / 3 | **CONTRACT** |
| **E04** | **logistics** | **9** | **0 / 0** | **WHOLE SEC FORM — defective** |
| E05 | escrow | 66 | 1 / 5 | **CONTRACT** |
| E07 | maintenance | 34 | 1 / 2 | **CONTRACT** (sourced under the four-step rule) |

**E04 is a second instance of E06's defect**: `tllp8-k06x23x2014.htm` is a complete Form
8-K current report *announcing* a West Coast logistics drop-down, not the agreement itself
— no `by and between`, no `WHEREAS`, 9 `shall` in 20,631 characters. Two of the six
originally-sourced EDGAR documents were therefore not contracts, which is a **33% defect
rate for the pre-step-3 method** and the justification for making step 3 binding rather
than advisory.

E04 is standard-stratum (`xref_pct` 2) and contributed 20 of 1,514 pool segments (1.3%),
none to the hard stratum — so §2.2's floor and the hard queue were unaffected by its fate.

**Resolved in v0.12: E04 retired, replaced by E08** (manifest v0.5) — Kirkland's Inc.
`LOGISTICS SERVICES AGREEMENT` (EX-10.20, accession 0001056285-19-000017, 123,630 bytes,
140 `shall`, 5 `WHEREAS`), sourced under §12.1 with three logged rejections above it.

**§12.1 step 3 was tightened as a direct result of this draw, and the reason is worth
recording: the first version of the automated check selected a GROUND LEASE.** Its title —
"GROUND LEASE BETWEEN TESORO ALASKA COMPANY LLC, AS LANDLORD, AND TESORO **LOGISTICS**
OPERATIONS LLC, AS TENANT" — contains the type term inside a **party's name**. Requiring
only that the term appear in the title was therefore not enough; the term must **qualify
the type noun** (within two words of `AGREEMENT`/`CONTRACT`). This is the third distinct
variant of the same error class (E06: a whole 10-K; E04: a whole 8-K; this: a party-name
match), and the first produced by the automated rule written to prevent the other two —
which is the argument for keeping the manual body-verification step even now that the
check is code. `is_contract()` carries regression coverage: it accepts E07, and rejects
both the ground lease and E04.

---

## 13. Selection-bias audit (session 1)

Recorded because the finding is real and the corpus was rebuilt because of it.

**What happened.** The v0.1 corpus was selected by hand-writing a list of 16
"obligation-dense" agreement types and drawing seeded-random within each. That type
filter **excluded 319 of 510 CUAD documents — 63% of the corpus.** (The count is 510,
corrected in v0.7 from a stale 506: CUAD v1's `full_contract_txt/` holds exactly 510
`.txt` files, verified directly against the Zenodo archive — see §18.) The stated motivation
was obligation density, and that does appear to have been the actual motivation: sentence
length and cross-referencing were never measured or looked at during selection.

**But intent is not the test.** Sampling 8 documents from the excluded types and profiling
them against the 12 selected showed the filter had removed the harder classes:

| | docs | median len | p90 len | x-ref % | >400ch % |
| :--- | --: | --: | --: | --: | --: |
| v0.1 selected | 12 | 264 | 611 | **13** | 25 |
| Types excluded | 8 | 282 | 693 | **23** | 31 |

Strategic Alliance (30 docs), Content License (16), Intellectual Property (13), Joint
Venture (9) — the structurally messiest classes — were exactly what the filter removed.

Two smaller defects found in the same audit: 4 of 16 CUAD downloads failed and the result
(12) was accepted without replacement because it coincided with the target; and the EDGAR
picks were chosen by search-relevance rank rather than drawn randomly.

**Corrections applied.** Six documents imported from the excluded hard types by seeded
draw; the 4 failed picks traced to genuine absence from CUAD's `full_contract_txt` subset
(they exist only as PDF) and replaced by seeded draw within the same types; all 6 EDGAR
documents redrawn by seeded random from full hit lists.

**The fix is partial, and that is stated rather than glossed.** The corpus now *contains*
a genuinely hard tail — 7 of 28 documents at ≥20% cross-reference density, up to 49%, with
p90 sentence lengths to 1,406 characters, holding 22% of all obligation sentences. But the
**pooled cross-reference rate is still 13%**, against 23% in the excluded-type sample:
adding 6 documents to 22 imports a hard tail without moving the centre. This corpus is
therefore *harder than v0.1 and still not representative of CUAD's harder half.* §2.2's
25-item floor is what guarantees the hard documents actually reach the gold set; without
it, the tail could be sampled away.

**The general lesson**, in the same shape as Standing Principle 6: a selection filter
justified on one axis (density) can silently correlate with another (difficulty). Any
future corpus, eval slice, or fixture set selected by a hand-written category list should
be profiled against what the list excluded — before it is used, not after.

---

## 14. Annotator uncertainty

The rules above cover *known* failure modes. This section covers the case where the
annotator reads a real sentence and does not know what the correct gold answer is.

### 14.1 Three states, kept strictly apart

| State | What it means | Route |
| :--- | :--- | :--- |
| `CONFIDENT` | One reading, and I hold it | Annotate normally |
| `AMBIGUOUS` | **The sentence** admits ≥2 defensible readings that yield *different* gold values | §14.3 |
| `UNCERTAIN` | I believe one right answer exists; I could not determine it | §14.4 — escalate |

`AMBIGUOUS` is a property of the text. `UNCERTAIN` is a property of the annotator.
Do not merge them: the first is a finding about contract language, the second is a
finding about this process, and they call for different responses.

### 14.2 `underspecified` is NEVER a confidence signal — prohibited

**Do not mark an item `underspecified` because you are unsure of the answer.**

`underspecified` has a closed structural definition (§3.9): an `ABSENT` party, an
unresolvable `DateRef`/`TriggerRef`, or a `bd` duration. It is a fact about what v1 can
resolve, not about annotator confidence, and it is a **scored field in the conjunctive
predicate** (§5, clause 8). Using it to record doubt would score the pipeline against the
annotator's uncertainty instead of against the document — silently, and in a direction
nobody could later detect.

A sentence can be maximally confusing and still be `underspecified = false`. A sentence
can be perfectly clear and `underspecified = true`. The two axes are independent.

### 14.3 `AMBIGUOUS` — resolve by accept-set where possible, escalate where not

- **If the ambiguity falls in an accept-set field** (`action` §3.4, `object_class` §3.6):
  widen the accept-set to cover every defensible reading. This is what accept-sets exist
  for, and it is the correct, cheap resolution. Record both readings in
  `annotator_notes`.
- **If the ambiguity falls in an exact-match field** (`modality`, `obligor`, `obligee`,
  `temporal` form or constituents, `conditions` count, `underspecified`): **escalate**
  (§14.4). These fields have no representational room for "either answer is fine," so
  choosing one would score the pipeline against a coin flip.

**AMENDED v0.64 (§8.8.5, §10.1 F22) — THE FIRST BULLET DOES NOT REACH A §8.8 GENUINE-GAP ITEM,
and the apparent conflict with §8.8's no-widening rule is a ROUTING ERROR AT §14.1 rather than a
clash between two live rules.** §14.1's own definition is *"**The sentence** admits ≥2 defensible
readings"*, glossed *"`AMBIGUOUS` is a property of the text."* Where the taxonomy has no member
denoting the performance, the **text** is not in doubt — `C10-02` says *add*, `E08-04` says
*dispute* — and what is uncertain is the **encoding**, which is §14.1's `UNCERTAIN` and routes to
§14.4. Independently of that reading: **§14.3's remedy presupposes each competing reading is
REPRESENTABLE.** Widening records that the sentence admits both, and in a genuine gap **none** of
the candidates is correct, so a widening would record the annotator's indecision among known-wrong
answers — §14.2's prohibition, applied to clause 2 instead of clause 8. **`action_accept_set`
records what the SENTENCE admits, never what the TAXONOMY forces the annotator to settle for.**
The full ruling, the eight-item census and the rejected narrow fix are §8.8.5.

### 14.4 Escalation — and why there is no "default to X" rule

An escalated item goes to the reviewer with: the segment, both/all candidate readings,
**which specific fields differ between them**, the annotator's best attempt, and what
information would resolve it.

**A "when uncertain, default to X" rule is deliberately rejected.** A default converts
random annotator error into *systematic* error pointing in one fixed direction — and if
the extraction model shares that same bias (both being trained on the same contract
language), the default rewards the pipeline for agreeing with a coin flip we pre-loaded.
Random error widens the confidence interval; systematic error moves the point estimate.
For a measurement instrument, the second is strictly worse.

**Escalation budget: ≤2 per batch of 10.** A batch exceeding it is evidence the guideline
is underspecified for that document class, and the correct response is a **guideline
amendment** (§10), not five individual adjudications. Repeated uncertainty is a missing
rule, and converting it into one is the entire point of the pre-freeze period.

**Outcomes**, both recorded:
- Reviewer decides → annotate per that decision; record `adjudicated_by: reviewer` and
  the reasoning. The item stays in the 100.
- Reviewer judges it genuinely ambiguous with no single right answer → the item is
  excluded, logged `AMBIGUOUS_EXCLUDED`, and a replacement is drawn by the §2.1 mechanism.

**Exclusion cap: ≤5 of 100.** Uncapped exclusion of hard items is exactly the
difficulty bias of §13 reappearing one level down, at item scope instead of document
scope. Every exclusion is listed in the final report with its segment text.

**Escalated items leave the holdout-eligible pool** (§7) — the reviewer has seen them, so
they can no longer serve as blind checks; the batch's holdout draw comes from the
remaining items. **Accepted limitation:** this makes the holdout sample systematically
*easier* than the gold set, since escalated items are by definition the hard ones. The
alternative — a contaminated holdout — is worse. Mitigation is disclosure: the escalation
count is reported alongside K, so a reader knows how much of the hard tail the tripwire
did not cover.

### 14.5 Rule citation is mandatory, not a habit

Every item records `rules_cited`: the § numbers actually invoked for any non-obvious
field. Example: `["§3.5 ABSENT-obligee", "§4.3 not-split (compound object)", "§3.7
vague-temporal→null"]`.

An annotation that applies a judgment call without citing the rule behind it is
**incomplete** and is returned in review, the same standing as a missing field. Every
§2 segment exclusion cites its rule (§2.1); every batch review packet carries a
rules-invoked column; every item stamps its `guideline_version` (§1).

This is the same discipline the codebase already applies to blueprint sections: a
decision traceable to a numbered rule can be audited and reversed. One that lives only in
a conversation cannot.

---

## 15. Vague temporal qualifiers ("promptly", "immediately")

**Status: v0.4 default, pending confirmation.** Raised in session 2 before any item was
drawn, because the pattern is common enough to move criterion 2 on its own.

### 15.1 Measured frequency

In the 960-segment eligible pool: **111 segments (12%) carry a vague temporal qualifier,
and 80 of those carry no quantified temporal form at all.** Sampled proportionally that is
roughly 8 of the 100 gold items. Frequency: `promptly` 63 · `immediately` 38 · `timely`
13 · `as soon as practicable` 6 · others 4.

### 15.2 The rule

For an obligation whose only timing signal is a vague, non-quantified qualifier:

| Field | Value | Why |
| :--- | :--- | :--- |
| `temporal` | `null` | None of the five frozen forms can represent it (§3.7, unchanged) |
| `underspecified` | **`false`** | See §15.3 — this is the non-obvious half |
| `vague_temporal_phrase` | the literal phrase | **New non-scored field**; verbatim from `span_text` |
| `annotator_notes` | records the phrase and this rule | §14.5 |

### 15.3 Why `underspecified` is `false` here, despite the semantics

`underspecified` has exactly three structural triggers in v1 (§3.9): an unresolvable
`DateRef`, an unresolvable `TriggerRef`, a `bd` duration. **`temporal is None` is a
deliberate, documented non-flag** — `compiler/typecheck.py:156` returns `None` without
appending to `missing_fields`, and that module's own docstring explains why: by the time an
AST exists the word "promptly" is gone, so `temporal: None` is genuinely indistinguishable
from an obligation that correctly has no timing element. CLAUDE.md's typechecker checkpoint
assigns recognising vague temporal phrases to a future extraction/critic stage.

Annotating `underspecified = true` would therefore make **every** such item fail clause 8
of the conjunctive predicate (§5) automatically — not because extraction was wrong, but
because gold asserted a capability v1 explicitly declined to build. That is measuring a
scope decision as a defect, silently, with no signal separating it from genuine extraction
errors.

This is **not** the §8 pattern. §8's known gaps fail *loudly* — `UNMAPPABLE_TEMPORAL`
surfaces in criterion 1b as a visible compile failure. A vague-temporal mismatch would fail
*silently* as a `PARTIAL` in criterion 2 with no attribution.

#### 15.3.1 The last paragraph above is FALSIFIED by measurement (v0.34)

~~This is **not** the §8 pattern… A vague-temporal mismatch would fail *silently* as a
`PARTIAL` in criterion 2 with no attribution.~~ **SUPERSEDED — struck in place per §19.3's
corrections-are-new-text discipline. The class fails LOUDLY, exactly like §8's.**

**What was measured.** Across the 35 recorded gold cassettes, whenever the model quotes the
vague qualifier into `temporal_raw` — which it does — `ir_compile._classify_temporal` returns
`None` and `UNMAPPABLE_TEMPORAL` **rejects the whole candidate**, so the item scores `MISSED`,
not `PARTIAL`. Five instances reached the classifier and **all five failed**:

| `temporal_raw` the model emitted | segment | outcome |
| :--- | :--- | :--- |
| `promptly` | `C14-076` run 2 | quarantined |
| `as soon as practicable` | `C17-021` run 1 | quarantined |
| `within a reasonable time after the Principal's death or mental incapacity` | `C11-094`, all 3 runs | failed first-pass; **rescued by the repair loop** |

*A sixth, `at reasonable intervals` (`C02-021` run 1), never reached the classifier — it was lost
at schema validation, so it is excluded from the five rather than counted.*

**SCOPED PRECISELY: §15.2's RULE IS UNAFFECTED. Only this section's CLASS PLACEMENT is wrong.**
The load-bearing argument for `underspecified = false` — §3.9's trigger list is closed,
`typecheck.py` returns `None` for an absent temporal without appending to `missing_fields`, and
annotating `true` would fail clause 8 on every such item — is untouched and still correct. The
two paragraphs above it stand. What is falsified is the separate claim about **which side of the
loud-versus-silent line this class sits on**, and therefore **what kind of loss it causes**: the
class costs **recall, loudly** (a `MISSED`, visible in criterion 1b) rather than **precision,
silently** (a `PARTIAL` with no attribution).

**Why that distinction is worth correcting rather than noting in passing.** §15.4 reports this
class as a headline count *alongside* criterion 2, on the premise that its cost is an
unattributed `PARTIAL`. If the real cost is a quarantined candidate, then §15.4's count does not
capture it, and the class is already visible in criterion 1b where §15.3 said it would not be.
§15.1 sizes the class at **12% of pool segments — roughly 8 of the 100 gold items** — so this is
not a corner case. §15.4 is **not amended here**: what to do about it is a decision, and this
section records the fact.

**No rule changed, no item restamped, no cassette stale.** Same footing as §8.9's two data
corrections: the evidence was wrong, not the instruction. Full investigation record in CLAUDE.md's
compile-stage bottleneck entry, including the finding this sits inside — that the temporal
classifier accepted **0 of 25** timing phrases that reached it on first pass, and that every
temporal in a typechecked obligation came from the repair loop.

### 15.4 The gap is reported, not buried

`vague_temporal_phrase` is **excluded from the scoring predicate** and reported as its own
headline figure alongside criterion 2 (§9):

> *N of 100 gold items carry a vague temporal qualifier that v1 represents as no timing
> at all.*

Same shape as §9's "report alongside, never fold in" and §14's refusal to collapse distinct
things into one field. The resulting count is direct evidence for the deferred critic-stage
decision, which buried `PARTIAL`s would not be.

### 15.5 Boundary cases

- **Vague qualifier + a quantified form** ("shall promptly, and in any event within 30 days,
  notify") → annotate the quantified form normally (`WITHIN`, 30, d). Record the vague word
  in `vague_temporal_phrase` as well. Real drafting pairs them often.
- **Vague qualifier on a non-obligation** ("this Agreement shall terminate immediately upon…")
  → not an item at all; excluded under §3.2's future-fact rule.
- **Vague quantity + an explicit trigger → the trigger decides the form (v0.28).** Where a
  vague qualifier is immediately followed by a named triggering event, annotate
  `RELATIVE_TO_TRIGGER` with that direction and trigger, **and** record the vague word in
  `vague_temporal_phrase`. The timing *is* specified relative to an event; only its offset is
  vague.
  - *"within a reasonable time after the Principal's death or mental incapacity"* (`C11-01`)
    → `RELATIVE_TO_TRIGGER(after, "the Principal's death or mental incapacity")`,
    `vague_temporal_phrase: "within a reasonable time"`.
  - *"Promptly after the receipt … of notice"* → `RELATIVE_TO_TRIGGER(after, "the receipt …
    of notice")`, `vague_temporal_phrase: "Promptly"`.
  - *"Immediately upon X"* → `RELATIVE_TO_TRIGGER(after, "X")`,
    `vague_temporal_phrase: "Immediately"`.
- **"within a reasonable time"**, with **no** trigger → vague. `temporal = null`, §15.2
  applies, unchanged.

**This generalizes the v0.4 `"Immediately upon X"` bullet rather than competing with it.**
Through v0.27 that bullet and the `"within a reasonable time"` bullet decided the *same*
sentence differently, and `C11-01`'s own temporal is both — a vague quantity **and** an explicit
trigger — so the item was resolved by whichever bullet the annotator read first. Measured:
vague-qualifier-plus-trigger occurs in **22 pool segments (1.4%) across 12 documents**,
excluding `immediately upon`.

**One consequence of generalizing, stated rather than slipped in:** the v0.4 bullet said *"do
not set `vague_temporal_phrase`"* for `"Immediately upon X"`. That is now reversed — the
qualifier is recorded in every branch. `vague_temporal_phrase` is **excluded from the scoring
predicate** (§15.4), so this changes no score; it makes §15.4's headline count complete rather
than silently omitting the trigger-bearing cases.

**ACCEPTED RISK (F7, §20.4): the gold answer here is model-quoting-dependent.**
`ir_compile._WITHIN_RE`/`_RELATIVE_RE` are anchored — `_RELATIVE_RE` is
`^(before|after)\s+(.+)$` — so what the extractor chooses to quote into `temporal_raw` decides
whether the correct form is reachable at all. Verified against the production classifier:

| `temporal_raw` the model emits | `_classify_temporal` |
| :--- | :--- |
| `after the receipt by the Escrow Agent of notice` | `AFTER "the receipt … of notice"` |
| `Promptly after the receipt of notice` | **`None`** — `UNMAPPABLE_TEMPORAL` |
| `within a reasonable time after the death` | **`None`** — `UNMAPPABLE_TEMPORAL` |

Both `"Promptly after…"` and `"after…"` are literal substrings of the span, so the grounding
gate permits either and the gold answer is reachable **only** if the quote starts at the
preposition. This is **not** a reason to annotate `null` — §8's standing posture and §11's
`_WITHIN_RE` decision both hold that a known gap is annotated honestly and measured, never
avoided — but it must be reported, not discovered in a scoring run.

**This is the second independent instance of a real risk class, not a one-off:** *does the
extractor's quote start early enough — or late enough — to satisfy a downstream regex or
grammar anchor?* The first was the leading-subordinate-clause grounding bug (CLAUDE.md's own
checkpoint: the model drew `span_text` at the main clause while quoting a fronted clause's
content into `temporal_raw`, and `ground_candidates()` correctly rejected it). Both are
quote-boundary decisions made by the model that determine whether deterministic downstream code
can accept the result at all, and neither is detectable by any property test over pure code —
only by sampling real model output. Standing Principle 6's own limit, arrived at from a second
direction.

---

## 16. Efforts qualifiers ("reasonable efforts", "best efforts")

**Status: v0.5 default, pending confirmation.** Raised in session 2 from a pool scan,
before any item was drawn.

### 16.1 The defect this corrects

v0.4's §3.2 table mapped `shall` → `MUST` **and** "will use reasonable efforts to" →
`SHOULD`. The dominant real form is **"shall use reasonable efforts"**, which matched both
rows simultaneously. §3.3 forbids accept-sets for modality, so each such item would have
been resolved by whichever row the annotator read first — 28 segments in the 960-segment
pool (3%), silently inconsistent.

### 16.2 The rule

**The modal verb governs modality. An efforts qualifier belongs to the action, never to the
deontic force.**

| Text | Modality | Note |
| :--- | :--- | :--- |
| shall use reasonable efforts to X | `MUST` | Obligation *of means*: trying is mandatory |
| shall use commercially reasonable / best / good faith efforts to X | `MUST` | Same |
| will use reasonable efforts to X | `MUST` | Per §3.2's undertaking rule for `will` |
| may use reasonable efforts to X | `MAY` | Modal governs |
| should use reasonable efforts to X | `SHOULD` | Modal governs |

Rationale: "shall use reasonable efforts" is a **binding** obligation whose *result* is
qualified, not whose *duty* is optional. Failing to try at all is a breach. `SHOULD` in IR
v1 asserts the duty itself is advisory — a materially different and stronger claim than the
text makes.

### 16.3 Consequences for other fields

- `action` — take the verb governing the qualified act (`AUDIT`, `INDEMNIFY`, `DELIVER`),
  not "USE". Author a generous `action_accept_set` (§3.4): efforts phrasing frequently makes
  more than one taxonomy verb defensible.
- `object_class` — describes the act being attempted, not the effort.
- `underspecified` — **unaffected.** An efforts standard is not one of §3.9's three
  structural triggers, and §14.2's prohibition applies: the qualifier makes the duty harder
  to *evaluate*, not structurally unresolved.
- IR v1 has **no field representing an efforts standard.** This is a real expressiveness gap
  and is not recorded per-item; it is noted here once so a future reader does not mistake
  `MUST INDEMNIFY` for an unqualified duty.

---

## 17. Internal booleans inside one condition

**Status: v0.6 default, pending confirmation.** Companion to §3.8. Distinguishes two shapes
that look alike on a fast read and must be scored differently.

### 17.1 The two shapes

| Shape | Example | Gold |
| :--- | :--- | :--- |
| **Two separable conditions** | "**If** the Agreement is renewed **and if** Customer requests it in writing, Vendor shall…" | **Two** `Condition` entries |
| **One condition, internal boolean** | "If Customer requests it in writing **or** by email, Vendor shall…" | **One** `Condition`, verbatim, boolean unparsed |

**Diagnostic:** count the scoping markers, not the connectives. A repeated `if` (or
`provided that`, `in the event that`) scopes a second, independently-satisfiable
condition → two entries. A single `if` governing a coordinated phrase → one entry, kept
verbatim including its internal `and`/`or`/`not`.

### 17.2 One entry with an internal boolean is CORRECT, not a failure

A single `Condition` whose text contains `and`/`or`/`not` is **the correct gold answer**.
It is not a `PARTIAL` on clause 7 of the predicate (§5), and it is not a defect to be
recorded as a known gap.

### 17.3 Where this boundary actually lives — and why that matters

**Not** the IR spec's frozen scope. `compiler/ast.py` defines real `AndPredicate`,
`OrPredicate`, and `NotPredicate` (lines 215/224/240), and `grammar/obligation.lark` has
explicit `->` rule aliases so the two are distinguishable in the parse tree. **IR v1 can
represent boolean structure.**

The boundary is `compiler/ir_compile.py`'s deliberate decision: each `condition_raws`
entry becomes exactly one `AtomPredicate` wrapping its raw text verbatim, never structured
by detecting connectives inside the string. Its reasoning, on record: boolean connectives
in free legal text are genuinely ambiguous — `"not later than"` contains "not" but is not
a boolean negation — a misclassification hazard a closed-vocabulary regex cannot safely
resolve. Only `parser.py`, parsing literal DSL `AND`/`OR` keywords, can produce a compound
predicate today; the extraction path never does.

**Consequence:** this is a revisitable compiler decision, not a frozen spec boundary. If
measurement shows internal booleans are common and materially wrong, that is a finding
that could change `ir_compile.py` — unlike §8's gaps, which are scope freezes. Recording
the distinction here so a future reader does not treat it as immovable.

### 17.4 Related known gap, deliberately not in scope here

`ir_hash.py` does **not** canonicalize AND/OR operand order *within* one predicate tree
(a documented gap with its own regression test). Dormant on the extraction path for the
same reason as above: `ir_compile.py` never builds a compound predicate from LLM output.
Named so the two facts are not later conflated.

### 17.5 Frequency

The 960-segment pool contains **2** segments with chained conditions (0.2%). This class is
rare in the real corpus; the rule exists for correctness, not volume. **Did not reproduce
in v0.7's re-measurement — see §18.4.**

---

## 18. Corpus verification (v0.7)

Recorded because the gap this closes was real and the result is load-bearing for every
number above.

### 18.1 The gap

This guideline and `corpus_manifest.json` were committed. **The corpus they describe was
not, and neither was the code that produced any statistic in either file.** The 28
documents lived only in a session scratchpad, which is deleted between sessions. The
hashes therefore survived; everything derived from them became unreproducible. A reader
could not confirm any density figure, and no corpus change could be re-measured.

`apps/brain/evals/corpus.py` closes it: `fetch` re-acquires all 28 documents from their
archival sources, `verify` hash-checks them, `profile` recomputes every per-document
statistic, and `pool` rebuilds the eligible-segment pool §§15–17 cite. Its metric
definitions are the specification — previously there was none.

### 18.2 Hash verification — unambiguous, and it passes

**All 28 documents re-acquired and verified byte-for-byte: 22/22 CUAD, 6/6 EDGAR, zero
mismatches.** CUAD from Zenodo (DOI `10.5281/zenodo.4595826`, `CUAD_v1.zip`, SHA-256
pinned in the script), EDGAR from the per-document URLs in the manifest.

**The corpus is exactly what the manifest says it is.** This is the one check in §18 with
no interpretation in it.

**CUAD license re-confirmed at the source**: the Zenodo record's own metadata returns
`"license": {"id": "cc-by-4.0"}`. CC BY 4.0 permits redistribution with attribution, which
every published eval number must carry (§12).

### 18.3 What re-measurement confirms

The original metric definitions were never written down, so the recomputation uses new,
explicitly-documented ones. **A delta is therefore ambiguous** between a wrong prior number
and a differing definition, and is not treated as convicting either. What matters is which
*findings* survive an independent measurement:

| Claim | Original | v0.7 re-measurement | Verdict |
| :--- | :--- | :--- | :--- |
| §8 `WITHIN` parenthetical share | 74% (119/161) | 84% (152/180) | **Confirmed** — differs in count, agrees in finding |
| §15 vague-temporal share of pool | 12% (111/960) | 12% (202/1679) | **Confirmed — exact rate match** |
| §16 efforts-qualifier share of pool | 3% (28/960) | 3% (52/1679) | **Confirmed — exact rate match** |
| §17 chained conditions | 0.2% (2/960) | 0.9% (15/1679) | **Not reproduced** — see §18.4 |
| Per-document raw counts | manifest | 134 of 196 values differ | Ambiguous by construction |

§15's and §16's rates reproducing **exactly**, off a pool built by a different rule, is
strong evidence both were genuinely measured.

**With one caveat found the hard way (§18.6): these rates are sensitive to segment size,
not just to segment count.** A defective intermediate enumeration that produced maximal
~2,000-character segments measured the same two properties at 24% and 7% — because a
longer segment has more chances to contain a qualifier. The agreement above therefore says
the original pool was built from *paragraph-sized* segments like the corrected one (median
561 characters), and is not a claim that any pool of any shape would reproduce it. A future
re-measurement must report its segment-size distribution alongside the rate, or the number
is not comparable.

### 18.4 §17's frequency did not reproduce, and is corrected downward in confidence

v0.7 measures chained conditions at 1.0% of the pool against the claimed 0.2% — a 5×
difference in rate, not a counting quibble. Both measurements agree the class is **rare**,
which is the only load-bearing part of §17.5's reasoning ("the rule exists for
correctness, not volume"), so §17's rule stands unchanged. But the specific figure `2` is
**no longer cited as established**; use the reproducible measurement or none.

### 18.5 What is still not verified

- **§13's selection-bias audit.** Its comparison table comes from re-running the original
  selection against the excluded types. Re-deriving it means redoing the sampling, not
  just re-profiling the 28 documents that were kept. The audit's conclusion is unaffected
  by anything in §18, and equally is not corroborated by it.
- **The eligible-segment pool is not the same pool.** v0.7's enumeration applies only
  §2.1's two mechanical criteria (length band, modal presence); the original 960 was
  reached some other way. §§15–17's *rates* reproduce, so the two pools appear to sample
  the same population — but they are not the same pool, and the 960 figure itself is not
  confirmed.
- **Nothing here is an annotation.** No gold item exists. §18 verifies the corpus and the
  statistics reasoned from it, nothing downstream of either.

### 18.6 The segment-enumeration defect (found before batch 1 was drawn)

The first enumeration split documents on single newlines. It put **24% fragments** into
the pool — entries beginning or ending mid-clause, which no annotator can annotate — and
they were **difficulty-correlated**: 48% of EDGAR segments against 21% of CUAD's, and 32%
of the hard stratum against 20% of the standard one.

**That is why this mattered enough to stop batch 1 for.** A drawn segment rejected under
§2 is replaced from its own stratum's queue, so the hard stratum would have been depleted
fastest — eroding §2.2's 25-item floor while every individual rejection looked perfectly
justified in its own log entry. It is the same class of difficulty-correlated selection
bias §13's audit was written about, arriving through a different mechanism, and it would
have been invisible in the finished gold set.

**Root cause: line structure is not consistent across this corpus and cannot be relied
on.** C04 stores one paragraph per line; C02 is hard-wrapped at ~93 characters *with blank
lines between the wrapped lines*, so blank lines are not paragraph boundaries there; EDGAR
emits a newline per block tag. No line-based rule survives all three.

Two candidate fixes were measured and one was rejected:

| Approach | Fragments | Verdict |
| :--- | :--- | :--- |
| Split on single newlines | 24% | Rejected — the original defect |
| Group whole sentences to the 2,000-char ceiling | 4.8% | **Rejected** — produced maximal blobs violating §2's "1–3 obligation-bearing clauses", and distorted §§15–16's rates to 24%/7% |
| Reconstruct paragraphs by sentence continuation | **4.6%** | Adopted (`reconstruct_paragraphs`) |

**Difficulty correlation is resolved**, which was the actual reason to stop:

| Slice | Before | After |
| :--- | :--- | :--- |
| Hard stratum | 32% | **4.6%** |
| Standard stratum | 20% | **4.5%** |
| CUAD | 21% | 3.4% |

The hard and standard strata are now within 0.1 points of each other. Pool: **1,679
segments** (408 hard, 1,271 standard), median segment 563 characters.

**The residual 4.6% is mostly the fragment detector's own false positives**, not
fragments: 34 complete clauses opening with a list marker (`(b) Except where AMAG is
required by Applicable Law…`), 24 opening with `$` in insurance-limit tables, 7 redaction
headers, 2 CUAD page-footer artifacts, 1 bankruptcy docket header. The last three classes
are removed by §2's semantic exclusions regardless.

**Separate finding, still open: E06 is not a contract.** It is `a04-3512_110k.htm`, a
complete Form 10-K annual report for AES Red Oak LLC (1.09 MB) — cover page, MD&A,
financial statements. The manifest labels it `contract_type: "maintenance"`, but
"MAINTENANCE AGREEMENT" appears **zero** times in it; the single "Maintenance Agreement"
hit is an MD&A heading *describing* a contract executed elsewhere. It contributes 194 pool
segments (11.6%) of disclosure prose and accounts for 114 of EDGAR's 137 residual
fragments — excluding it takes the pool to 4.6% overall and EDGAR to 13.1%. This was a
corpus-composition defect in the committed manifest, not an enumeration defect.

**Resolved in v0.10: E06 retired, replaced by E07** (manifest v0.4). E07 is Instinet
Group's `SOFTWARE MAINTENANCE AGREEMENT` (EX-10.35, accession 0000950123-02-002976,
30,246 bytes), drawn by seeded random — seed `20260817`, the reviewer's — from an EDGAR
full-text hit list of 352 exhibit-shaped candidates, per §13's own method, with **five
logged rejections above it**.

**The selection check that E06's original selection lacked:** a candidate now qualifies
only if `MAINTEN` appears in the document's **own title**, not merely somewhere in its
body. This was added after the first pass of the redraw selected an *LLC Membership
Interest Purchase Agreement* that mentions maintenance agreements 24 times — reproducing
E06's exact failure mode inside the fix for it. Body-frequency is not evidence of document
type; only the title is.

E06 is retained in the manifest under `retired_documents` with its real SHA-256, so the
substitution is auditable rather than silent. It was standard-stratum (`xref_pct` 1), so
§2.2's hard floor was unaffected and the hard queue is unchanged by the swap. Pool after
replacement: **1,514 segments** (408 hard, 1,106 standard); §15's and §16's rates still
reproduce at 12% and 3%.

---

## 19. Recalibration (v0.26) — measured cost, measured discovery rate

Added 2026-08-21, after batch 2 was paused at 8 of 10 items. **No annotation rule changes
here.** This section records what the first 18 items actually cost and what that does and
does not license, separating measured quantities from judgment. Every figure below marked
*measured* is reproducible from the artifacts named; every figure marked *assumption* is
not.

### 19.1 The cost of batches 1 and 2 — measured

Source: session transcript message timestamps (`1fb27e05` for batch 2, the corresponding
window of `788ae2d2` for batch 1), plus `annotated_at`/`logged_at` in the item and exclusion
files. Overnight idle is excluded; "active elapsed" is wall-clock minus gaps in which
neither party was working.

| | batch 1 | batch 2 (8 items) |
| :--- | ---: | ---: |
| raw wall-clock span | 836.1 min | 1,028.4 min |
| overnight idle removed | 693.1 min | 807.4 min |
| **active elapsed** | **143.0 min** | **221.0 min** |
| **min/item** | **14.3** | **27.6** |
| drafter working time | 74.1 min (52%) | 57.7 min (26%) |
| reviewer turnaround | 68.8 min (48%) | 163.4 min (74%) |
| blocking adjudication gaps (≥5 min) | 4 | 9 |
| mean reviewer time per gap | 17.2 min | 18.2 min |
| segment-level acceptance | 38% (8/21) | 29% (4/14) |

**The throughput limiter is reviewer adjudication latency, not annotation.** Drafter working
time *fell* between batches while producing the same number of rules over fewer items; the
entire 78-minute increase is reviewer turnaround, and reviewer time per decision is
essentially constant. What changed is the number of decisions requiring adjudication.

**Two corrections to figures previously on record**, both of which quoted raw wall-clock
including overnight idle and overstate real cost by 4–6×: batch 1 was recorded as *"814
minutes wall-clock, ≈90 min/item"* and batch 2's in-session close-out reported *"1,028 min ·
17.1 h → 128 min/item."* The real figures are 143.0 min / 14.3 min/item and 221.0 min /
27.6 min/item.

**Reviewer-error correction cycles cost 14.6 min of batch 2's 221.0 — 6.6%** (the `18%`
figure exchange, 18:17:25–18:22:55; the phantom-item-7 exchange, 09:33:04–09:42:09).
Error-adjusted rate: 25.8 min/item. Both cycles produced a real corpus measurement as a
byproduct (§2.4's OCR class; the efforts-qualifier frequency). **Reviewer error is not a
material cost driver and correcting for it does not change any planning number.**

### 19.2 Rule-discovery rate — measured, and NOT tapering

Bumps per item, in annotation order, item 1 as baseline:
`[1,0,0,1,0,1,1,1,0, 1,1,2,2,0,2,0,0]` — 13 bumps over 17 scoreable positions.

| | batch 1 | batch 2 | ratio | exact p | 95% CI on ratio |
| :--- | ---: | ---: | ---: | ---: | :--- |
| item-stamped bumps (v0.12→v0.17 / v0.17→v0.25) | 5/10 = 0.50 | 8/8 = 1.00 | 2.00 | 0.168 | [0.65, 6.11] |
| incl. batch-1 draw-walk rules (v0.10, v0.11) | 7/10 = 0.70 | 8/8 = 1.00 | 1.43 | 0.330 | [0.52, 3.94] |

Poisson regression of bumps on item index: slope **+0.0322/item** (multiplier 1.033×), 95%
profile-likelihood CI on the multiplier **[0.924, 1.159]**, LR χ² = 0.321 (1 df), **p >
0.05**. First 6 items: 3 bumps. Last 6: 6 bumps.

**There is no evidence of tapering. Both point estimates increase; neither is significant;
the interval is compatible with anything from a 7.6% decline to a 15.9% rise per item.** All
planning below therefore assumes the **non-tapered** batch-2 rate. A taper would be a welcome
surprise, never a premise.

**A document-saturation model was proposed and falsified on this data**, recorded so it is
not re-proposed: batch 1 drew from 7 documents and produced 5 bumps (0.71/doc); batch 2 drew
from **3** and produced **8** (2.67/doc) — fewer documents, more rules. Within-document
position does not rescue it (first-in-document items: 0.50 bumps in batch 1, 1.67 in batch
2). The surviving hypothesis — consistent with the data, **not** established at n=18 — is
that discovery tracks which drafting patterns a given draw happens to surface, which implies
high batch-to-batch variance and means no single batch's rate is a reliable estimator.

### 19.3 Conforming debt, and four false claims corrected

**154 outstanding item × rule re-checks** *(corrected at v0.27; v0.26 said 127, having
counted version bumps rather than rules — v0.16, v0.17 and v0.21 each introduced two)*.
Fifteen of the 18 locked items were annotated against a ruleset that has since changed — `E01-01` has never been checked against 13 later
rule versions, `E03-01`/`C22-01`/`C03-01` against 12, down to 0 for the `C02` trio. §10's
conforming pass is mandatory before the freeze regardless; §10 now runs it at 18 items. Of
the 154, **139 clear mechanically and 15 need reviewer judgment** — see §19.7.

Three claims in this document were false and are corrected at v0.26:

1. The header read **"No items have been annotated against this document yet"** from v0.1
   through v0.25. Eighteen have, since 2026-08-19.
2. The **v0.15** changelog entry claimed "v0.15 is the version batch 1 is annotated under."
3. The **v0.17** entry claimed the same thing for v0.17, contradicting (2).

Batch 1's items in fact stamp **six** versions (v0.12 ×1, v0.13 ×3, v0.14 ×2, v0.15 ×1,
v0.16 ×1, v0.17 ×2), monotonically increasing with annotation time. The per-item stamps are
the honest artifact and §10's rule was followed correctly; the summary claims overstated.
`apps/brain/evals/goldens/batch01/SUMMARY.md` carries the same defect ("Guideline version:
v0.17") and is **not** corrected here — it is consolidation-pass work.

**A fourth false claim, corrected at v0.29 — and the first caught by §10's own close-out
consistency check rather than by a later session.** The Status line read, from v0.26 through
v0.28, that the consolidation pass was *"in progress, not complete"*, that *"Items stamp
guideline versions v0.12–v0.25"*, and that *"the §10 conforming pass has **not** run."* All
three were false the moment the pass completed: v0.28's own changelog entry says every
proposal was ruled and all 18 items conformed, and reading the items directly shows **all 18
now stamp `v0.28`** — a single version, which is what conforming means. The mechanism is the
one §10 predicts exactly: mid-pass wording is accurate when written and becomes false on
completion, and nothing in the normal editing flow revisits it. What is new is that the
check caught it **in the session that made it stale**, which is the whole point of adding it.
*(Also, and separately: the count in §10's own prose — "This document has carried a false
header claim three times" — is now four. It is left as written, being a dated record of what
was true when §10 was added; this entry is the correction.)*

### 19.4 Batch 2 is paused at 8 of 10

Two items remain undrawn. They are **not** being drawn until the consolidation pass
completes. The reason is not that the items are expensive (~55 min at the measured rate) but
that they cannot answer anything: adding 2 items to a 17-item sequence narrows §19.2's
interval by roughly 5%.

The consolidation pass closes, in one sitting: the **seven open decisions** — five rules at
`DEFAULT, PENDING CONFIRMATION` (§15 v0.4, §16 v0.5, §17 v0.6, §8.3.1 v0.23, §8.8 v0.24) and
two items at `DRAFTER_JUDGMENT_PENDING_REVIEW` (`C03-02`, `C11-01`) — three of which have
been open since **before batch 1 existed**, 18 items and 15 rule versions ago; the 154
re-checks (139 already cleared, §19.7); `SUMMARY.md`'s version claim; and a §7 amendment for a held-out draw against an
8-item batch 2. **Estimated ~6 h in v0.26; the §19.7 sweep cuts the re-check component
from 154 reviewer judgments to 15, so the realistic figure is now ~2.5–3 h.** The remaining
per-judgment cost still rests on the unmeasured 18.2 min-per-adjudication figure.

### 19.5 Target size: 100 is a working figure, NOT an analytically justified one

**Stated plainly because the analysis does not support the confidence a bare number implies.**

What *is* established, across the whole measured interval and independent of any unmeasured
parameter: **criterion 2 at ≥80% over all items is unreachable** (§9). That conclusion is
solid.

What is **not** established is the item count. The argument that 100 is near-minimal depends
on three things that do not bear the weight:

1. **An unmeasured true fully-correct rate.** The required scoreable N is 25 at a true 95%,
   54 at 90%, 87 at 88%, and 230 at 85%. No fully-correct rate has ever been computed for
   this pipeline. The choice of 90% is plausible, not evidenced.
2. **A gap-rate interval too wide to discriminate.** 7/18 = 38.9%, CI [20.3%, 61.4%] — from
   100 annotated items that is anywhere from **39 to 80 scoreable**, straddling the 54
   threshold entirely.
3. **An independence assumption the data violates.** Wilson intervals assume independent
   items; these cluster by segment (batch 2's 8 items came from 4 segments, 3 from
   `C02-021` alone). Clustering widens the true interval, so every required-N figure above
   is an **underestimate**.

**100 therefore stands as the working target because it is the existing specification and
nothing yet justifies changing it — not because it was derived.** The decision is deferred to
after the scoring harness runs against the 18 already-locked items, which is the cheapest
available way to learn which column of the required-N table this project is actually in and
requires no further annotation.

### 19.6 Planning figures — and their status

**Assumption, not measurement:** `min/item = (adjudications/item × 18.2) + 7`. This is a
**two-parameter model fitted to two data points — zero residual degrees of freedom, so it
cannot fail to fit.** It is a structural story about where time goes, not a validated law.

| | adj/item | min/item | remaining 82 items |
| :--- | ---: | ---: | ---: |
| batch-1 rate — taper, **not assumed** | 0.40 | 14.3 | 19.5 h |
| **batch-2 measured rate — the plan** | **1.13** | **27.6** | **37.7 h** |
| +50% | 1.70 | 37.9 | 51.9 h |
| contingency ceiling | 1.82 | 40.1 | 54.8 h |

**Plan on 38 h; hold contingency to 55 h.** Total to a scored criterion-2 number ≈ **62–73 h**
(consolidation 6 · harness build and run 4–8 · 82 items 38 · freeze-time conforming 6 · §7
held-out 8–15), of which the harness, held-out and re-check components are **guesses with no
measured basis**. An unquantified `K ≥ 4 → REDESIGN` branch in §7 would reset most of it.

**Tripwire.** Record adjudications per item per batch — currently recoverable only by mining
transcripts. If batch 3 produces **≥15 bumps over 10 items** (adj/item ≥ 1.50), the 38 h plan
is broken and target size re-opens. Because discovery is draw-dependent and high-variance
(§19.2), evaluate against the cumulative rate across batches 2–3, never batch 3 alone.

### 19.7 Consolidation sweep — 139 of 154 re-checks cleared mechanically

Run 2026-08-21 as the first step of the consolidation pass. For each of §19.3's 154 item ×
rule pairs, a detector asks whether the later rule could apply to that item at all. A pair
clears only when no detector fires; every fired pair goes to the reviewer.

**Result: 139 cleared (90%), 15 need a reviewer look.**

| item | stamped | unchecked | flagged | rules to look at |
| :--- | :--- | ---: | ---: | :--- |
| `E01-01` | v0.12 | 16 | 5 | §8.3 compound, §8.3 split rule, §8.4 mutual, §3.5.3 passive, §8.3.1 split-span |
| `E03-01` | v0.13 | 15 | 1 | §8.4 mutual |
| `C22-01` | v0.13 | 15 | 1 | §8.4 mutual |
| `C03-01` | v0.13 | 15 | 3 | §8.3 compound, §8.3 split rule, §8.3.1 split-span |
| `C03-02` | v0.14 | 14 | 2 | §8.3 split rule, §8.3.1 split-span |
| `C11-01` | v0.17 | 9 | 1 | §3.5.1.1 disjunctive obligors |
| `C04-01` | v0.18 | 8 | 1 | §8.3.1 split-span |
| `C04-02` | v0.19 | 7 | 1 | §3.5.2 beneficiary purpose |
| `C03-03`, `E07-01`, `C17-01`, `C17-02`, `C04-03`, `C14-01`, `C14-02`, `C02-01/02/03` | — | 71 | 0 | fully cleared |

**The detectors are deliberately high-recall, low-precision, and that is the correct bias
here** — a false positive costs reviewer minutes, a false negative silently leaves a
conformance gap. The §8.3/§8.3.1 compound-and-split detectors in particular over-fire on noun
conjunctions; they are a screen, not a verdict.

**A detector bug found and fixed during the sweep, recorded because it is the same class of
error §18 exists to catch.** The §2.4 OCR detector was first written `[a-hj-z]`, intending to
exclude the real one-letter words *a* and *I* — but that class still contains `a`, so it
matched "in a", "of a", "to a" and fired on **11 of 18 items across 8 documents, at a 100%
false-positive rate with zero true positives**. §2.4's own measured ground truth — 6 segments,
all in `C11`, zero elsewhere — is what exposed it. Corrected to `[b-hj-z]`, after which it
fires on nothing, correctly: no locked item's segment carries the split-word signature, and
`C11-01` was already verified clean when §2.4 was written.


---

## 20. Pending adjudication (v0.28) — PROPOSED, NOT ADOPTED

**STATUS AT CLOSE (2026-08-22): all 16 items in this section are ruled — 7 consolidation
decisions and 9 probe findings. Every approved rule has been written into its own rule section
above; §20.1/§20.2's rows are struck with their rulings, and §20.4 carries the full adjudication
log with rejected alternatives.** Items may now be stamped `v0.28` once the conforming pass
(§10) has run against the six affected locked items.

*(Original framing, retained: nothing in this section was in force while it was being
adjudicated; no rule section was modified until its proposal was individually approved.)* Each entry is adjudicated
individually and, only if approved, written into its own rule section — at which point it is
struck from here with the ruling recorded. This mirrors §10's discipline: a version string must
denote exactly one ruleset, so proposals are quarantined rather than mixed into live text.

Two sources feed this list: the consolidation sweep (§19.7) and the `E05-019` probe, which was
run against the proposals *before* any were adopted, precisely to find out whether they compose.

### 20.1 Seven proposed amendments (from the consolidation pass)

| # | proposal | touches | status |
| :-- | :--- | :--- | :--- |
| M1 | ~~Merge §3.5.1 + §3.5.1.1 + §8.4.1's value half into one slot-neutral party-slot rule~~ **ADOPTED — now §3.5.1** | §3.5.1, §3.5.1.1, §8.4, §8.4.1 | **RULED — approved as written** |
| M2 | ~~Merge §4.3's and §8.3's splitting tests into one performance-identity test~~ **ADOPTED — now §4.3** | §4.3, §8.3 | **RULED — approved as written** |
| M3 | ~~Restate §3.9's first trigger …~~ **ADOPTED — §3.9, §5, §21** | §3.9, §3.5, §5, §21 | **RULED — approved, both halves** |
| 4 | ~~Strike the `underspecified: true` instruction from §8.1 and §8.6~~ **ADOPTED — also §3.7.1, a third instance found on write-in** | §3.7.1, §8.1, §8.6 | **RULED — approved** |
| 5 | ~~New §3.8.1 — route a trailing qualifier by structure, not by marker word~~ **ADOPTED — §3.8.1, plus §8 table and §8.2 corrected** | §3.8.1, §8, §8.2, §4.3 | **RULED — approved, with (i) and (ii)** |
| 6 | ~~§15.5 — vague quantity + explicit trigger resolves to `RELATIVE_TO_TRIGGER`~~ **ADOPTED — option (a)** | §15.5 | **RULED — approved (a), F7 recorded** |
| 7 | ~~Pair A precedence — `on behalf of` governs over §3.5.3's obligee promotion~~ **ADOPTED — one sentence in §3.5.3** | §3.5.2, §3.5.3 | **RULED — approved** |

### 20.2 Seven probe findings (from `E05-019`)

| # | finding | kind | status |
| :-- | :--- | :--- | :--- |
| F1 | ~~`RELATIVE_TO_TRIGGER` preposition gap~~ **ADOPTED as §8.9, tag `relative_trigger_preposition`** | new corpus class | **RULED — approved** |
| F2 | ~~§8.3's `compound_action` tag over-fires on a same-taxonomy-verb doublet~~ **ADOPTED — §8.3 refined, three branches** | defect in an adopted rule | **RULED — (a)** |
| F3 | ~~Proposed §3.8.1 branch 1 false-positives on `if a claim shall be made`~~ **CONFIRMED — 63.3% FP rate measured; fix (c) delegates to §2/§3.2/§3.5.3/§8.8** | defect in proposal 5 | **RULED — (c)** |
| F4 | ~~M1 as first drafted is slot-asymmetric — no rule for a collective **obligee** (`such parties`)~~ **Claim partly falsified on test — see §20.4** | defect in proposal M1 | **RULED — (c)** |
| F5 | ~~M3 leaves `underspecified` undecidable at annotation time~~ **CONFIRMED — registry defined in §21** | defect in proposal M3 | **RULED — (b)** |
| F6 | ~~§2's cross-reference exclusion does not address a cross-reference inside a dropped carve-out~~ **ADOPTED — §2's row restated as scored-field dependence** | unstated boundary | **RULED — (a)** |
| F7 | ~~Proposal 6's correctness is model-quoting-dependent~~ **RECORDED as accepted risk in §15.5; second instance of the quote-boundary risk class** | accepted risk in proposal 6 | **RULED — recorded** |
| F8 | ~~Object-scope post-modifier vs `conditions` entry — no rule decided it~~ **ADOPTED — removal test added to §3.8** | unstated boundary | **RULED — approved** |
| F9 | **Surfaced by probe pass 3 (`C06-113`, fresh draw).** ~~No rule for an obligation restated within one segment~~ **ADOPTED — §4.3.1; §4.4's scope widened** | new corpus class | **RULED — approved** |

### 20.4 Adjudication log

Each entry is written when the reviewer rules, before the corresponding rule text is drafted.

**F4 — RULED (c), 2026-08-22.** *Slot-neutral prose, no new scored field; alternatives for a
joint or disjunctive `obligee` are recorded in `annotator_notes`.*

**The finding's original statement was falsified while being tested, and the correction is the
substantive part of this entry.** F4 first claimed that no rule in adopted v0.27 covered a
collective **obligee**. That is wrong: §3.5's rule is already slot-neutral — *"Annotate the
party alias exactly as it appears inside `span_text`"* — and its `ABSENT` branch is scoped to
*"a party genuinely not stated in the span."* `"such parties"` **is** stated and **is** in the
span, so §3.5 alone yields `obligee: "such parties"` with no amendment. §8.4.1 exists for the
obligor slot **only because §8.4 issued a competing instruction** (*"first-named party"*) that
had no referent for a collective subject; no rule issues a competing instruction for the obligee
slot, so there was nothing to disambiguate.

**The residual asymmetry is real but small:** the accept-set machinery is obligor-only
(`obligor_accept_set` is a §1 field; there is no `obligee_accept_set`, and §3.5.1/§3.5.1.1 write
only the obligor's). Measured over the 1,547-segment pool, obligee position after a dative verb:
**joint obligee 0 segments; disjunctive obligee 3 (0.2%); collective/relational 9 by the narrow
dative match.** **Zero of the 18 locked items has a multi-party obligee**, checked mechanically.

**Rejected alternatives, recorded so they are not relitigated.** *(b) full symmetry* — adding
`obligee_accept_set` to §1 and §5 clause 4 — was rejected as disproportionate at 0.2% and
because it would deepen an existing schema gap (9 of 10 batch-1 items already lack the
`obligor_accept_set` key entirely). *(a) reject outright* was rejected because the slot-neutrality
of the **test** was genuinely arbitrary even though the field asymmetry is now justified.
The reviewer's stated ground: this is the symmetric application of the principle §3.5.1 already
established for joint obligors — *"Tagging it would assert a v1 limitation that does not exist"* —
here, declining to assert a scoring need the corpus does not show.

**Consequence for M1:** step 1 is written slot-neutrally, with the accept-set branch scoped to
the `obligor` slot and `annotator_notes` carrying the rare obligee case. `E05-P2`'s annotation is
unchanged under any of the three options.

**M1 — APPROVED as written, 2026-08-22.** *Merged into a new §3.5.1, "The party slot."*

Three sections answered one question — *what string goes in the party slot?* — selected by one
binary test: **does the span name the individual parties filling this slot?** §3.5.1.1 derived
itself from §3.5.1 in its own text (*"§3.5.1's own test decides it"*) and gave an identical
instruction; §8.4.1 was the other branch of the same test, and existed only because §8.4 carried
a value instruction (*"first-named party"*) with no referent for a collective subject.

**Evidence the split misdirected annotation:** four locked items of the same family cite four
different rule sets — `C17-01` §8.4 only, `C17-02` §3.5.1 only, `C02-01` §3.5.1 + §3.5.1.1,
`C14-01` §8.4 + §8.4.1 + §8.3.1. `C17-01` and `C17-02` are the same named-conjunction shape
citing disjoint rules.

**Cost verified, not assumed: zero field values change.** All 18 locked items were checked
mechanically; every existing party value is already what the merged rule produces. Four items'
`rules_cited` normalize to `3.5.1`.

**§3.5.1.1 and §8.4.1 are retained as pointers, not deleted** — `C02-01` cites `3.5.1.1`, and
`C04-02`/`C14-01`/`C14-02` cite `8.4.1`; a citation must resolve. §8.4.1 keeps its measurement
table (collective 7.4%, distributive 4.7%, named conjunction 3.2%, `both Parties` 0.2%) and its
`ABSENT`-is-false reasoning, both cited by the merged §3.5.1. §8.4 keeps only its tag semantics.

**Rejected alternatives.** *Merge §8.4 in too* — rejected as orthogonal, and §8.4.1's own
measurement establishes the independence: only **31 of 132 (23%)** collective-reference sentences
carry a reciprocity marker, where a shared predicate would sit near 0% or 100%. *Keep §3.5.1.1
separate for the `and`/`or` semantics* — the distinction is real but produces no different
annotator action; retained as a note inside branch 1.

**M2 — APPROVED as written, 2026-08-22.** *§4.3 and §8.3's splitting tests merged into one
performance-identity test, stated once in §4.3.*

**The two rules genuinely conflicted.** §4.3 (v0.1) tested object identity; §8.3 (v0.15,
reviewer-confirmed) explicitly repudiated that test — *"not 'one object or two' on its own"* —
and gave *"shall promptly notify and remedy any breach"* as its counter-example. Run that
sentence through §4.3 and it is one item; through §8.3, two. Both were in force.

**Measured exposure: 29 pool segments (1.9%), 12 documents** carry the divergent shape
(`manufacture and test all Devices`, `obtain and maintain all necessary licenses`,
`label and package the Products`), concentrated in `C02` and `C03` — two documents that
between them already supplied 6 of the 18 locked items.

**Verification method, stated precisely because the reviewer required it and because the
condition as originally stated could not be met.** A fully automated comparison of the two
tests is **impossible**: §8.3's performance-identity test is irreducibly semantic — no detector
decides whether `label and package` is one performance. What was done instead:

1. *Mechanical, reproducible:* four high-recall coordination detectors run over the **full
   text of all 12 distinct source segments** behind the 18 locked items. **8 occurrences
   flagged across 6 segments; 6 segments clear.**
2. *Manual, shown in full:* each of the 8 classified as inside-an-annotated-clause or not,
   then both tests applied by hand to those that are.

**Result: exactly 2 of 8 occurrences sit inside an annotated clause — `C03-192`→`C03-02`
(both tests: one item) and `C14-076`→`C14-01`/`C14-02` (both tests: two items). Both agree.
Zero locked items require re-annotation.** The other 6 are in clauses no item was drawn from:
four with non-party or copular subjects, two in undrawn sentences.

**A detector recall gap, disclosed rather than quietly corrected.** The real `C14-076`
splitting sentence — *"Each party shall deduct such taxes … **and shall** promptly furnish …"* —
was **missed** by the two-modal detector: the text between the two modals is ~148 characters
against a `{0,140}` window. `C14-076` appears in the flagged list only because a *different*
coordination in the same segment was caught. Found by checking flagged context against the known
sentence, then covered manually. Same class as §19.7's `[a-hj-z]` bug: a pattern that passes
inspection while missing the real case. **An earlier presentation of M2 asserted `C14-01`/
`C14-02` were verified-agreeing; that conclusion was correct but had been reached by reading,
and the detector meant to back it had missed that very sentence.**

**F2 corroborated independently of the probe.** Occurrence 5 of the sweep is
*"shall indemnify and hold harmless the other Party"* in `C17-066` — the **same doublet** as the
probe's `E05-P1`, in a locked item's own source segment. F2's class (a coordinated pair whose
verbs collapse to a single taxonomy verb) therefore recurs in the corpus and is not an artifact
of the one probe segment. Carried forward to F2's adjudication.

**F5 — RULED (b), 2026-08-22.** *The scoring registry contains every party the source
document's preamble defines — proper names and defined roles alike — and never collectives,
distributives, relational references, or unnamed third parties. Written into §21 R3.*

**Unlike F4, the claim survived testing.** A grep of the whole guideline for any annotation-time
rule about what resolves returns only four passing uses of the adjective *"registry-resolvable"*
inside §3.5.1 — all assuming the concept, none defining membership. `underspecified` is scored
(§5 clause 8) and must be written at annotation time, so the gap was real.

**The rule was derived from the locked set, not invented.** Nine items assert
`underspecified: false`, and each is a constraint that *every* alias in it resolves. That set is
`AT&T, TIBCO, AMAG, Antares, Bellicum, Miltenyi` (proper names) **and**
`Vendor, Client, Provider, Recipient` (defined roles) — so the locked annotations already
presuppose that defined roles resolve. Option (c) proper-names-only would flip four further
items (`C03-01`, `C03-02`, `C17-01`, `E07-01`); option (a) an empty registry would contradict
all nine and make §9's "share correctly underspecified" 100% by construction.

**Testing F5 surfaced a larger, separate problem, now also resolved.** `ast.ResolvedParty`
carries `(party_id, canonical_name)` and **discards the span alias**, and `PipelineResult`
retains the `LLMCandidate` only for rejected/quarantined candidates. So the registry decision
does not only determine clause 8 — it determines whether **clauses 3 and 4 are evaluable at
all**, in the opposite direction: every party registered removes an item's alias from the
comparison. §5 had no rule for this. The party-comparison rule now in §5 closes it; the reasons
it matches against the registry rather than the model's own resolution path are recorded there.

**M3 — APPROVED, both halves, 2026-08-22.** *§3.9 trigger 1 restated to match
`typecheck.py`; registry definition and harness requirements in §21; §5 party-comparison rule.*

`typecheck.py` computes `underspecified = bool(missing_fields)` and `_resolve_party` appends on
`resolve_party() is None`, not on `ABSENT`. **437 of 1,547 pool segments (28.2%)** carry a party
reference that can never resolve. Consequences on locked items, checked individually:
`C14-01` and `C14-02` were **guaranteed clause-8 failures** (`false` where the pipeline emits
`true`); `E03-01` is guaranteed-wrong in the intended configuration (see decision 4);
`C11-01`/`C22-01`/`E01-01`/`C04-02` have the right value but understate the reason in
non-scored `missing_fields`; and **11 further items were undecidable** without a registry rule.

**Rejected alternatives.** *Change the code to match §3.9* — would require `resolve_party` to
treat an unresolvable-but-stated alias as resolved, inventing a party identity; forbidden by
Standing Principle 2 and §3.5's positional discipline. *Leave §3.9 and accept the mismatches* —
three guaranteed failures and eleven undecidable items out of 18. *Drop `underspecified` from
§5's predicate* — it is the field distinguishing "compiled faithfully" from "resolved", which
§9 requires precisely because the headline number is misread without it.

**Decision 4 — APPROVED, 2026-08-22.** *The `underspecified: true` instruction struck from
§8.1, §8.6 **and §3.7.1**.*

**A third instance was found while writing the approved change in.** The decision was put to the
reviewer as §8.1 and §8.6; a grep for every instruction setting the field showed §3.7.1 carries a
verbatim copy of §8.1's clause. Same defect, same fix, struck at the same time and recorded here
rather than left for a later grep to rediscover. The three *correct* uses of the field — §3.5's
`ABSENT`-party rule, §3.5.3's passive-obligor rule, §3.9's own explanatory paragraph — were
checked and left untouched.

**The contradiction was three-way, and §15.3 had already argued it in advance:** *"annotating
`underspecified = true` would therefore make **every** such item fail clause 8 … not because
extraction was wrong, but because gold asserted a capability v1 explicitly declined to build."*
§3.9's trigger list is closed; §14.2 forbids use outside it; `typecheck.py:153` returns `None`
for an absent temporal without appending to `missing_fields`.

**Live instance: `E03-01`.** Both parties (`Kissei`, `Rigel`) are preamble-defined proper names
that resolve under §21 R3, and `temporal: null` is never flagged — so the pipeline emits
`underspecified: false` for a perfect extraction while gold asserted `true`. A guaranteed
clause-8 failure manufactured entirely by the rule. **`C17-02` carried the same §8.6 instruction
but was masked**: it is `underspecified: true` anyway via its `ABSENT` obligee, so the defect was
live on two items and visible on one.

**Rejected alternative: widen §3.9 to flag `temporal: null`.** It contradicts `typecheck.py`'s
deliberate design, §15.3 rejected it in writing, and it would additionally fail clause 8 on every
vague-temporal item — §15's measured **12% of segments** — converting a scope decision into a
silent defect across a far larger class than the two gap rules. The fix stays the size of the
defect.

**Cost: one scored field changes.** `E03-01` `underspecified` `true` → `false`; it keeps
`missing_fields: ["temporal"]`, `redacted_phrase`, and its `redacted_value` tag. `C17-02` stays
`true`, now correctly derived from §3.9 trigger 1 rather than from §8.6.

**Together with M3 this closes all three of M3's flagged clause-8 failures** — `C14-01` and
`C14-02` by M3's trigger restatement, `E03-01` here.

**F3 — RULED (c), 2026-08-22.** *Branch 1 asks whether the qualifier would stand alone as an
obligation-bearing clause under §2 and §3.2, delegating to existing rules rather than applying a
fourth independent test.*

**Confirmed, and not a one-off.** The probe's case — *"if a claim in respect thereof **shall be
made** against the other parties hereto"* — has a subject and a modal but is a condition:
non-party subject, archaic conditional `shall`. Conditional subordinator + non-party subject +
`<modal> be` occurs in **13 pool segments (0.8%)**.

**The figure that originally sized branch 1 was measuring the wrong thing, and is corrected
here.** *"74.3% of `provided that` occurrences have a modal in the tail"* counts modals, not
obligations. Hand-classified seeded sample (seed `20260822`, n=30, §8.8's methodology), asking
of each *"would this clause, standing alone, be an obligation-bearing clause?"*: **11 genuine
branch-1 against 19 false positives — 36.7%, 95% Wilson CI [21.9%, 54.5%]**. Applied to the
128-occurrence modal-in-tail population: **~47 genuine, not 128**; as a share of all 171
`provided that` occurrences, **~27%, not 74.3%.** The v1 test's false-positive rate is **63.3%**.
The dominant false-positive class is the interpretive provision — *"nothing in this Section shall
inhibit…"*, *"no such severability shall be effective…"*, *"the foregoing shall not limit…"*.

**A second-order defect in the drafter's own first replacement, found while classifying the
sample and recorded rather than quietly dropped.** The proposed fix *"predicates a deontic modal
of a party subject"* fails on *"provided that such display, hanging signs, and interior banners
**shall be professionally produced and hung**"* — an agentless passive with a non-party subject,
which **§3.5.3 explicitly admits** as a real obligation with `obligor: ABSENT`. That fix would
route a genuine obligation into `conditions`, the same error F3 identifies, pointing the other
way. Option (c) survives both cases because it introduces no new test: it delegates to §2, §3.2,
§3.5.3 and §8.8, which already decide what counts as an obligation-bearing clause.

**No locked item is affected** — §3.8.1 did not exist when this was ruled; the ruling determines
the text decision 5 is presented with.

**Decision 5 — APPROVED, 2026-08-22, together with (i) and (ii).** *§3.8.1 added; §8's gap
table and §8.2's opening corrected to state measured compile behaviour; the underlying
production defect recorded in CLAUDE.md.*

**The routing gap was real and the locked set had already papered over it twice.** `C14-01`
sent a negative carve-out to destination 2 citing §8.2; `C04-01` sent an affirmative proviso to
destination 1 citing §3.8/§17. Both correct, neither citable to a rule that names the test.
§8.2 covered one marker word; non-`unless` carve-out markers outnumber `unless` **1.85 : 1** by
segment across 19–21 of the 28 documents.

**Branch 1 delegates to §2/§3.2/§3.5.3/§8.8 rather than applying its own test** — see F3's
entry for the two drafts that failed and why.

**Tag renamed `unless_unsupported` → `exception_unsupported`**: the class is semantic, not
lexical. `E01-01` and `C14-01` are re-stamped; no field value changes on either. §8.2 is
retained as a pointer — both items cite it.

**(i) §8's table row and §8.2's opening corrected.** Both asserted *"fails to parse."* Tested
against the real pipeline: a carve-out arriving as a `condition_raws` entry compiles cleanly
into an `AtomPredicate`. The claim was true of the DSL path only, which extraction never takes.

**(ii) The production defect is recorded in CLAUDE.md's debt list**, tied to the Normalizer
checkpoint, as an unfixed contradiction of `SPEC.md` §6's frozen never-silently-absorb
principle and the third instance of that pattern. Not gold-set work; recorded so it does not
live only in a conversation.

**Cost: zero scored fields change.** `E01-01` and `C14-01` re-stamped for the tag rename;
`C04-01`'s existing condition entry is confirmed and now citable to branch 2.

**Decision 6 — APPROVED, option (a), 2026-08-22.** *Vague quantity + explicit trigger resolves
to `RELATIVE_TO_TRIGGER`; F7 recorded in §15.5 as an accepted risk.*

**The collision was live in a locked item.** §15.5's `"Immediately upon X"` bullet and its
`"within a reasonable time"` bullet decided the same sentence differently, and `C11-01`'s
temporal — *"within a reasonable time after the Principal's death or mental incapacity"* — is
both. Measured at **22 pool segments (1.4%), 12 documents**, excluding `immediately upon`.

**Option (b) — restrict the rule to prepositions `_RELATIVE_RE` can actually accept — was
rejected on a principle this guideline has now applied twice.** §11 rejected widening
`_WITHIN_RE` before measuring, on the ground that it would tune the compiler to the corpus it is
about to be graded on; §8's standing posture is that a known gap is *"annotated honestly and
measured, never avoided."* Annotating `temporal: null` because the compiler cannot swallow
`upon` would hide F1's gap inside a field that looks correct. The principle was applied
consistently rather than relitigated.

**A consequence recorded rather than slipped in:** generalizing reverses the v0.4 bullet's
*"do not set `vague_temporal_phrase`"* instruction for `"Immediately upon X"`. The field is
excluded from §5's predicate (§15.4), so no score changes; §15.4's headline count becomes
complete instead of silently omitting trigger-bearing cases.

**F7 — RECORDED as an accepted risk, 2026-08-22.** The gold answer is reachable only if the
extractor quotes `temporal_raw` from the preposition: `after the receipt …` classifies,
`Promptly after the receipt …` returns `None`. Both are substrings of the span, so the grounding
gate permits either.

**F7 establishes a risk class, which is why it is recorded rather than merely noted.** It is the
**second independent instance** of *"does the extractor's quote start early enough to satisfy a
downstream anchor?"* — the first being the leading-subordinate-clause grounding bug already on
record in CLAUDE.md. Both are model quote-boundary decisions that determine whether
deterministic downstream code can accept the output at all; neither is reachable by any property
test over pure code, only by sampling real model output. That is Standing Principle 6's own
stated limit, arrived at from a second direction.

**Cost: one locked item changes a scored field.** `C11-01` gains
`temporal: RELATIVE_TO_TRIGGER(after, "the Principal's death or mental incapacity")` in place of
`null`, keeping its `vague_temporal_phrase`.

**F1 — APPROVED as §8.9, 2026-08-22.** *New gap class and tag `relative_trigger_preposition`;
`_RELATIVE_RE` widening deferred, not rejected.*

**The largest single finding of the consolidation pass.** `_RELATIVE_RE` accepts two
prepositions; `upon`, `following`, `prior to` and `on` fall through to `UNMAPPABLE_TEMPORAL`,
rejecting the whole candidate. Measured against the real classifier: **111 of 142 trigger-bearing
segments rejected, 3.58 : 1** — against §8.6's 7 confirmed instances for the sibling defect in
`_WITHIN_RE`.

**Kept separate from §8.6 rather than folded in**: different regex, different cause, different
fix. Folding would inflate §8.6's measured size with a differently-caused class — §8.6's own
objection to being folded into §8's parenthetical row.

**Third consistent application of §11's measure-before-changing principle.** §11 deferred
widening `_WITHIN_RE`; decision 6 rejected restricting §15.5 to prepositions the compiler can
already swallow; §8.9 defers widening `_RELATIVE_RE`. The reviewer's note on the record: three
consistent applications is evidence of a real, stable design principle rather than an ad hoc
call made once and reused loosely. The one-line widening
(`before|after|upon|following|prior to|on`) is queued as a named candidate for after criterion
1b has produced a baseline, not rejected.

**Cost: zero locked items.** No locked item carries an `upon`/`following`/`prior to` trigger
temporal; probe `E05-P1` already carries the tag provisionally.

**Decision 7 — APPROVED, 2026-08-22.** *One-sentence precedence clarification in §3.5.3:
`on behalf of` governs, and that party is never promoted to `obligee`.*

**The drafter's earlier estimate of this class was too high and is corrected here.** The party-
family walkthrough reported *"12 co-occurrences → 6 survive inspection → single-digit, ≤5."*
That excluded definitions and copular constructions but never checked whether the two
constructions sit in the **same clause**. Measuring the character gap between them leaves
**exactly one genuine instance in 1,547 pool segments (0.06%)** — `C14-148`. The other eleven:
three definitions, three copular, two with an explicit by-agent (so §3.5.3 never fires), three
99–691 characters apart in different clauses.

**Approved at n=1 on cost asymmetry, not frequency, and the distinction is the reviewer's
stated ground:** this is not new machinery — no field, no tag, no schema change — it closes an
ambiguity between **two rules that already exist**, which would otherwise force a full
re-derivation of the §3.5.2/§3.5.3 boundary the next time anyone hits it. That is a different
cost category from F4's rejected option (b) (a new scored field plus a migration across 18
items at 0.2%), and from the low-frequency cases rejected elsewhere in this pass.

**The measurement is stated inline in §3.5.3** so the class is never later cited as common.

**Cost: zero locked items; the probe is unaffected** (`E05-P1` has an explicit by-agent, so
§3.5.3 never fires on it).

---

**All seven original consolidation decisions are now ruled: M1, M2, M3, the §8.1/§8.6/§3.7.1
strike, §3.8.1, §15.5, and this.** Probe findings F1, F3, F4, F5 and F7 are ruled. **F2 and F6
remain open**, followed by the re-run of probe `E05-019` against adopted v0.28.

**F2 — APPROVED (a), 2026-08-22.** *§8.3's `compound_action` tag fires only where a verb is
actually lost; class-3 co-occurrence with `action_not_in_taxonomy` settled at the same time.*

**Approved without first sizing the class, deliberately.** The reviewer's stated ground: this is
a correctness fix to an existing tag's false-positive rate, not new scoring infrastructure, so
the argument — *same taxonomy verb → nothing lost → the tag firing is simply wrong* — does not
depend on frequency, unlike the earlier low-frequency cases where the rate genuinely decided
whether new machinery was worth building. The rate is recoverable later from `known_gaps` data.

**A corpus-wide rate was attempted and discarded** — the classifier was defective; see the
standing note in CLAUDE.md (Standing Principle 7). Two real instances stand on their own: the
probe's, and `C17-066` in a locked item's own source segment, found independently by M2's sweep.

**Cost: zero locked items.** `C03-02` is `provide`+`keep current` → `PROVIDE`+`MAINTAIN`, two
different taxonomy verbs, so its tag stays.

**F6 — APPROVED (a), 2026-08-22.** *§2's cross-reference exclusion restated: the test is whether
a **scored field** depends on resolving the reference, not whether a reference is present.*

**This writes down existing practice; it was verified against the logs, not assumed.** All six
exclusions citing cross-reference dependence are genuine dependence cases — `C04-018` (scope,
three places), `E03-005` (temporal), `C04-118` (object/amount), `C05-043` (the primary duty
qualified), `C15-046` (the action's manner), `C11-079` (the operative proviso). Every one
survives the narrower test unchanged, so no exclusion is overturned.

**The gap it closes:** **424 of 1,547 pool segments (27.4%)** contain a cross-reference token
while only 6 of 27 exclusions cite one — so a presence-based reading was never actually being
applied, but nothing said so, and it left `E05-P1`'s case (a reference inside a §3.8.1 branch-3
carve-out that reaches no scored field) undecided.

**A self-raised depletion concern, tested and not reproduced.** Because §2.2's hard stratum is
*defined* by cross-reference density (`xref_pct ≥ 20`), cross-reference exclusions could
preferentially deplete the documents the 25-item floor protects — §13's and §18.6's failure mode
through a third mechanism. Measured: cross-reference exclusions split **3 hard / 3 standard**
against an all-exclusions split of 14/13, and the locked set stands at **6 of 18 hard (33%)**,
above §2.2's 25% floor. **No depletion at n=18.** Recorded rather than dropped, and flagged for
**re-check at batch 3** — the floor is a per-100 figure and 18 items is a small sample. If
anything the amendment cuts against depletion, since it admits segments the ambiguous reading
might have excluded.

**F8 — APPROVED, 2026-08-22.** *Removal test added to §3.8: a condition states a circumstance
under which the duty applies; a phrase restricting which instances of the object are covered is
object scope.*

**Surfaced by the v0.28 re-run, not by the first probe pass** — the first pass produced one new
class and five defects in the proposed amendments; the second produced this, and no defects.

**Smaller than it first appeared, because the extraction prompt already implies the answer.**
`prompts/extraction/v2.yaml` defines `object_raw_text` as *"the phrase naming that object"* and
`condition_raws` as *"'if'-type conditional phrases that this obligation depends on."* A scope
modifier on the object is neither, so a correct extraction emits it nowhere, and gold annotating
it as a condition would score a correct extraction wrong on §5's count-sensitive clause 7. The
rule was never written down because the prompt made it unnecessary — until a segment appeared
where the phrase was long enough to look like a condition.

**Verified: all 8 `conditions` entries across the 18 locked items pass the removal test as
conditions; none is an object-scope phrase.** Nothing is overturned. Class size: **93 pool
segments (6.0%)**, larger than several classes that earned their own rules in this pass.

**Why it needed a rule at all rather than being left to judgment:** `conditions` count is an
exact-match field, so §14.3 routes any ambiguity to **escalation**, not to an accept-set. At 6.0%
of segments that is roughly 1–2 items per batch of 10 against §14.4's budget of ≤2 per batch —
the ambiguity alone would have consumed the escalation budget.

**A residual is tracked in CLAUDE.md's debt list rather than resolved here:** gold's existing
conditions use several non-`if` markers (`upon`, `As requested by`, `solely to the extent`,
`provided that`) while the prompt says *"if"-type*. Whether the model actually emits
`condition_raws` for those markers is unverified against real output and is only checkable by a
live run.

**F9 — APPROVED, 2026-08-22.** *§4.3.1 added; §4.4's scope widened to cover a span excluded as a
restatement rather than by §2.*

**Surfaced by probe pass 3** — a seeded random draw (`20260822`) from the 309 eligible segments
in the 11 never-touched documents, screened against §2 with five rejections logged. Selection
method was deliberately changed from pass 1's open-rule-coverage scoring, which biases toward
finding issues adjacent to rules already known.

**The reviewer's proposed treatment was tested against the motivating case and half of it did
not survive.** *"Annotate the more complete restatement"* presupposes one clause contains the
other; `C06-113`'s two `may abandon` clauses differ on **two scored fields** (trigger text and
object restriction) and neither contains the other. Step 1 — the actual-identity test — was added
in front of the treatment and does the real work: it reclassifies `C06-113` as **three distinct
obligations**, so the segment that produced this rule never reaches its step 2.

**§4.4 reused rather than a new tag invented.** Annotating both restatements costs a `MISSED`;
dropping one costs an `UNEXPECTED`; §4.4's "neither correct nor a false positive" is the only
neutral treatment, and it already existed.

**Step 2 is recorded as UNTESTED.** No instance has arisen in any material seen — the same
footing §8.3's split branch held until `C14-076`. Its logical soundness must not borrow
confidence from step 1's demonstration.

**Cost: zero locked items** — no locked segment carries a restatement marker.

### 20.3 What this section does NOT claim

- **Not** that no merges were found. Three were identified (M1, M2, M3); the party-resolution
  comparison in the consolidation pass is the reasoning for M1 and against merging §3.5.2/§3.5.3
  and §8.4/§8.4.1.
- **Not** that discovery is finished. **Three independent probe passes produced three new
  classes** — F1 (pass 1, `E05-019` against the proposals), F8 (pass 2, `E05-019` against adopted
  v0.28), F9 (pass 3, `C06-113`, a fresh seeded draw from a never-touched document). The new-class
  rate did not fall across the three.
- **What the passes do establish**, and it is the narrower claim: the **defect** rate against the
  adopted ruleset went **5 → 0 → 0**. Pass 1 broke five of the six proposals it exercised
  (F2–F5, F7); passes 2 and 3 found none. The fixes hold, including on unseen material from a
  document type neither earlier pass touched. **"Composes correctly under test" is therefore
  supported; "complete" is not.**
- **Not** that the consolidation pass is complete. Seven pre-existing decisions remain open —
  five rules at `DEFAULT, PENDING CONFIRMATION` (§15 v0.4, §16 v0.5, §17 v0.6, §8.3.1 v0.23,
  §8.8 v0.24) and two items at `DRAFTER_JUDGMENT_PENDING_REVIEW` (`C03-02`, `C11-01`) — alongside
  15 of §19.3's 154 re-checks and `SUMMARY.md`'s uncorrected version claim.
- **Not** that discovery is slowing. §19.2's measurement is unchanged: no evidence of tapering.

---

## 21. Scoring-harness build requirements (v0.28)

**These are build requirements, not notes.** Each was derived from real corpus or real code
during the consolidation pass, and each has a failure mode that would be attributed to
extraction quality if it were missed. R5 exists so that R1–R3 cannot be silently violated.

### R1 — one `parties` registry per source document, torn down between documents

`symbols.resolve_party()` returns `None` when its query matches more than one row
(`len(rows) != 1` — a deliberate *"an ambiguous match is still UNRESOLVED, not a guess"*
decision). Measured across the 28-document corpus: **`Client` is a defined party role in both
E02 and E07; `Provider` and `Recipient` in both C17 and E01.** A single shared org registry
would therefore resolve those three aliases to nothing, flipping locked items **`E07-01`** and
**`C17-01`** from `underspecified: false` to `true` and failing §5 clause 8 on both — a scoring
failure caused entirely by harness setup. Mirrors what the eval-harness pilot already did for
its 2 synthetic parties.

> **CORRECTION IN PLACE (v0.65): THE RULE STANDS; ITS CITED EVIDENCE DOES NOT SURVIVE CHECKING.
> ALL THREE of the collisions the paragraph above names were measured against the corpus and the
> committed registries, and NONE of them reproduces.** Found while authoring `registry/E02.json`
> for batch 5's first E02 item — the first time any session had reason to read E02's preamble.
>
> | cited collision | what the documents actually define |
> | :--- | :--- |
> | `Client` in **E02** and E07 | E07 defines `Client` (= Instinet Corporation). **E02 defines no bare `Client` at all** — all 22 occurrences of the token are inside `Client Facility`, which E02 defines as *"the departments and facilities of the CBay customer"*, an **unnamed third party R3 excludes**. E02's registry could never have held the entry |
> | `Provider`/`Recipient` in C17 and **E01** | C17 defines both as roles and its registry carries them. **E01 defines `Service Provider` / `Service Recipient`** — 78 and 57 occurrences, **zero** bare `Provider`/`Recipient`, checked for definitional quotation marks as well as raw counts |
>
> **And the stated CONSEQUENCE was tested by execution rather than argued.** A single registry
> merged from all ten committed ones resolves `Client` → Instinct Corporation, `Provider` →
> Provider and `Recipient` → Recipient, **each uniquely** — so `E07-01` and `C17-01` would **not**
> flip, and the specific failure this paragraph predicts does not occur.
>
> **R1 IS NOT AMENDED AND EVERY REGISTRY IN THE REPOSITORY FOLLOWS IT.** Per-document registries
> remain correct on the ground that survives: `resolve_party()`'s `len(rows) != 1` rule is real,
> and `Provider` against E01's `Service Provider` is a genuine **near-miss** that a different
> document, or a registry authored with E01's role terms in it, could turn into an actual
> collision. What is falsified is the **measurement** offered in support, not the rule — the same
> footing as §8.9's `on`/`until` rows and §2.4's *"6 segments, contained"* claim, and the same
> corrections-are-new-text discipline. **Scoped honestly: this was measured over the ELEVEN
> committed registries, not over all 28 documents**, so it establishes that the cited collisions
> do not reproduce, never that no collision exists anywhere in the corpus.
>
> The identical claim is repeated in `evals/harness/registry.py`'s docstring — a **second copy**,
> the same hand-maintained-duplicate hazard v0.61 recorded for the tag vocabulary — and in
> CLAUDE.md's debt list. Both are corrected alongside this one.

### R2 — alias entries MUST be registered with exact span casing

The production query is:

```sql
SELECT id, canonical_name FROM parties
 WHERE lower(canonical_name) = lower(:alias) OR :alias = ANY(aliases)
```

`canonical_name` is matched **case-insensitively**; the `aliases` array is matched
**case-sensitively**. Gold stores party aliases verbatim from the span (§3.5), capitalization
included, so an alias registered in the wrong case silently fails to resolve.

**Concrete failing case:** gold `obligor: "Vendor"`; registry row
`canonical_name = 'Vendor Inc.'`, `aliases = ['vendor']`. Neither branch matches —
`lower('Vendor Inc.') ≠ lower('Vendor')`, and `'Vendor' = ANY(['vendor'])` is false — so
`resolve_party` returns `None`, the item flips to `underspecified: true`, and §5 clause 8 fails
on an item whose extraction was perfect. Registering `aliases = ['Vendor']` fixes it.

**This affects the `aliases` array only.** An alias that happens to equal `canonical_name` is
matched case-insensitively and is not exposed to this.

### R3 — registry contents are committed with the harness and published with every number

Per §3.9 trigger 1 and §20.4 (F5, option (b)): the registry holds every party the source
document's own preamble defines — proper names **and** defined roles — and never collectives,
distributives, relational references, or unnamed third parties. Whether an item is
`underspecified` is a function of this fixture, so a published criterion-2 number without its
registry is not reproducible.

### R4 — clause 3/4 comparison is by `party_id`, not by string, for resolved parties

Implement §5's party-comparison rule exactly. The model's own alias is **not** recoverable from
`PipelineResult` for a successfully typechecked obligation; do not build a scorer that assumes
it is.

### R6 — `UNEXPECTED` is a KNOWN OVER-COUNT until §4.4 spans are annotated (v0.28)

**Every report MUST carry this caveat verbatim until the underlying data exists:**

> *`UNEXPECTED` counts in gold-set scoring reports are a known over-count until
> `NOT_ANNOTATABLE` spans are annotated for all 12 gold segments (real judgment work, same
> review discipline as gold items, not yet scheduled).*

**The gap.** §4.4 says a prediction aligning to a `NOT_ANNOTATABLE` span *"counts as **neither**
a correct item **nor** a false positive"*, and §4.3.1 step 2 relies on that mechanism for
restatements. But **the item schema has no field for it.** `NOT_ANNOTATABLE` is a *segment*-level
fact and gold items are stored *item*-level, so there is nowhere to record the excluded clauses.
Consequently a prediction on any un-annotated clause inside a gold segment scores `UNEXPECTED` —
a false positive charged to extraction for correctly reading a clause §2 excludes.

**The eventual data shape, decided now so adding it later is additive rather than a rewrite:** a
per-segment file `goldens/batchNN/segments/<segment_id>.json` carrying
`[{span_char_start, span_char_end, reason}]`. Segment-level, because the fact is. The scorer
accepts this input from the outset and simply receives an empty list until it is populated.

**Why the interim state is honest rather than convenient.** The alternatives were to fabricate
precision (suppress `UNEXPECTED` and report nothing) or to defer scoring entirely. Reporting the
count with a stated direction of error preserves the signal and names its bias. **It is a
measured over-count, not an unknown one: the error is one-directional and can only shrink.**

**The exclusion logs are a PARTIAL SOURCE for this data, which reduces the work and makes the
over-count triageable rather than merely acknowledged (v0.28, G1).** `E03-005` yields one gold
item, and the batch-1 exclusion log already names two further obligation-bearing clauses in that
same segment, with reasons: **`E03-005#itemize`** (*"For clarity, each Order Forecast shall
itemize…"* — logged `NOT AN ITEM (drafter's judgment, reviewer did not rule -- reversible at
batch review)`) and **`E03-005#discuss`** (cross-reference-dependent). A correct extraction of
either scores `UNEXPECTED` today. So populating §4.4 data is **partly transcription from the
exclusion logs**, not wholly fresh judgment — and every `UNEXPECTED` the harness emits carries
its **span text and offsets** so it can be triaged against the log rather than counted blind.

**`E03-005#itemize` is additionally tracked as a `DRAFTER_JUDGMENT_PENDING_REVIEW` item** — the
log records that the reviewer never ruled on it and that it is reversible.

**Scheduling, stated so this does not quietly become permanent.** Populating it is annotation
work over **12 segments**, requiring the same per-item adjudication every gold item received.
Until it is done, R6's caveat travels with every published `UNEXPECTED` figure, and no precision
or false-positive claim may be made from gold-set scoring.

**SCHEDULED at v0.50 — §2.7 rules that this data is a by-product of drafting, and the paragraph
above is corrected on two points rather than merely satisfied.** (1) *"requiring the same
per-item adjudication every gold item received"* is **not** what §2.7 requires: a disposition
carries offsets, verbatim text, one of four outcome labels, a rule citation and one sentence of
reason — no `action`, no `object_class`, no accept-set, no field-level adjudication. That
narrowing is the whole cost control. (2) The measured retrofit is **39 spans over 22 segments**
(12 of them cassette-covered), of which roughly half already have prose to transcribe and 13 are
one-line class entries — not 12 segments of fresh per-item work.

**R6's verbatim caveat above still travels, and MUST, because §2.7 narrows it rather than
retiring it.** Measured across all 35 gold cassettes: **19 of the 24** grounded candidates that
score `UNEXPECTED` today are retired by populating this data (79%); the residual **5** are
sub-sentence spans falling *inside* sentences that already carry a gold item, which §2.7's
sentence-level unit does not reach. Delete the caveat only when the sub-sentence class is
addressed too. See `evals/goldens/holdout/SPLITTING_EXCLUSION_INVESTIGATION.md` §11 and
`splitting/disposition_cost.py`.

**§6.3 of that investigation corrected R6's *"partly transcription from the exclusion logs"*
claim downward to ~11%, and that correction is itself scoped**: it was measured over the 9
surplus clauses, a subsample selected for annotator disagreement. Over the 21 sentences §2.7
actually reaches, 10 already carry a genuine disposition. Both figures are right for their own
denominator; use the second when estimating this work.

### R5 — startup self-check, so R1–R3 cannot fail silently

Before scoring any item, the harness MUST assert, for every locked gold item in scope, that
**each of its `obligor`/`obligee` values resolves iff the item's annotated `underspecified`
value requires it to.** A mismatch is a **hard startup failure naming the item and the alias**,
never a scored result. Without R5 every fixture defect in R1–R3 surfaces as a clause-8 failure
indistinguishable from an extraction error — which is precisely how a harness measures its own
setup and reports it as model quality.

---

## 22. The conforming blocker (v0.31) — OPEN DECISION, nothing changed

§8.3.1's v0.31 amendment changes exactly one locked item, `C14-02` (span `[184:253]` →
`[12:253]`, the only item tagged `shared_subject_split`). Conforming it is a two-line edit.
**It has not been made**, because restamping that item collides with two invariants that
each deserve an explicit decision rather than a convenient reading.

**Invariant A — one guideline stamp per scored set.** `run_scoring.guideline_version_from_items()`
raises when the 18 items stamp more than one version, on the ground that scoring items
annotated under different rulesets silently mixes two questions. Conforming `C14-02` alone
yields `{v0.28 ×17, v0.31 ×1}` and the scorer refuses to run. §10 permits mixed stamps
pre-freeze — batch 1 legitimately spanned six versions — so this invariant is **stricter than
§10 requires**, and may simply be wrong.

**Invariant B — `guideline_version` is a cassette-staleness dimension.** `Cassette.verify()`
treats a `guideline_version` mismatch as `StaleCassette`. Restamping all 18 items to `v0.31`
(the genuine conforming pass: the other 17 carry no `shared_subject_split` and conform
already) therefore invalidates **all 35 recorded cassettes** and demands a full re-record —
live model calls, and `C17-021` run 3 is known to be unobtainable at all.

**Why B looks like a real design defect rather than an inconvenience.** The guideline never
enters the model request. `prompts/` supplies the prompt; the corpus supplies the segment
text; the guideline governs only how the *answer is scored*, downstream and offline.
`cassette.py`'s own docstring justifies staleness in terms of *"the segment text, the prompt
version, or the model id"* — it does **not** argue for `guideline_version`, which was checked
anyway. Under the current rule the gold set can never be amended without re-spending model
calls, which inverts the purpose of recording cassettes and creates a standing incentive not
to correct a rule once found wrong — the exact failure this session has spent its time
undoing elsewhere.

### 22.1 Decision (v0.32): neither fix is adopted, and this is deferred on purpose

Two fixes were put forward — drop `guideline_version` from `Cassette.verify()`'s staleness
test while keeping it as provenance, and relax invariant A to permit mixed stamps pre-freeze.
**Both are REJECTED for now, and this is a decision, not an open recommendation.** A later
reader must not treat §22 as a to-do list.

**`C14-02` stays annotated under the superseded §8.3.1 v0.23 rule and continues to score
`MISSED`.** That is a known wrong number carrying an honest label — a tracked conforming gap
— and it is strictly better than the alternative on offer: a system in which correcting a
genuinely broken rule costs more than leaving it broken. Weakening either invariant so one
item becomes conformable would buy a marginally better score by making the harness
permanently less strict, which is the wrong trade in the wrong direction.

**REINFORCED, not re-litigated, by §7's cold second-annotator run (v0.43, 2026-08-29).**
`C14-02` is the single item the cold annotator did not match at all — exactly the predicted
consequence of staying unconformed, occurring independently rather than being re-argued here.
Nothing about this decision changes: `C14-02` still stays annotated under the superseded
§8.3.1 v0.23 rule, and whether this counts toward the "forcing function" described below is
left to that later session, not decided here.

**Why defer rather than solve it now.** The real question — how to handle a mid-flight
guideline correction against already-recorded cassettes — is a general one, and solving it in
the abstract against a sample of exactly one item invites a design fitted to that item rather
than to the problem. **The forcing function to wait for is a `v0.32`-or-later correction that
ALSO requires conforming**, i.e. a second, independent instance. At that point the question
has real shape, more than one case to generalise from, and a genuine cost to leaving it
unsolved. Until then this stays exactly as written: visible, tracked, and not quietly fixed.

**What must NOT happen in the meantime:** conforming `C14-02` alone (it yields mixed stamps
and the scorer will refuse to run), restamping all 18 items (it invalidates all 35 cassettes
and `C17-021` run 3 cannot be re-recorded at all), or relaxing a staleness dimension to route
around either.

### 22.2 Is v0.33 the second instance? **NOT DECIDED — deliberately held (v0.33)**

v0.33 queues three locked items for accept-set widening at the §10 freeze pass (`C02-03`,
`C11-01`, `C02-01` — §3.4's bounded exception). Those widenings **would** require conforming,
so the question arises immediately: does this satisfy §22.1's forcing function?

**The decision is to NOT decide yet, and the reason is the same one §22.1 itself gives.**
§22.1 declined to design against a sample of one. Ruling *now* that three queued
accept-set widenings constitute the second instance would repeat that error from the other
side — settling the general question against a scope estimated **in advance** of the pass that
determines it. The freeze pass conforms everything at once: `C14-02`'s §8.3.1 amendment, these
three widenings, and whatever batch 3 adds. **Its real, combined scope is knowable then and
only guessable now.**

**So the trigger is re-armed, not fired.** Re-evaluate at the freeze pass, against what is
actually on the table. Nothing in v0.33 is blocked by leaving this open: every v0.33 change is
forward-only or comparison-only, restamps nothing, and the three queued items keep scoring as
failures in the meantime — a stated understatement, which §9's inline disclosure reports.

### 22.3 Invariant B's real cost, measured for the first time (v0.49): staleness does not
disappear when a shared-segment item is restamped, it moves to the sibling

§22's invariant B was argued in the abstract — restamping an item invalidates its cassette,
demanding a live re-record. The v0.49 `C04-117` re-record (§10.1 F7's resolution, §9.2) is the
first time that cost was actually paid on a segment two gold items share, and it surfaced a
sharper shape than the abstract argument states.

`C04-117` backs **two** locked items, `C04-01` (stays `v0.28`) and `C04-02` (restamped `v0.48`
at the freeze pass, §10.1 F7). One cassette, one `guideline_version` field, two items with
different stamps sharing it — `Cassette.verify()` can only agree with one of them at a time.
Before this session, the cassette was recorded at `v0.28`: valid for `C04-01`, stale against
`C04-02`. Re-recording it at `v0.48` to unblock `C04-02`'s criterion-2 score flips this exactly:
now valid for `C04-02`, stale against `C04-01`. **The cassette did not go from stale to clean —
it went from stale-for-one-sibling to stale-for-the-other.** Nothing was gained for `C04-01`,
and nothing was lost for it either, beyond what was already true of the pre-v0.49 state read
the other way.

**Why this is worth a citable record of its own, separate from the v0.49 changelog entry that
disclosed it inline.** It is a **general property of a single-`guideline_version`-per-cassette
scheme**, not a fact about `C04-117` specifically: any segment backing two-or-more items whose
restamp history diverges will exhibit it, and the next occurrence should be recognised as an
instance of this rather than re-derived. It also sharpens §22's own framing — the abstract
argument treats "restamping invalidates the cassette" as if there is a clean before/after; the
real mechanism, now measured, is a **transfer of validity between the items that share the
recording**, not a simple gain or loss. `C04-01` is unaffected in practice today only because it
was never in criterion 2's denominator to begin with (its `known_gaps` question was never at
issue) — a future segment shared by two denominator-relevant items would make this transfer
directly costly rather than incidental, which is the case this record exists to make findable
before it happens.
