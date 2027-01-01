"""Batch 8 after-fix hash pins (2027-01-01; pass `batch08-after-fix`, policy "flag").

Pins the 18 cassettes under `evals/cassettes/batch08_after/`, the root's policy
marker `_policy_marker.json` and the pass ledger
`evals/recordings/batch08_after/_spend_after.json`, by sha256 of file bytes.
Also asserts the marker's policy, the ledger's pass and cap, and that the
scorer refuses to replay this root under the legacy "quarantine" policy.
A deliberate change to any pinned file requires a ruling and a pin update in
the same commit. No database, no model, no .env; nothing is printed.
"""
import hashlib
import json
import pathlib

import pytest

EVALS = pathlib.Path(__file__).resolve().parents[2] / "evals"
AFTER = EVALS / "cassettes" / "batch08_after"
MARKER = AFTER / "_policy_marker.json"
LEDGER = EVALS / "recordings" / "batch08_after" / "_spend_after.json"

CASSETTE_PINS = {
    "C03-097/run1.json": "fb05e330e7f215e602be2592d24c33624790a7e820ad3328cdb3311ec3bc9a4c",
    "C03-097/run2.json": "23f0fc0aa8072c609c3ab5f1428ce3d76f9afbc4ebb98af005bb79912aa929d5",
    "C03-097/run3.json": "c32388dd70a99b7aec6326937a4014df83cce45ee8c4ff16b482b0408e120930",
    "C03-196/run1.json": "3a4cf9c086a824abec82fb9756cf432144b4fa5a491cf8fdccde13cbb0ef3fbe",
    "C03-196/run2.json": "9045431f0644469db41b5422653291baeae1927ca6075ecfb769f1c6f4db32fa",
    "C03-196/run3.json": "97c360314ba2a2f3e6bbf0d194318306be10aa967516ec59453b34c677032c8b",
    "C14-056/run1.json": "219652d2bb4b0c11d2528aaaaab0d77cb5475e62eda3fb96c1cb4a682c593df3",
    "C14-056/run2.json": "bb8b4896d9c6c58ffde3588e04cf71a640c05d3cd5c82e28c0d74acb7ed3af48",
    "C14-056/run3.json": "cad6e411230f885e6eb3706720a1d69bd9b83c2ebadc004aebbbb426b4d61cbf",
    "C14-122/run1.json": "b24f7d8118da1643fa858de1eeab4d98e3cbd559760f71a2e36aa29d2fc6331e",
    "C14-122/run2.json": "e98983aab3ff3a69d13e4a2fc7d3db8004bba30a66f1bc4883010a424b74c0f8",
    "C14-122/run3.json": "4b41957a71dcbd6b85a46289da5225deae0ccb1c182fec9fa35a43354940879e",
    "C14-132/run1.json": "43a5e3f137f82280d09d8df461c6518b805a870a399441379d318d4ef579f526",
    "C14-132/run2.json": "8c2740353c69c730fb9ef889ffdf044abb11567f7f32154c58308ac6a792d4c3",
    "C14-132/run3.json": "48733de72c05869eef146810ceae6718e0c03078dd9cd39773e6abba46114446",
    "C14-149/run1.json": "6b100a19d59b35b72dddc3c03aa6fdcfbf7f93f4048a9da365c45a9b7c70cbcd",
    "C14-149/run2.json": "87c60359555cdcda1f3b99ada8f458728575fd755b17ae705aa90766c3b538c4",
    "C14-149/run3.json": "65f794e93a45c43eaba87aef65f05a82c248092598437843bf23a8955d1b8547",
}

MARKER_PIN = "1f151bfaf1e98171cab9c1baa282ef1232d3793e50b160fd0bce7cbc891cb2f8"
LEDGER_PIN = "d6baf7be0a8b96524cb332b05222334931314f74125b3aa17fc0529327bb874d"


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_batch08_after_cassettes_pinned():
    present = {p.relative_to(AFTER).as_posix() for p in AFTER.rglob("*")
               if p.is_file() and p != MARKER}
    assert present == set(CASSETTE_PINS), (
        f"extra: {sorted(present - set(CASSETTE_PINS))}, "
        f"missing: {sorted(set(CASSETTE_PINS) - present)}"
    )
    bad = sorted(rel for rel, want in CASSETTE_PINS.items() if sha256_file(AFTER / rel) != want)
    assert not bad, f"digest mismatch: {bad}"


def test_batch08_after_marker_pinned():
    assert sha256_file(MARKER) == MARKER_PIN
    assert json.loads(MARKER.read_text()) == {
        "pass": "batch08-after-fix", "unmapped_temporal_policy": "flag"}


def test_batch08_after_ledger_pinned():
    assert sha256_file(LEDGER) == LEDGER_PIN
    led = json.loads(LEDGER.read_text())
    assert (led["pass"], led["pass_cap"]) == ("batch08-after-fix", 54)


def test_scorer_refuses_this_root_under_quarantine():
    from evals.harness import run_scoring
    with pytest.raises(ValueError, match="refusing to replay"):
        run_scoring.check_policy_marker(AFTER, "quarantine")
    run_scoring.check_policy_marker(AFTER, "flag")
