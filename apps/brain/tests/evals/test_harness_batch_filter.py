"""2026-12-30 (B2): run_scoring's batch filter and the published scope.

Batch 8 is scored SEPARATELY from the published in-force set. These tests pin
the loader filter (`exclude_batches` / `only_batches`) and run_published()'s
fixed scope. No database, no model, no .env: every test reads committed JSON
or fails on an argument check before scoring starts.
"""
from __future__ import annotations

import glob
import json
from pathlib import Path

import pytest

from evals.harness import run_scoring as rs

BATCH8_IDS = {
    "C14-13", "C14-14", "C14-15", "C14-16", "C14-17", "C14-18",
    "C03-05", "C03-06", "C03-07", "C03-08",
}


def _ids(items):
    return {i["item_id"] for i in items}


def test_default_loads_every_batch():
    items = rs.load_gold_items()
    raw = [json.loads(Path(p).read_text())
           for p in sorted(glob.glob(str(rs.GOLDENS_DIR / "*/items/*.json")))]
    assert items == raw
    assert len(items) == 89
    assert len(rs.segments_from_items(items)) == 54


def test_exclude_batch08_drops_exactly_its_ten_ids():
    every = rs.load_gold_items()
    kept = rs.load_gold_items(exclude_batches={"batch08"})
    assert len(kept) == 79
    assert len(rs.segments_from_items(kept)) == 48
    assert _ids(every) - _ids(kept) == BATCH8_IDS


def test_only_batch08_loads_exactly_its_ten_ids():
    items = rs.load_gold_items(only_batches={"batch08"})
    assert _ids(items) == BATCH8_IDS
    assert len(rs.segments_from_items(items)) == 6


def test_not_annotatable_filtered_in_step():
    every = rs.load_not_annotatable()
    excl = rs.load_not_annotatable(exclude_batches={"batch08"})
    only = rs.load_not_annotatable(only_batches={"batch08"})
    b8_segments = set(rs.segments_from_items(rs.load_gold_items(only_batches={"batch08"})))
    assert set(only) == b8_segments
    assert set(excl) == set(every) - b8_segments
    assert set(excl).isdisjoint(only)


def test_unknown_batch_name_raises():
    with pytest.raises(ValueError, match="batch99"):
        rs.load_gold_items(exclude_batches={"batch99"})
    with pytest.raises(ValueError, match="batch99"):
        rs.load_not_annotatable(only_batches={"batch99"})


def test_exclude_and_only_together_raises():
    with pytest.raises(ValueError, match="mutually exclusive"):
        rs.load_gold_items(exclude_batches={"batch07"}, only_batches={"batch08"})


def test_published_exclusion_constant_is_batch08():
    assert rs.PUBLISHED_EXCLUDE == frozenset({"batch08"})
    # The argument check runs before run() is called, so no database is touched.
    with pytest.raises(ValueError, match="fixes the batch scope"):
        rs.run_published(model_id="unused", exclude_batches=())
    with pytest.raises(ValueError, match="fixes the batch scope"):
        rs.run_published(model_id="unused", only_batches={"batch08"})
