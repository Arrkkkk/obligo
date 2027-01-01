"""O3b (2027-01-01): typecheck() preserves ast.Obligation.unmapped_temporal_raw,
against a real registered party and a real typecheck() call. Same real-Neon,
skip-if-unset, owner-seeds pattern and skip gate as test_ir_hash_db.py."""

from __future__ import annotations

import dataclasses
import os
import uuid
from collections.abc import Iterator

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.exc import DBAPIError

from obligo_brain.compiler import ast
from obligo_brain.compiler.ir_hash import ir_hash
from obligo_brain.compiler.parser import parse
from obligo_brain.compiler.typecheck import typecheck
from obligo_brain.platform.tenancy.context import TenantContext

pytestmark = pytest.mark.skipif(
    not (os.environ.get("DATABASE_URL") and os.environ.get("BRAIN_DB_PASSWORD")),
    reason="DATABASE_URL/BRAIN_DB_PASSWORD not set -- skipping real-database test",
)

_DSL = ('MUST "Vendor" DELIVER "Customer" deliverables "the Deliverables" '
        "00000000-0000-0000-0000-000000000001 0 10 0.9")


@pytest.fixture
def org_id() -> Iterator[uuid.UUID]:
    engine = create_engine(
        os.environ["DATABASE_URL"].replace("postgresql://", "postgresql+psycopg://", 1))
    oid, pid = uuid.uuid4(), uuid.uuid4()
    try:
        with engine.begin() as conn:
            conn.execute(text("INSERT INTO organizations (id, name) VALUES (:id, 'Org O3b')"),
                         {"id": oid})
            conn.execute(text("INSERT INTO parties (id, org_id, canonical_name, aliases) "
                              "VALUES (:id, :org_id, 'Acme Corp', ARRAY['Vendor'])"),
                         {"id": pid, "org_id": oid})
    except DBAPIError as exc:
        engine.dispose()
        pytest.skip(f"parties table or obligo_brain role not provisioned on this branch yet: {exc}")
    try:
        yield oid
    finally:
        with engine.begin() as conn:
            conn.execute(text("DELETE FROM parties WHERE org_id = :id"), {"id": oid})
            conn.execute(text("DELETE FROM organizations WHERE id = :id"), {"id": oid})
        engine.dispose()


@pytest.mark.parametrize("raw", [None, "promptly after the kickoff meeting"])
def test_typecheck_preserves_unmapped_temporal_raw(org_id, raw):
    ob = dataclasses.replace(parse(_DSL), unmapped_temporal_raw=raw)
    TenantContext.set(org_id)
    try:
        checked = typecheck(ob)
    finally:
        TenantContext.clear()
    assert isinstance(checked.obligor, ast.ResolvedParty)
    assert checked.unmapped_temporal_raw == raw
    assert ("unmapped_temporal_raw" in checked.to_dict()) is (raw is not None)
    assert ir_hash(checked) == ir_hash(dataclasses.replace(checked, unmapped_temporal_raw=None))
