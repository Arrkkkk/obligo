"""2027-01-01: the scorer's policy-marker guard. A cassette root carrying
`_policy_marker.json` must be replayed under exactly that policy; a root
without one behaves as before. No DB: mismatches raise before any fixture."""
from __future__ import annotations

import json

import pytest

from evals.harness import cassette as cassette_mod
from evals.harness import run_scoring as rs


def _root(tmp_path, payload):
    root = tmp_path / "root"
    root.mkdir()
    if payload is not None:
        (root / rs.POLICY_MARKER_NAME).write_text(json.dumps(payload))
    return root


def test_absent_marker_is_legacy_behaviour(tmp_path):
    root = _root(tmp_path, None)
    assert rs.read_policy_marker(root) is None
    for p in ("quarantine", "flag"):
        rs.check_policy_marker(root, p)


def test_gold_root_has_no_marker():
    assert not (cassette_mod.CASSETTE_DIR / rs.POLICY_MARKER_NAME).exists()
    assert rs.read_policy_marker(None) is None


@pytest.mark.parametrize("policy", ["quarantine", "flag"])
def test_matching_marker_passes(tmp_path, policy):
    root = _root(tmp_path, {"pass": "x", "unmapped_temporal_policy": policy})
    rs.check_policy_marker(root, policy)


@pytest.mark.parametrize("marker,asked", [("flag", "quarantine"), ("quarantine", "flag")])
def test_mismatch_raises(tmp_path, marker, asked):
    root = _root(tmp_path, {"unmapped_temporal_policy": marker})
    with pytest.raises(ValueError, match="refusing to replay"):
        rs.check_policy_marker(root, asked)


@pytest.mark.parametrize("payload", [{"pass": "x"}, ["flag"], {"unmapped_temporal_policy": "drop"}])
def test_malformed_marker_raises(tmp_path, payload):
    root = _root(tmp_path, payload)
    with pytest.raises(ValueError):
        rs.check_policy_marker(root, "flag")


def test_run_checks_marker_before_any_fixture(tmp_path, monkeypatch):
    root = _root(tmp_path, {"unmapped_temporal_policy": "flag"})

    def boom(*a, **k):
        raise AssertionError("items loaded before the marker check")

    monkeypatch.setattr(rs, "load_gold_items", boom)
    with pytest.raises(ValueError, match="refusing to replay"):
        rs.run(model_id="m", cassette_root=root)            # default policy is legacy
    with pytest.raises(ValueError, match="refusing to replay"):
        rs.run(model_id="m", cassette_root=root, unmapped_temporal_policy="quarantine")


def test_replay_segment_checks_marker(tmp_path, monkeypatch):
    root = _root(tmp_path, {"unmapped_temporal_policy": "flag"})
    monkeypatch.setattr(cassette_mod, "load", lambda *a, **k: pytest.fail("cassette loaded"))
    with pytest.raises(ValueError, match="refusing to replay"):
        rs.replay_segment("S1", "t", 1, segment_uuid="u", org_id="o", root=root)


def test_cassette_loader_ignores_the_marker(tmp_path):
    root = _root(tmp_path, {"unmapped_temporal_policy": "flag"})
    assert cassette_mod.path_for("S1", 1, root=root) == root / "S1" / "run1.json"
    with pytest.raises(cassette_mod.CassetteMissing):
        cassette_mod.load("S1", 1, root=root)
