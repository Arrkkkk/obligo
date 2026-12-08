"""Regression tests for guideline §8.8.4 (v0.56) -- the `be`/`remain responsible`/`liable
for X` ruling, and for the two things about it that are easiest to undo by accident.

WHAT IS ACTUALLY AT RISK HERE, and why these are the tests rather than a prose assertion:

  (1) THE RULING'S BEHAVIOURAL EFFECT. Ruling `C14-076` candidate 1 NOT_OBLIGATION_BEARING
      only means anything downstream because the span lands in `not_annotatable`, where
      align.py sets aside a prediction covering it (§4.4: neither, in either direction).
      The model DOES emit a candidate at that span on run 1, so the effect is live and not
      hypothetical -- before the ruling it was counted as an UNEXPECTED prediction.

  (2) HOW THE BAND QUESTION §8.8.4 DELIBERATELY LEFT OPEN WAS ACTUALLY RESOLVED. These
      tests originally pinned "candidate 2 is still AMBIGUOUS and the segment is still
      ESCALATED_BAND_RISK", which was correct on 2026-09-17 and was CLOSED by reviewer
      ruling on 2026-09-18 (guideline v0.57). They now pin the resolution, and the shape of
      it is what matters: candidate 2 yields ONE item, from VERB 2 ONLY, so the segment
      sits at 3 -- AT §2's band ceiling, eligible -- rather than at the 4 the escalation
      had assumed since 2026-09-04. The failure of these tests on the ruling day is the
      system working: they pinned a live open question and stopped compiling when it
      closed.

  (3) THE EVIDENCE THE RULE RESTS ON. The rule is drafted against `C03-024` -- and its
      whole shape comes from `C03-024` and `C03-016` landing on OPPOSITE sides while
      sitting in the same document with the same obligor. If the classifier ever stops
      reproducing that pair, §8.8.4's central worked example has gone out from under it.

GROUP (3) DOES NOT RUN IN CI, AND THAT IS STATED HERE RATHER THAN LEFT TO BE INFERRED FROM A
SKIP COUNT. Those five tests rebuild the 1,547-segment pool from `.corpus/`, which is
git-ignored (28 source documents plus CUAD's 106MB zip, re-acquired on demand and
hash-verified by `evals/corpus.py fetch`). No other test in `tests/evals/` touches the raw
corpus -- every one of them reads only committed artifacts -- so this file is the first to
need the guard, and it is `skipif`, not a silent no-op.

**Why that is acceptable, stated precisely.** Groups (1) and (2) are the tests that protect
anything a scoring run can see -- the `not_annotatable` wiring, the band staying escalated,
no item restamped -- and they read only committed gold JSON, so they run everywhere. Group
(3) pins a measurement over source documents that CI does not have; it is checked locally,
and the first run of this file recorded 13 passed with the corpus present. **Do not read a
green CI as having re-verified §8.8.4's corpus evidence** -- it verifies the ruling's effect
on the gold set, which is a different and smaller claim. This distinction is exactly the one
CLAUDE.md's own audit entry names, where a checkpoint's "0 failed... clean" turned out to be
a without-DB-env number with 33 tests silently skipping.
"""
import json
import pathlib
import sys

import pytest

from evals.harness import run_scoring as rs

GOLDENS = pathlib.Path(rs.__file__).resolve().parents[1] / "goldens"
SEGMENT = GOLDENS / "batch02" / "segments" / "C14-076.json"

CANDIDATE_1 = (
    "Each party will be solely responsible for any and all taxes imposed thereon, "
    "including, without limitation, all income taxes, sales taxes, goods and services taxes."
)
CANDIDATE_2 = (
    "Israel value added tax shall be added, if applicable, to all amounts payable hereunder "
    "and will be paid against submission of appropriate tax invoices."
)


@pytest.fixture(scope="module")
def segment():
    return json.loads(SEGMENT.read_text())


def _disposition(segment, span_text):
    hits = [d for d in segment["dispositions"] if d["span_text"] == span_text]
    assert len(hits) == 1, f"expected exactly one disposition for the span, got {len(hits)}"
    return hits[0]


# --- (1) the ruling's behavioural effect ------------------------------------

def test_candidate_1_is_ruled_not_obligation_bearing_under_8_8_4(segment):
    d = _disposition(segment, CANDIDATE_1)
    assert d["disposition"] == "NOT_OBLIGATION_BEARING"
    assert "8.8.4" in d["rule"]


def test_candidate_1s_span_actually_reaches_the_scorer_as_not_annotatable(segment):
    """The disposition is inert unless it is ALSO in `not_annotatable` -- that array, not
    `dispositions`, is the one run_scoring.load_not_annotatable() reads (§2.7's own schema
    note). A ruling recorded in only one of the two places is a ruling with no effect."""
    d = _disposition(segment, CANDIDATE_1)
    spans = rs.load_not_annotatable(GOLDENS)["C14-076"]
    assert (d["span_char_start"], d["span_char_end"]) in spans


def test_the_ruled_span_is_where_the_segment_text_says_it_is(segment):
    """Guards the char offsets themselves: an off-by-N here would silently set aside the
    wrong region of the segment, which no other assertion in this file would catch."""
    d = _disposition(segment, CANDIDATE_1)
    text = rs.segments_from_items(rs.load_gold_items(GOLDENS))["C14-076"][1]
    assert text[d["span_char_start"]:d["span_char_end"]] == CANDIDATE_1


# --- (2) what the ruling deliberately did NOT settle -------------------------

def test_candidate_2_split_into_an_excluded_verb_1_and_an_annotated_verb_2(segment):
    """The v0.57 ruling, at clause granularity. The sentence is NOT disposed as a whole any
    more -- it is four spans, mirroring this segment's own `C14-01`/`C14-02` treatment:
    verb 1 (the gross-up statement) excluded, the ` and ` connective excluded, verb 2
    annotated as `C14-06`, the trailing `.` excluded. Pinning the SPLIT rather than a single
    verdict is the point: "candidate 2 is an obligation" and "candidate 2 is not" are both
    wrong, and either one stated flatly would lose the ruling."""
    by_start = {d["span_char_start"]: d for d in segment["dispositions"]}
    assert by_start[420]["disposition"] == "NOT_OBLIGATION_BEARING"   # verb 1, gross-up
    assert by_start[506]["disposition"] == "NOT_OBLIGATION_BEARING"   # " and "
    assert by_start[511]["disposition"] == "ANNOTATED"                # verb 2, the duty
    assert by_start[511]["item_id"] == "C14-06"
    assert by_start[570]["disposition"] == "NOT_OBLIGATION_BEARING"   # "."


def test_only_verb_1_reaches_the_scorer_as_not_annotatable(segment):
    """Verb 1 must be set aside; verb 2 must NOT be, because it is now a real gold item and
    putting an annotated span in that array would make the scorer discard predictions for
    the very item it is meant to score."""
    spans = rs.load_not_annotatable(GOLDENS)["C14-076"]
    assert (420, 506) in spans
    assert (511, 570) not in spans


def test_the_segment_is_reconciled_at_three_clauses_at_the_band_ceiling(segment):
    """REWRITTEN TWICE, and both rewrites are the record. It first asserted `== 3` (the
    §8.8.4 amendment's leftover, which silently encoded one of three live readings), then
    an explicit INDETERMINATE while the question was open, and now the ruled value. Three is
    AT §2's 1-3 ceiling and eligible -- settled by the v0.50 ruling that `C11-094` and
    `C17-021` "are NOT §2 band violations ... both sit exactly at the 1-3 band's ceiling at
    3". So `C14-01`/`C14-02` are no longer at band risk."""
    r = segment["reconciliation"]
    assert r["obligation_bearing_clauses"] == 3
    assert r["items_annotated"] == 3              # C14-01, C14-02, C14-06
    assert r["status"] == "RECONCILED"


def test_c14_06_is_stamped_v057_and_is_therefore_cassette_unscoreable():
    """The new item carries the current stamp against `C14-076`'s v0.28 cassettes, so F16's
    per-item check makes it cassette-unscoreable and G8 discloses it -- the same position
    `C11-02` and `C04-06` are in. Backdating it to force a cassette match is exactly §22.1's
    forbidden "restamping to force one stamp", and this pins that it was not done."""
    items = {i["item_id"]: i for i in rs.load_gold_items(GOLDENS)}
    assert items["C14-06"]["guideline_version"] == "v0.57"
    assert items["C14-06"]["known_gaps"] == ["shared_subject_split"]


def test_no_item_was_restamped_by_this_ruling():
    """§8.8.4 is a §10.2 Part 1 clarification whose measured conforming cost is ONE locked
    SEGMENT and ZERO locked ITEMS. `C14-01`/`C14-02` keep their v0.28 stamps: restamping
    them would stale three cassettes for a ruling that does not touch either item."""
    items = {i["item_id"]: i for i in rs.load_gold_items(GOLDENS)}
    assert items["C14-01"]["guideline_version"] == "v0.28"
    assert items["C14-02"]["guideline_version"] == "v0.28"


def test_the_set_is_48_items_over_28_segments():
    # v0.62: batch 4 adds 12 items over 6 new segments. §8.8.4's own measured
    # cost -- one locked SEGMENT, zero locked ITEMS -- is unaffected by an
    # addition and is asserted by the test above this one, which names the
    # items rather than counting them.
    # v0.65: batch 5 adds E02-01/E02-02 over one new segment (E02-006), so the
    # set is 50 items over 29 segments. §8.8.4's measured cost is unaffected by
    # an addition, for the reason the comment above gives.
    # v0.65+ (batch 5, 2026-09-25): 54 items over 32 segments. Batch 5's
    # remaining four items land on THREE new segments (C04-174, C10-025,
    # E03-022), so both counts move. §8.8.4's measured cost is unaffected by
    # an addition, for the reason the comment above gives.
    # v0.65+ (E01-004, 2026-09-25): 56 items over 33 segments.
    # v0.65+ (C04-144, 2026-10-04): 58 items over 34 segments.
    # v0.65+ (C04-033, 2026-10-05): 60 items over 35 segments. C04-033 is also the
    # FIRST LOCKED INSTANCE of one §8.8.4 predicate carrying BOTH limbs across a
    # coordinated complement -- C04-13 is the RENDER half; the ABSORB half is
    # NOT_OBLIGATION_BEARING in the segment file. §8.8.4's measured cost is
    # unaffected: no locked item it names is touched.
    items = rs.load_gold_items(GOLDENS)
    # v0.68 (C04-017, 2026-10-07): 61 items over 36 segments. §8.8.4's measured
    # cost is unaffected -- the construction does not occur in C04-017 at all.
    # v0.68 (C04-15, 2026-10-07): 62 items over 36 segments -- the SEGMENT count does
    # NOT move, because C04-15 is C04-017's second item rather than a new segment.
    # v0.68 (C04-045, 2026-10-07): 63 items over 37 segments -- the segment count DOES
    # move here, C04-045 being a new segment, unlike C04-15's second item on C04-017.
    # v0.68 (C03-125, 2026-10-08): 64 items over 38 segments. DIRECTLY RELEVANT to this
    # file: C03-04 is the FIRST LOCKED ITEM of the 'Each Party shall bear its own costs'
    # shape §8.8.4's precondition names (its own example E03-027 is a corpus instance,
    # not a gold item), annotated NORMALLY as an active-verb allocation. §8.8.4's
    # measured cost is unaffected: no locked item it names is touched.
    # v0.68 (C17-006, 2026-10-08): 65 items over 39 segments.
    # v0.68 (C14-095, 2026-10-08): 68 items over 40 segments -- ONE segment yielding
    # THREE items, the most in batch 6.
    # v0.68 (C06-051, 2026-10-08): 69 items over 41 segments. DIRECTLY RELEVANT HERE:
    # C06-02 is a §8.8.4 'shall be solely responsible for' predicate whose COORDINATED
    # complement carries BOTH limbs -- the RENDER half ('the disposition and/or
    # abandonment of all Excluded Goods') is the item, the ABSORB half ('and all costs,
    # expenses, and obligations associated therewith') is NOT_OBLIGATION_BEARING in the
    # segment file. C04-13/C04-033 is the precedent for that split. §8.8.4's measured
    # cost is unaffected: no locked item it names is touched.
    # v0.68 (batch 7 lock, 2026-12-08): 77 items over 47 segments (+8 items, +6 segments).
    # C04-17 (C04-055) and C05-02 (C05-032) are §8.8.4 RENDER items, locked as PROCESS +
    # action_not_in_taxonomy on the C06-02 precedent; no locked item §8.8.4 names is touched.
    # v0.68 (C14-080 released on the F39 ruling, 2026-12-08): 79 items over 48 segments (+2 items,
    # +1 segment). C14-080's 'for which NICE shall be responsible' is ABSORB under §8.8.4 and
    # is recorded NOT_OBLIGATION_BEARING in the segment file; no locked item §8.8.4 names is touched.
    assert len(items) == 79
    assert len(rs.segments_from_items(items)) == 48


# --- (3) the evidence the rule rests on --------------------------------------
#
# Corpus-gated: see the module docstring. `.corpus/` is git-ignored and absent in CI, so
# these five are SKIPPED there and run only where the corpus has been fetched.

CORPUS = pathlib.Path(rs.__file__).resolve().parents[4] / ".corpus"

corpus_required = pytest.mark.skipif(
    not (CORPUS / "cuad").is_dir(),
    reason=(
        "needs the git-ignored .corpus/ working copy (28 documents + CUAD zip; fetch with "
        "`python -m evals.corpus fetch`). §8.8.4's corpus evidence is therefore NOT "
        "re-verified by CI -- see this module's docstring, which says so rather than "
        "leaving it to be inferred from a skip count."
    ),
)


# No marker here: pytest markers are inert on a fixture. The guard belongs on each test,
# and the fixture body only ever runs for a test that was not skipped.
@pytest.fixture(scope="module")
def classifier():
    sys.path.insert(0, str(GOLDENS / "holdout" / "band_risk"))
    import responsible_for_rule as rr
    return rr


@corpus_required
def test_the_c03_contrast_pair_still_lands_on_opposite_sides(classifier):
    """§8.8.4's central worked example. `C03-016` ('...any and all OBLIGATIONS of any such
    Affiliate') and `C03-024` ('...such Affiliate's FAILURE to satisfy its obligations') are
    the same document, the same obligor and the same subject -- and the rule turns entirely
    on them coming out differently. If they ever agree, the section has lost its anchor."""
    _, _, rows = classifier.classify_all()
    cls = {seg: (ov or c)
           for seg, _, side, c, _, _, ov in rows
           if side == "AFFIRM" and seg in ("C03-016", "C03-024")}
    assert cls == {"C03-016": "RENDER", "C03-024": "ABSORB"}


@corpus_required
def test_candidate_1_classifies_absorb_like_the_ruling_says(classifier):
    _, _, rows = classifier.classify_all()
    got = [(ov or c) for seg, _, side, c, _, _, ov in rows
           if seg == "C14-076" and side == "AFFIRM"]
    assert got == ["ABSORB"]


@corpus_required
def test_c02_045_the_falsified_near_miss_classifies_render(classifier):
    """The citation §8.8.4 overturns: `C02-045` reads as 'almost identical language' and is
    RENDER ('the timely PAYMENT of ... TO the applicable Governmental Authority'), locked as
    C02-04 with action PAY. Near-identical construction, opposite complement."""
    _, _, rows = classifier.classify_all()
    got = [(ov or c) for seg, _, side, c, _, _, ov in rows
           if seg == "C02-045" and side == "AFFIRM"]
    assert got == ["RENDER"]


@corpus_required
def test_polarity_is_a_prior_filter_that_the_complement_axis_does_not_answer_for(classifier):
    """`C04-163`'s complement is an act nominalisation -- it reads RENDER -- yet the clause
    is EXCLUDED, because §8.8.1's polarity filter removes it first. The two axes are
    independent, and an earlier draft of the classifier's own known-answer block asserted
    the affirmative class here and correctly FAILED. Pinned so the axes stay separate."""
    _, _, rows = classifier.classify_all()
    got = [(c, side) for seg, _, side, c, _, _, _ in rows if seg == "C04-163"]
    assert got == [("RENDER", "NEGATIVE")]


@corpus_required
def test_the_classifiers_known_answer_gate_still_passes(classifier):
    """Standing Principle 7: the totals are not evidence unless the gate passes. Runs the
    same 11-case check the script runs before printing anything."""
    _, _, rows = classifier.classify_all()
    for seg, (want_head, want_cls, want_side, why) in classifier.KNOWN.items():
        got = [(h, c, s) for sg, _, s, c, h, _, _ in rows if sg == seg]
        assert (want_head, want_cls, want_side) in got, f"{seg}: {why} -- got {got}"
