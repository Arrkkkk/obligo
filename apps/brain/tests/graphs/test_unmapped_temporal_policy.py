"""O3b (2027-01-01): the opt-in unmapped_temporal_policy.

"quarantine" is the legacy behaviour and the default everywhere; "flag"
compiles an unmappable temporal as temporal=None and carries the verbatim
phrase in ast.Obligation.unmapped_temporal_raw. No DB, no network.
"""

from __future__ import annotations

import contextlib
import inspect
import json
from types import SimpleNamespace

import pytest

from obligo_brain.compiler import ast
from obligo_brain.compiler.ir_compile import (
    CompileFailure,
    CompileFailureReason,
    compile_candidate,
    compile_candidates,
)
from obligo_brain.graphs import pipeline as pipeline_module
from obligo_brain.graphs import repair as repair_module
from obligo_brain.graphs.repair import RepairLoopResult, RepairResult, repair_candidates
from obligo_brain.graphs.state import GroundedCandidate, GroundingTier, LLMCandidate, SegmentRecord
from obligo_brain.models.providers.base import ChatCompletion
from obligo_brain.prompts import registry as prompt_registry

_SEGMENT_ID = "00000000-0000-0000-0000-000000000001"
_SPAN = "Vendor shall report to the Customer every 30 days during the Term."
_OVER = "every 30 days during the Term"
_SEGMENT = SegmentRecord(id=_SEGMENT_ID, text=f"1.1 {_SPAN} 1.2 Something else.")

# The phrasings test_ir_compile.py pins as UNMAPPABLE_TEMPORAL.
_FORMER_FAILING = [
    "promptly",
    "no later than 5 business days after the date of discovery",
    "not later than 30 days following the Effective Date",
    "on or before December 31, 2026",
    "prior to the Closing Date",
    "within thirty (30) days of receipt",
    "annually",
    "within 5 calendar days of",
    "during the Term",
]

_MAPPED = [
    "within 5 business days of discovering a Security Incident",
    "by 2027-01-01",
    "every 30 days",
    "during 2026-01-01 .. 2026-12-31",
    "after receipt of the returned Product",
]


def _candidate(*, temporal_raw=None, action="REPORT", span_text=_SPAN) -> GroundedCandidate:
    start = _SEGMENT.text.index(span_text)
    return GroundedCandidate(
        llm_candidate=LLMCandidate(
            span_text=span_text, modality="MUST", obligor_alias="Vendor",
            obligee_alias="Customer", action=action, object_class="status",
            object_raw_text="the Customer", temporal_raw=temporal_raw,
            condition_raws=[], confidence=0.9,
        ),
        source=ast.SourceRef(segment_id=_SEGMENT_ID, char_start=start,
                             char_end=start + len(span_text)),
        grounding_tier=GroundingTier.EXACT,
    )


# --- compile_candidate ------------------------------------------------------


@pytest.mark.parametrize("phrase", _FORMER_FAILING)
def test_default_policy_still_fails_former_phrasings(phrase):
    result = compile_candidate(_candidate(temporal_raw=phrase))
    assert isinstance(result, CompileFailure)
    assert result.reason is CompileFailureReason.UNMAPPABLE_TEMPORAL
    explicit = compile_candidate(_candidate(temporal_raw=phrase),
                                 unmapped_temporal_policy="quarantine")
    assert explicit == result


@pytest.mark.parametrize("phrase", _FORMER_FAILING)
def test_flag_sets_field_equal_to_temporal_raw_exactly(phrase):
    result = compile_candidate(_candidate(temporal_raw=phrase), unmapped_temporal_policy="flag")
    assert isinstance(result, ast.Obligation)
    assert result.temporal is None
    assert result.unmapped_temporal_raw == phrase
    assert result.to_dict()["unmapped_temporal_raw"] == phrase


def test_flag_keeps_untrimmed_temporal_raw_verbatim():
    phrase = "  promptly  "
    result = compile_candidate(_candidate(temporal_raw=phrase), unmapped_temporal_policy="flag")
    assert isinstance(result, ast.Obligation)
    assert result.unmapped_temporal_raw == phrase


@pytest.mark.parametrize("policy", ["quarantine", "flag"])
@pytest.mark.parametrize("phrase", _MAPPED)
def test_mapped_temporals_leave_field_none(phrase, policy):
    result = compile_candidate(_candidate(temporal_raw=phrase), unmapped_temporal_policy=policy)
    assert isinstance(result, ast.Obligation)
    assert result.temporal is not None
    assert result.unmapped_temporal_raw is None
    assert "unmapped_temporal_raw" not in result.to_dict()


def test_no_temporal_leaves_field_none_under_flag():
    result = compile_candidate(_candidate(), unmapped_temporal_policy="flag")
    assert isinstance(result, ast.Obligation)
    assert result.temporal is None and result.unmapped_temporal_raw is None


def test_parse_error_precedence_under_flag():
    cand = _candidate(temporal_raw="promptly", action="TELEPORT")
    legacy = compile_candidate(cand)
    assert isinstance(legacy, CompileFailure)
    assert legacy.reason is CompileFailureReason.UNMAPPABLE_TEMPORAL
    flagged = compile_candidate(cand, unmapped_temporal_policy="flag")
    assert isinstance(flagged, CompileFailure)
    assert flagged.reason is CompileFailureReason.PARSE_ERROR


@pytest.mark.parametrize("bad", ["", "FLAG", "drop", None])
def test_compile_candidate_rejects_unknown_policy(bad):
    with pytest.raises(ValueError):
        compile_candidate(_candidate(), unmapped_temporal_policy=bad)


def test_compile_candidates_forwards_policy():
    compiled, failed = compile_candidates([_candidate(temporal_raw="promptly")],
                                          unmapped_temporal_policy="flag")
    assert failed == [] and compiled[0].unmapped_temporal_raw == "promptly"
    compiled, failed = compile_candidates([_candidate(temporal_raw="promptly")])
    assert compiled == [] and failed[0].reason is CompileFailureReason.UNMAPPABLE_TEMPORAL


# --- repair recompile -------------------------------------------------------


class _Fake:
    def __init__(self, responses):
        self._r = list(responses)

    def __call__(self, *, system, user, model_id, temperature=0.0):
        return ChatCompletion(content=self._r.pop(0) if self._r else '{"repairs": []}',
                              model_id=model_id, input_tokens=1, output_tokens=1,
                              latency_ms=1.0)


def test_repair_recompile_under_flag_carries_the_field():
    failure = compile_candidate(_candidate(temporal_raw=_OVER, action="TELEPORT"),
                                unmapped_temporal_policy="flag")
    assert isinstance(failure, CompileFailure)
    assert failure.reason is CompileFailureReason.PARSE_ERROR
    result = repair_candidates(
        _SEGMENT, [failure],
        chat_model=_Fake([json.dumps({"repairs": [{"index": 0, "action": "REPORT"}]})]),
        prompt=prompt_registry.load("repair"), model_id="fake-model",
        unmapped_temporal_policy="flag",
    )
    assert result.quarantined == []
    assert len(result.compiled) == 1
    assert result.compiled[0].temporal is None
    assert result.compiled[0].unmapped_temporal_raw == _OVER


def test_repair_recompile_default_is_legacy():
    # Same repaired action, default policy: the recompile still hits the
    # unmappable temporal and does not compile.
    failure = compile_candidate(_candidate(temporal_raw=_OVER, action="TELEPORT"),
                                unmapped_temporal_policy="flag")
    result = repair_candidates(
        _SEGMENT, [failure],
        chat_model=_Fake([json.dumps({"repairs": [{"index": 0, "action": "REPORT"}]})]),
        prompt=prompt_registry.load("repair"), model_id="fake-model",
        max_repairs=1,
    )
    assert result.compiled == []
    assert result.quarantined[0].failure_reason == CompileFailureReason.UNMAPPABLE_TEMPORAL.value


def test_run_repair_forwards_policy(monkeypatch):
    seen = {}

    def fake_rc(segment, failures, **kw):
        seen.update(kw)
        return RepairLoopResult()

    monkeypatch.setattr(repair_module, "repair_candidates", fake_rc)
    monkeypatch.setattr(repair_module, "tenant_scope", contextlib.nullcontext)
    failure = compile_candidate(_candidate(temporal_raw="promptly"))
    repair_module.run_repair(_SEGMENT, "org", [failure], chat_model=_Fake([]),
                             unmapped_temporal_policy="flag")
    assert seen["unmapped_temporal_policy"] == "flag"
    seen.clear()
    repair_module.run_repair(_SEGMENT, "org", [failure], chat_model=_Fake([]))
    assert seen["unmapped_temporal_policy"] == "quarantine"


# --- run_pipeline -----------------------------------------------------------


@pytest.mark.parametrize("policy", [None, "quarantine", "flag"])
def test_run_pipeline_forwards_policy_to_compile_and_repair(monkeypatch, policy):
    seen = {}
    monkeypatch.setattr(pipeline_module, "run_extraction", lambda *a, **k: SimpleNamespace(
        grounded=[], rejected=[], agent_run_id="r", segment=_SEGMENT))

    def fake_cc(grounded, **kw):
        seen["compile"] = kw["unmapped_temporal_policy"]
        return [], []

    def fake_rr(*a, **kw):
        seen["repair"] = kw["unmapped_temporal_policy"]
        return RepairResult(compiled=[], quarantined=[], agent_run_ids=[])

    monkeypatch.setattr(pipeline_module, "compile_candidates", fake_cc)
    monkeypatch.setattr(pipeline_module, "run_repair", fake_rr)
    kw = {} if policy is None else {"unmapped_temporal_policy": policy}
    pipeline_module.run_pipeline("seg", "org", chat_model=_Fake([]), **kw)
    expected = policy or "quarantine"
    assert seen == {"compile": expected, "repair": expected}


def test_defaults_are_legacy_on_every_threaded_signature():
    from evals.harness import run_scoring as rs
    for fn in (compile_candidate, compile_candidates, repair_candidates,
               repair_module.run_repair, pipeline_module.run_pipeline,
               rs.replay_segment, rs.run, rs.run_published):
        p = inspect.signature(fn).parameters["unmapped_temporal_policy"]
        assert p.kind is inspect.Parameter.KEYWORD_ONLY, fn.__name__
        assert p.default == "quarantine", fn.__name__
