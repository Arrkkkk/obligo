"""Batch-07 recorder for the 13 never-recorded segments: session table and cap
arithmetic only (rulings S1-S2, 2026-12-08; pre-registered in
`evals/recordings/batch07/PREREGISTRATION.md`).

Pure offline: reads committed items and cassettes, writes only to tmp_path. No
database, no `.corpus/`, no network, no provider key. The approval token in the
committed pre-registration is never read or compared here.
"""
from __future__ import annotations

import importlib.util
import json
import pathlib
import re
import sys

import httpx
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[4]
REC = ROOT / "apps/brain/evals/recordings/batch07"


@pytest.fixture(scope="module")
def rr():
    spec = importlib.util.spec_from_file_location("rec13_run_recording", REC / "run_recording.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_session_table_is_the_ruled_one(rr):
    assert rr.SESSIONS == [
        ("v0.68", 32, ["C04-055", "C04-063", "C14-040", "C14-080"]),
        ("v0.62", 39, ["C02-047", "C04-051", "C04-072", "E01-042", "E03-057"]),
        ("v0.48", 10, ["C04-139"]),
        ("v0.41", 17, ["C02-045", "C14-044"]),
        ("v0.38", 10, ["C22-022"]),
    ]
    assert rr.PASS_CAP == 92 and rr.RUNS == 3
    assert sum(s for _, s, _ in rr.SESSIONS) == 108
    assert sum(len(x) for _, _, x in rr.SESSIONS) == 13
    rr.assert_disjoint()
    assert rr.KNOWN_FATAL == {}
    assert rr.MODEL_ID == "openai/gpt-oss-120b" and rr.PROMPT_VERSION == "v3"


def test_disjointness_gate_fires_on_a_planted_duplicate(rr):
    with pytest.raises(AssertionError, match="TWO SESSIONS"):
        rr.assert_disjoint([("v0.68", 1, ["C04-055"]), ("v0.62", 1, ["C04-055"])])


def test_every_session_stamp_matches_its_items_and_scope_is_unrecorded(rr):
    segs = rr.verify_stamps()
    assert sum(len(v) for v in segs.values()) == 22
    assert segs["C04-139"] == ["C04-04", "C04-05"]
    # a planted wrong stamp is refused
    with pytest.raises(AssertionError, match="stamped"):
        rr.verify_stamps([("v0.68", 10, ["C04-139"])])
    # R3, re-scoped by T1 (2026-12-08): "recorded" is DERIVED from the gold
    # cassettes, never from a literal list. A session counts as recorded only when
    # every one of its segments has all RUNS cassettes, each carrying the session's
    # stamp, prompt and model; every other session must have NO cassette at all.
    recorded, unrecorded = [], []
    for n, (ver, _, ss) in enumerate(rr.SESSIONS, 1):
        runs = {s: sorted((rr.GOLD / s).glob("run*.json")) for s in ss}
        whole = all(
            len(ps) == rr.RUNS and all(
                (c["guideline_version"], c["prompt_version"], c["model_id"])
                == (ver, rr.PROMPT_VERSION, rr.MODEL_ID)
                for c in (json.loads(p.read_text()) for p in ps))
            for ps in runs.values())
        (recorded if whole else unrecorded).append(n)
    stray = [s for n in unrecorded for s in rr.SESSIONS[n - 1][2] if (rr.GOLD / s).exists()]
    assert not stray, f"UNRECORDED SESSION HAS GOLD CASSETTES: {stray}"
    # the pass's own ledger names exactly the sessions the cassettes show recorded
    led = {int(k.split("-")[0].removeprefix("session")) for k in rr.load_ledger()["sessions"]}
    assert led == set(recorded), f"LEDGER {sorted(led)} != CASSETTES {recorded}"


@pytest.mark.parametrize("sub,prior,spent,want", [
    (32, 0, 0, 32),          # fresh pass
    (10, 0, 71, 10),         # sessions 1+2 spent their full sub-caps: 92-71=21
    (17, 0, 81, 11),         # then the pass cap binds
    (10, 0, 92, 0),          # session 5 gets nothing
    (39, 20, 25, 19),        # resume: the sub-cap is NOT refreshed (39-20)
    (32, 0, 90, 2),
])
def test_effective_cap_known_answers(rr, sub, prior, spent, want):
    assert rr.effective_cap(sub, prior, spent) == want


def test_ledger_is_this_passs_own_and_never_the_2026_10_09_one(rr, tmp_path):
    assert rr.SPEND_FILE == REC / "_spend.json"
    old = ROOT / "apps/brain/evals/recordings/batch0506/_spend.json"
    assert rr.SPEND_FILE != old
    with pytest.raises(SystemExit, match="not this pass's ledger"):
        rr.load_spend(old)                        # 63 of 80 must never leak in
    p = tmp_path / "_spend.json"
    assert rr.load_spend(p) == 0 and rr.prior_spend_this_session(2, p) == 0
    rr.save_spend(11, {"session2-attempt1": {"recording_calls": 11}}, p)
    rr.save_spend(14, {"session2-attempt2": {"recording_calls": 3}}, p)
    assert rr.load_spend(p) == 14
    assert rr.prior_spend_this_session(2, p) == 14
    assert rr.prior_spend_this_session(1, p) == 0
    assert rr.effective_cap(39, rr.prior_spend_this_session(2, p), rr.load_spend(p)) == 25
    assert set(json.loads(p.read_text())["sessions"]) == {"session2-attempt1", "session2-attempt2"}


def test_live_gate(rr, tmp_path):
    pre = tmp_path / "PRE.md"
    pre.write_text("x\nAPPROVAL_TOKEN: planted-abc\ny\n")
    assert rr.live_gate(False, None, pre) is False
    with pytest.raises(SystemExit, match="without --live"):
        rr.live_gate(False, "planted-abc", pre)
    with pytest.raises(SystemExit, match="requires --approval-token"):
        rr.live_gate(True, None, pre)
    with pytest.raises(SystemExit, match="does not match"):
        rr.live_gate(True, "wrong", pre)
    assert rr.live_gate(True, "planted-abc", pre) is True
    pre.write_text("APPROVAL_TOKEN: a\nAPPROVAL_TOKEN: b\n")
    with pytest.raises(SystemExit, match="exactly one"):
        rr.read_approval_token(pre)
    # the committed pre-registration carries exactly one token line (value not read here)
    assert (REC / "PREREGISTRATION.md").read_text().count("\nAPPROVAL_TOKEN: ") == 1


def test_default_is_plan_only_no_network_no_write(rr, monkeypatch, capsys):
    def boom(*a, **k):
        raise AssertionError("network attempted in the default dry run")
    monkeypatch.setattr(httpx.Client, "send", boom)
    monkeypatch.setattr(httpx.HTTPTransport, "handle_request", boom)
    monkeypatch.setattr(rr, "record_session", boom)
    mods_before = set(sys.modules)
    before = sorted(p for p in (ROOT / "apps/brain/evals").rglob("*") if p.is_file())
    stamp = {p: p.stat().st_mtime_ns for p in before}
    assert rr.main([]) == 0
    assert rr.main(["--session", "3"]) == 0
    after = sorted(p for p in (ROOT / "apps/brain/evals").rglob("*") if p.is_file()
                   and "__pycache__" not in p.parts)
    assert [p for p in after if p not in stamp] == []
    assert [p for p in after if p.stat().st_mtime_ns != stamp[p]] == []
    out = capsys.readouterr().out
    # T1 (2026-12-08): structure, not the literal mean-calls string -- the mean is
    # drawn from every gold cassette and moves as sessions are recorded.
    row = re.compile(r"^session (\d) {2}(v0\.\d+) {2}runs (\d+) {2}calls (\d+)/(\d+)/(\d+) "
                     r"\(min/mean/max\) {2}sub-cap (\d+) {2}effective cap now (-?\d+)$", re.M)
    rows = [tuple(int(x) if x.lstrip("-").isdigit() else x for x in m) for m in row.findall(out)]
    assert [r[0] for r in rows] == [1, 2, 3, 4, 5, 3]          # main([]) then --session 3
    cpr, _ = rr.recorded_basis()
    spent = rr.load_spend()
    for n, ver, runs, lo, mid, hi, sub, eff in rows:
        v, s, ss = rr.SESSIONS[n - 1]
        assert (ver, sub, runs) == (v, s, rr.RUNS * len(ss))
        assert (lo, hi) == (runs * min(cpr), runs * max(cpr)) and lo <= mid <= hi
        assert eff == rr.effective_cap(s, rr.prior_spend_this_session(n), spent)
    assert [r[2] for r in rows[:5]] == [12, 15, 3, 6, 3]
    tot = re.findall(r"^TOTAL runs (\d+); calls \d+/\d+/\d+; sub-caps sum (\d+); "
                     r"pass cap (\d+) binds; spent so far (\d+) {2}\[PLAN ONLY", out, re.M)
    assert tot == [("39", "108", "92", str(spent))] * 2
    assert not [m for m in sys.modules if m not in mods_before and m.split(".")[0] in
                ("obligo_brain", "evals", "psycopg", "psycopg2", "sqlalchemy", "groq", "openai")]
    with pytest.raises(SystemExit, match="requires --approval-token"):
        rr.main(["--live", "--session", "1"])
