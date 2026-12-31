"""Batch 8 baseline recorder (2026-12-31 rulings; pre-registered in
`evals/recordings/batch08/PREREGISTRATION.md`): session table, cap arithmetic,
ledger, live gate, cassette root and no-resume pre-flight.

Pure offline: reads committed items and cassettes, writes only to tmp_path. No
database, no `.corpus/`, no network, no provider key, no `--mock-pipeline`, no
`--live`. The committed pre-registration's token line is never read or counted
here: the approval commit adds one, and that must not break a test.
"""
from __future__ import annotations

import importlib.util
import json
import pathlib
import sys

import httpx
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[4]
REC = ROOT / "apps/brain/evals/recordings/batch08"
SEGS = ["C14-122", "C14-056", "C03-097", "C14-132", "C03-196", "C14-149"]


@pytest.fixture(scope="module")
def rr():
    spec = importlib.util.spec_from_file_location("rec08_run_recording", REC / "run_recording.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_session_table_is_the_ruled_one(rr):
    assert rr.SESSIONS == [("v0.68", 54, SEGS)]
    assert rr.PASS_CAP == 54 and rr.RUNS == 3
    assert rr.MAX_FATAL_SEGMENTS == 2
    assert rr.KNOWN_FATAL == {} and rr.MIXED_STAMP_EXEMPTIONS == {}
    assert rr.MODEL_ID == "openai/gpt-oss-120b" and rr.PROMPT_VERSION == "v3"
    assert rr.EXPECTED_TPM == 8_000
    assert rr.PREREG == REC / "PREREGISTRATION.md"
    rr.assert_disjoint()


def test_every_segment_stamp_matches_and_baseline_root_is_unrecorded(rr):
    items = rr.load_items()
    got = rr.verify_stamps(items=items)
    assert sorted(got) == sorted(SEGS)
    assert sum(len(v) for v in got.values()) == 10
    # 2026-12-31: baseline recorded (18 runs over 6 segments); the cassettes are frozen.
    files = sorted(str(p.relative_to(rr.ROOT_BASELINE))
                   for p in rr.ROOT_BASELINE.rglob("*") if p.is_file())
    assert files == sorted(f"{seg}/run{n}.json" for seg in SEGS for n in (1, 2, 3))


@pytest.mark.parametrize("sub,prior,spent,want", [
    (54, 0, 0, 54),          # fresh pass
    (54, 20, 20, 34),        # ledger with prior use: the sub-cap is NOT refreshed
    (54, 46, 46, 8),         # 8 left: one run can still overshoot by up to 8
    (54, 54, 54, 0),         # cap reached: nothing left
    (54, 62, 62, -8),        # after the worst-case 8-call overshoot (62 charged)
])
def test_effective_cap_known_answers(rr, sub, prior, spent, want):
    assert rr.effective_cap(sub, prior, spent) == want


def test_ledger_is_this_passs_own(rr, tmp_path):
    assert rr.SPEND_FILE == REC / "_spend_baseline.json"
    assert rr.PASS_NAME == "batch08-baseline"
    p = tmp_path / "_spend_baseline.json"
    led = rr.load_ledger(p)
    assert (led["pass"], led["pass_cap"], led["pass_calls_used"]) == ("batch08-baseline", 54, 0)
    rr.save_spend(7, {"session1-attempt1": {"recording_calls": 7}}, p)
    assert rr.load_spend(p) == 7 and rr.prior_spend_this_session(1, p) == 7
    for bad in ({"pass": "cu12", "pass_cap": 54}, {"pass": "batch08-baseline", "pass_cap": 156}):
        q = tmp_path / "foreign.json"
        q.write_text(json.dumps({**bad, "pass_calls_used": 0, "sessions": {}}))
        with pytest.raises(SystemExit, match="not this pass's ledger"):
            rr.load_ledger(q)
    cu12 = ROOT / "apps/brain/evals/recordings/cu12/_spend.json"
    with pytest.raises(SystemExit, match="not this pass's ledger"):
        rr.load_spend(cu12)


def test_live_gate_refuses_zero_token_lines(rr, tmp_path):
    pre = tmp_path / "PRE.md"
    pre.write_text("x\nThe approval-token line is added in the approval commit.\ny\n")
    with pytest.raises(SystemExit, match="exactly one"):
        rr.read_approval_token(pre)
    with pytest.raises(SystemExit, match="exactly one"):
        rr.live_gate(True, "anything", pre)
    assert rr.live_gate(False, None, pre) is False


def test_live_gate_refuses_pending(rr, tmp_path):
    pre = tmp_path / "PRE.md"
    pre.write_text("x\nAPPROVAL_TOKEN: PENDING\ny\n")
    with pytest.raises(SystemExit, match="PENDING"):
        rr.live_gate(True, "PENDING", pre)
    pre.write_text("x\nAPPROVAL_TOKEN: planted-abc\ny\n")
    with pytest.raises(SystemExit, match="does not match"):
        rr.live_gate(True, "wrong", pre)
    assert rr.live_gate(True, "planted-abc", pre) is True     # argument check only


def test_live_root_is_baseline_not_gold(rr, tmp_path):
    assert rr.live_root() == rr.ROOT_BASELINE
    assert rr.ROOT_BASELINE == ROOT / "apps/brain/evals/cassettes/batch08_baseline"
    assert rr.live_root() != rr.GOLD
    base = tmp_path / "base"
    (base / "C14-122").mkdir(parents=True)
    (base / "C14-122" / "run1.json").write_text(json.dumps({
        "guideline_version": "v0.41", "prompt_version": "v3", "model_id": rr.MODEL_ID}))
    with pytest.raises(SystemExit, match="foreign cassette"):
        rr.guard_foreign_cassettes(SEGS, "v0.68", root=base)
    rr.guard_foreign_cassettes(SEGS, "v0.68", root=tmp_path / "empty")   # nothing there


def test_live_start_refuses_when_baseline_root_or_ledger_used(rr, tmp_path):
    root, led = tmp_path / "root", tmp_path / "_spend_baseline.json"
    root.mkdir()
    rr.guard_no_resume(SEGS, root=root, ledger_path=led)             # fresh: passes
    (root / "C03-196").mkdir()
    (root / "C03-196" / "run1.json").write_text("{}")
    with pytest.raises(SystemExit, match="1 cassette"):
        rr.guard_no_resume(SEGS, root=root, ledger_path=led)
    (root / "C03-196" / "run1.json").unlink()
    rr.save_spend(0, {"session1-attempt1": {"recording_calls": 0}}, led)
    with pytest.raises(SystemExit, match="1 ledger invocation"):
        rr.guard_no_resume(SEGS, root=root, ledger_path=led)
    led.write_text(json.dumps({"pass": "batch08-baseline", "pass_cap": 54,
                               "pass_calls_used": 3, "sessions": {}}))
    with pytest.raises(SystemExit, match="3 call"):
        rr.guard_no_resume(SEGS, root=root, ledger_path=led)


def test_default_is_plan_only_no_network_no_write(rr, monkeypatch, capsys):
    def boom(*a, **k):
        raise AssertionError("network or recording attempted in the default dry run")
    monkeypatch.setattr(httpx.HTTPTransport, "handle_request", boom)
    monkeypatch.setattr(httpx.AsyncHTTPTransport, "handle_async_request", boom)
    monkeypatch.setattr(rr, "record_session", boom)
    monkeypatch.setattr(rr, "_batch0506", boom)              # corpus loader is never reached
    before = sorted(p for p in (ROOT / "apps/brain/evals").rglob("*") if p.is_file())
    stamp = {p: p.stat().st_mtime_ns for p in before}
    assert rr.main([]) == 0
    assert rr.main(["--session", "1"]) == 0
    after = sorted(p for p in (ROOT / "apps/brain/evals").rglob("*") if p.is_file()
                   and "__pycache__" not in p.parts)
    assert [p for p in after if p not in stamp] == []
    assert [p for p in after if p.stat().st_mtime_ns != stamp[p]] == []
    assert "corpus" not in sys.modules
    out = capsys.readouterr().out
    assert out.count("session 1  v0.68  runs 18") == 2
    assert "pass cap 54 binds" in out and "[PLAN ONLY -- no call, no write]" in out
