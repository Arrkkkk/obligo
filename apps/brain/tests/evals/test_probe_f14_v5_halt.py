"""F14 `v5` recorder: rule (a) as NARROWED by reviewer ruling M1 (2026-12-08),
before any call.

ONLY an HTTP 400 isolates a segment as §6.1 "unobtainable" (the errored call is
still charged and the probe continues; on `C03-192` it leaves fewer than 3 runs,
so the negative control is INCOMPLETE and the probe halts). ANY OTHER status
error -- 401, 402, 403, 5xx, or a 429 that survives the harness's own retries --
HALTS immediately, the errored call is charged, no further call is made, and the
ledger persists. The cap is never exceeded on any of these paths, including the
harness's in-run 429 retries, which `CallCap` guards per request.

Every case is a planted known answer (Standing Principle 7). No network, no
database, no `.corpus/`.
"""
from __future__ import annotations

import importlib.util
import json
import pathlib

import httpx
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[4]
PROBE = ROOT / "apps/brain/evals/probes/f14_v5"


@pytest.fixture(scope="module")
def rp():
    spec = importlib.util.spec_from_file_location("f14v5_run_probe_halt", PROBE / "run_probe.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _cas(seg, run, obligor="Vendor"):
    content = json.dumps({"obligations": [{"span_text": "x", "obligor_alias": obligor,
                                           "obligee_alias": ""}]})
    return {"segment_id": seg, "run": run, "model_id": "openai/gpt-oss-120b",
            "prompt_version": "v5", "segment_sha256": "x", "guideline_version": "v0.68",
            "responses": [{"status_code": 200, "json": {"id": "real", "choices": [
                {"index": 0, "message": {"role": "assistant", "content": content}}]}}]}


def _status_error(code: int) -> httpx.HTTPStatusError:
    req = httpx.Request("POST", "https://example.invalid/chat/completions")
    return httpx.HTTPStatusError(f"{code}", request=req, response=httpx.Response(code, request=req))


def _recorder(root, budget, *, error_at=None, code=None, failed_at=None):
    """Fake record_run. Mirrors RecordingSession: exhaustion checked at run start,
    the errored call charged before the error surfaces."""
    from evals.harness import record
    seen = []

    def record_run(seg, text, run):
        if budget.exhausted:
            raise record.BudgetExhausted(f"{budget.used}/{budget.max_calls}")
        seen.append((seg, run))
        if error_at == (seg, run):
            budget.charge(1)
            raise _status_error(code)
        if failed_at == (seg, run):
            budget.charge(3)          # three 429'd attempts, each charged
            return record.RunOutcome(seg, run, "FAILED", attempts=3,
                                     detail="rate limited on 3 attempts")
        d = root / seg
        d.mkdir(parents=True, exist_ok=True)
        (d / f"run{run}.json").write_text(json.dumps(_cas(seg, run)))
        budget.charge(1)
        return record.RunOutcome(seg, run, "RECORDED", calls=1)
    return record_run, seen


def _run(rp, tmp_path, **kw):
    from evals.harness import record
    budget = record.Budget(max_calls=rp.CONFIRMED_CAP)
    rr, seen = _recorder(tmp_path / "v5", budget, **kw)
    st = rp.execute(budget=budget, root=tmp_path / "v5",
                    segments={s: "t" for s, _, _ in rp.ARMS}, record_run=rr,
                    ledger_path=tmp_path / "_spend.json", dry_run=True)
    ledger = json.loads((tmp_path / "_spend.json").read_text())["attempts"]["attempt1"]
    return st, seen, budget, ledger


def test_a_400_on_a_non_control_segment_isolates_it_and_the_probe_continues(rp, tmp_path):
    st, seen, budget, ledger = _run(rp, tmp_path, error_at=("C14-095", 2), code=400)
    assert st["halted"] is None and st["exit"] == "complete"
    assert "C14-095" in st["unobtainable"] and st["unobtainable"]["C14-095"].startswith("HTTP 400 run2")
    assert ("C14-095", 3) not in seen, "an isolated segment's remaining runs must not be attempted"
    assert [s for s, _ in seen].count("C04-017") == 3, "later segments must still run"
    # 3 + 2 (one of them the charged 400) + 3 + 3 + 3
    assert budget.used == 14 and ledger["calls"] == 14
    assert ledger["unobtainable"]["C14-095"].startswith("HTTP 400")


def test_a_400_on_the_negative_control_leaves_it_incomplete_and_halts(rp, tmp_path):
    st, seen, budget, ledger = _run(rp, tmp_path, error_at=("C03-192", 2), code=400)
    assert st["halted"] and "negative control did not HOLD" in st["halted"]
    assert "CONTROL INCOMPLETE" in st["halted"]
    assert {s for s, _ in seen} == {"C03-192"} and budget.used == 2
    assert ledger["halted"] == st["halted"]


@pytest.mark.parametrize("code", [401, 402, 403, 500, 502, 503])
def test_any_other_status_error_halts_immediately_and_charges_the_call(rp, tmp_path, code):
    st, seen, budget, ledger = _run(rp, tmp_path, error_at=("C14-095", 1), code=code)
    assert st["halted"] == f"HTTP {code} on C14-095 run1 (M1: non-400 status error halts)"
    assert st["unobtainable"] == {}, "a non-400 must HALT, not isolate"
    assert seen[-1] == ("C14-095", 1), "no further call after the halt"
    assert budget.used == 4 and ledger["calls"] == 4      # 3 control + the errored call
    assert ledger["halted"] == st["halted"] and ledger["exit"] == "halted"
    assert sorted(p.name for p in (tmp_path / "v5").iterdir()) == ["C03-192"], \
        "recorded cassettes persist and nothing past the halt is written"


def test_a_429_that_survives_the_harness_retries_halts(rp, tmp_path):
    st, seen, budget, ledger = _run(rp, tmp_path, failed_at=("C17-006", 1))
    assert st["halted"].startswith("HTTP 429 survived the harness's retries on C17-006 run1")
    assert st["unobtainable"] == {}
    assert seen[-1] == ("C17-006", 1)
    assert budget.used == 3 + 3 + 3 + 3 and ledger["calls"] == 12
    assert ledger["exit"] == "halted"


def test_call_cap_refuses_the_request_that_would_exceed_the_cap(rp):
    cap = rp.CallCap(45, start=44)
    factory = cap.wrap(lambda: httpx.MockTransport(lambda r: httpx.Response(429)))
    with httpx.Client(transport=factory()) as c:
        assert c.post("https://example.invalid/x").status_code == 429   # request 45: allowed
        with pytest.raises(rp.CapExceeded):
            c.post("https://example.invalid/x")                           # request 46: refused
    assert cap.sent == 45


def test_in_run_429_retries_cannot_carry_spend_past_45(rp, tmp_path, monkeypatch):
    """The harness's own retry loop, driven for real: a 429 on the LAST run's
    first attempt must not let attempts 2-3 send calls 46+. Budget exhaustion is
    only checked at run start, so without the per-request guard this overshoots."""
    from evals.harness import ratelimit, record
    monkeypatch.setenv("GROQ_API_KEY", "test-placeholder-not-a-key")
    budget = record.Budget(max_calls=45)
    budget.used = 44
    cap = rp.CallCap(45, start=budget.used)
    window = ratelimit.TokenWindow()
    monkeypatch.setattr(window, "sleep", lambda s: None)
    factory = cap.wrap(lambda: httpx.MockTransport(
        lambda r: httpx.Response(429, json={"error": "rate"}, headers={"retry-after": "0"})))

    def invoke(segment_id, chat_model):
        chat_model(system="s", user="u", model_id="m", temperature=0.0)

    session = record.RecordingSession(budget=budget, window=window, invoke=invoke,
                                      transport_factory=factory, model_id="m",
                                      prompt_version="v5", guideline_version="v0.68",
                                      root=tmp_path)
    with pytest.raises(rp.CapExceeded):
        session.record_run("C04-017", "t", 3)
    assert budget.used == 45 and cap.sent == 45


def test_a_cap_exceeded_mid_run_still_persists_the_ledger(rp, tmp_path):
    from evals.harness import record
    budget = record.Budget(max_calls=rp.CONFIRMED_CAP)

    def record_run(seg, text, run):
        budget.charge(1)
        raise rp.CapExceeded("planted")
    with pytest.raises(rp.CapExceeded):
        rp.execute(budget=budget, root=tmp_path / "v5", segments={s: "t" for s, _, _ in rp.ARMS},
                   record_run=record_run, ledger_path=tmp_path / "_spend.json", dry_run=True)
    led = json.loads((tmp_path / "_spend.json").read_text())["attempts"]["attempt1"]
    assert led["exit"].startswith("exception: CapExceeded") and led["calls"] == 1
