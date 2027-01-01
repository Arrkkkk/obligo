"""Aggregates scored runs into the figures section 9 requires, with the
caveats that make them honest.

Six decisions are implemented literally here rather than left to the caller,
because each is a way a report could quietly overstate:

G2 -- MODAL OUTCOME TIE-BREAK. Section 6 asks for "the per-item modal outcome
plus a count of items unstable across runs" but three runs can produce three
different outcomes, in which case no mode exists. Where there is no unique
mode the WORST outcome is reported, and such an item is always counted
unstable. Never round a measurement in the pipeline's favour; the instability
count carries the real signal either way.

G3 -- CRITERION 2's DUAL DENOMINATOR IS IN FORCE (section 9.1, v0.33). Approved
after being carried as "RECOMMENDED, NOT YET APPROVED" since v0.26. The PRIMARY
figure is items IR v1 can represent faithfully, and all-items is reported
ALONGSIDE it, never as the criterion. Both are still always emitted and always
labelled; what changed is which one is the criterion.

G3's PREDICATE CHANGED AT v0.59 (section 8.10 / section 10.1 F9) and the figure
MOVED: the in-force denominator is no longer `len(known_gaps) == 0` but
`gap_kinds.in_force_scope()`, which excludes by the tag's KIND. Measured by a
real run at the time it landed, 3/9 = 33.3% -> 3/10 = 30.0%: `corpus_artifact_in_span`
and `shared_subject_split` no longer exclude, because section 9.1 ground 1's own
text ("items IR v1 can represent faithfully") describes them exactly. The
numerator did not move, so this LOWERS the figure -- the safe direction for
section 3.6's monotone-widening hazard, unlike an accept-set widening.

Two independent grounds, recorded because they fail differently: (1)
reachability -- the all-items ceiling is ~39-61% at the measured gap rate, so
section 21's >=80% is unreachable there; contingent on that rate holding.
(2) validity -- the all-items denominator can count an IR that is knowingly NOT
a faithful representation as FULLY_CORRECT, which does NOT depend on the rate.
Ground 2 is why G6 exists.

G6 -- INLINE GAP DISCLOSURE AT THE NUMERATOR (section 9.1, v0.33). Any item in
either numerator carrying a non-empty known_gaps is named ON THE SPOT, beside
the figure, split into OVERSTATING gaps (exception_unsupported: the IR claims
MORE than the contract -- a monitor flags a breach the contract exempts) and
INCOMPLETENESS gaps (compound_action, mutual_obligation: the IR claims LESS --
a monitor misses a real breach). Not a footnote: the same on-the-spot rule
section 6.1 already imposes on a short run, for the same reason.

G6 AT v0.60: direction is disclosed for tags of a kind where GOLD DEPARTS FROM
THE DOCUMENT -- REPRESENTATIONAL and, since v0.60 (F18), WITHHELD_VALUE. A tag of
any other kind is disclosed BY ITS KIND with no direction, because gold is
faithful for those kinds and nothing departs from the contract -- see gap_kinds.
The UNCLASSIFIED bucket survives and now means "a tag whose KIND was never ruled
on", which is the decision a new tag must force.

(v0.59 said REPRESENTATIONAL alone. That was a PROXY for the test above -- correct
on the tags then live, wrong in general -- and F18 replaced it with the test
itself once `redacted_value` turned out to depart from the document too.)

Not hypothetical. The first scoring run's all-items numerator already held two
incompleteness items (C03-02, C04-02), and C14-01 -- an OVERSTATING item,
section 8.2's "stronger than the one the contract imposes" -- enters it as soon
as clause 5's number rule lands. section 8.2 defends the annotation convention
on the promise that such overstatement stays "recoverable from the data rather
than baked silently into a score"; a denominator that never reads the tag is
exactly that baking, and G6 is the reporting half of the fix.

G4 -- NO PREDICTED CEILING. Section 9 asks for "the expected all-items ceiling
stated in advance", but the consolidation pass established that the
tag-derived 39-61% ceiling is wrong item by item -- most tagged items compile
fine. Publishing it would quote a number already shown unsound. The report
states tag counts and the observed rate, and says explicitly that no per-item
reachability ceiling has been computed.

G5 -- A SHORT RUN STATES ITS RUN COUNT INLINE. Section 6.1 (v0.29) admits
items scored over fewer than 3 runs when the provider reproducibly refuses a
request, and requires the run count and reason stated ON THE SPOT wherever the
item's figure appears -- not in a footnote. ItemReport therefore carries
run_count, and render() annotates any item whose count differs from the set's
maximum. The n=2 tie resolves via G2's worst-outcome rule, which section 6.1
defers to as of v0.30; there is no separate "no modal outcome" status.

G1 -- UNSCOREABLE CANDIDATES CARRY THEIR SPAN TEXT. Section 21 R6's UNEXPECTED
over-count is triageable, not merely acknowledged: the exclusion logs already
name excluded obligation-bearing clauses for at least one segment
(E03-005#itemize, E03-005#discuss), so each UNEXPECTED is emitted with its span
so it can be checked against the log rather than counted blind.

G7 -- THE DENOMINATOR-SENSITIVITY BAND (evals/goldens/holdout/GAP_AGREEMENT_
DESIGN.md, approved 2026-08-29). `known_gaps` is not one of score.CLAUSES, so
two annotators can disagree about whether an item is even scoreable while K
(the section-5 agreement metric) stays silent about it -- and that
disagreement moves criterion 2's own denominator. When a `GapAgreementResult`
(evals.harness.gap_agreement) is supplied, the in-force criterion-2 line is
NEVER a bare point estimate: it always carries the band `[D_int, D_uni]` and
the `G_swing` verdict inline, per the design's mandatory display rule. Absent
a `GapAgreementResult` (no cold-annotator comparison exists for this run),
the point figure alone is still all that is computable, which is why this
stays an opt-in field rather than a hard requirement on every render().

G9 -- CLAUSE 2 ON A GENUINE-GAP ITEM IS A FORCED-CHOICE AGREEMENT CHECK, NOT AN
ACTION-IDENTIFICATION MEASUREMENT (section 8.8.5, v0.64, F22). Where the real
verb is outside the closed 34-verb taxonomy, section 8.8 puts the NEAREST verb
in `action` and THAT VERB ALONE in `action_accept_set`. That rule was CONFIRMED
at v0.64 -- but section 8.8's own SUB-CHOICE paragraph states the cost in its
own words: "an extractor scores clause 2 correct only by picking the SAME
near-miss the annotator picked". So on such an item clause 2 answers "did the
model settle on the same near-miss?" and NOT "did extraction identify the
action?", because no correct answer exists to identify. Confirming the rule
without saying so wherever the number appears would bank the complaint and
publish the figure anyway, which is the same failure section 9.1's ground 2
describes for tags generally -- the convention was sound, the reporting layer
was not keeping its half of the bargain. G9 is the reporting half.

The empty-set alternative (an empty `action_accept_set`, making every such item
an automatic PARTIAL) was re-priced at v0.64 and rejected: both figures are
recoverable from the committed data either way, since `action` holds the nearest
verb whichever the set is. So this is a DISCLOSURE, deliberately, and not a data
change.
"""

from __future__ import annotations

import collections
from dataclasses import dataclass, field
from typing import Iterable, Sequence

from evals.harness.gap_agreement import GapAgreementResult
from evals.harness.score import Outcome

# G6's gap taxonomy. RULED AT v0.59 (section 8.10, F9/F10): the vocabulary carries
# TWO axes, and `kind` is the first one -- `direction` applies only where GOLD
# DEPARTS FROM THE DOCUMENT. The five tags that were UNCLASSIFIED through v0.58 are
# resolved by KIND, not by finally assigning each a direction: for REACHABILITY,
# CORPUS_DEFECT and ANNOTATION_CONVENTION gold is FAITHFUL, so nothing departs from
# the contract and there is no direction to assign. Both maps and the denominator
# predicate live in one module so they cannot drift apart.
#
# AMENDED v0.60 (section 8.10.1, F18): WITHHELD_VALUE was in that faithful list and
# is NOT -- section 8.1 rules the field null for a clause the document states IS
# constrained, so `redacted_value` carries INCOMPLETENESS. It stays EXCLUDED from
# the denominator either way, now by ruling rather than pending one, so no published
# figure moved.
#
# Re-exported rather than moved outright: GAP_DIRECTION is the name every prior session
# record and test refers to, and a rename would make this ruling look like a bigger
# code change than it is.
from evals.harness.gap_kinds import (
    GAP_DIRECTION,
    GAP_KIND,
    DEFERRED_DIRECTION,
    UNCLASSIFIED_KIND,
    direction_of,
    in_force_scope,
    kind_of,
)

__all__ = ["GAP_DIRECTION", "GAP_KIND", "ItemReport", "Report", "build"]

# Worst-first severity. Used only for the no-unique-mode tie-break (G2).
SEVERITY = {Outcome.UNEXPECTED: 3, Outcome.MISSED: 2, Outcome.PARTIAL: 1, Outcome.FULLY_CORRECT: 0}

R6_CAVEAT = (
    "UNEXPECTED counts in gold-set scoring reports are a known over-count until "
    "NOT_ANNOTATABLE spans are annotated for all 12 gold segments (real judgment work, "
    "same review discipline as gold items, not yet scheduled)."
)


def modal_outcome(outcomes: Sequence[Outcome]) -> tuple[Outcome, bool]:
    """Returns (modal outcome, unstable). No unique mode -> worst outcome (G2)."""
    if not outcomes:
        raise ValueError("an item must have at least one run to have a modal outcome")
    counts = collections.Counter(outcomes)
    top = max(counts.values())
    tied = [o for o, n in counts.items() if n == top]
    unstable = len(set(outcomes)) > 1
    if len(tied) == 1:
        return tied[0], unstable
    return max(tied, key=lambda o: SEVERITY[o]), True


@dataclass(frozen=True)
class UnscoreableCandidate:
    """An UNEXPECTED prediction, emitted with enough context to triage it against
    the exclusion log rather than count it blind (G1)."""
    run: int
    segment_id: str
    char_start: int
    char_end: int
    span_text: str


@dataclass(frozen=True)
class CassetteUnscoreableItem:
    """G8 (F16, §10.1) -- a locked gold item with ZERO counted runs: either its
    segment has no recorded cassette at all (batch 3, not yet spent), or every
    run that exists is stale on guideline_version against THIS item's own
    stamp (§22.3's validity-transfer case -- a sibling item on the same
    segment may score fine). Excluded from both criterion-2 denominators
    exactly as an item run_scoring never reached would be, but DISCLOSED here
    with its own reason rather than left implicit or, as before F16's fix,
    crashing the whole run."""
    item_id: str
    reason: str


@dataclass
class ItemReport:
    item_id: str
    known_gaps: tuple[str, ...]
    outcomes: tuple[Outcome, ...]
    modal: Outcome
    unstable: bool
    failed_clauses: tuple[str, ...] = ()
    short_run_reason: str = ""      # G5: why this item has fewer runs than the set

    @property
    def run_count(self) -> int:
        return len(self.outcomes)


@dataclass
class Report:
    items: list[ItemReport] = field(default_factory=list)
    unscoreable_candidates: list[UnscoreableCandidate] = field(default_factory=list)
    vague_temporal_items: int = 0
    # 2027-01-01 (O3b): compiled, typechecked PREDICTIONS carrying
    # ast.Obligation.unmapped_temporal_raw -- a visibility count only, never
    # scored. Always 0 under the legacy "quarantine" policy. Total, and per
    # run number (run -> count over every segment replayed at that run).
    unmapped_temporal_predictions: int = 0
    unmapped_temporal_predictions_by_run: dict = field(default_factory=dict)
    unscoreable_items: int = 0
    provenance: dict = field(default_factory=dict)
    miss_kinds: dict = field(default_factory=dict)   # item_id -> per-run miss diagnosis
    gap_agreement: GapAgreementResult | None = None  # G7: the denominator-sensitivity band
    # G8: locked items scored over ZERO runs -- see CassetteUnscoreableItem.
    cassette_unscoreable_gold_items: list[CassetteUnscoreableItem] = field(default_factory=list)

    # --- section 9's two denominators -------------------------------------
    @property
    def criterion2_all_items(self) -> tuple[int, int]:
        n = sum(1 for i in self.items if i.modal is Outcome.FULLY_CORRECT)
        return n, len(self.items)

    @property
    def criterion2_no_known_gaps(self) -> tuple[int, int]:
        """Section 9.1's IN-FORCE criterion. Scoped by tag KIND since v0.59 (F9).

        The property name is deliberately unchanged: it is what every prior
        session record, CLAUDE.md entry and test refers to, and renaming it would
        make a predicate ruling look like an API change. What it computes is now
        `in_force_scope` -- excluding by kind -- rather than `len(known_gaps)==0`.
        """
        scope = [i for i in self.items if in_force_scope(i.known_gaps)]
        return sum(1 for i in scope if i.modal is Outcome.FULLY_CORRECT), len(scope)

    @property
    def legacy_no_known_gaps_denominator(self) -> int:
        """The pre-v0.59 `len(known_gaps)==0` scope size.

        Retained for ONE purpose: `gap_agreement`'s d_gold/d_int/d_uni are still
        computed on that scope, so render()'s coherence check must compare like
        with like. Aligning the two is filed as F17, WITH the numbers already
        measured -- it moves a published band, which is its own decision and not
        this ruling's to take. Keeping the legacy figure computable is what makes
        that check honest instead of silently comparing two different scopes.
        """
        return sum(1 for i in self.items if not i.known_gaps)

    @property
    def forced_choice_action_items(self) -> list[str]:
        """G9 (section 8.8.5, v0.64, F22): scored items whose clause-2 outcome is
        a forced-choice agreement check rather than an action-identification
        measurement.

        Keyed on the TAG and not on a singleton accept-set, deliberately. A
        singleton set is neither necessary nor sufficient: an untagged item can
        legitimately carry one verb (nothing else is defensible), and the thing
        that makes clause 2 a forced choice is the ruled fact that NO taxonomy
        member denotes the performance -- which is exactly what the tag asserts.
        Reading the set instead would silently sweep in ordinary confident items.
        """
        return sorted(
            i.item_id for i in self.items
            if "action_not_in_taxonomy" in (i.known_gaps or ())
        )

    @property
    def numerator_gap_disclosure(self) -> list[str]:
        """G6: name every numerator item carrying a gap, split by DIRECTION.

        The direction is the whole point. An OVERSTATING gap yields an IR that
        claims more than the contract does (a monitor flags a breach the
        contract exempts); an INCOMPLETENESS gap yields one that claims less (a
        monitor misses a real breach). Collapsing them into "carries a tag"
        loses the distinction that makes overstatement the worse thing to
        certify as FULLY_CORRECT.

        An UNCLASSIFIED bucket is deliberate rather than defensive: a tag added
        later must show up here unclassified and force a decision, never fall
        silently into whichever bucket a default picked.

        v0.59 (F9/F10): direction is asked only of a tag whose kind departs from
        the document. A tag of any other kind is disclosed under its KIND with no
        direction, because gold is faithful for those kinds -- there is no
        departure from the contract to give a direction to. UNCLASSIFIED now
        means the tag's KIND was never ruled on, which is the decision a new tag
        must still force.

        v0.60 (F18): that set is REPRESENTATIONAL *and* WITHHELD_VALUE, not
        REPRESENTATIONAL alone -- see gap_kinds.DIRECTION_BEARING_KINDS. So a
        `redacted_value` item in a numerator now surfaces under INCOMPLETENESS
        rather than under its kind, and the WITHHELD_VALUE bucket is REMOVED from
        `order` because it became unreachable by construction, not because the
        kind went away. Verified by execution rather than reasoned about: for any
        tag of a direction-bearing kind `direction_of` returns a direction or
        UNCLASSIFIED and never None, so the `else kind_of(tag)` branch cannot fire
        for it -- a future withheld-value tag with no ruled direction routes to
        UNCLASSIFIED, which is the correct report (a decision is owed) and the
        same treatment a new REPRESENTATIONAL tag already gets. A bucket kept
        after it can no longer be reached would read as "no such items" when it
        in fact means "no such path"; a test pins the unreachability instead.

        v0.63 (F21): a THIRD bucket, DIRECTION_DEFERRED, for a direction-bearing
        tag whose direction is RULED OPEN rather than unruled. It is kept apart
        from UNCLASSIFIED for exactly the reason UNCLASSIFIED is kept apart from
        None one level up: "we asked and the answer varies by item" and "nobody
        has ruled" are different reports, and collapsing them would let a
        genuinely unruled tag hide behind a deliberate deferral.
        """
        order = ("OVERSTATING", "INCOMPLETENESS", DEFERRED_DIRECTION, "REACHABILITY",
                 "CORPUS_DEFECT", "ANNOTATION_CONVENTION", UNCLASSIFIED_KIND)
        buckets: dict[str, list[str]] = {k: [] for k in order}
        for i in self.items:
            if i.modal is not Outcome.FULLY_CORRECT or not i.known_gaps:
                continue
            for tag in sorted(set(i.known_gaps)):
                # A REPRESENTATIONAL tag is bucketed by its DIRECTION; any other
                # kind by the kind itself. direction_of() returns None for the
                # latter and UNCLASSIFIED only for a representational tag with no
                # direction ruled -- the two must not collapse, or a genuinely
                # undecided tag would hide among the deliberately direction-free.
                direction = direction_of(tag)
                bucket = direction if direction is not None else kind_of(tag)
                buckets[bucket].append(f"{i.item_id} ({tag})")
        lines = []
        for bucket in order:
            if buckets[bucket]:
                lines.append(f"    {bucket}: {', '.join(buckets[bucket])}")
        return lines

    @property
    def per_tag_counts(self) -> dict[str, int]:
        c: collections.Counter[str] = collections.Counter()
        for i in self.items:
            c.update(set(i.known_gaps))
        return dict(sorted(c.items()))

    @property
    def unstable_count(self) -> int:
        return sum(1 for i in self.items if i.unstable)

    @property
    def max_runs(self) -> int:
        return max((i.run_count for i in self.items), default=0)

    @property
    def short_run_items(self) -> list[ItemReport]:
        """Items scored over fewer runs than the rest of the set (G5/section 6.1)."""
        top = self.max_runs
        return [i for i in self.items if i.run_count < top]

    @property
    def correctly_underspecified_note(self) -> str:
        return "share correctly underspecified is reported per item via clause 8"

    def render(self) -> str:
        fc_all, n_all = self.criterion2_all_items
        fc_ng, n_ng = self.criterion2_no_known_gaps
        pct = lambda a, b: f"{a}/{b} = {a / b * 100:.1f}%" if b else f"{a}/0 = n/a"
        lines = [
            "GOLD-SET TIER-2 SCORING REPORT",
            "",
            f"CRITERION 2 (IN FORCE, §9.1 — kind-scoped, §8.10): {pct(fc_ng, n_ng)}",
        ]
        ga = self.gap_agreement
        if ga is not None:
            # Coherence precondition, not defensive padding: the design's own
            # template (§5) prints D_gold once as the bare "over D=" figure
            # and once as the band's own D_gold-vs-D_int/D_uni comparison --
            # both are "items with gold.known_gaps==[]" over the SAME item
            # population, just computed by two different call sites. A
            # `gap_agreement` built over a different population (e.g. a
            # partial cold-annotator pass that doesn't yet cover every scored
            # item) would silently print an incoherent D=X [Y-Z] line, the
            # exact class of unhandled-input failure Standing Principle 7
            # names -- so this is checked before trusting it, not assumed.
            # v0.59 (F9): this report's in-force denominator is now KIND-scoped
            # while gap_agreement's d_gold/d_int/d_uni are still computed on the
            # legacy len(known_gaps)==0 scope. Comparing the two directly would be
            # comparing different questions and would fire on every real run, so
            # the check is made against the legacy figure EXPLICITLY -- the
            # population coherence it was written to guarantee is unchanged, only
            # the scope it is stated in. Aligning gap_agreement to the kind axis
            # moves a published band (measured: all-pairs (16,17) -> (17,19),
            # conforming (15,15) -> (16,17)) and is filed as F17, not taken here.
            if ga.d_gold != self.legacy_no_known_gaps_denominator:
                raise ValueError(
                    f"gap_agreement.d_gold ({ga.d_gold}) does not match this report's own "
                    f"legacy len(known_gaps)==0 denominator "
                    f"({self.legacy_no_known_gaps_denominator}). gap_agreement must be "
                    "computed over the exact same item population this report scores -- "
                    "see G7. NOTE (F9, v0.59): the in-force criterion is kind-scoped "
                    f"({n_ng}); the band below is still legacy-scoped -- see F17."
                )
            # G7 -- mandatory display rule (GAP_AGREEMENT_DESIGN.md §5): the
            # point figure is NEVER printed without the band. Band %'s hold
            # the numerator fixed (fc_ng) and vary only the denominator
            # across [D_int, D_uni] (see GapAgreementResult.criterion2_band).
            lo_pct, hi_pct = ga.criterion2_band(fc_ng)
            d_lo, d_hi = ga.d_band
            lines.append(
                f"    [band {lo_pct * 100:.1f}%–{hi_pct * 100:.1f}%]   "
                f"over D={ga.d_gold} [{d_lo}–{d_hi}]   "
                f"G_swing={ga.g_swing_count}/{ga.n} → {ga.g_swing_verdict}"
            )
            # Stated, not left for a reader to notice: the band's D is the LEGACY
            # len(known_gaps)==0 scope and the criterion above it is kind-scoped,
            # so the two are not the same denominator until F17 lands. Printing
            # them adjacent without saying so is exactly the silent-mismatch class
            # Standing Principle 7 is about.
            if ga.d_gold != n_ng:
                lines.append(
                    f"    ^ BAND IS LEGACY-SCOPED (len(known_gaps)==0, D={ga.d_gold}); the "
                    f"criterion above is kind-scoped (D={n_ng}). Not comparable -- see F17."
                )
            lines.append(
                f"    G (overall known_gaps disagreement) = {ga.g_count}/{ga.n} "
                f"→ {ga.g_overall_verdict} (Wilson95 lower {ga.g_overall_wilson_lower * 100:.1f}%)"
            )
        lines += [
            "    ^ THE criterion as of guideline v0.33. Items IR v1 can represent faithfully.",
            "      Scope is by TAG KIND since v0.59 (§8.10 F9): REPRESENTATIONAL, REACHABILITY,",
            "      WITHHELD_VALUE and UNCLASSIFIED tags exclude; CORPUS_DEFECT and",
            "      ANNOTATION_CONVENTION do NOT -- neither the IR nor the annotation departs",
            "      from the contract, which is §9.1 ground 1's own test.",
            "      WITHHELD_VALUE is RULED excluded as of v0.60 (F18), no longer held pending",
            "      one: §8.1's null discards a constraint the document states, and §5 cannot",
            "      see the channel §8.1 makes it recoverable through. Membership is unchanged,",
            "      so the figure does NOT move -- only the reason it is excluded.",
            f"Reported alongside, over ALL items:                {pct(fc_all, n_all)}",
            "    ^ NOT the criterion (§9.1). Its numerator can contain IRs that are knowingly",
            "      not faithful representations -- see the disclosure directly below.",
            "",]
        disclosure = self.numerator_gap_disclosure
        lines += [
            "NUMERATOR ITEMS CARRYING A KNOWN GAP (§9.1 G6 — stated here, not in a footnote):",
        ]
        if disclosure:
            lines += disclosure
            lines += [
                "    OVERSTATING = the IR claims MORE than the contract (a monitor flags a",
                "      breach the contract exempts). INCOMPLETENESS = it claims LESS (a monitor",
                "      misses a real breach). Both are REPRESENTATIONAL, counted FULLY_CORRECT",
                "      in the all-items figure above and excluded from the in-force criterion.",
                "    Both are kinds where GOLD DEPARTS FROM THE DOCUMENT (§8.10 as amended",
                "      v0.60, F18): REPRESENTATIONAL because the IR has no form for the clause,",
                "      WITHHELD_VALUE because §8.1 rules the field null though the IR HAS the",
                "      form. Both are excluded from the in-force criterion.",
                "    A bucket named for a KIND rather than a direction (REACHABILITY,",
                "      CORPUS_DEFECT, ANNOTATION_CONVENTION) carries NO direction by ruling,",
                "      not by omission: gold is faithful for those kinds, so nothing departs",
                "      from the contract (§8.10, F10). DIRECTION_DEFERRED means the tag's kind",
                "      departs but its DIRECTION is RULED OPEN (§8.12, F21 — it varies by item).",
                "      UNCLASSIFIED means the tag's KIND was",
                "      never ruled on and a decision is owed.",
            ]
        else:
            lines.append("    None -- every item in either numerator carries a known gap.")

        # G9 -- section 8.8.5 (v0.64, F22). Printed adjacent to the criterion-2
        # figures rather than in a methods section, for section 6.1's own reason:
        # a reader who does not reach the methods section still gets the caveat.
        fc = self.forced_choice_action_items
        lines += [
            "",
            "CLAUSE 2 ON A GENUINE-GAP ITEM IS A FORCED-CHOICE AGREEMENT CHECK (§8.8.5 G9):",
        ]
        if fc:
            lines.append(f"    {len(fc)} scored item(s): " + ", ".join(fc))
            lines += [
                "    §8.8 puts the NEAREST taxonomy verb in `action` and THAT VERB ALONE in",
                "      `action_accept_set`, because NO member denotes the performance. So on",
                "      these items clause 2 answers 'did the model settle on the same",
                "      near-miss?' and NOT 'did extraction identify the action?' -- there is",
                "      no correct answer to identify. Do not read their clause-2 outcome as",
                "      an action-identification result in either direction.",
                "    The rule was CONFIRMED at v0.64, not merely left standing; the empty-set",
                "      alternative was re-priced and rejected. This line is the reporting half",
                "      of that confirmation, not a hedge about it.",
            ]
        else:
            lines += [
                "    None among SCORED items. The class is not empty -- it is cassette-",
                "      unscoreable (G8 below names each one), so no clause-2 outcome of this",
                "      kind reached either criterion-2 figure in this run.",
            ]
        lines += [
            "",
            "NO PREDICTED CEILING IS STATED (§9's 'ceiling in advance').",
            "    The tag-derived 39-61% ceiling was shown wrong item by item during the",
            "    consolidation pass -- most tagged items compile fine. A per-item",
            "    reachability ceiling has NOT been computed.",
            "",
            f"Items unstable across runs (§6):          {self.unstable_count}/{len(self.items)}",
            f"Items carrying a vague temporal (§15.4):  {self.vague_temporal_items}",
            f"Predictions with unmapped_temporal_raw:   {self.unmapped_temporal_predictions}"
            + (" (by run: " + ", ".join(
                f"run{r}={n}" for r, n in sorted(self.unmapped_temporal_predictions_by_run.items()))
               + ")" if self.unmapped_temporal_predictions_by_run else "")
            + " -- visibility only, not scored",
            f"Unscoreable items (redacted_clause):      {self.unscoreable_items}",
            "",
            "Per-tag counts -- NON-SUMMABLE (§9): one item may carry several, so these",
            "overlap and their sum exceeds the number of tagged items.",
        ]
        for tag, n in self.per_tag_counts.items():
            lines.append(f"    {n} items carry {tag!r}")
        short = self.short_run_items
        lines += ["", f"Runs per item: {self.max_runs} (§6)."]
        if short:
            lines.append(
                f"    {len(short)} item(s) scored over FEWER runs -- §6.1, stated here and "
                "again on each item's own line below:"
            )
            for i in short:
                lines.append(
                    f"    {i.item_id}: {i.run_count} runs, not {self.max_runs}"
                    + (f" -- {i.short_run_reason}" if i.short_run_reason else "")
                )
        else:
            lines.append("    Every item scored over the full number of runs.")

        cu = self.cassette_unscoreable_gold_items
        lines += ["",
                  f"Cassette-unscoreable items (G8, §10.1 F16): {len(cu)}/"
                  f"{len(self.items) + len(cu)} locked items -- ZERO counted runs, excluded "
                  "from both criterion-2 denominators, same as any item this run never reached:"]
        if cu:
            for u in sorted(cu, key=lambda u: u.item_id):
                lines.append(f"    {u.item_id}: {u.reason}")
        else:
            lines.append("    None -- every locked item was scored over at least one run.")

        lines += ["", "Per item (modal outcome; run count stated inline per §6.1):"]
        for i in self.items:
            note = "" if i.run_count == self.max_runs else (
                f"  [{i.run_count} RUNS, not {self.max_runs}"
                + (f": {i.short_run_reason}" if i.short_run_reason else "") + "]"
            )
            flag = " UNSTABLE" if i.unstable else ""
            gaps = f" gaps={list(i.known_gaps)}" if i.known_gaps else ""
            failed = f" failed={list(i.failed_clauses)}" if i.failed_clauses else ""
            lines.append(
                f"    {i.item_id:8s} {i.modal.value:14s}"
                f" runs={[o.value for o in i.outcomes]}{flag}{gaps}{failed}{note}"
            )

        if self.miss_kinds:
            lines += ["", "MISSED items, diagnosed (a boundary miss is not an extraction miss):"]
            for item_id, kinds in sorted(self.miss_kinds.items()):
                lines.append(f"    {item_id}: {kinds}")

        lines += ["", f"UNEXPECTED predictions: {len(self.unscoreable_candidates)}", f"    {R6_CAVEAT}"]
        for u in self.unscoreable_candidates:
            lines.append(
                f"    run{u.run} {u.segment_id}[{u.char_start}:{u.char_end}] {u.span_text[:90]!r}"
            )
        lines += ["", "Provenance:"]
        for k, v in sorted(self.provenance.items()):
            lines.append(f"    {k}: {v}")
        return "\n".join(lines)


def build(
    per_item_runs: dict[str, list[Outcome]],
    gold_by_id: dict[str, dict],
    *,
    unscoreable_candidates: Iterable[UnscoreableCandidate] = (),
    provenance: dict | None = None,
    short_run_reasons: dict[str, str] | None = None,
    failed_clauses: dict[str, Sequence[str]] | None = None,
    gap_agreement: GapAgreementResult | None = None,
    cassette_unscoreable_items: dict[str, str] | None = None,
) -> Report:
    """`short_run_reasons` maps item_id -> why that item has fewer runs (G5).
    An item scored over fewer runs than the set's maximum WITHOUT a reason is a
    programming error, not a reportable state: section 6.1 admits a short run only
    when the provider refused the request, and an unexplained one means the driver
    silently dropped a run. It raises rather than rendering an unexplained gap.

    `cassette_unscoreable_items` maps item_id -> why (G8, §10.1 F16): a locked
    item with ZERO counted runs. It must NOT also appear as a key in
    per_item_runs -- zero runs belongs to exactly one of the two collections,
    never both, and never silently neither."""
    reasons = dict(short_run_reasons or {})
    failed = dict(failed_clauses or {})
    unscoreable = dict(cassette_unscoreable_items or {})
    overlap = set(unscoreable) & set(per_item_runs)
    if overlap:
        raise ValueError(
            f"item(s) {sorted(overlap)} appear in BOTH per_item_runs and "
            "cassette_unscoreable_items -- an item is either scored over its actual "
            "runs or disclosed as cassette-unscoreable, never both."
        )
    report = Report(provenance=dict(provenance or {}), gap_agreement=gap_agreement)
    top = max((len(o) for o in per_item_runs.values()), default=0)
    for item_id, outcomes in sorted(per_item_runs.items()):
        if len(outcomes) < top and not reasons.get(item_id):
            raise ValueError(
                f"item {item_id} was scored over {len(outcomes)} run(s) against a set maximum "
                f"of {top}, with no reason given. Section 6.1 requires the reason stated "
                "inline wherever the figure appears; an unexplained short run means a run was "
                "dropped, which is a bug rather than a caveat."
            )
        modal, unstable = modal_outcome(outcomes)
        gold = gold_by_id[item_id]
        report.items.append(
            ItemReport(
                item_id=item_id,
                known_gaps=tuple(gold.get("known_gaps", ())),
                outcomes=tuple(outcomes),
                modal=modal,
                unstable=unstable,
                failed_clauses=tuple(failed.get(item_id, ())),
                short_run_reason=reasons.get(item_id, ""),
            )
        )
    report.unscoreable_candidates = list(unscoreable_candidates)
    report.vague_temporal_items = sum(
        1 for g in gold_by_id.values() if g.get("vague_temporal_phrase")
    )
    report.unscoreable_items = sum(
        1 for g in gold_by_id.values() if "redacted_clause" in g.get("known_gaps", ())
    )
    report.cassette_unscoreable_gold_items = [
        CassetteUnscoreableItem(item_id=item_id, reason=reason)
        for item_id, reason in sorted(unscoreable.items())
    ]
    return report
