"""Batch 8 AFTER-FIX recorder (2027-01-01; pre-registered in
`evals/recordings/batch08_after/PREREGISTRATION.md`): scope, policy, ledger,
live gate, root and marker guards, no-resume.

Pure offline, tmp_path only. It never calls load_items/verify_stamps/plan/main
(those read committed items), never reads a batch 8 gold file, never imports
the corpus module, and never lists the baseline root.
"""
from __future__ import annotations

import importlib.util
import inspect
import json
import pathlib
import re
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[4]
REC = ROOT / "apps/brain/evals/recordings/batch08_after"
SEGS = ["C14-122", "C14-056", "C03-097", "C14-132", "C03-196", "C14-149"]


@pytest.fixture(scope="module")
def rr():
    spec = importlib.util.spec_from_file_location("rec08after_run_recording",
                                                  REC / "run_recording.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_import_touches_no_corpus():
    # Measured as the modules a fresh load ADDS: other tests in the same
    # process may already have imported anything.
    before = set(sys.modules)
    spec = importlib.util.spec_from_file_location("rec08after_fresh", REC / "run_recording.py")
    spec.loader.exec_module(importlib.util.module_from_spec(spec))
    added = set(sys.modules) - before
    assert [m for m in added if "corpus" in m] == []


def test_pass_constants(rr):
    assert rr.SESSIONS == [("v0.68", 54, SEGS)]
    assert list(rr.EXPECTED_SEGMENTS) == SEGS and rr.EXPECTED_RUNS == 3
    assert rr.PASS_CAP == 54 and rr.RUNS == 3 and rr.MAX_FATAL_SEGMENTS == 2
    assert rr.KNOWN_FATAL == {} and rr.MIXED_STAMP_EXEMPTIONS == {}
    assert rr.MODEL_ID == "openai/gpt-oss-120b" and rr.PROMPT_VERSION == "v3"
    assert rr.EXPECTED_TPM == 8_000
    assert rr.POLICY == "flag"
    assert rr.PASS_NAME == "batch08-after-fix"
    assert rr.SPEND_FILE == REC / "_spend_after.json"
    assert rr.PREREG == REC / "PREREGISTRATION.md"
    assert rr.ROOT_AFTER == ROOT / "apps/brain/evals/cassettes/batch08_after"
    rr.assert_scope()
    rr.assert_disjoint()


def test_marker_name_matches_scorer(rr):
    from evals.harness import run_scoring
    assert rr.MARKER_NAME == run_scoring.POLICY_MARKER_NAME
    assert rr.marker_payload() == {"pass": "batch08-after-fix", "unmapped_temporal_policy": "flag"}


@pytest.mark.parametrize("sessions,runs", [
    ([("v0.68", 54, SEGS[:5])], 3),
    ([("v0.68", 54, SEGS + ["C14-080"])], 3),
    ([("v0.68", 54, SEGS[:5] + ["C14-080"])], 3),
    ([("v0.68", 54, SEGS + ["C14-122"])], 3),
    ([("v0.68", 54, SEGS)], 2),
    ([("v0.68", 54, SEGS)], 4),
])
def test_scope_refuses_anything_but_six_by_three(rr, sessions, runs):
    with pytest.raises(SystemExit, match="REFUSING"):
        rr.assert_scope(sessions, runs)


def test_pipeline_invoked_with_flag_policy(rr):
    src = inspect.getsource(rr.record_session)
    assert "unmapped_temporal_policy=POLICY" in src
    assert src.index("write_marker(root)") < src.index("old.catalogue_check()")


def test_halt_messages_offer_no_resume(rr):
    src = (REC / "run_recording.py").read_text()
    assert "resume only on explicit reviewer approval" not in src.lower()


def test_preregistration_has_exactly_the_approved_token_line(rr):
    # 2027-01-01 approval commit: exactly one line, the fresh token.
    text = (REC / "PREREGISTRATION.md").read_text()
    lines = [ln for ln in text.splitlines() if ln.startswith("APPROVAL_TOKEN")]
    assert lines == ["APPROVAL_TOKEN: B8-AFTER-20270101"]
    token = rr.read_approval_token()
    assert token == "B8-AFTER-20270101"
    assert token != "PENDING" and token != "B8-BASELINE-20261231"


def test_live_gate_refuses_zero_token_lines(rr, tmp_path):
    pre = tmp_path / "PRE.md"
    pre.write_text("x\nno token line here\n")
    with pytest.raises(SystemExit, match="exactly one"):
        rr.live_gate(True, "anything", pre)
    assert rr.live_gate(False, None, pre) is False


def test_live_gate_refuses_pending_and_mismatch(rr, tmp_path):
    pre = tmp_path / "PRE.md"
    pre.write_text("x\nAPPROVAL_TOKEN: PENDING\n")
    with pytest.raises(SystemExit, match="PENDING"):
        rr.live_gate(True, "PENDING", pre)
    pre.write_text("x\nAPPROVAL_TOKEN: planted-abc\nAPPROVAL_TOKEN: planted-def\n")
    with pytest.raises(SystemExit, match="exactly one"):
        rr.live_gate(True, "planted-abc", pre)
    pre.write_text("x\nAPPROVAL_TOKEN: planted-abc\n")
    with pytest.raises(SystemExit, match="does not match"):
        rr.live_gate(True, "wrong", pre)
    assert rr.live_gate(True, "planted-abc", pre) is True
    with pytest.raises(SystemExit, match="without --live"):
        rr.live_gate(False, "planted-abc", pre)


def test_root_guard_refuses_gold_and_baseline(rr):
    assert rr.live_root() == rr.ROOT_AFTER
    assert rr.live_root() not in (rr.GOLD, rr.ROOT_BASELINE)
    for bad in (rr.GOLD, rr.ROOT_BASELINE):
        with pytest.raises(SystemExit, match="gold or baseline root"):
            rr.guard_root(bad)
        with pytest.raises(SystemExit, match="gold or baseline root"):
            rr.write_marker(bad)


def test_marker_written_then_idempotent(rr, tmp_path):
    root = tmp_path / "after"
    rr.guard_root(root)                           # absent root: passes
    m = rr.write_marker(root)
    assert m == root / rr.MARKER_NAME
    assert json.loads(m.read_text()) == rr.marker_payload()
    before = m.read_bytes()
    rr.write_marker(root)
    assert m.read_bytes() == before
    (root / "C14-122").mkdir()
    (root / "C14-122" / "run1.json").write_text("{}")
    rr.guard_root(root)                           # marker + scope cassette: passes


@pytest.mark.parametrize("payload", [
    {"pass": "batch08-after-fix", "unmapped_temporal_policy": "quarantine"},
    {"pass": "gold-after-change", "unmapped_temporal_policy": "flag"},
    {"unmapped_temporal_policy": "flag"},
])
def test_marker_mismatch_refuses(rr, tmp_path, payload):
    root = tmp_path / "after"
    root.mkdir()
    (root / rr.MARKER_NAME).write_text(json.dumps(payload))
    with pytest.raises(SystemExit, match="policy marker"):
        rr.guard_root(root)
    with pytest.raises(SystemExit, match="policy marker"):
        rr.write_marker(root)


@pytest.mark.parametrize("rel", [
    "C14-080/run1.json",          # foreign segment
    "C14-122/run4.json",          # run outside the pass
    "_spend_baseline.json",       # a previous pass's file
    "C14-122/notes.txt",
])
def test_root_guard_refuses_leftovers(rr, tmp_path, rel):
    root = tmp_path / "after"
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("{}")
    with pytest.raises(SystemExit, match="not this pass's"):
        rr.guard_root(root)


def test_foreign_cassette_guard(rr, tmp_path):
    base = tmp_path / "after"
    (base / "C14-122").mkdir(parents=True)
    (base / "C14-122" / "run1.json").write_text(json.dumps({
        "guideline_version": "v0.41", "prompt_version": "v3", "model_id": rr.MODEL_ID}))
    with pytest.raises(SystemExit, match="foreign cassette"):
        rr.guard_foreign_cassettes(SEGS, "v0.68", root=base)
    rr.guard_foreign_cassettes(SEGS, "v0.68", root=tmp_path / "empty")


def test_ledger_is_this_passs_own(rr, tmp_path):
    p = tmp_path / "_spend_after.json"
    led = rr.load_ledger(p)
    assert (led["pass"], led["pass_cap"], led["pass_calls_used"]) == ("batch08-after-fix", 54, 0)
    rr.save_spend(5, {"session1-attempt1": {"recording_calls": 5}}, p)
    assert rr.load_spend(p) == 5 and rr.prior_spend_this_session(1, p) == 5
    q = tmp_path / "_spend_baseline.json"
    q.write_text(json.dumps({"pass": "batch08-baseline", "pass_cap": 54,
                             "pass_calls_used": 0, "sessions": {}}))
    with pytest.raises(SystemExit, match="not this pass's ledger"):
        rr.load_ledger(q)


def test_no_resume(rr, tmp_path):
    root, led = tmp_path / "root", tmp_path / "_spend_after.json"
    root.mkdir()
    rr.guard_no_resume(SEGS, root=root, ledger_path=led)
    (root / rr.MARKER_NAME).write_text(json.dumps(rr.marker_payload()))
    rr.guard_no_resume(SEGS, root=root, ledger_path=led)      # marker alone is not a cassette
    (root / "C03-196").mkdir()
    (root / "C03-196" / "run1.json").write_text("{}")
    with pytest.raises(SystemExit, match="1 cassette"):
        rr.guard_no_resume(SEGS, root=root, ledger_path=led)
    (root / "C03-196" / "run1.json").unlink()
    rr.save_spend(0, {"session1-attempt1": {"recording_calls": 0}}, led)
    with pytest.raises(SystemExit, match="1 ledger invocation"):
        rr.guard_no_resume(SEGS, root=root, ledger_path=led)


@pytest.mark.parametrize("sub,prior,spent,want", [
    (54, 0, 0, 54), (54, 20, 20, 34), (54, 54, 54, 0), (54, 62, 62, -8)])
def test_effective_cap(rr, sub, prior, spent, want):
    assert rr.effective_cap(sub, prior, spent) == want


def test_new_test_reads_no_corpus_or_batch08_goldens():
    src = pathlib.Path(__file__).read_text()
    assert re.search(r"goldens/" + "batch08", src) is None
    assert ("import " + "corpus") not in src
