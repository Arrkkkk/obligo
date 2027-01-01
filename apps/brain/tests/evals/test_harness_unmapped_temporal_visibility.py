"""O3b (2027-01-01): the report counts predictions carrying
unmapped_temporal_raw, and the scorer ignores the field. No DB."""

from __future__ import annotations

import dataclasses

from evals.harness import report as report_mod
from evals.harness import run_scoring as rs
from evals.harness import score
from tests.evals.test_harness_score import baseline, gold, reg  # noqa: F401  (fixtures)


def test_clauses_unchanged():
    assert score.CLAUSES == (
        "modality", "action", "obligor", "obligee",
        "object_class", "temporal", "conditions", "underspecified",
    )


def test_scorer_ignores_the_field(gold, baseline, reg):  # noqa: F811
    flagged = dataclasses.replace(baseline, unmapped_temporal_raw="promptly")
    a = score.score_item(gold, baseline, reg)
    b = score.score_item(gold, flagged, reg)
    assert a.outcome == b.outcome
    assert a.clauses == b.clauses


def test_prediction_counts_total_and_per_run(baseline):  # noqa: F811
    flagged = dataclasses.replace(baseline, unmapped_temporal_raw="promptly")
    runs = [
        rs.SegmentRun(segment_id="S1", run=1, typechecked=[baseline, flagged]),
        rs.SegmentRun(segment_id="S2", run=1, typechecked=[flagged]),
        rs.SegmentRun(segment_id="S1", run=2, typechecked=[baseline]),
    ]
    assert rs.unmapped_temporal_prediction_counts(runs) == (2, {1: 2, 2: 0})
    assert rs.unmapped_temporal_prediction_counts([]) == (0, {})


def test_report_default_zero_and_rendered():
    rep = report_mod.Report()
    assert rep.unmapped_temporal_predictions == 0
    assert rep.unmapped_temporal_predictions_by_run == {}
    rep.unmapped_temporal_predictions = 3
    rep.unmapped_temporal_predictions_by_run = {1: 2, 2: 1}
    assert "Predictions with unmapped_temporal_raw:   3 (by run: run1=2, run2=1)" in rep.render()
