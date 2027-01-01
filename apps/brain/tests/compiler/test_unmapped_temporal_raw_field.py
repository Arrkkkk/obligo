"""Grammar 1.1.0 (2027-01-01, O3b): the optional `unmapped_temporal_raw`
field. Omitted from to_dict() when None, validated when set, outside
ir_hash."""

from __future__ import annotations

import dataclasses
import json
from pathlib import Path

import jsonschema
import pytest

from obligo_brain.compiler.ir_hash import ir_hash
from obligo_brain.compiler.parser import parse

IR_SPEC_DIR = Path(__file__).resolve().parents[4] / "packages" / "ir-spec"
_schema = json.loads((IR_SPEC_DIR / "schema" / "obligation-ir.schema.json").read_text())
_validator = jsonschema.Draft202012Validator(_schema)

_DSL = ('MUST "Vendor" DELIVER "Customer" deliverables "the Deliverables" '
        "00000000-0000-0000-0000-000000000010 0 72 0.9")


def _errors(ir: dict) -> list:
    return list(_validator.iter_errors(ir))


def test_to_dict_omits_key_when_none():
    ob = parse(_DSL)
    assert ob.unmapped_temporal_raw is None
    assert "unmapped_temporal_raw" not in ob.to_dict()
    assert _errors(ob.to_dict()) == []


def test_to_dict_emits_and_validates_when_set():
    ob = dataclasses.replace(parse(_DSL), unmapped_temporal_raw="promptly")
    d = ob.to_dict()
    assert d["unmapped_temporal_raw"] == "promptly"
    assert d["temporal"] is None
    assert _errors(d) == []


@pytest.mark.parametrize("bad", [5, None, ["promptly"], {"raw": "x"}])
def test_schema_rejects_non_string(bad):
    d = parse(_DSL).to_dict()
    d["unmapped_temporal_raw"] = bad
    assert _errors(d) != []


def test_ir_hash_identical_with_and_without_field():
    ob = parse(_DSL)
    flagged = dataclasses.replace(ob, unmapped_temporal_raw="promptly after the kickoff meeting")
    assert ir_hash(ob) == ir_hash(flagged)


def test_new_example_fixture_built_by_attaching_field_after_parse():
    fixture = json.loads((IR_SPEC_DIR / "examples" / "must-unmapped-temporal-flag.json").read_text())
    built = dataclasses.replace(parse(_DSL), unmapped_temporal_raw=fixture["ir"]["unmapped_temporal_raw"])
    assert built.to_dict() == fixture["ir"]
    assert _errors(fixture["ir"]) == []


from hypothesis import given, settings  # noqa: E402

from obligo_brain.compiler.unparse import unparse  # noqa: E402
from tests.compiler.strategies import obligation  # noqa: E402


@settings(max_examples=50, deadline=None)
@given(obligation())
def test_round_trip_strategy_never_generates_the_field(ob):
    # The DSL cannot carry the field, so round-trip strategies must leave it None.
    assert ob.unmapped_temporal_raw is None
    assert parse(unparse(ob)) == ob
