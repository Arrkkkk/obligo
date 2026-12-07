"""F14 `v5` scorer: a zero-run arm reports NOT MEASURED, never CONTROL FAILS
(reviewer ruling N3, 2026-12-08).

The probe halted on its negative control before the temporal arms, and the
first `_scored.json` persisted `CONTROL FAILS` on `0/0` runs for the `C11-094`
temporal control. The cause was the committed `temporal_v4.control_verdict`
applied to an empty arm. That was a scorer defect and never a result. Each case
here is a planted known answer (Standing Principle 7), plus the committed
`C03-192` cassettes, whose negative-control verdict must NOT move. No database,
no `.corpus/`, no network.
"""
from __future__ import annotations

import ast
import importlib.util
import json
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[4]
PROBE = ROOT / "apps/brain/evals/probes/f14_v5"


@pytest.fixture(scope="module")
def sp():
    spec = importlib.util.spec_from_file_location("f14v5_score_probe_nm", PROBE / "score_probe.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


V3_CONTROL = {"runs": [{"run": r, "compiled": True, "clause6": True} for r in (1, 2, 3)]}


def test_a_zero_run_temporal_control_is_not_measured(sp):
    assert sp.temporal_control_verdict(V3_CONTROL, {"label": "x", "runs": []}) == ("NOT MEASURED", "no runs")
    assert sp.temporal_control_verdict(V3_CONTROL, {"label": "x"}) == ("NOT MEASURED", "no runs")
    # the defect this replaces, pinned so it cannot quietly return:
    assert sp.control_verdict(V3_CONTROL, {"runs": []})[0] == "CONTROL FAILS"


def test_a_measured_temporal_control_is_unchanged(sp):
    held = {"runs": [{"run": r, "compiled": True, "retained": True, "clause6": True} for r in (1, 2, 3)]}
    failed = {"runs": [{"run": r, "compiled": True, "retained": False, "clause6": True} for r in (1, 2, 3)]}
    for arm in (held, failed):
        assert sp.temporal_control_verdict(V3_CONTROL, arm) == sp.control_verdict(V3_CONTROL, arm)
    assert sp.temporal_control_verdict(V3_CONTROL, held)[0] == "CONTROL HOLDS"
    assert sp.temporal_control_verdict(V3_CONTROL, failed)[0] == "CONTROL FAILS"


def test_a_zero_run_target_arm_is_not_measured_and_a_measured_one_is_untouched(sp):
    empty = {"label": "TARGET   v5 x C17-006", "modal": "NO RUNS", "runs": []}
    assert sp.arm_result(empty) == {**empty, "modal": "NOT MEASURED", "note": "no runs"}
    measured = {"label": "TARGET   v5 x C04-017", "modal": "QUARANTINED_SAME", "note": "3/3",
                "runs": [{"run": 1}, {"run": 2}, {"run": 3}]}
    assert sp.arm_result(measured) is measured


def test_hazard_verdict_with_unrecorded_targets(sp):
    for modals in (["NOT MEASURED", "NOT MEASURED"], ["QUARANTINED_SAME", "NOT MEASURED"],
                   ["NO RUNS", "QUARANTINED_SAME"], []):
        assert sp.hazard_verdict(modals) == "NOT YET MEASURED (targets unrecorded)"
    assert sp.hazard_verdict(["QUARANTINED_SAME", "QUARANTINED_SAME"]) == "REFUTED"
    assert sp.hazard_verdict(["QUARANTINED_SAME", "DROPPED_AND_COMPILED"]) == "CONFIRMED"


def test_the_committed_c03_192_verdicts_do_not_move(sp):
    off = sp.score_offline(PROBE / "v5")
    assert off["instrument_gate"] == ["CONTROL HOLDS", "9/9 candidates populated over 3 runs"]
    verdict, detail = off["negative_control"]
    assert verdict == "CONTROL FAILS"
    assert detail.startswith("3/12 candidates with an EMPTY obligor")
    assert [r for r, _ in ast.literal_eval(detail.split(": ", 1)[1])] == [1, 2, 3]   # one per run
    assert off["f14_verdict"] == ["NOT YET MEASURED", "no runs"]


def test_the_persisted_scored_json_reads_not_measured_for_the_zero_run_arms():
    d = json.loads((PROBE / "_scored.json").read_text())
    assert d["temporal_control_verdict"] == ["NOT MEASURED", "no runs"]
    targets = [a for a in d["temporal_arms"] if a["label"].startswith("TARGET")]
    assert len(targets) == 2 and all(a["modal"] == "NOT MEASURED" and a["note"] == "no runs" for a in targets)
    assert d["temporal_hazard_verdict"] == "NOT YET MEASURED (targets unrecorded)"
    assert d["negative_control"][0] == "CONTROL FAILS"
    assert d["instrument_gate"][0] == "CONTROL HOLDS"
