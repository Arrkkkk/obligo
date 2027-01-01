"""O3b (2027-01-01): run()/run_published()/replay_segment() thread
unmapped_temporal_policy, default legacy, and reject unknown values. No DB:
every collaborator is replaced in memory; no gold item or cassette is read."""

from __future__ import annotations

import contextlib
from types import SimpleNamespace

import pytest

from evals.harness import run_scoring as rs


class _Stop(Exception):
    pass


@pytest.mark.parametrize("bad", ["", "FLAG", "drop", None])
def test_run_rejects_unknown_policy(bad):
    with pytest.raises(ValueError):
        rs.run(model_id="m", unmapped_temporal_policy=bad)


@pytest.mark.parametrize("bad", ["", "FLAG", "drop", None])
def test_run_published_rejects_unknown_policy(bad):
    with pytest.raises(ValueError):
        rs.run_published(model_id="m", unmapped_temporal_policy=bad)


@pytest.mark.parametrize("policy", [None, "quarantine", "flag"])
def test_run_published_threads_policy_default_legacy(monkeypatch, policy):
    seen = {}

    def fake_run(**kw):
        seen.update(kw)
        return "rep", "cond", {}

    monkeypatch.setattr(rs, "run", fake_run)
    kw = {} if policy is None else {"unmapped_temporal_policy": policy}
    rs.run_published(model_id="m", **kw)
    assert seen["unmapped_temporal_policy"] == (policy or "quarantine")
    assert seen["exclude_batches"] == rs.PUBLISHED_EXCLUDE


@pytest.mark.parametrize("policy", [None, "quarantine", "flag"])
def test_run_threads_policy_to_replay_segment(monkeypatch, policy):
    from evals.harness import selfcheck
    seen = {}
    item = {"item_id": "X-01", "segment_id": "S1", "doc_id": "D1",
            "guideline_version": "v0"}
    monkeypatch.setattr(rs, "load_gold_items", lambda *a, **k: [item])
    monkeypatch.setattr(rs, "registry_backed_items", lambda items: (list(items), {}))
    monkeypatch.setattr(rs, "segments_from_items", lambda items: {"S1": ("D1", "text")})
    monkeypatch.setattr(rs, "load_not_annotatable", lambda *a, **k: {})
    monkeypatch.setattr(selfcheck, "run", lambda *a, **k: [])

    @contextlib.contextmanager
    def fake_fixtures(per_doc):
        yield {"D1": SimpleNamespace(segment_uuids={"S1": "u"}, org_id="o")}

    monkeypatch.setattr(rs.fixtures_mod, "document_fixtures", fake_fixtures)
    monkeypatch.setattr(rs, "runs_for_item",
                        lambda *a, **k: rs.ItemRunAvailability(runs=(1,), skipped={}))
    monkeypatch.setattr(rs.registry_mod, "load", lambda doc: None)

    def fake_replay(*a, **kw):
        seen.update(kw)
        raise _Stop

    monkeypatch.setattr(rs, "replay_segment", fake_replay)
    kw = {} if policy is None else {"unmapped_temporal_policy": policy}
    with pytest.raises(_Stop):
        rs.run(model_id="m", verbose=False, **kw)
    assert seen["unmapped_temporal_policy"] == (policy or "quarantine")


@pytest.mark.parametrize("policy", [None, "flag"])
def test_replay_segment_threads_policy_to_run_pipeline(monkeypatch, policy):
    from obligo_brain.graphs import pipeline as pipeline_module
    seen = {}
    monkeypatch.setattr(rs.cassette_mod, "load", lambda *a, **k: object())
    monkeypatch.setattr(rs.cassette_mod, "StrictPlayer",
                        lambda c: SimpleNamespace(assert_fully_consumed=lambda: None))
    monkeypatch.setattr(rs.cassette_mod, "chat_model_for", lambda p: None)

    def fake_pipeline(seg, org, **kw):
        seen.update(kw)
        return SimpleNamespace(typechecked=[], rejected=[], quarantined=[])

    monkeypatch.setattr(pipeline_module, "run_pipeline", fake_pipeline)
    kw = {} if policy is None else {"unmapped_temporal_policy": policy}
    rs.replay_segment("S1", "text", 1, segment_uuid="00000000-0000-0000-0000-000000000009",
                      org_id="00000000-0000-0000-0000-000000000009", **kw)
    assert seen["unmapped_temporal_policy"] == (policy or "quarantine")
