"""Section 8.10's `kind` axis (section 10.1 F9) and F10's resolution of the five
formerly-UNCLASSIFIED tags.

The point of the ruling is that `kind` is the FIRST axis and `direction` is a
sub-axis of REPRESENTATIONAL only. Most of what could go wrong here is silent:
a new tag drifting into the headline denominator because a default admitted it,
a non-representational tag acquiring a direction because a lookup returned
something plausible, or the guideline's kind map falling out of step with the
tags the committed gold set actually uses. Each of those is planted below rather
than assumed away.
"""

from __future__ import annotations

import json

import pytest

from evals.harness.gap_kinds import (
    DEFERRED_DIRECTION,
    DENOMINATOR_EXCLUDING_KINDS,
    DIRECTION_BEARING_KINDS,
    DIRECTION_DEFERRED,
    GAP_DIRECTION,
    GAP_KIND,
    UNCLASSIFIED_KIND,
    direction_of,
    excluding_tags,
    in_force_scope,
    kind_of,
)
from evals.harness.report import build
from evals.harness.run_scoring import GOLDENS_DIR, load_gold_items
from evals.harness.score import Outcome


@pytest.fixture(scope="module")
def gold_items():
    items = load_gold_items(GOLDENS_DIR)
    # A known-answer gate before any count below is read off this fixture
    # (Standing Principle 7): an empty or short load would make every
    # denominator assertion in this file pass vacuously.
    # A FLOOR, not an equality: this gate exists to catch an empty or short
    # load, and pinning it to an exact count would make every future batch look
    # like a defect. The DATED figures below scope their own population instead.
    assert len(items) >= 36, f"expected at least the 36 locked items, loaded {len(items)}"
    return items


# §8.10/F9's cost was measured at v0.59 over the 36 items then locked. Batch 4
# (v0.62) is outside that population by construction -- see
# test_gold_accept_set_rules.V058_STAMPS for the same mechanism and the reason:
# a published figure recomputed over gold the ruling never saw is not a
# reproduction of it (v0.53's K fix, F20's G finding).
F9_STAMPS = frozenset({"v0.28", "v0.38", "v0.41", "v0.44", "v0.48", "v0.52",
                       "v0.53", "v0.55", "v0.57"})


def _f9_population(items):
    return [i for i in items if i["guideline_version"] in F9_STAMPS]


# --- the vocabulary itself --------------------------------------------------

def test_every_tag_the_committed_gold_set_uses_has_a_ruled_kind(gold_items):
    """The forcing function. A tag added to an item without a §8.10 kind ruling
    fails HERE, not silently in a denominator months later."""
    live = {t for i in gold_items for t in i["known_gaps"]}
    unruled = sorted(t for t in live if kind_of(t) == UNCLASSIFIED_KIND)
    assert unruled == [], f"tags in live use with no §8.10 kind: {unruled}"


def test_direction_is_defined_for_exactly_the_direction_bearing_tags():
    """F10's resolution, stated as an invariant rather than as a comment: a tag
    of a kind where gold does NOT depart from the document has no direction BY
    RULING. If someone adds a direction for a REACHABILITY or CORPUS_DEFECT tag,
    that is the masquerade F10 was filed separately to prevent, and it fails
    here.

    v0.60 (F18) widens the set from REPRESENTATIONAL alone to
    DIRECTION_BEARING_KINDS. The assertion is deliberately written against that
    constant rather than against a literal pair of kind names: the v0.59 version
    of this test hardcoded "REPRESENTATIONAL", which is exactly the shape
    CLAUDE.md's debt list calls "a test pinning the very thing the mechanism
    exists to vary".

    v0.63 (F21) introduces a THIRD state and the invariant is widened to carry it
    EXPLICITLY rather than loosened: a direction-bearing tag may be absent from
    GAP_DIRECTION only if it is named in DIRECTION_DEFERRED, i.e. only if the
    deferral was ruled. A tag that is merely forgotten still fails here, which is
    the whole point -- "ruled open" and "nobody looked" must not be the same
    spelling (§8.12)."""
    bearing = {t for t, k in GAP_KIND.items() if k in DIRECTION_BEARING_KINDS}
    assert set(GAP_DIRECTION) == bearing - DIRECTION_DEFERRED
    assert DIRECTION_DEFERRED <= bearing, (
        "a deferred tag must be of a direction-bearing kind; deferring a kind "
        "that carries no direction anyway would be meaningless")
    assert not (set(GAP_DIRECTION) & DIRECTION_DEFERRED), (
        "a tag cannot be both ruled and deferred")


def test_withheld_value_is_direction_bearing_because_gold_departs_from_the_document():
    """§8.10.1's principle, pinned: direction is assignable wherever gold departs
    from the document -- REPRESENTATIONAL (the IR has no form) and
    WITHHELD_VALUE (§8.1 rules the field null though the IR HAS the form). The
    other three kinds must stay direction-free."""
    assert DIRECTION_BEARING_KINDS == {"REPRESENTATIONAL", "WITHHELD_VALUE"}
    assert direction_of("redacted_value") == "INCOMPLETENESS"
    for kind in ("REACHABILITY", "CORPUS_DEFECT", "ANNOTATION_CONVENTION"):
        assert kind not in DIRECTION_BEARING_KINDS


@pytest.mark.parametrize("tag,expected", [
    ("exception_unsupported", "OVERSTATING"),
    ("compound_action", "INCOMPLETENESS"),
    ("action_not_in_taxonomy", "INCOMPLETENESS"),
    ("within_preposition", None),
    ("relative_trigger_preposition", None),
    ("corpus_artifact_in_span", None),
    ("shared_subject_split", None),
    # v0.60 (F18): was None, now ruled INCOMPLETENESS -- §8.1 sets the field null
    # for a clause the document states IS constrained, so the IR claims less.
    ("redacted_value", "INCOMPLETENESS"),
])
def test_f10s_tags_resolve_to_no_direction_and_the_direction_bearing_ones_keep_theirs(tag, expected):
    assert direction_of(tag) == expected


def test_None_and_UNCLASSIFIED_are_different_answers_and_do_not_collapse():
    """None means "this kind has no direction to assign"; UNCLASSIFIED means "a
    decision is owed". Collapsing them would let a genuinely unruled tag hide
    among the deliberately direction-free ones."""
    assert direction_of("corpus_artifact_in_span") is None       # ruled: no direction
    assert direction_of("some_future_tag") is None               # unruled kind -> not direction-bearing
    assert kind_of("some_future_tag") == UNCLASSIFIED_KIND       # ...but the KIND is owed
    assert kind_of("corpus_artifact_in_span") != UNCLASSIFIED_KIND


# --- the denominator predicate ----------------------------------------------

@pytest.mark.parametrize("tags,expected,why", [
    ([], True, "untagged items are in, unchanged"),
    (["corpus_artifact_in_span"], True, "CORPUS_DEFECT enters (§9.1 ground 1)"),
    (["shared_subject_split"], True, "ANNOTATION_CONVENTION enters"),
    (["mutual_obligation"], False, "REPRESENTATIONAL excluded (ground 2)"),
    (["within_preposition"], False, "REACHABILITY excluded (guaranteed failure)"),
    (["redacted_value"], False, "WITHHELD_VALUE RULED excluded v0.60 (F18) on ground 2"),
    (["some_future_tag"], False, "an unruled kind must NEVER enter silently"),
    (["mutual_obligation", "shared_subject_split"], False,
     "C14-02's real shape: one excluding tag is enough"),
    (["corpus_artifact_in_span", "shared_subject_split"], True,
     "several admitting tags still admit -- membership is by kind, never by count"),
])
def test_in_force_scope_by_kind(tags, expected, why):
    assert in_force_scope(tags) is expected, why


def test_an_unruled_tag_excludes_conservatively_rather_than_defaulting_in():
    """The direction of the default is the whole safety property. Admitting an
    unruled tag would quietly move this phase's headline acceptance figure."""
    assert UNCLASSIFIED_KIND in DENOMINATOR_EXCLUDING_KINDS
    assert excluding_tags(["some_future_tag"]) == ["some_future_tag"]


# --- the committed gold set: the ruling's measured effect -------------------

def test_the_whole_set_denominators_move_17_to_20(gold_items):
    """The ruling's whole-set cost, pinned. Three items move; the rest is the
    cassette-unscoreable population, which this predicate does not touch."""
    pop = _f9_population(gold_items)
    assert len(pop) == 36, f"F9's population must stay at 36; got {len(pop)}"
    legacy = [i["item_id"] for i in pop if not i["known_gaps"]]
    kinded = [i["item_id"] for i in pop if in_force_scope(i["known_gaps"])]
    assert len(legacy) == 17
    assert len(kinded) == 20
    assert sorted(set(kinded) - set(legacy)) == ["C04-01", "C04-03", "C14-06"]


def test_batch_4_adds_five_in_force_items_and_the_kind_axis_decides_which(gold_items):
    """The live counterpart to the dated figure above, and the reason both exist.

    Batch 4's 12 items split 5 in-force / 7 excluded, and the split is NOT
    "has tags / has none": `E03-02` and `E08-03` both carry `shared_subject_split`
    and both ENTER, because §8.10 rules ANNOTATION_CONVENTION an admitting kind.
    That is exactly the distinction the kind axis was introduced to draw, so it
    is asserted on real data rather than trusted from the ruling's prose.
    """
    # v0.65: this is a DATED figure about BATCH 4, so its population is scoped
    # to batch 4's own stamp rather than to "everything after F9" -- batch 5
    # arrives with v0.65 and would otherwise silently re-baseline a claim the
    # v0.62 ruling made. Same mechanism as `published_population()` for K.
    new = [i for i in gold_items if i["guideline_version"] == "v0.62"]
    assert len(new) == 12
    in_force = sorted(i["item_id"] for i in new if in_force_scope(i["known_gaps"]))
    assert in_force == ["C02-05", "E01-03", "E03-02", "E08-02", "E08-03"]
    tagged_but_in_force = [i["item_id"] for i in new
                           if i["known_gaps"] and in_force_scope(i["known_gaps"])]
    assert sorted(tagged_but_in_force) == ["E03-02", "E08-03"]
    for i in new:
        if i["item_id"] in tagged_but_in_force:
            assert [kind_of(t) for t in i["known_gaps"]] == ["ANNOTATION_CONVENTION"]


def test_E03_01_stays_excluded_and_v060_made_that_a_RULING_not_a_hold(gold_items):
    """Pinned so it cannot be quietly flipped: `redacted_value` is its own kind
    AND stays out of the denominator. If someone admits it, the in-force figure
    moves 3/10 -> 3/11 and this test is the thing that says so.

    v0.60 (F18) changes the REASON without changing the membership: the kind is
    now excluded by ruling, on §9.1 ground 2, because it carries a direction.
    Both halves are asserted, because "excluded" alone would still pass if the
    direction were silently reverted to None -- and that revert is precisely what
    would reopen the question this ruling closed.

    EXTENDED v0.61 (F19), NOT relaxed. The item now carries a SECOND excluding
    tag, so `in_force_scope(e03["known_gaps"]) is False` would pass even if
    v0.60's ruling were reverted -- the assertion would go vacuous exactly
    where it is load-bearing. The fix is to test `redacted_value` ALONE for the
    v0.60 half, so this test keeps failing if that ruling is undone, and to
    assert the item's full tag set separately for the F19 half.

    EXTENDED AGAIN v0.63 (F21), on the same discipline: the item gains a THIRD
    excluding tag, `temporal_composition`, swept in by §8.12 from §8.11's own
    observation that F19's note omitted `during the Term`. The per-tag halves
    above are what keep this test load-bearing as the set grows."""
    e03 = next(i for i in gold_items if i["item_id"] == "E03-01")
    assert sorted(e03["known_gaps"]) == [
        "lead_time_unrepresentable", "redacted_value", "temporal_composition"]
    assert GAP_KIND["redacted_value"] == "WITHHELD_VALUE"
    assert direction_of("redacted_value") == "INCOMPLETENESS"
    # v0.60's ruling, checked on its own tag so F19's tag cannot carry it.
    assert in_force_scope(["redacted_value"]) is False
    assert in_force_scope(e03["known_gaps"]) is False


def test_E03_01_gold_asserts_a_null_temporal_which_is_what_the_ruling_turns_on(gold_items):
    """§8.10.1's factual premise, pinned against the committed item rather than
    restated in prose: §8.1 sets the field null and names it in `missing_fields`,
    and `redacted_phrase` holds the literal withheld text. The ruling is that the
    first of those three is all §5's predicate can see -- so if a future edit
    moved `temporal` off null, the ground-2 argument would no longer apply and
    this test should be revisited rather than deleted."""
    e03 = next(i for i in gold_items if i["item_id"] == "E03-01")
    assert e03["temporal"] is None
    assert "temporal" in e03["missing_fields"]
    assert e03["redacted_phrase"].startswith("At least ** before the **")


def test_C14_02_is_excluded_by_its_representational_tag_not_its_convention_tag(gold_items):
    """The mixed case. `shared_subject_split` now admits, so C14-02 stays out
    ONLY because `mutual_obligation` is present -- worth pinning, because if the
    predicate ever became "any admitting tag admits" this item would flip and
    nothing else in the suite would notice."""
    c14 = next(i for i in gold_items if i["item_id"] == "C14-02")
    assert set(c14["known_gaps"]) == {"mutual_obligation", "shared_subject_split"}
    assert excluding_tags(c14["known_gaps"]) == ["mutual_obligation"]
    assert in_force_scope(c14["known_gaps"]) is False


# --- G6's disclosure --------------------------------------------------------

def _report(rows):
    per_item = {i: [o, o, o] for i, o, _ in rows}
    gold_by_id = {i: {"item_id": i, "known_gaps": g, "vague_temporal_phrase": None}
                  for i, _, g in rows}
    return build(per_item, gold_by_id)


def test_G6_discloses_a_non_representational_tag_by_KIND_with_no_direction():
    rep = _report([("A-01", Outcome.FULLY_CORRECT, ["corpus_artifact_in_span"])])
    out = rep.render()
    assert "CORPUS_DEFECT: A-01 (corpus_artifact_in_span)" in out
    assert "OVERSTATING: A-01" not in out
    assert "INCOMPLETENESS: A-01" not in out


def test_G6_buckets_a_redacted_value_item_under_INCOMPLETENESS_not_under_its_kind():
    """v0.60 (F18): the one live WITHHELD_VALUE tag now carries a direction, so a
    numerator item carrying it surfaces as a DIRECTION, alongside the
    representational incompleteness cases rather than in a kind-named bucket."""
    rep = _report([("A-01", Outcome.FULLY_CORRECT, ["redacted_value"])])
    out = rep.render()
    assert "INCOMPLETENESS: A-01 (redacted_value)" in out
    assert "WITHHELD_VALUE: A-01" not in out


def test_the_WITHHELD_VALUE_bucket_is_unreachable_and_an_unruled_one_routes_to_UNCLASSIFIED():
    """The consequence of the v0.60 ruling that was found BY EXECUTION rather
    than reasoned about, and that an earlier draft of the amendment got wrong in
    prose before this test existed.

    For any tag of a direction-bearing kind, `direction_of` returns a direction
    or UNCLASSIFIED and NEVER None -- so report.py's `else kind_of(tag)` branch
    cannot fire for it and the WITHHELD_VALUE bucket is dead. That is why the
    bucket was removed from `order` rather than left standing: a bucket kept
    after it can no longer be reached reads as "no such items" when it actually
    means "no such path".

    The routing that replaces it is the CORRECT one and is pinned here: a future
    withheld-value tag with no ruled direction lands in UNCLASSIFIED, which is
    exactly "a decision is owed" and the same treatment a new REPRESENTATIONAL
    tag already gets."""
    GAP_KIND["hypothetical_withheld"] = "WITHHELD_VALUE"
    try:
        assert direction_of("hypothetical_withheld") == UNCLASSIFIED_KIND
        assert direction_of("hypothetical_withheld") is not None
        rep = _report([("A-01", Outcome.FULLY_CORRECT, ["hypothetical_withheld"])])
        out = rep.render()
        assert f"{UNCLASSIFIED_KIND}: A-01 (hypothetical_withheld)" in out
        assert "WITHHELD_VALUE: A-01" not in out
        # ...and it still excludes from the denominator, by KIND, with no
        # direction ruled -- the loud default is not weakened by the routing.
        assert in_force_scope(["hypothetical_withheld"]) is False
    finally:
        del GAP_KIND["hypothetical_withheld"]


def test_G6_still_forces_a_decision_on_a_tag_with_no_ruled_kind():
    rep = _report([("A-01", Outcome.FULLY_CORRECT, ["some_future_tag"])])
    assert f"{UNCLASSIFIED_KIND}: A-01 (some_future_tag)" in rep.render()


def test_G6_splits_one_item_carrying_tags_of_two_different_kinds():
    """A planted mixed item: the representational tag goes to its direction
    bucket and the convention tag to its kind bucket, in the same render."""
    rep = _report([("A-01", Outcome.FULLY_CORRECT,
                    ["mutual_obligation", "shared_subject_split"])])
    out = rep.render()
    assert "INCOMPLETENESS: A-01 (mutual_obligation)" in out
    assert "ANNOTATION_CONVENTION: A-01 (shared_subject_split)" in out


def test_the_render_names_which_kinds_exclude_so_the_figure_is_readable_alone():
    rep = _report([("A-01", Outcome.FULLY_CORRECT, [])])
    out = rep.render()
    assert "kind-scoped, §8.10" in out
    assert "CORPUS_DEFECT and" in out and "ANNOTATION_CONVENTION do NOT" in out


# --- the legacy scope, retained only for gap_agreement's coherence check ----

def test_the_legacy_denominator_is_still_computable_and_differs(gold_items):
    """F17's precondition. `gap_agreement`'s d_gold is still legacy-scoped, so
    render() must be able to compare like with like rather than silently
    comparing two different questions."""
    rows = [(i["item_id"], Outcome.PARTIAL, i["known_gaps"])
            for i in _f9_population(gold_items)]
    rep = _report(rows)
    assert rep.legacy_no_known_gaps_denominator == 17
    assert rep.criterion2_no_known_gaps[1] == 20

    # The same two predicates over the LIVE set, so the gap F17 exists to close
    # stays visible as the set grows rather than being frozen at its v0.59 size.
    # LIVE and expected to move: v0.59 measured 17/20 over its own population,
    # v0.62 read 20/25 live, v0.65 reads 21/26. E02-01 carries no tag so it
    # enters BOTH scopes; E02-02 carries `within_parenthetical`, a REACHABILITY
    # tag, so it enters NEITHER -- which is the kind axis doing its job.
    live = _report([(i["item_id"], Outcome.PARTIAL, i["known_gaps"]) for i in gold_items])
    # v0.65+ (batch 5, 2026-09-25): 22. The +1 is EXACTLY `C10-03`, verified
    # by execution rather than inferred: it is the only one of batch 5's four
    # new items with an EMPTY `known_gaps`, because the event-bounded-interval
    # temporal gap it carries has no §8 tag (§10.1 F25 -- deliberately not
    # minted on a sample of one). This assertion moving is therefore the
    # documented COST of F25 being measured rather than a bookkeeping bump:
    # an untagged gap makes an item scoreable. C04-09, E03-04 and E03-05 all
    # carry tags and do NOT move this number.
    # v0.65+ (E01-004, 2026-09-25): 23. The +1 is `E01-05` alone. Its sibling
    # E01-04 carries `mutual_obligation` (REPRESENTATIONAL), so it is excluded
    # from BOTH scopes on its own tag -- a simpler exclusion than E03-04/E03-05's,
    # where an ADMITTING kind was overridden by a co-occurring excluding one.
    # v0.65+ (C04-144, 2026-10-04): 24. The +1 is `C04-10` alone -- its disjunctive
    # gap (F28) and its efforts-standard redaction (F29) are both carried UNTAGGED
    # by ruling, so nothing excludes it. Its sibling C04-11 carries
    # action_not_in_taxonomy and does not move either denominator.
    # v0.65+ (C04-033, 2026-10-05): 25. THE TWO DENOMINATORS MOVE BY DIFFERENT
    # AMOUNTS HERE FOR THE FIRST TIME IN BATCH 5, and that is the kind axis doing
    # exactly what F9 built it for. LEGACY moves +1, `C04-13` alone, because legacy
    # keys on `known_gaps` being EMPTY and C04-12 carries one tag.
    # v0.68 (C04-017, 2026-10-07): 26. The +1 is `C04-15` ALONE, verified against the
    # real Report rather than inferred: its `known_gaps` is EMPTY, while its sibling
    # C04-14 carries `compound_action` and is excluded from BOTH scopes on that tag.
    # C04-15 is therefore the first batch-6 item seated in a criterion-2 denominator,
    # AND it carries a temporal v1 provably cannot represent (§8's `during the Term`
    # row; F25 unminted so no tag is available) -- the same cost F25 prices for
    # C10-03, latent only because C04-017 has no cassette.
    # v0.68 (C17-006, 2026-10-08): 27. The +1 is `C17-03` ALONE -- its `known_gaps` is
    # EMPTY, and it is the first item seated in this denominator by TWO untagged
    # STRUCTURAL gaps at once: §10.1 F28's disjunctive obligation AND the F25-shaped
    # unrepresentable `during the Term` temporal. Neither has a minted tag, so nothing
    # excludes it. Both costs are latent -- C17-006 has no cassette.
    # v0.68 (C14-095, 2026-10-08): 28. The +1 is `C14-09` ALONE of the segment's three --
    # the both-ABSENT S3 item, whose `known_gaps` is EMPTY. Its siblings C14-07
    # (temporal_composition) and C14-08 (relative_trigger_preposition) each carry an
    # excluding tag, so neither moves either denominator.
    # v0.68 (batch 7 lock, 2026-12-08): 30. The +2 is EXACTLY C04-20 and C14-10, the only
    # two of batch 7's eight items with an EMPTY `known_gaps`; the other six carry
    # action_not_in_taxonomy or mutual_obligation (both REPRESENTATIONAL).
    # v0.68 (C14-080 released on the F39 ruling, 2026-12-08): 32. The +2 is EXACTLY C14-11 and C14-12,
    # both with an EMPTY `known_gaps` (C14-11's temporal is null with NO tag, amendment B1).
    # 2026-12-30 (batch 8 lock): 33. The +1 is EXACTLY C14-17, the only one of batch 8's ten items with an EMPTY `known_gaps`.
    assert live.legacy_no_known_gaps_denominator == 33
    # v0.65+ (batch 5, 2026-09-25): 27. BOTH scopes move by exactly +1 and the
    # +1 is `C10-03` in both -- it carries no tag at all, so nothing excludes it
    # from either. THE OTHER THREE ARE THE INTERESTING HALF, and they are the
    # first items where an ENTERING kind is overridden by a co-occurring
    # excluding one: `E03-04` carries `corpus_artifact_in_span` (CORPUS_DEFECT,
    # which §9.1 ADMITS) and `E03-05` carries `shared_subject_split`
    # (ANNOTATION_CONVENTION, likewise admitted) -- yet both are excluded, because
    # each ALSO carries `action_not_in_taxonomy` (REPRESENTATIONAL) and §9's
    # membership rule excludes by ANY excluding tag. That is the v0.22 rule the
    # kind axis left untouched, doing its job on a new combination; `C14-02` is
    # the precedent (excluded by `mutual_obligation` despite `shared_subject_split`).
    # v0.65+ (E01-004, 2026-09-25): 28. Same +1, same single item (`E01-05`):
    # it carries no tag at all, so nothing excludes it from either scope.
    # v0.65+ (C04-144, 2026-10-04): 29. Same +1, same single item (`C04-10`).
    # C04-11 is the batch's second item where an ADMITTING kind is overridden by a
    # co-occurring excluding one -- corpus_artifact_in_span is CORPUS_DEFECT, which
    # §9.1 admits, but action_not_in_taxonomy (REPRESENTATIONAL) excludes it anyway
    # under §9's any-excluding-tag rule. E03-04/E03-05 are the precedent.
    # v0.65+ (C04-033, 2026-10-05): 31 -- KIND-SCOPED moves +2, BOTH new items.
    # C04-12's only tag is `corpus_artifact_in_span`, a CORPUS_DEFECT kind §9.1
    # ADMITS, so it enters the kind-scoped denominator while staying out of the
    # legacy one. This is the MIRROR of C04-11, where an ADMITTING kind
    # (corpus_artifact_in_span again) was OVERRIDDEN by a co-occurring
    # REPRESENTATIONAL tag -- same tag, opposite outcome, decided by what else the
    # item carries.
    # v0.68 (C04-017, 2026-10-07): 32 -- BOTH scopes move +1 and by the SAME single
    # item, C04-15, which is the simple case: it carries no tag, so nothing excludes
    # it from either. C04-14's `compound_action` is REPRESENTATIONAL and excludes it
    # from both, so the two denominators move in lockstep here.
    # v0.68 (C17-006, 2026-10-08): 33 -- BOTH scopes move +1 by the SAME single item,
    # C17-03, which carries no tag at all, so nothing excludes it from either.
    # v0.68 (C14-095, 2026-10-08): 34 -- BOTH scopes move +1 by the same single item,
    # C14-09. AND C14-07 IS NOW THE FIRST ITEM EXCLUDED FROM THIS DENOMINATOR BY
    # `temporal_composition` ALONE, which falsifies the UNSCOPED reading of v0.63's
    # exclusion-neutrality claim -- see test_harness_temporal_composition.py.
    # v0.68 (batch 7 lock, 2026-12-08): 36 -- BOTH scopes move +2 by the SAME two items,
    # C04-20 and C14-10, which carry no tag at all.
    # v0.68 (C14-080 released on the F39 ruling, 2026-12-08): 38 -- BOTH scopes move +2 by the SAME two
    # items, C14-11 and C14-12, which carry no tag at all.
    # 2026-12-30 (batch 8 lock): 40 -- the +2 is EXACTLY C03-08 (shared_subject_split, ANNOTATION_CONVENTION) and C14-17 (no tag).
    assert live.criterion2_no_known_gaps[1] == 40
    assert live.criterion2_no_known_gaps[1] > live.legacy_no_known_gaps_denominator, (
        "the two scopes must still differ -- that difference IS F17"
    )


# --- v0.61 (F19): lead_time_unrepresentable --------------------------------
#
# These tests check the RULING'S OWN FACTUAL CLAIMS against the production IR,
# not just the bookkeeping. Section 8.11 argues from what the five temporal
# forms can hold; if that ever stops being true the ruling is wrong and these
# must fail rather than the prose quietly going stale.

def test_lead_time_tag_is_representational_and_incompleteness():
    assert GAP_KIND["lead_time_unrepresentable"] == "REPRESENTATIONAL"
    assert direction_of("lead_time_unrepresentable") == "INCOMPLETENESS"
    assert in_force_scope(["lead_time_unrepresentable"]) is False


def test_no_v1_temporal_form_pairs_a_duration_with_a_direction():
    """Section 8.11's DECISIVE claim, and the reason the gap is single-form
    rather than compositional: composition joins whole forms, so if no form
    holds {duration, direction} then no composition of forms can express a
    lead time either. Asserted against the real dataclasses."""
    import dataclasses
    from obligo_brain.compiler import ast

    forms = [ast.ByTemporal, ast.WithinTemporal, ast.EveryTemporal,
             ast.DuringTemporal, ast.RelativeToTriggerTemporal]
    slots = {f.__name__: {x.name for x in dataclasses.fields(f)} for f in forms}

    assert not [n for n, s in slots.items() if {"duration", "direction"} <= s]
    assert not [n for n, s in slots.items() if {"duration", "direction", "trigger"} <= s]
    # The two halves exist, just never together -- which is what makes this an
    # expressiveness gap rather than a missing feature nobody noticed.
    assert {n for n, s in slots.items() if "duration" in s} == {
        "WithinTemporal", "EveryTemporal"}
    assert {n for n, s in slots.items() if "direction" in s} == {
        "RelativeToTriggerTemporal"}


def test_a_lead_time_phrase_does_not_classify_but_its_stripped_form_does():
    """The gap is the DURATION, pinned by difference rather than asserted: the
    same phrase classifies once the lead time is removed, which is exactly the
    content the IR loses and why the direction is INCOMPLETENESS."""
    from obligo_brain.compiler.ir_compile import _classify_temporal as classify

    assert classify("at least 30 days before the first day of each Calendar Quarter") is None
    assert classify("30 days before the first day of each Calendar Quarter") is None
    assert classify("before the first day of each Calendar Quarter") == (
        'BEFORE "the first day of each Calendar Quarter"')


def test_E03_01s_temporal_fails_even_unredacted():
    """F19's conclusion, which SURVIVED the mechanism correction. Checked on a
    plausible unredacted phrase as well as the redacted one, because the whole
    question was whether the redaction is doing the work. It is not."""
    from obligo_brain.compiler.ir_compile import _classify_temporal as classify

    assert classify(
        "At least ** before the ** of each Calendar Quarter "
        "during the Term of this Supply Agreement") is None
    assert classify(
        "At least thirty (30) days before the first day of each Calendar Quarter "
        "during the Term of this Supply Agreement") is None


def test_the_recurrence_operand_the_annotator_claimed_is_not_available_either():
    """Section 8.11 ground (a). `EVERY` is only reachable for this clause via a
    paraphrase gold never performed -- `Duration` has no UNRESOLVED variant, so
    a recurrence named by a defined term has no form."""
    import dataclasses
    from obligo_brain.compiler import ast
    from obligo_brain.compiler.ir_compile import _classify_temporal as classify

    assert classify("each Calendar Quarter") is None
    assert classify("every Calendar Quarter") is None
    assert classify("every 3 months") == "EVERY 3mo"  # the paraphrase, for contrast
    assert {f.name for f in dataclasses.fields(ast.Duration)} == {"amount", "unit"}


def test_EVERY_plus_DURING_is_unmappable_on_the_extraction_path():
    """The guideline's corrected section 8 row, and the FOURTH tracked instance
    of a grammar-layer guarantee the extraction path bypasses. Both halves are
    asserted together, because the row was wrong precisely by stating one and
    being read as the other."""
    import warnings
    from obligo_brain.compiler.ir_compile import _classify_temporal as classify
    from obligo_brain.compiler.parser import parse

    # extraction path: no form matches at all
    assert classify("every 30 days during 2026-01-01 .. 2026-12-31") is None
    assert classify("every 30 days during the Term") is None

    # grammar path: the warn-and-degrade guarantee is REAL, just unreachable
    dsl = ('MUST "A" PROVIDE "B" rep "r" EVERY 30d DURING 2026-01-01 .. 2026-12-31 '
           "11111111-1111-1111-1111-111111111111 0 5 0.9")
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        obligation = parse(dsl)
    assert obligation.temporal.duration.amount == 30
    assert any("cannot represent" in str(w.message) for w in caught)


def test_every_ruled_kind_is_a_tag_section_8_recognises():
    """The two hand-maintained copies of §8's vocabulary must not drift apart.

    Found the hard way at v0.61: adding `lead_time_unrepresentable` to GAP_KIND
    alone left `annotator_agreement.SECTION_8_TAGS` stale, which marked E03-01
    NON_CONFORMING and moved `A` -- a failure in a DIFFERENT instrument from the
    one the tag was added for, and one no test in this file would have caught.

    The invariant is the SUBSET direction, not equality: SECTION_8_TAGS is
    deliberately wider, holding tags §8 defines but no item uses yet."""
    from evals.harness.annotator_agreement import SECTION_8_TAGS

    unrecognised = sorted(set(GAP_KIND) - SECTION_8_TAGS)
    assert unrecognised == [], (
        f"tags with a ruled §8.10 kind that SECTION_8_TAGS does not recognise: "
        f"{unrecognised}. Add them there too, or gold items carrying them are "
        "silently NON_CONFORMING."
    )
