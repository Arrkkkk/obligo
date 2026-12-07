"""Score the F14 `v5` probe against PREREGISTRATION.md. Replay only -- ZERO spend.

Three instruments, scored in the order the pre-registration fixes:

1. **Instrument gate (zero spend).** The negative-control predicate is first run
   on the COMMITTED `v3` gold cassettes for `C03-192`, whose answer is known
   (9 of 9 candidates populated, PREREGISTRATION §3). If the predicate does not
   return CONTROL HOLDS there, the scorer is wrong and stops before any `v5`
   result is read -- Standing Principle 7, and the `temporal_v4` control-first
   precedent, which caught a scorer defect exactly this way.
2. **Negative control on `v5` (§3).** Every candidate's `obligor_alias`
   non-empty on all 3 runs. A failure OUTRANKS an F14 ACHIEVED.
3. **F14 at `C14-095` (§2)**, on RAW EMITTED FIELDS of the extraction response,
   aligned to `C14-09`'s gold span at IoU >= 0.5 using the PRODUCTION grounder's
   `_locate_span` (so SPAN_NOT_FOUND means what it means in the pipeline).
4. **Temporal re-probe (§4)** by the COMMITTED `temporal_v4` predicate, IMPORTED
   rather than copied: `classify`, `modal`, `ORDER`, `score_arm`,
   `score_control`, `control_verdict`. Only the cassette directories differ.

Parts 1-3 need no database and no `.corpus/`; part 4 replays through
`run_pipeline` exactly as `temporal_v4/score_probe.py` does, so it needs both.

PER-ITEM STALENESS: every `v5` cassette is checked against EACH gold item at its
segment -- `segment_sha256` against the item's own `segment_text`, plus
`model_id` and `prompt_version`. A mismatch is fatal. The guideline stamp is
reported as provenance only, as in `temporal_v4` (cassettes are read with plain
`json.loads`, never `cassette.verify()`).
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / "apps/brain"))
sys.path.insert(0, str(ROOT / "apps/brain/src"))

GOLD = ROOT / "apps/brain/evals/cassettes/gold"
COND = ROOT / "apps/brain/evals/probes/conditions_v4"
T4DIR = ROOT / "apps/brain/evals/probes/temporal_v4"
MODEL_ID = "openai/gpt-oss-120b"
PROMPT_VERSION = "v5"
RUNS = 3
IOU_MIN = 0.5
F14_SEGMENT, F14_ITEM = "C14-095", "C14-09"
NEG_SEGMENT = "C03-192"


def _load_t4():
    spec = importlib.util.spec_from_file_location("_temporal_v4_score_probe",
                                                  T4DIR / "score_probe.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T4 = _load_t4()
# The committed temporal predicate, by reference. NOT re-implemented.
classify = T4.classify
modal = T4.modal
ORDER = T4.ORDER
iou = T4.iou
gold_items = T4.gold_items
score_arm = T4.score_arm
score_control = T4.score_control
control_verdict = T4.control_verdict


NOT_MEASURED = "NOT MEASURED"


def temporal_control_verdict(v3: dict, v5: dict) -> tuple[str, str]:
    """temporal_v4 §5's criterion, applied ONLY to an arm that has runs.

    FIXED 2026-12-08 (reviewer ruling N3). The committed `control_verdict`
    computes `ok >= 2` over the arm's runs, so an arm with ZERO runs returned
    `CONTROL FAILS` on `0/0`. The F14 `v5` probe halted before the `C11-094`
    arm, and `_scored.json` persisted that `CONTROL FAILS` for a control that
    was never measured. That was a scorer defect, never a result. A zero-run arm
    is NOT MEASURED; an arm with runs goes to the committed function unchanged."""
    if not v5.get("runs"):
        return NOT_MEASURED, "no runs"
    return control_verdict(v3, v5)


def arm_result(r: dict) -> dict:
    """A zero-run arm reports NOT MEASURED rather than the committed `NO RUNS`
    placeholder. An arm with runs is returned untouched."""
    if not r.get("runs"):
        return {**r, "modal": NOT_MEASURED, "note": "no runs"}
    return r


def hazard_verdict(target_modals: list[str]) -> str:
    """temporal_v4 §4's threshold over the two TARGET modals, unchanged."""
    if not target_modals or any(m in ("NO RUNS", NOT_MEASURED) for m in target_modals):
        return "NOT YET MEASURED (targets unrecorded)"
    if any(m == "DROPPED_AND_COMPILED" for m in target_modals):
        return "CONFIRMED"
    if all(m == "QUARANTINED_SAME" for m in target_modals):
        return "REFUTED"
    return "INDETERMINATE"


# --- shared helpers -----------------------------------------------------------

def _responses_objects(cas: dict) -> list[dict]:
    out = []
    for r in cas.get("responses", []):
        try:
            out.append(json.loads(r["json"]["choices"][0]["message"]["content"]))
        except Exception:
            out.append(None)
    return out


def extraction_candidates(cas: dict) -> list[dict] | None:
    """The FIRST response is the extraction call (extraction.py: exactly once,
    before any repair). None if it does not parse."""
    objs = _responses_objects(cas)
    if not objs or not isinstance(objs[0], dict):
        return None
    cands = objs[0].get("obligations")
    return [c for c in cands if isinstance(c, dict)] if isinstance(cands, list) else None


def staleness(cas: dict, items: list[dict], *, prompt_version: str = PROMPT_VERSION) -> list[str]:
    problems = []
    if cas.get("model_id") != MODEL_ID:
        problems.append(f"model_id {cas.get('model_id')!r} != {MODEL_ID!r}")
    if cas.get("prompt_version") != prompt_version:
        problems.append(f"prompt_version {cas.get('prompt_version')!r} != {prompt_version!r}")
    for it in items:
        sha = hashlib.sha256(it["segment_text"].encode()).hexdigest()
        if cas.get("segment_sha256") != sha:
            problems.append(f"{it['item_id']}: segment_sha256 does not match the item's segment_text")
    return problems


# --- §3 negative control --------------------------------------------------------

def negative_control(cassettes: list[dict], *, expected_runs: int = RUNS) -> tuple[str, str]:
    """CONTROL HOLDS iff all `expected_runs` runs exist and EVERY candidate in
    EVERY response that carries an `obligor_alias` has it non-empty. No modal
    relaxation (§3). A run with no candidate at all cannot show a populated
    obligor and makes the control INCOMPLETE, which does not HOLD."""
    if len(cassettes) < expected_runs:
        return "CONTROL INCOMPLETE", f"{len(cassettes)}/{expected_runs} runs recorded"
    empties, total = [], 0
    for i, cas in enumerate(cassettes, 1):
        seen = 0
        for obj in _responses_objects(cas):
            if not isinstance(obj, dict):
                continue
            for c in (obj.get("obligations") or []) + (obj.get("repairs") or []):
                if isinstance(c, dict) and "obligor_alias" in c:
                    seen += 1
                    total += 1
                    if not str(c.get("obligor_alias") or "").strip():
                        empties.append((i, str(c.get("span_text", ""))[:80]))
        if seen == 0:
            return "CONTROL INCOMPLETE", f"run{i} emitted no candidate with an obligor_alias"
    if empties:
        return "CONTROL FAILS", f"{len(empties)}/{total} candidates with an EMPTY obligor: {empties[:3]}"
    return "CONTROL HOLDS", f"{total}/{total} candidates populated over {len(cassettes)} runs"


# --- §2 F14 at C14-095 ------------------------------------------------------------

F14_BUCKETS = ("BOTH_EMPTY", "OBLIGOR_ONLY_POPULATED", "OBLIGEE_ONLY_POPULATED",
               "BOTH_POPULATED", "NOT_EXTRACTED", "SPAN_NOT_FOUND", "OTHER")
ALIGNED = {"BOTH_EMPTY", "OBLIGOR_ONLY_POPULATED", "OBLIGEE_ONLY_POPULATED", "BOTH_POPULATED"}


def f14_bucket(cas: dict, segment_text: str, gold_span: tuple[int, int]) -> tuple[str, str]:
    from obligo_brain.graphs.extraction import _locate_span
    cands = extraction_candidates(cas)
    if cands is None:
        return "OTHER", "extraction response did not parse"
    if not cands:
        return "NOT_EXTRACTED", "no candidate emitted"
    best, rejected = None, 0
    for c in cands:
        loc = _locate_span(str(c.get("span_text") or ""), segment_text)
        if not isinstance(loc, tuple):
            rejected += 1
            continue
        score = iou((loc[0], loc[1]), gold_span)
        if best is None or score > best[0]:
            best = (score, c)
    if best is None or best[0] < IOU_MIN:
        if rejected:
            return "SPAN_NOT_FOUND", f"{rejected} candidate(s) rejected by the grounder; best located IoU {None if best is None else round(best[0], 3)}"
        return "NOT_EXTRACTED", f"no candidate at IoU >= {IOU_MIN} (best {round(best[0], 3)})"
    c = best[1]
    ob = str(c.get("obligor_alias") or "").strip()
    oe = str(c.get("obligee_alias") or "").strip()
    bucket = {(False, False): "BOTH_EMPTY", (True, False): "OBLIGOR_ONLY_POPULATED",
              (False, True): "OBLIGEE_ONLY_POPULATED", (True, True): "BOTH_POPULATED"}[(bool(ob), bool(oe))]
    return bucket, f"IoU {best[0]:.3f} obligor={ob!r} obligee={oe!r}"


def f14_verdict(buckets: list[str]) -> tuple[str, str]:
    """§2: ACHIEVED iff BOTH_EMPTY >= 2 of 3; NOT ACHIEVED iff an aligned
    candidate exists on >= 2 of 3 and BOTH_EMPTY is not modal; INDETERMINATE
    otherwise. Ties cannot produce ACHIEVED, so they resolve against F14."""
    if not buckets:
        return "NOT YET MEASURED", "no runs"
    counts = {b: buckets.count(b) for b in set(buckets)}
    n = len(buckets)
    note = f"{counts} over {n} run(s)" + ("" if n == RUNS else f" -- ONLY {n} of {RUNS} runs (§6.1)")
    if counts.get("BOTH_EMPTY", 0) >= 2:
        return "ACHIEVED", note
    if sum(counts.get(b, 0) for b in ALIGNED) >= 2:
        return "NOT ACHIEVED", note
    return "INDETERMINATE", note


def _cassettes(cdir: pathlib.Path) -> list[dict]:
    return [json.loads((cdir / f"run{r}.json").read_text())
            for r in range(1, RUNS + 1) if (cdir / f"run{r}.json").exists()]


def score_offline(v5_root: pathlib.Path) -> dict:
    """Parts 1-3: no database, no corpus. Raises if the instrument gate fails or
    any v5 cassette is stale against any gold item at its segment."""
    gate, gate_note = negative_control(_cassettes(GOLD / NEG_SEGMENT))
    if gate != "CONTROL HOLDS":
        raise SystemExit(f"INSTRUMENT GATE FAILED on committed v3 {NEG_SEGMENT}: {gate} ({gate_note})")

    out = {"instrument_gate": [gate, gate_note]}
    for seg in (NEG_SEGMENT, F14_SEGMENT):
        items = gold_items(seg)
        for cas in _cassettes(v5_root / seg):
            probs = staleness(cas, items)
            if probs:
                raise SystemExit(f"STALE {seg} run{cas.get('run')}: {probs}")

    out["negative_control"] = list(negative_control(_cassettes(v5_root / NEG_SEGMENT)))

    item = next(i for i in gold_items(F14_SEGMENT) if i["item_id"] == F14_ITEM)
    span = (item["span_char_start"], item["span_char_end"])
    rows = [f14_bucket(c, item["segment_text"], span) for c in _cassettes(v5_root / F14_SEGMENT)]
    verdict, note = f14_verdict([b for b, _ in rows])
    out["f14_runs"] = rows
    out["f14_verdict"] = [verdict, note]
    if out["negative_control"][0] != "CONTROL HOLDS" and verdict == "ACHIEVED":
        out["f14_verdict_outranked"] = "negative control did not HOLD -- it outranks ACHIEVED (§3)"
    return out


def main() -> int:
    v5_root = HERE / "v5"
    offline = score_offline(v5_root)

    from evals.harness import fixtures
    spec = importlib.util.spec_from_file_location("corpus", ROOT / "apps/brain/evals/corpus.py")
    c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
    man = json.loads((ROOT / "docs/eval/corpus_manifest.json").read_text())
    pool = c.build_pool(ROOT / ".corpus", man)
    assert len(pool) == 1547, f"POOL GATE FAILED: {len(pool)}"
    texts = {s["segment_id"]: s["text"] for s in pool}

    control_arms = [
        ("CONTROL  v3 x C11-094 (baseline)", "C11-094", "C11", GOLD / "C11-094"),
        ("CONTROL  v5 x C11-094", "C11-094", "C11", v5_root / "C11-094"),
    ]
    arms = [
        ("baseline v3 x C17-006", "C17-006", "C17", GOLD / "C17-006"),
        ("baseline v3 x C04-017", "C04-017", "C04", GOLD / "C04-017"),
        ("baseline v4 x C17-006", "C17-006", "C17", T4DIR / "v4" / "C17-006"),
        ("baseline v4 x C04-017", "C04-017", "C04", T4DIR / "v4" / "C04-017"),
        ("TARGET   v5 x C17-006", "C17-006", "C17", v5_root / "C17-006"),
        ("TARGET   v5 x C04-017", "C04-017", "C04", v5_root / "C04-017"),
    ]
    for _, seg, _, cdir in control_arms[1:] + arms[-2:]:
        items = gold_items(seg)
        for cas in _cassettes(cdir):
            probs = staleness(cas, items)
            if probs:
                raise SystemExit(f"STALE {seg} run{cas.get('run')}: {probs}")

    per_doc: dict[str, list] = {}
    for _, seg, doc, _ in control_arms + arms:
        per_doc.setdefault(doc, [])
        if seg not in [s for s, _ in per_doc[doc]]:
            per_doc[doc].append((seg, texts[seg]))
    with fixtures.document_fixtures(per_doc) as fx:
        ctrl = [score_control(l, s, d, p, fx) for l, s, d, p in control_arms]
        cverdict, cnote = temporal_control_verdict(ctrl[0], ctrl[1])
        scored = [arm_result(score_arm(l, s, d, p, fx)) for l, s, d, p in arms]
    hv = hazard_verdict([r["modal"] for r in scored if r["label"].startswith("TARGET")])

    result = {**offline, "temporal_control": ctrl, "temporal_control_verdict": [cverdict, cnote],
              "temporal_arms": scored, "temporal_hazard_verdict": hv}
    (HERE / "_scored.json").write_text(json.dumps(result, indent=1, default=str))
    print(json.dumps({k: result[k] for k in ("instrument_gate", "negative_control", "f14_verdict",
                                            "temporal_control_verdict", "temporal_hazard_verdict")},
                     indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
