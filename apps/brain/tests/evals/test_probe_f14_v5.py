"""The F14 `v5` probe (§10.1 F14, ruled B 2026-12-07; PREREGISTRATION.md).

What could go wrong silently here, each pinned by a planted known answer
(Standing Principle 7) rather than assumed away:

1. **The reviewed wording drifts.** `v5.yaml`'s sha256 is pinned, it must not
   live in `prompts/extraction/`, and the registry must still read `v3`.
2. **`v5` differs from `v4` by more than F14.** `user_template` (which carries
   v4's leaked changelog, R1/F42) and `model_constraints` must equal `v4`'s.
3. **The F14 predicate is wrong in either direction.** ACHIEVED, NOT ACHIEVED
   and INDETERMINATE are each planted on synthetic `C14-095` cassettes built
   from the gold segment, never from model output.
4. **The negative control fails to halt.** A planted empty obligor at
   `C03-192` must stop the run before any other arm is attempted.
5. **The cap, the ledger, the TPM gate and the live gate fail open.**
6. **The temporal arms drift from the committed predicate.** They must be
   `temporal_v4`'s own functions, by identity.

None needs `.corpus/`, a database or a network, so all run in CI.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import pathlib

import httpx
import pytest
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[4]
PROBE = ROOT / "apps/brain/evals/probes/f14_v5"
PROMPTS = ROOT / "apps/brain/src/obligo_brain/prompts"
GOLD = ROOT / "apps/brain/evals/cassettes/gold"
REVIEWED_SHA = "cf3589ae20b73d82be53681e756154bd37519ccb11a39623cc363076a6c8fa72"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(f"f14v5_{name}", PROBE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def sp():
    return _load("score_probe")


@pytest.fixture(scope="module")
def rp():
    return _load("run_probe")


def _cas(obligations, *, seg="C14-095", run=1, extra_responses=0, sha="x",
         prompt_version="v5", rid="real"):
    msg = {"index": 0, "message": {"role": "assistant",
                                   "content": json.dumps({"obligations": obligations})}}
    resp = {"status_code": 200, "json": {"id": rid, "choices": [msg]}}
    return {"segment_id": seg, "run": run, "model_id": "openai/gpt-oss-120b",
            "prompt_version": prompt_version, "segment_sha256": sha,
            "guideline_version": "v0.68",
            "responses": [resp] + [resp] * extra_responses}


def _c14_item(sp):
    return next(i for i in sp.gold_items("C14-095") if i["item_id"] == "C14-09")


def _cand(span, obligor="", obligee=""):
    return {"span_text": span, "modality": "MUST", "obligor_alias": obligor,
            "obligee_alias": obligee, "action": "PROVIDE", "object_class": "x",
            "object_raw_text": "", "temporal_raw": None, "condition_raws": [],
            "confidence": 0.9}


# --- (1)/(2) the wording ----------------------------------------------------------

def test_v5_is_the_reviewed_wording_and_is_not_activated():
    assert hashlib.sha256((PROBE / "v5.yaml").read_bytes()).hexdigest() == REVIEWED_SHA
    assert not (PROMPTS / "extraction/v5.yaml").exists(), "v5 must not be placed in prompts/"
    reg = yaml.safe_load((PROMPTS / "registry.yaml").read_text())
    assert reg["extraction"]["environments"]["default"] == "v3"


def test_v5_differs_from_v4_only_in_system_text():
    v4 = yaml.safe_load((PROMPTS / "extraction/v4.yaml").read_text())
    v5 = yaml.safe_load((PROBE / "v5.yaml").read_text())
    assert v5["version"] == "v5"
    assert v5["model_constraints"] == v4["model_constraints"]
    # R1: the leaked changelog text is RETAINED, so v4 -> v5 is F14 alone.
    assert v5["user_template"] == v4["user_template"]
    assert "NOT activated in registry.yaml." in v5["user_template"]
    assert v5["system"] != v4["system"]
    assert '"obligor_alias": "",' in v5["system"] and '"obligor_alias": ""' not in v4["system"]


def test_run_probe_refuses_a_tampered_v5(rp, tmp_path):
    bad = tmp_path / "v5.yaml"
    bad.write_bytes((PROBE / "v5.yaml").read_bytes() + b"\n# tampered\n")
    with pytest.raises(SystemExit, match="not the reviewed wording"):
        rp.check_fingerprint(bad)
    assert rp.check_fingerprint() == REVIEWED_SHA


# --- (3) F14 predicate, planted ------------------------------------------------------

def test_f14_achieved_on_planted_both_empty(sp):
    it = _c14_item(sp)
    span = (it["span_char_start"], it["span_char_end"])
    cas = _cas([_cand(it["span_text"])])
    assert sp.f14_bucket(cas, it["segment_text"], span)[0] == "BOTH_EMPTY"
    assert sp.f14_verdict(["BOTH_EMPTY"] * 3)[0] == "ACHIEVED"
    assert sp.f14_verdict(["BOTH_EMPTY", "BOTH_EMPTY", "NOT_EXTRACTED"])[0] == "ACHIEVED"


def test_f14_not_achieved_on_planted_populated_slot(sp):
    it = _c14_item(sp)
    span = (it["span_char_start"], it["span_char_end"])
    word = it["span_text"].split()[0]
    for ob, oe, want in ((word, "", "OBLIGOR_ONLY_POPULATED"),
                         ("", word, "OBLIGEE_ONLY_POPULATED"),
                         (word, word, "BOTH_POPULATED")):
        assert sp.f14_bucket(_cas([_cand(it["span_text"], ob, oe)]), it["segment_text"], span)[0] == want
    # RED: a populated slot on every run must never read ACHIEVED.
    assert sp.f14_verdict(["OBLIGOR_ONLY_POPULATED"] * 3)[0] == "NOT ACHIEVED"
    assert sp.f14_verdict(["BOTH_EMPTY", "BOTH_POPULATED", "OBLIGEE_ONLY_POPULATED"])[0] == "NOT ACHIEVED"


def test_f14_indeterminate_when_the_slots_are_never_reached(sp):
    it = _c14_item(sp)
    span = (it["span_char_start"], it["span_char_end"])
    seg = it["segment_text"]
    assert sp.f14_bucket(_cas([]), seg, span)[0] == "NOT_EXTRACTED"
    assert sp.f14_bucket(_cas([_cand("words that are not in the segment at all qq")]), seg, span)[0] == "SPAN_NOT_FOUND"
    assert sp.f14_verdict(["NOT_EXTRACTED", "NOT_EXTRACTED", "BOTH_EMPTY"])[0] == "INDETERMINATE"
    assert sp.f14_verdict(["SPAN_NOT_FOUND", "NOT_EXTRACTED", "BOTH_EMPTY"])[0] == "INDETERMINATE"
    # a 1/1/1 tie containing BOTH_EMPTY resolves AGAINST F14
    assert sp.f14_verdict(["BOTH_EMPTY", "NOT_EXTRACTED", "OTHER"])[0] == "INDETERMINATE"


def test_f14_alignment_ignores_a_candidate_on_another_clause(sp):
    it = _c14_item(sp)
    span = (it["span_char_start"], it["span_char_end"])
    other = next(i for i in sp.gold_items("C14-095") if i["item_id"] != "C14-09")
    cas = _cas([_cand(other["span_text"])])     # both-empty, but on the WRONG clause
    assert sp.f14_bucket(cas, it["segment_text"], span)[0] == "NOT_EXTRACTED"


# --- (4) negative control ---------------------------------------------------------------

def test_negative_control_known_answer_on_committed_v3_cassettes(sp):
    cas = [json.loads((GOLD / "C03-192" / f"run{r}.json").read_text()) for r in (1, 2, 3)]
    assert sp.negative_control(cas) == ("CONTROL HOLDS", "9/9 candidates populated over 3 runs")


def test_negative_control_fails_on_one_planted_empty_obligor(sp):
    good = [_cas([_cand("a", "Vendor")], seg="C03-192", run=r) for r in (1, 2, 3)]
    assert sp.negative_control(good)[0] == "CONTROL HOLDS"
    bad = good[:2] + [_cas([_cand("a", "Vendor"), _cand("b", "")], seg="C03-192", run=3)]
    assert sp.negative_control(bad)[0] == "CONTROL FAILS"
    assert sp.negative_control(good[:2])[0] == "CONTROL INCOMPLETE"
    assert sp.negative_control(good[:2] + [_cas([], seg="C03-192", run=3)])[0] == "CONTROL INCOMPLETE"


def test_staleness_is_checked_per_item(sp):
    items = sp.gold_items("C03-192")
    cas = json.loads((GOLD / "C03-192/run1.json").read_text())
    assert sp.staleness(cas, items, prompt_version="v3") == []
    assert any("prompt_version" in p for p in sp.staleness(cas, items))
    forged = dict(cas, segment_sha256="0" * 64)
    assert len([p for p in sp.staleness(forged, items, prompt_version="v3")
                if "segment_sha256" in p]) == len(items) == 3


# --- (4)/(5) the executor ------------------------------------------------------------------

def _fake_recorder(rp, root, budget, *, calls=1, obligor="Vendor", fail_at=None):
    from evals.harness import record
    seen = []

    def record_run(seg, text, run):
        if budget.exhausted:
            raise record.BudgetExhausted(f"{budget.used}/{budget.max_calls}")
        seen.append((seg, run))
        if fail_at is not None and len(seen) == fail_at:
            budget.charge(1)
            raise RuntimeError("planted mid-run failure")
        d = root / seg
        d.mkdir(parents=True, exist_ok=True)
        (d / f"run{run}.json").write_text(json.dumps(
            _cas([_cand("x", obligor)], seg=seg, run=run, extra_responses=calls - 1)))
        budget.charge(calls)
        return record.RunOutcome(seg, run, "RECORDED", calls=calls)
    return record_run, seen


def _segments(rp):
    return {s: "text" for s, _, _ in rp.ARMS}


def test_order_is_controls_first_and_a_full_mock_completes(rp, tmp_path):
    from evals.harness import record
    budget = record.Budget(max_calls=rp.CONFIRMED_CAP)
    rr, seen = _fake_recorder(rp, tmp_path / "v5", budget, calls=1)
    st = rp.execute(budget=budget, root=tmp_path / "v5", segments=_segments(rp),
                    record_run=rr, ledger_path=tmp_path / "_spend.json", dry_run=True)
    assert [s for s, _, _ in rp.ARMS] == ["C03-192", "C14-095", "C11-094", "C17-006", "C04-017"]
    assert seen == [(s, r) for s, _, _ in rp.ARMS for r in (1, 2, 3)]
    assert st["exit"] == "complete" and st["halted"] is None and budget.used == 15


def test_failed_negative_control_halts_before_any_other_arm(rp, tmp_path):
    from evals.harness import record
    budget = record.Budget(max_calls=rp.CONFIRMED_CAP)
    rr, seen = _fake_recorder(rp, tmp_path / "v5", budget, obligor="")
    st = rp.execute(budget=budget, root=tmp_path / "v5", segments=_segments(rp),
                    record_run=rr, ledger_path=tmp_path / "_spend.json", dry_run=True)
    assert st["halted"] and "negative control did not HOLD" in st["halted"]
    assert {s for s, _ in seen} == {"C03-192"}
    assert sorted(p.name for p in (tmp_path / "v5").iterdir()) == ["C03-192"]


def test_cap_45_is_exactly_the_ceiling_and_binds_past_it(rp, tmp_path):
    from evals.harness import record
    assert rp.CONFIRMED_CAP == 45 == len(rp.ARMS) * rp.RUNS * 3
    budget = record.Budget(max_calls=rp.CONFIRMED_CAP)
    rr, _ = _fake_recorder(rp, tmp_path / "a", budget, calls=3)
    st = rp.execute(budget=budget, root=tmp_path / "a", segments=_segments(rp),
                    record_run=rr, ledger_path=tmp_path / "a.json", dry_run=True)
    assert st["exit"] == "complete" and budget.used == 45
    # RED: an invocation costing MORE than the structural 3 must hit the cap.
    budget = record.Budget(max_calls=rp.CONFIRMED_CAP)
    rr, seen = _fake_recorder(rp, tmp_path / "b", budget, calls=4)
    st = rp.execute(budget=budget, root=tmp_path / "b", segments=_segments(rp),
                    record_run=rr, ledger_path=tmp_path / "b.json", dry_run=True)
    assert st["halted"] and st["halted"].startswith("cap:")
    assert len(seen) == 12 and budget.used == 48


def test_ledger_is_persisted_on_a_forced_mid_run_exception(rp, tmp_path):
    from evals.harness import record
    ledger = tmp_path / "_spend.json"
    budget = record.Budget(max_calls=rp.CONFIRMED_CAP)
    rr, _ = _fake_recorder(rp, tmp_path / "v5", budget, fail_at=2)
    with pytest.raises(RuntimeError, match="planted"):
        rp.execute(budget=budget, root=tmp_path / "v5", segments=_segments(rp),
                   record_run=rr, ledger_path=ledger, dry_run=True)
    d = json.loads(ledger.read_text())
    assert d["attempts"]["attempt1"]["exit"].startswith("exception: RuntimeError")
    assert d["attempts"]["attempt1"]["calls"] == 2
    # a second attempt MERGES under a NEW key (the batch0506 reused-key defect)
    budget2 = record.Budget(max_calls=rp.CONFIRMED_CAP)
    rr2, _ = _fake_recorder(rp, tmp_path / "v5b", budget2)
    rp.execute(budget=budget2, root=tmp_path / "v5b", segments=_segments(rp),
               record_run=rr2, ledger_path=ledger, dry_run=True)
    assert set(json.loads(ledger.read_text())["attempts"]) == {"attempt1", "attempt2"}


def test_tpm_gate_keys_on_observations_and_still_writes_the_ledger(rp, tmp_path):
    from evals.harness import record

    class Window:
        ceiling, ceiling_observations = 8000, []
    budget = record.Budget(max_calls=rp.CONFIRMED_CAP)
    rr, seen = _fake_recorder(rp, tmp_path / "v5", budget)
    with pytest.raises(SystemExit, match="UNMEASURED"):
        rp.execute(budget=budget, root=tmp_path / "v5", segments=_segments(rp),
                   record_run=rr, ledger_path=tmp_path / "_spend.json", dry_run=True,
                   tpm_gate=lambda: rp.T4.assert_tpm_or_halt(Window()))
    assert len(seen) == 1, "the gate must fire after ONE recorded invocation"
    assert json.loads((tmp_path / "_spend.json").read_text())["attempts"]["attempt1"]["exit"].startswith("exception: SystemExit")


# --- (5) the live gate --------------------------------------------------------------------------

def test_mock_is_the_default_and_live_needs_both_flags(rp, monkeypatch):
    def boom(*a, **k):
        raise AssertionError("refusal must happen before the pool or the network")
    monkeypatch.setattr(rp.T4, "pool_segments", boom)
    monkeypatch.setattr(rp.T4, "catalogue_check", boom)
    assert rp.parse_mode([]).live is False
    for argv in (["--live"], ["--live", "--confirm-cap", "44"],
                 ["--live", "--confirm-cap", "46"], ["--live", "--confirm-cap", "45", "--root", "x"]):
        with pytest.raises(rp.LiveRefused):
            rp.main(argv)
    assert rp.parse_mode(["--confirm-cap", "45"]).live is False
    assert rp.parse_mode(["--live", "--confirm-cap", "45"]).live is True
    with pytest.raises(SystemExit, match="NEVER write under the live root"):
        rp.parse_mode(["--root", str(rp.HERE)])


def test_mock_cassettes_are_rejected_by_the_live_path_guard(rp, tmp_path):
    (tmp_path / "C03-192").mkdir()
    real = tmp_path / "C03-192" / "run1.json"
    real.write_text(json.dumps(_cas([], seg="C03-192")))
    rp.refuse_mocks(tmp_path)                       # a real cassette passes
    (tmp_path / "C03-192" / "run2.json").write_text(json.dumps(_cas([], seg="C03-192", rid="dry")))
    with pytest.raises(SystemExit, match="REFUSING TO START"):
        rp.refuse_mocks(tmp_path)


def test_mock_transport_is_structurally_marked_and_populated(rp):
    t = rp.mock_transport_factory()
    with httpx.Client(transport=t) as c:
        r = c.post("https://example.invalid/x")
    assert r.json()["id"] == "dry" and r.headers["x-ratelimit-limit-tokens"] == "8000"
    obl = json.loads(r.json()["choices"][0]["message"]["content"])["obligations"][0]
    assert obl["obligor_alias"], "a mock with an empty obligor would halt every dry run"


def test_socket_audit_blocks_a_provider_host(rp, monkeypatch):
    import socket
    # The audit wraps a STUB, so even a broken guard cannot reach a resolver.
    # (Red-validating the first version, which wrapped the real getaddrinfo,
    # let one DNS lookup of the provider host out -- no connection, no HTTP.)
    def stub(host, *a, **k):
        return []
    monkeypatch.setattr(socket, "getaddrinfo", stub)
    with rp.SocketAudit() as a:
        with pytest.raises(RuntimeError, match="BLOCKED"):
            socket.getaddrinfo("api.groq.com", 443)
    assert a.lookups == ["api.groq.com"]


# --- (6) the temporal arms ---------------------------------------------------------------------

def test_temporal_arms_use_the_committed_temporal_v4_predicate(sp):
    t4 = sp.T4
    assert t4.__file__.endswith("temporal_v4/score_probe.py")
    for name in ("classify", "modal", "iou", "score_arm", "score_control", "control_verdict"):
        assert getattr(sp, name) is getattr(t4, name), name
    assert sp.ORDER is t4.ORDER
    assert sp.hazard_verdict(["QUARANTINED_SAME", "QUARANTINED_SAME"]) == "REFUTED"
    assert sp.hazard_verdict(["QUARANTINED_SAME", "DROPPED_AND_COMPILED"]) == "CONFIRMED"
    assert sp.hazard_verdict(["QUARANTINED_SAME", "ABSORBED"]) == "INDETERMINATE"
    assert sp.hazard_verdict(["QUARANTINED_SAME", "NO RUNS"]).startswith("NOT YET MEASURED")


def test_temporal_v4_files_are_untouched():
    import subprocess
    out = subprocess.run(["git", "diff", "--quiet", "HEAD", "--",
                          "apps/brain/evals/probes/temporal_v4",
                          "apps/brain/evals/probes/conditions_v4"], cwd=ROOT)
    assert out.returncode == 0
