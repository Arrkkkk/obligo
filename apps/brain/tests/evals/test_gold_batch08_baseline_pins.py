"""Batch 8 baseline hash pins (2026-01-01, baseline freeze; follows ruling B4).

Pins the 18 baseline cassettes under `evals/cassettes/batch08_baseline/` and
the pass ledger `evals/recordings/batch08/_spend_baseline.json`, by sha256 of
file bytes. A deliberate change to any pinned file requires a ruling and a pin
update in the same commit. No database, no model, no .env.
"""
import hashlib
import pathlib

EVALS = pathlib.Path(__file__).resolve().parents[2] / "evals"
BASELINE = EVALS / "cassettes" / "batch08_baseline"
LEDGER = EVALS / "recordings" / "batch08" / "_spend_baseline.json"

CASSETTE_PINS = {
    "C03-097/run1.json": "3c7cdc906e55221abece35cc5bd6fa27f5c0400f29272d2d8e545d0e682c2166",
    "C03-097/run2.json": "49b617445b9a23b41a81a6058bcbb9fc117eed6b59db4754802c4d916ed5b12d",
    "C03-097/run3.json": "e434f64514694005e243d60341b0af7150530fda792d4843c57066ba7df733ba",
    "C03-196/run1.json": "a3edf31c47ab8b42a2319ec94979477306f451a01879e589f702f4b3f1c5dc10",
    "C03-196/run2.json": "1a2cf366d7d2bfd833f805119bf3fc2cf70f56a4a9a56a57a3f4c8be25366687",
    "C03-196/run3.json": "b710e41225ad7db50b8ea0dee7b4fa75d8894041dfc13637298140517b5feba4",
    "C14-056/run1.json": "65de716a0d6fb3417e976fe67e3229be26bad0ddbeac656599b1be6b49d60880",
    "C14-056/run2.json": "ea65317609d9e6a9216fcda6585bb48deaabc193ff5ff2d61cb9b4e6d89a15a4",
    "C14-056/run3.json": "6f2f04fc57e98e902d998a86481b06d1db514afde35c7038ecaa8779c4b61a63",
    "C14-122/run1.json": "3e19d1e01fe52553c89f3ef66c9cd9a15bd5c0ebff55e637df23f574c7d42b21",
    "C14-122/run2.json": "c782973aafb7ec1b99bcca0d83fe1b5553a14c345b614313f751f8e0caa32a13",
    "C14-122/run3.json": "8ccdb7052bd13b4729e53c79808fec2ff83baca7e1cbfd3a91127f4c76ee87da",
    "C14-132/run1.json": "a4a48eb11a67f10001a243b7111030429ab337422088e4c751eb800e99fb8c3e",
    "C14-132/run2.json": "f6469b5445c481d0dac69b4d9b78c3c9253d6f1fdb6640902d19c946a90d7c23",
    "C14-132/run3.json": "916de32ff39b96cc193b17ff6d7e009a9a4d007ca23e98e5c19419800bdf15e0",
    "C14-149/run1.json": "5ecc06ab2fcd2f2a84e47b84b36fc670b5f52276223bcf5b9a042a2876f965d7",
    "C14-149/run2.json": "9e48133126a335b489463f044dd80e27185b4a20f06c3af2744dbf6497969cb4",
    "C14-149/run3.json": "93be3feb139776b5afafb327f00ded19740def3ceb37037ce75bce7ce18b9692",
}

LEDGER_PIN = "bc31f3da5abbc90f02429c3cd5b419c5ab8657178a9cbb728c38303f61dea75a"


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_batch08_baseline_cassettes_pinned():
    present = {p.relative_to(BASELINE).as_posix() for p in BASELINE.rglob("*") if p.is_file()}
    assert present == set(CASSETTE_PINS), (
        f"extra: {sorted(present - set(CASSETTE_PINS))}, "
        f"missing: {sorted(set(CASSETTE_PINS) - present)}"
    )
    bad = {rel: (want, sha256_file(BASELINE / rel)) for rel, want in sorted(CASSETTE_PINS.items())
           if sha256_file(BASELINE / rel) != want}
    assert not bad, f"digest mismatch (path: expected, actual): {bad}"


def test_batch08_baseline_ledger_pinned():
    got = sha256_file(LEDGER)
    assert got == LEDGER_PIN, f"_spend_baseline.json: expected {LEDGER_PIN}, actual {got}"
