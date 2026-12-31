"""Batch 8 hash pins (2026-12-31, ruling B4).

Pins the batch 8 freeze: the 10 item files, the 6 segment records,
draw.json, exclusions.json and the C14 and C03 registries, by sha256 of
file bytes. A deliberate change to any pinned file requires a ruling and
a pin update in the same commit. No database, no model, no .env.
"""
import hashlib
import pathlib

EVALS = pathlib.Path(__file__).resolve().parents[2] / "evals"
BATCH08 = EVALS / "goldens" / "batch08"
REGISTRY = EVALS / "registry"

ITEM_PINS = {
    "C03-05": "a5cc63634044c1a426b047f875b3c365ef01539cb4301d87650bdad59557df03",
    "C03-06": "923f5a7ced2f721eb9cabe0fa7327c3af31bf34af6bea9b11d299ae3d78adef7",
    "C03-07": "1f6ac9871402d79fa496f2da617010c47f5395d33e2122f4a861b1c833a03c1e",
    "C03-08": "678007cb6d84714c22e2cc8a8fcf795014e37243f77771532324110935e92363",
    "C14-13": "84e54dac13e069a93a97c523c33704b6a566a43772d848d7c9a22e94a32a81c7",
    "C14-14": "0f998b76cbefee1148856acf70c7d3b5c29ad9b47ba4da9753c8247d33f28878",
    "C14-15": "7afaee9f5e40affe632ebc8540ba969c2e4c5bcb5daf8bda5a957bc3463e0b62",
    "C14-16": "9472fb121e9e8c6720e745994199b83f9183ab6e48e6db374f4ffa7d89b61f5d",
    "C14-17": "8508067c22cb6b4c5fcdeee55a18c083719db50f75fa01d5ee9db5fae916b5ae",
    "C14-18": "e8172dd9efdde6f57b4c090de23f6e49d9d144654cb547e7a28265e0ef417df4",
}

SEGMENT_PINS = {
    "C03-097": "6c95032133c74b08501319ae74c48667644b6f0a557b8882a73c35f19fd6a176",
    "C03-196": "916a82727ec7e2f5244f2e4f71f3fe7d6f461f027d0b8d75441d371c84762678",
    "C14-056": "c020be96604779790d95611c6310a4e7cc9420aaafaf541b9ad080a6fc584157",
    "C14-122": "f14805275e0cb0cd337ce3fb5d17a8e5e7d291f7eb9130578c20ca1af756d488",
    "C14-132": "b24ccb8c6f113a121d780f29ce8345b4059956c0bc9f876cf998025766a21ea4",
    "C14-149": "8a930fc4e4da6ef81c43ca0afd0c7689bec5698681c475ba2fd243a6c6ae6f14",
}

DRAW_AND_EXCLUSIONS_PINS = {
    "draw.json": "58b53608a543fa3b4aeccfe62dc32213eec5473e8cbe49579e67cf46478747ef",
    "exclusions.json": "7c696afa20807be985f4e4e881633a1b3bb0a391eac045be0c864e11e159ac1c",
}

REGISTRY_PINS = {
    "C03": "7436f8d4e93eba2c9fcc5428c07c25b2e8c830a8edde31d6cfc44051383fe5fd",
    "C14": "c35d534193f9663f3f91bee97d747f30c159457de04a10aab05636805243d430",
}


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _check_folder(folder: pathlib.Path, pins: dict[str, str]) -> None:
    present = {p.stem for p in folder.glob("*.json")}
    assert present == set(pins), (
        f"extra: {sorted(present - set(pins))}, missing: {sorted(set(pins) - present)}"
    )
    bad = {i: (pins[i], sha256_file(folder / f"{i}.json")) for i in sorted(pins)
           if sha256_file(folder / f"{i}.json") != pins[i]}
    assert not bad, f"digest mismatch (id: expected, actual): {bad}"


def test_batch08_item_bytes_pinned():
    _check_folder(BATCH08 / "items", ITEM_PINS)


def test_batch08_segment_records_pinned():
    _check_folder(BATCH08 / "segments", SEGMENT_PINS)


def test_batch08_draw_and_exclusions_pinned():
    for name, want in DRAW_AND_EXCLUSIONS_PINS.items():
        got = sha256_file(BATCH08 / name)
        assert got == want, f"{name}: expected {want}, actual {got}"


def test_batch08_registries_pinned():
    for doc, want in REGISTRY_PINS.items():
        got = sha256_file(REGISTRY / f"{doc}.json")
        assert got == want, f"{doc}: expected {want}, actual {got}"
