"""GOLD after-change recorder (2027-01-01; pre-registered in
`evals/recordings/gold_after/PREREGISTRATION.md`): scope, sessions, cap,
policy, ledger, live gate, root and marker guards, no-resume, and the offline
byte-copy of the unaffected segments.

Pure offline, tmp_path only: every gold root and item set here is synthetic.
It never calls load_items/verify_stamps/plan/main, never reads a committed
cassette or gold item, never reads a batch 8 file, and never imports corpus.
"""
from __future__ import annotations

import hashlib
import importlib.util
import inspect
import json
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[4]
REC = ROOT / "apps/brain/evals/recordings/gold_after"
SEGS = ["C02-045", "C02-047", "C04-017", "C04-045", "C04-063", "C04-072", "C04-087",
        "C04-117", "C05-027", "C06-018", "C10-025", "C11-094", "C13-017", "C13-041",
        "C14-040", "C14-044", "C14-076", "C14-080", "C17-006", "C17-021", "C20-005",
        "C22-022", "E02-006", "E03-005", "E03-022", "E07-010"]


@pytest.fixture(scope="module")
def rr():
    spec = importlib.util.spec_from_file_location("recgold_after_run_recording",
                                                  REC / "run_recording.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_import_touches_no_corpus():
    before = set(sys.modules)
    spec = importlib.util.spec_from_file_location("recgold_after_fresh", REC / "run_recording.py")
    spec.loader.exec_module(importlib.util.module_from_spec(spec))
    assert [m for m in set(sys.modules) - before if "corpus" in m] == []


def test_scope_sessions_and_cap(rr):
    assert sorted(rr.EXPECTED_SEGMENTS) == sorted(SEGS) and len(rr.EXPECTED_SEGMENTS) == 26
    segs = [s for _, _, ss in rr.SESSIONS for s in ss]
    assert sorted(segs) == sorted(SEGS)
    assert rr.RUNS == rr.EXPECTED_RUNS == 3 and rr.RUNS * len(segs) == 78
    assert rr.PASS_CAP == 234
    assert sum(sub for _, sub, _ in rr.SESSIONS) == 234
    assert all(sub == 9 * len(ss) for _, sub, ss in rr.SESSIONS)
    assert [v for v, _, _ in rr.SESSIONS] == ["v0.28", "v0.38", "v0.41", "v0.48",
                                             "v0.62", "v0.64", "v0.65", "v0.68"]
    assert all(len(ss) <= 9 for _, _, ss in rr.SESSIONS)
    assert set(rr.MIXED_STAMP_EXEMPTIONS) == {"C04-117", "C11-094", "C14-076", "E02-006"}
    for seg, (ver, _) in rr.MIXED_STAMP_EXEMPTIONS.items():
        assert any(seg in ss and v == ver for v, _, ss in rr.SESSIONS), seg
    assert rr.POLICY == "flag" and rr.PASS_NAME == "gold-after-change"
    assert rr.SPEND_FILE == REC / "_spend_gold_after.json"
    assert rr.PREREG == REC / "PREREGISTRATION.md"
    assert rr.ROOT_GOLD_AFTER == ROOT / "apps/brain/evals/cassettes/gold_after"
    assert rr.MAX_FATAL_SEGMENTS == 5 and rr.KNOWN_FATAL == {}
    assert rr.MODEL_ID == "openai/gpt-oss-120b" and rr.PROMPT_VERSION == "v3"
    assert rr.EXPECTED_TPM == 8_000
    rr.assert_scope()
    rr.assert_disjoint()


@pytest.mark.parametrize("drop,add,runs", [
    (1, [], 3), (0, ["C04-144"], 3), (1, ["C04-144"], 3), (0, ["C02-045"], 3),
    (0, [], 2), (0, [], 4)])
def test_scope_refuses_anything_else(rr, drop, add, runs):
    segs = SEGS[drop:] + add
    with pytest.raises(SystemExit, match="REFUSING"):
        rr.assert_scope([("v0.68", 234, segs)], runs)


def test_marker_and_policy(rr):
    from evals.harness import run_scoring
    assert rr.MARKER_NAME == run_scoring.POLICY_MARKER_NAME
    assert rr.marker_payload() == {"pass": "gold-after-change", "unmapped_temporal_policy": "flag"}
    src = inspect.getsource(rr.record_session)
    assert "unmapped_temporal_policy=POLICY" in src
    assert src.index("write_marker(root)") < src.index("old.catalogue_check()")
    assert "resume only on explicit reviewer approval" not in (REC / "run_recording.py").read_text().lower()


def test_preregistration_has_exactly_the_approved_token_line(rr):
    # 2027-01-02: the approval commit adds exactly one fresh token for the whole pass.
    text = (REC / "PREREGISTRATION.md").read_text()
    lines = [ln for ln in text.splitlines() if ln.startswith("APPROVAL_TOKEN")]
    assert lines == ["APPROVAL_TOKEN: G-AFTER-20270102"]
    tok = rr.read_approval_token(REC / "PREREGISTRATION.md")
    assert tok == "G-AFTER-20270102"
    assert tok != "PENDING"
    assert tok not in ("B8-BASELINE-20261231", "B8-AFTER-20270101")


def test_live_gate(rr, tmp_path):
    pre = tmp_path / "PRE.md"
    pre.write_text("x\n")
    with pytest.raises(SystemExit, match="exactly one"):
        rr.live_gate(True, "anything", pre)
    pre.write_text("APPROVAL_TOKEN: PENDING\n")
    with pytest.raises(SystemExit, match="PENDING"):
        rr.live_gate(True, "PENDING", pre)
    pre.write_text("APPROVAL_TOKEN: planted-abc\n")
    with pytest.raises(SystemExit, match="does not match"):
        rr.live_gate(True, "wrong", pre)
    assert rr.live_gate(True, "planted-abc", pre) is True
    assert rr.live_gate(False, None, pre) is False


def test_refuses_gold_baseline_and_batch08_after_roots(rr):
    assert rr.live_root() == rr.ROOT_GOLD_AFTER
    for bad in (rr.GOLD, rr.ROOT_BASELINE, rr.ROOT_B8_AFTER):
        with pytest.raises(SystemExit, match="not this pass's root"):
            rr.guard_root(bad)
        with pytest.raises(SystemExit, match="not this pass's root"):
            rr.write_marker(bad)
        with pytest.raises(SystemExit, match="not this pass's root"):
            rr.copy_unaffected(root=bad, items={})


# --- synthetic gold root --------------------------------------------------------

TEXT = {"C04-144": "seg a", "C99-001": "seg b", "C02-045": "seg c"}


def _sha(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def _items(vers=None):
    vers = vers or {}
    return {f"{s}-i": {"item_id": f"{s}-i", "segment_id": s, "segment_text": t,
                       "guideline_version": vers.get(s, "v0.41")} for s, t in TEXT.items()}


def _gold(tmp_path, **override):
    gold = tmp_path / "gold"
    layout = {"C04-144": [1], "C99-001": [1, 2, 3], "C02-045": [1, 2, 3]}
    for seg, runs in layout.items():
        for n in runs:
            h = {"segment_id": seg, "run": n, "model_id": "openai/gpt-oss-120b",
                 "prompt_version": "v3", "segment_sha256": _sha(TEXT[seg]),
                 "guideline_version": "v0.41", "responses": []}
            h.update(override.get(f"{seg}/run{n}", {}))
            p = gold / seg / f"run{n}.json"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(h))
    return gold


def test_copy_copies_unaffected_only_and_leaves_gaps(rr, tmp_path):
    gold, root = _gold(tmp_path), tmp_path / "after"
    counts = rr.copy_unaffected(gold=gold, root=root, items=_items({"C99-001": "v0.62"}))
    got = sorted(str(p.relative_to(root)) for p in root.rglob("*") if p.is_file())
    assert got == ["C04-144/run1.json", "C99-001/run1.json", "C99-001/run2.json",
                   "C99-001/run3.json", rr.MARKER_NAME]          # no C02-045, no C04-144 run2/3
    for rel in got[:-1]:
        assert (root / rel).read_bytes() == (gold / rel).read_bytes()
    assert counts == {"copied": 4, "segments": 2, "guideline_version_matches_all_items": 1,
                      "guideline_version_matches_some_items": 0,
                      "guideline_version_matches_no_item": 3}
    assert json.loads((root / rr.MARKER_NAME).read_text()) == rr.marker_payload()
    rr.guard_root(root, gold)                   # copied files are this pass's


def test_copy_refuses_overwrite_and_writes_nothing(rr, tmp_path):
    gold, root = _gold(tmp_path), tmp_path / "after"
    (root / "C99-001").mkdir(parents=True)
    (root / "C99-001" / "run2.json").write_text("{}")
    with pytest.raises(SystemExit, match="destination exists"):
        rr.copy_unaffected(gold=gold, root=root, items=_items())
    assert sorted(p.name for p in root.rglob("*") if p.is_file()) == ["run2.json"]


def test_copy_refuses_twice(rr, tmp_path):
    gold, root = _gold(tmp_path), tmp_path / "after"
    rr.copy_unaffected(gold=gold, root=root, items=_items())
    with pytest.raises(SystemExit, match="destination exists"):
        rr.copy_unaffected(gold=gold, root=root, items=_items())


@pytest.mark.parametrize("override,msg", [
    ({"C99-001/run2": {"segment_sha256": "0" * 64}}, "segment_sha256 mismatch"),
    ({"C99-001/run2": {"model_id": "other"}}, "model_id/prompt_version"),
    ({"C99-001/run2": {"prompt_version": "v4"}}, "model_id/prompt_version"),
    ({"C99-001/run2": {"run": 3}}, "segment_id/run"),
    ({"C99-001/run2": {"segment_id": "C04-144"}}, "segment_id/run"),
])
def test_copy_refuses_header_mismatch(rr, tmp_path, override, msg):
    gold, root = _gold(tmp_path, **override), tmp_path / "after"
    with pytest.raises(SystemExit, match=msg):
        rr.copy_unaffected(gold=gold, root=root, items=_items())
    assert not root.exists()


def test_copy_refuses_segment_without_item(rr, tmp_path):
    gold, root = _gold(tmp_path), tmp_path / "after"
    items = {k: v for k, v in _items().items() if v["segment_id"] != "C99-001"}
    with pytest.raises(SystemExit, match="no committed item"):
        rr.copy_unaffected(gold=gold, root=root, items=items)


def test_copy_detects_byte_mismatch(rr, tmp_path, monkeypatch):
    gold, root = _gold(tmp_path), tmp_path / "after"
    real = pathlib.Path.read_bytes

    def tampered(self):
        data = real(self)
        return data + b" " if root in self.parents else data

    monkeypatch.setattr(pathlib.Path, "read_bytes", tampered)
    with pytest.raises(SystemExit, match="differ from source"):
        rr.copy_unaffected(gold=gold, root=root, items=_items())


def test_root_guard_admits_copies_and_refuses_strays(rr, tmp_path):
    gold, root = _gold(tmp_path), tmp_path / "after"
    root.mkdir()
    for rel in ("C99-001/run1.json", "C02-045/run3.json", rr.MARKER_NAME):
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(rr.marker_payload()) if rel == rr.MARKER_NAME else "{}")
    rr.guard_root(root, gold)
    for rel in ("C04-144/run2.json", "C77-000/run1.json", "_spend_after.json"):
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("{}")
        with pytest.raises(SystemExit, match="not this pass's"):
            rr.guard_root(root, gold)
        p.unlink()


@pytest.mark.parametrize("payload", [
    {"pass": "gold-after-change", "unmapped_temporal_policy": "quarantine"},
    {"pass": "batch08-after-fix", "unmapped_temporal_policy": "flag"},
])
def test_marker_mismatch_refuses(rr, tmp_path, payload):
    root = tmp_path / "after"
    root.mkdir()
    (root / rr.MARKER_NAME).write_text(json.dumps(payload))
    with pytest.raises(SystemExit, match="policy marker"):
        rr.guard_root(root, tmp_path / "nogold")
    with pytest.raises(SystemExit, match="policy marker"):
        rr.copy_unaffected(gold=tmp_path / "nogold", root=root, items={})


def test_foreign_cassette_and_no_resume(rr, tmp_path):
    root, led = tmp_path / "root", tmp_path / "_spend_gold_after.json"
    (root / "C04-117").mkdir(parents=True)
    rr.guard_no_resume(SEGS, 1, root=root, ledger_path=led)
    (root / "C04-117" / "run1.json").write_text(json.dumps({
        "guideline_version": "v0.41", "prompt_version": "v3", "model_id": rr.MODEL_ID}))
    with pytest.raises(SystemExit, match="foreign cassette"):
        rr.guard_foreign_cassettes(["C04-117"], "v0.48", root=root)
    with pytest.raises(SystemExit, match="1 cassette"):
        rr.guard_no_resume(SEGS, 1, root=root, ledger_path=led)


def test_ledger_is_this_passs_own(rr, tmp_path):
    p = tmp_path / "_spend_gold_after.json"
    led = rr.load_ledger(p)
    assert (led["pass"], led["pass_cap"], led["pass_calls_used"]) == ("gold-after-change", 234, 0)
    q = tmp_path / "other.json"
    q.write_text(json.dumps({"pass": "batch08-after-fix", "pass_cap": 54,
                             "pass_calls_used": 0, "sessions": {}}))
    with pytest.raises(SystemExit, match="not this pass's ledger"):
        rr.load_ledger(q)


@pytest.mark.parametrize("sub,prior,spent,want", [
    (54, 0, 0, 54), (72, 0, 200, 34), (9, 9, 100, 0), (45, 0, 242, -8)])
def test_effective_cap(rr, sub, prior, spent, want):
    assert rr.effective_cap(sub, prior, spent) == want


def test_new_test_reads_no_corpus_or_batch08():
    src = pathlib.Path(__file__).read_text()
    assert ("batch" + "08/") not in src and ("import " + "corpus") not in src


# 2027-01-02: no-resume is per session for this 8-session pass (offline, tmp_path only).
def _write_ledger(rr, path, sessions, used):
    path.write_text(json.dumps({"pass": rr.PASS_NAME, "pass_cap": rr.PASS_CAP,
                                "pass_calls_used": used, "sessions": sessions}))


def _fake_cassettes(root, segs):
    for seg in segs:
        (root / seg).mkdir(parents=True, exist_ok=True)
        (root / seg / "run1.json").write_text("{}")


def test_no_resume_session2_not_refused_by_session1(rr, tmp_path):
    root, led = tmp_path / "root", tmp_path / "_spend_gold_after.json"
    _fake_cassettes(root, rr.SESSIONS[0][2])
    _write_ledger(rr, led, {"session1-attempt1": {"recording_calls": 20, "invocations": 18}}, 20)
    rr.guard_no_resume(rr.SESSIONS[1][2], 2, root=root, ledger_path=led)


def test_no_resume_session2_refused_by_own_ledger_entry(rr, tmp_path):
    root, led = tmp_path / "root", tmp_path / "_spend_gold_after.json"
    root.mkdir()
    _write_ledger(rr, led, {"session2-attempt1": {"recording_calls": 0, "invocations": 0}}, 0)
    with pytest.raises(SystemExit, match="session 2: 0 cassette"):
        rr.guard_no_resume(rr.SESSIONS[1][2], 2, root=root, ledger_path=led)


def test_no_resume_session2_refused_by_own_cassettes(rr, tmp_path):
    root, led = tmp_path / "root", tmp_path / "_spend_gold_after.json"
    _fake_cassettes(root, rr.SESSIONS[1][2][:1])
    with pytest.raises(SystemExit, match="session 2: 1 cassette"):
        rr.guard_no_resume(rr.SESSIONS[1][2], 2, root=root, ledger_path=led)


def test_no_resume_session1_refused_after_own_ledger_entry(rr, tmp_path):
    root, led = tmp_path / "root", tmp_path / "_spend_gold_after.json"
    root.mkdir()
    _write_ledger(rr, led, {"session1-attempt1": {"recording_calls": 5, "invocations": 1}}, 5)
    with pytest.raises(SystemExit, match="session 1: 0 cassette.*5 call"):
        rr.guard_no_resume(rr.SESSIONS[0][2], 1, root=root, ledger_path=led)


# 2027-01-02: make-up sessions 9 and 10 (offline, tmp_path only; no recorder run).
FIVE = ["C06-018", "C14-040", "C14-080", "C17-006", "C20-005"]


def test_makeup_scope_constants(rr):
    assert rr.MAKEUP_SESSIONS == {
        9: ("v0.28", 9, [("C17-021", 1), ("C17-021", 2), ("C17-021", 3)]),
        10: ("v0.68", 15, [(s, 3) for s in FIVE]),
    }
    assert rr.MAKEUP_CAP == 24 and rr.PASS_CAP == 234
    rr.assert_makeup_scope()
    rr.assert_scope()
    assert rr.session_spec(9)[3] == [("C17-021", 1), ("C17-021", 2), ("C17-021", 3)]
    assert rr.session_spec(10)[2] == FIVE
    ver, sub, segs, pairs = rr.session_spec(1)
    assert (ver, sub, segs) == rr.SESSIONS[0]
    assert pairs == [(s, r) for r in (1, 2, 3) for s in rr.SESSIONS[0][2]]


def test_makeup_scope_refuses_out_of_scope(rr):
    bad = dict(rr.MAKEUP_SESSIONS)
    bad[10] = ("v0.28", 15, bad[10][2])
    with pytest.raises(SystemExit, match="out of scope"):
        rr.assert_makeup_scope(bad)
    with pytest.raises(SystemExit, match="8 runs"):
        rr.assert_makeup_scope({9: rr.MAKEUP_SESSIONS[9]})


def _runs(root, seg, ns):
    (root / seg).mkdir(parents=True, exist_ok=True)
    for k in ns:
        (root / seg / f"run{k}.json").write_text("{}")


def test_makeup_preconditions_pass(rr, tmp_path):
    root = tmp_path / "root"
    for s in FIVE:
        _runs(root, s, (1, 2))
    rr.guard_makeup_preconditions(9, root=root)
    rr.guard_makeup_preconditions(10, root=root)


def test_makeup_preconditions_refusals(rr, tmp_path):
    root = tmp_path / "root"
    (root / "C17-021").mkdir(parents=True)
    with pytest.raises(SystemExit, match="C17-021: directory exists"):
        rr.guard_makeup_preconditions(9, root=root)
    for s in FIVE:
        _runs(root, s, (1, 2))
    (root / "C20-005" / "run2.json").unlink()
    with pytest.raises(SystemExit, match="C20-005: holds"):
        rr.guard_makeup_preconditions(10, root=root)
    _runs(root, "C20-005", (2, 3))
    with pytest.raises(SystemExit, match="C20-005: holds"):
        rr.guard_makeup_preconditions(10, root=root)


def test_makeup_no_resume_own_cassettes(rr, tmp_path):
    root, led = tmp_path / "root", tmp_path / "_spend_gold_after.json"
    for s in FIVE:
        _runs(root, s, (1, 2))
    rr.guard_makeup_no_resume(10, root=root, ledger_path=led)
    _runs(root, "C14-080", (3,))
    with pytest.raises(SystemExit, match="session 10: 1 cassette"):
        rr.guard_makeup_no_resume(10, root=root, ledger_path=led)
    _runs(root, "C17-021", (2,))
    with pytest.raises(SystemExit, match="session 9: 1 cassette"):
        rr.guard_makeup_no_resume(9, root=root, ledger_path=led)


def test_makeup_no_resume_own_ledger(rr, tmp_path):
    root, led = tmp_path / "root", tmp_path / "_spend_gold_after.json"
    root.mkdir()
    _write_ledger(rr, led, {"session1-attempt1": {"recording_calls": 20},
                            "session8-attempt1": {"recording_calls": 30}}, 50)
    rr.guard_makeup_no_resume(9, root=root, ledger_path=led)
    rr.guard_makeup_no_resume(10, root=root, ledger_path=led)
    _write_ledger(rr, led, {"session10-attempt1": {"recording_calls": 0}}, 0)
    with pytest.raises(SystemExit, match="session 10: 0 cassette.*1 ledger"):
        rr.guard_makeup_no_resume(10, root=root, ledger_path=led)
    rr.guard_no_resume(rr.SESSIONS[0][2], 1, root=root, ledger_path=led)   # session1- != session10-


def test_makeup_token_gate(rr, tmp_path):
    pre = tmp_path / "PREREGISTRATION.md"
    pre.write_text("APPROVAL_TOKEN: main-abc\n")
    with pytest.raises(SystemExit, match="found 0"):
        rr.live_gate(True, "main-abc", pre, session=9)
    pre.write_text("APPROVAL_TOKEN: main-abc\nMAKEUP_TOKEN: PENDING\n")
    with pytest.raises(SystemExit, match="PENDING"):
        rr.live_gate(True, "PENDING", pre, session=10)
    with pytest.raises(SystemExit, match="PENDING"):
        rr.live_gate(True, "x", pre, session=10)
    pre.write_text("APPROVAL_TOKEN: main-abc\nMAKEUP_TOKEN: mk-1\nMAKEUP_TOKEN: mk-2\n")
    with pytest.raises(SystemExit, match="found 2"):
        rr.live_gate(True, "mk-1", pre, session=9)
    pre.write_text("APPROVAL_TOKEN: main-abc\nMAKEUP_TOKEN: mk-1\n")
    assert rr.live_gate(True, "mk-1", pre, session=9) is True
    assert rr.live_gate(True, "mk-1", pre, session=10) is True
    assert rr.live_gate(True, "main-abc", pre, session=1) is True
    assert rr.live_gate(True, "main-abc", pre) is True
    with pytest.raises(SystemExit, match="does not match"):
        rr.live_gate(True, "main-abc", pre, session=9)
    with pytest.raises(SystemExit, match="does not match"):
        rr.live_gate(True, "mk-1", pre, session=8)


def test_exception_path_writes_ledger_and_reraises(rr, tmp_path):
    led = tmp_path / "_spend_gold_after.json"
    _write_ledger(rr, led, {"session1-attempt1": {"recording_calls": 20}}, 88)

    class FakeConnectionFault(Exception):
        pass

    def body():
        raise FakeConnectionFault("secret-looking message that must not be stored")

    with pytest.raises(FakeConnectionFault):
        rr.run_then_record_ledger(body, lambda: (7, 3, {}), 8, "v0.68", 88, True, led)
    got = json.loads(led.read_text())
    assert got["pass_calls_used"] == 95
    e = got["sessions"]["session8-attempt1"]
    assert e["halted"] == "FakeConnectionFault"
    assert (e["recording_calls"], e["invocations"]) == (7, 3)
    assert "secret" not in led.read_text()


def test_exception_path_not_live_writes_nothing(rr, tmp_path):
    led = tmp_path / "_spend_gold_after.json"

    def body():
        raise RuntimeError("x")

    with pytest.raises(RuntimeError):
        rr.run_then_record_ledger(body, lambda: (1, 1, {}), 9, "v0.28", 0, False, led)
    assert not led.exists()
    assert rr.run_then_record_ledger(lambda: "ok", lambda: (0, 0, {}), 9, "v0.28", 0, True,
                                     led) == "ok"
    assert not led.exists()


def test_session_entry_fields_unchanged(rr, tmp_path):
    led = tmp_path / "_spend_gold_after.json"
    assert rr.write_session_entry(2, "v0.38", 10, 4, 3, {}, None, led) == 14
    rr.write_session_entry(2, "v0.38", 14, 0, 0, {}, "X", led)
    got = json.loads(led.read_text())
    assert list(got["sessions"]) == ["session2-attempt1", "session2-attempt2"]
    assert list(got["sessions"]["session2-attempt1"]) == [
        "guideline_version", "recording_calls", "catalogue_calls_charged", "invocations",
        "isolated", "halted"]


def test_preregistration_has_exactly_the_makeup_token_line(rr):
    # 2027-01-02: the make-up approval commit adds exactly one fresh MAKEUP_TOKEN line.
    text = (REC / "PREREGISTRATION.md").read_text()
    lines = [ln for ln in text.splitlines() if ln.startswith("MAKEUP_TOKEN")]
    assert lines == ["MAKEUP_TOKEN: G-MAKEUP-20270102"]
    tok = rr.read_makeup_token(REC / "PREREGISTRATION.md")
    assert tok == "G-MAKEUP-20270102" and tok != "PENDING"
    assert tok not in ("B8-BASELINE-20261231", "B8-AFTER-20270101", "G-AFTER-20270102")
    assert rr.read_approval_token(REC / "PREREGISTRATION.md") == "G-AFTER-20270102"
