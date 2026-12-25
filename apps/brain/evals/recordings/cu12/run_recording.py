"""Records gold cassettes for the 12 catch-up segments (rulings S-split, S-segments, S-C10016, S-cap, S-token, 2026-12-24).

PRE-REGISTERED in `PREREGISTRATION.md` (same directory), committed before this
file. That document, not this docstring, is the authority on scope, caps and
reading rules.

DEFAULT BEHAVIOUR IS A PLAN-ONLY DRY RUN: it reads committed items and cassettes,
prints the session table, token estimates, planned call ranges and effective
caps, and returns. It imports no provider, database or pipeline code, opens no
socket and writes no file.

Two other modes exist, both explicit:

* `--mock-pipeline` runs the real pipeline against a MockTransport (zero
  provider calls), writing cassettes to a fresh temporary directory, never the
  gold root. It needs the database fixtures, i.e. Neon -- network, but no
  provider.
* `--live` records for real into the gold root. It requires `--approval-token`
  equal to the `APPROVAL_TOKEN:` line in the committed PREREGISTRATION.md. That
  token is NOT a secret and NOT an approval: it only makes an accidental live
  start impossible. Using it requires the reviewer's separate spend approval.
  The live path makes a provider request before any recording call: the
  catalogue check, `GET /openai/v1/models`.

What is deliberately the SAME as the 2026-10-09 recorder
(`../batch0506/run_recording.py`), and is imported from it rather than copied:
`pool_segments`, `mock_transport_factory`, `guard_gold_root_clean`,
`catalogue_check`, `assert_tpm_or_halt`. That module is not modified.

What is deliberately DIFFERENT:

* THE LEDGER IS THIS PASS'S OWN. `SPEND_FILE` is `_spend.json` in this directory and the
  pass cap is 156. The 2026-10-09 and rec13 ledgers are never read, so their spend
  and caps cannot leak into this pass's effective cap. `load_spend` also refuses a
  ledger whose recorded `pass_cap` is not 156.
* FIVE SESSIONS, ONE PER ITEM STAMP (S1). `verify_stamps()` checks every
  session's stamp against the committed items, so a cassette can never be
  stamped differently from the items it serves. ONE pre-registered exemption
  (S-C10016): `C10-016` is recorded at v0.48 and must hold exactly `C10-01`
  (v0.48) and `C10-02` (v0.44); `C10-02` stays stale. Any other mixed segment refuses.
* NO SEGMENT IS PRE-DECLARED FATAL. `KNOWN_FATAL` is empty for this pass.
* A FOREIGN CASSETTE GUARD. Before a live start, any cassette already in the gold
  root for a scope segment must carry this session's stamp, prompt and model.
  `cassette.write` overwrites in place, so without this guard a mismatched
  cassette would be re-recorded silently rather than refused.
"""
from __future__ import annotations

import argparse
import glob
import importlib.util
import json
import pathlib
import re
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[4]
EVALS = ROOT / "apps/brain/evals"
GOLD = EVALS / "cassettes/gold"
PREREG = HERE / "PREREGISTRATION.md"

MODEL_ID = "openai/gpt-oss-120b"
PROMPT_VERSION = "v3"
RUNS = 3
PASS_CAP = 156
EXPECTED_TPM = 8_000
SPEND_FILE = HERE / "_spend.json"
MAX_FATAL_SEGMENTS = 3          # carried from the 2026-10-09 ruling; pre-registered §4
KNOWN_FATAL: dict[str, str] = {}

# (guideline_version, sub_cap, [segment_id, ...]) -- reviewer's order (S1, S2).
SESSIONS: list[tuple[str, int, list[str]]] = [
    ("v0.41", 65, ["C05-027", "C06-016", "C13-017", "C13-041", "E08-005"]),
    ("v0.48", 13, ["C10-016"]),
    ("v0.62", 13, ["E08-016"]),
    ("v0.65", 13, ["C10-025"]),
    ("v0.68", 52, ["C05-032", "C06-018", "C06-051", "C20-005"]),
]
# S-C10016 (pre-registered): the ONLY segment allowed mixed item stamps.
# segment -> (session stamp, exact {item_id: item stamp} that must be on it).
MIXED_STAMP_EXEMPTIONS: dict[str, tuple[str, dict[str, str]]] = {
    "C10-016": ("v0.48", {"C10-01": "v0.48", "C10-02": "v0.44"}),
}


# ---------------------------------------------------------------- pure helpers

def doc_of(segment_id: str) -> str:
    return segment_id.split("-", 1)[0]


def assert_disjoint(sessions=SESSIONS) -> None:
    seen: dict[str, str] = {}
    for ver, _, segs in sessions:
        for seg in segs:
            assert seg not in seen, f"SEGMENT IN TWO SESSIONS: {seg} at {seen[seg]} and {ver}"
            seen[seg] = ver


def effective_cap(sub_cap: int, prior_this_session: int, spent_total: int,
                  pass_cap: int = PASS_CAP) -> int:
    """`min(sub_cap - this session's earlier spend, pass_cap - total spent)`.

    Same rule as `batch0506/run_recording.py:287-289`. The sub-cap is NOT refreshed
    on resume: `prior_this_session` is every call already charged to the session.
    """
    return min(sub_cap - prior_this_session, pass_cap - spent_total)


def load_ledger(path: pathlib.Path = SPEND_FILE) -> dict:
    if not path.exists():
        return {"pass": "cu12", "pass_cap": PASS_CAP, "pass_calls_used": 0, "sessions": {}}
    led = json.loads(path.read_text())
    if led.get("pass") != "cu12" or int(led.get("pass_cap", -1)) != PASS_CAP:
        raise SystemExit(
            f"REFUSING: {path} is not this pass's ledger (pass={led.get('pass')!r}, "
            f"pass_cap={led.get('pass_cap')!r}); the 2026-10-09 ledger must never be mixed in."
        )
    return led


def load_spend(path: pathlib.Path = SPEND_FILE) -> int:
    return int(load_ledger(path)["pass_calls_used"])


def prior_spend_this_session(n: int, path: pathlib.Path = SPEND_FILE) -> int:
    return sum(int(v.get("recording_calls", 0))
               for k, v in load_ledger(path)["sessions"].items()
               if k.startswith(f"session{n}-"))


def save_spend(total: int, detail: dict, path: pathlib.Path = SPEND_FILE) -> None:
    led = load_ledger(path)
    led["sessions"].update(detail)
    led["pass_calls_used"] = total
    path.write_text(json.dumps(led, indent=2) + "\n")


_TOKEN_LINE = re.compile(r"^APPROVAL_TOKEN: (\S+)\s*$", re.M)


def read_approval_token(prereg: pathlib.Path = PREREG) -> str:
    hits = _TOKEN_LINE.findall(prereg.read_text())
    if len(hits) != 1:
        raise SystemExit(f"REFUSING: expected exactly one APPROVAL_TOKEN line in {prereg}, "
                         f"found {len(hits)}")
    return hits[0]


def live_gate(live: bool, token: str | None, prereg: pathlib.Path = PREREG) -> bool:
    """True only for an explicitly requested live run with the pre-registered token."""
    if not live:
        if token is not None:
            raise SystemExit("REFUSING: --approval-token given without --live")
        return False
    if not token:
        raise SystemExit("REFUSING LIVE: --live requires --approval-token")
    if token != read_approval_token(prereg):
        raise SystemExit("REFUSING LIVE: --approval-token does not match PREREGISTRATION.md")
    return True


def load_items() -> dict[str, dict]:
    items = {}
    for p in glob.glob(str(EVALS / "goldens/batch0*/items/*.json")):
        d = json.loads(pathlib.Path(p).read_text())
        items[d["item_id"]] = d
    return items


def verify_stamps(sessions=SESSIONS, items: dict | None = None) -> dict[str, list[str]]:
    """Every item on a session's segments carries that session's stamp (S1), each
    segment has at least one item, and each document has a scoring registry."""
    items = items if items is not None else load_items()
    out: dict[str, list[str]] = {}
    for ver, _, segs in sessions:
        for seg in segs:
            mine = sorted(i for i, d in items.items() if d["segment_id"] == seg)
            assert mine, f"{seg}: no locked item"
            stamps = {items[i]["guideline_version"] for i in mine}
            if seg in MIXED_STAMP_EXEMPTIONS:
                want_ver, want_items = MIXED_STAMP_EXEMPTIONS[seg]
                got = {i: items[i]["guideline_version"] for i in mine}
                assert ver == want_ver and got == want_items, (
                    f"{seg}: exemption S-C10016 expects {want_items} at {want_ver}, "
                    f"found {got} at {ver}")
            else:
                assert stamps == {ver}, f"{seg}: items stamped {sorted(stamps)}, session is {ver}"
            assert (EVALS / "registry" / f"{doc_of(seg)}.json").exists(), f"{seg}: no registry"
            out[seg] = mine
    return out


def recorded_basis(gold: pathlib.Path = GOLD, items: dict | None = None):
    """Calls per run, and the first-call prompt_tokens ~ chars fit, from the
    committed gold cassettes. Pure read."""
    items = items if items is not None else load_items()
    text = {}
    for d in items.values():
        text.setdefault(d["segment_id"], d["segment_text"])
    cpr, firsts = [], {}
    for p in sorted(gold.glob("*/run*.json")):
        c = json.loads(p.read_text())
        cpr.append(len(c["responses"]))
        firsts.setdefault(c["segment_id"], []).append(
            c["responses"][0]["json"]["usage"]["prompt_tokens"])
    xs = [len(text[s]) for s in firsts]
    ys = [statistics.median(v) for v in firsts.values()]
    mx, my = statistics.mean(xs), statistics.mean(ys)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return cpr, (my - b * mx, b)


def plan(sessions=SESSIONS, ledger_path: pathlib.Path = SPEND_FILE) -> list[dict]:
    items = load_items()
    segs = verify_stamps(sessions, items)
    text = {d["segment_id"]: d["segment_text"] for d in items.values()}
    cpr, (a, b) = recorded_basis(items=items)
    mean = statistics.mean(cpr)
    spent = load_spend(ledger_path)
    rows = []
    for n, (ver, sub, ss) in enumerate(sessions, 1):
        runs = RUNS * len(ss)
        rows.append({
            "session": n, "version": ver, "segments": ss,
            "items": {s: segs[s] for s in ss}, "runs": runs,
            "est_first_call_prompt_tokens": {s: round(a + b * len(text[s])) for s in ss},
            "calls_min": runs * min(cpr), "calls_mean": runs * mean, "calls_max": runs * max(cpr),
            "sub_cap": sub,
            "effective_cap_now": effective_cap(sub, prior_spend_this_session(n, ledger_path),
                                               spent),
        })
    return rows


# ---------------------------------------------------------------- recording path

def _batch0506():
    spec = importlib.util.spec_from_file_location(
        "rec0506_run_recording", HERE.parent / "batch0506/run_recording.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def guard_foreign_cassettes(segs: list[str], ver: str) -> None:
    bad = []
    for seg in segs:
        for p in sorted((GOLD / seg).glob("run*.json")):
            c = json.loads(p.read_text())
            if (c["guideline_version"], c["prompt_version"], c["model_id"]) != (
                    ver, PROMPT_VERSION, MODEL_ID):
                bad.append(f"{p.relative_to(EVALS)} ({c['guideline_version']}, "
                           f"{c['prompt_version']}, {c['model_id']})")
    if bad:
        raise SystemExit(f"REFUSING: foreign cassette(s) in scope would be overwritten: {bad}")


def record_session(n: int, live: bool) -> int:
    import tempfile
    from uuid import UUID

    import httpx

    sys.path.insert(0, str(ROOT / "apps/brain"))
    sys.path.insert(0, str(ROOT / "apps/brain/src"))
    from evals.harness import fixtures, ratelimit, record
    from obligo_brain.prompts import registry as prompt_registry

    old = _batch0506()
    ver, sub_cap, segs = SESSIONS[n - 1]
    assert_disjoint()
    verify_stamps()
    segments = old.pool_segments()
    items = load_items()
    for seg in segs:
        item_text = next(d["segment_text"] for d in items.values() if d["segment_id"] == seg)
        assert segments[seg] == item_text, f"{seg}: pool text != item segment_text"

    active = prompt_registry.load("extraction")
    assert active.version == PROMPT_VERSION, f"expected {PROMPT_VERSION}, got {active.version}"

    if live:
        old.guard_gold_root_clean()
        guard_foreign_cassettes(segs, ver)
        spent, prior = load_spend(), prior_spend_this_session(n)
    else:
        spent, prior = 0, 0
    effective = effective_cap(sub_cap, prior, spent)
    print(f"session {n}: guideline {ver}, {len(segs)} segments x {RUNS} runs; sub-cap {sub_cap} "
          f"- {prior} = {sub_cap - prior}; pass cap {PASS_CAP} - {spent} = {PASS_CAP - spent} "
          f"-> EFFECTIVE CAP {effective}  [{'LIVE' if live else 'MOCK PIPELINE, no provider'}]")
    if effective <= 0:
        raise SystemExit("HALT: cap reached. Resume only on explicit reviewer approval.")
    if live:
        old.catalogue_check()            # GET /openai/v1/models -- a provider request

    budget = record.Budget(max_calls=effective)
    window = ratelimit.TokenWindow()
    transport_factory = (lambda: httpx.HTTPTransport()) if live else old.mock_transport_factory
    root = None if live else pathlib.Path(tempfile.mkdtemp(prefix="cu12_mock_"))
    per_doc: dict[str, list[tuple[str, str]]] = {}
    for seg in segs:
        per_doc.setdefault(doc_of(seg), []).append((seg, segments[seg]))

    halted = None
    dead: dict[str, str] = dict(KNOWN_FATAL)
    with fixtures.document_fixtures(per_doc) as fx:
        def invoke(segment_id: str, chat_model):
            from obligo_brain.graphs.pipeline import run_pipeline
            from obligo_brain.platform.tenancy.context import TenantContext
            f = fx[doc_of(segment_id)]
            TenantContext.set(UUID(str(f.org_id)))
            try:
                return run_pipeline(str(f.segment_uuids[segment_id]), str(f.org_id),
                                    chat_model=chat_model)
            finally:
                TenantContext.clear()

        session = record.RecordingSession(
            budget=budget, window=window, invoke=invoke, transport_factory=transport_factory,
            model_id=MODEL_ID, prompt_version=PROMPT_VERSION, guideline_version=ver, root=root,
        )
        checked_tpm = False
        for run in range(1, RUNS + 1):
            for seg in segs:
                if seg in dead:
                    continue
                try:
                    out = session.record_run(seg, segments[seg], run)
                except record.BudgetExhausted as exc:
                    halted = str(exc)
                    print(f"  *** HARD HALT: {exc}")
                    break
                except httpx.HTTPStatusError as exc:
                    body = ""
                    try:
                        body = exc.response.text[:800]
                    except Exception:
                        pass
                    print(f"  *** FATAL {exc.response.status_code} on {seg} run{run}: {body}")
                    dead[seg] = f"HTTP {exc.response.status_code} run{run}: {body[:200]}"
                    if len(dead) >= MAX_FATAL_SEGMENTS:
                        halted = f"{len(dead)} segments failed fatally ({sorted(dead)})"
                        print(f"  *** HARD HALT: {halted}")
                        break
                    continue
                print(f"  {seg} run{run}: {out.status} calls={out.calls} attempts={out.attempts}")
                if not checked_tpm and out.status == "RECORDED":
                    old.assert_tpm_or_halt(window)
                    checked_tpm = True
            if halted:
                break

    print(f"\n=== {session.summary()} ===")
    if not window.ceiling_observations and budget.used > 0:
        raise SystemExit("HALT: calls made but no rate-limit header observed; TPM unmeasured.")
    if live:
        led = load_ledger()
        attempt = 1 + sum(1 for k in led["sessions"] if k.startswith(f"session{n}-attempt"))
        save_spend(spent + budget.used, {f"session{n}-attempt{attempt}": {
            "guideline_version": ver, "recording_calls": budget.used,
            "catalogue_calls_charged": 0,
            "invocations": len([o for o in session.outcomes if o.status == "RECORDED"]),
            "isolated": dead, "halted": halted}})
        print(f"pass spend: {spent + budget.used}/{PASS_CAP} calls")
    else:
        print(f"mock cassettes written to {root} (NOT the gold root)")
    if halted:
        print("HALTED -- resume only on explicit reviewer approval.")
        return 2
    return 0


# ---------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--session", type=int, choices=range(1, len(SESSIONS) + 1),
                    help="session number; omit for the plan of all five")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--mock-pipeline", action="store_true",
                      help="run the pipeline on a MockTransport into a temp dir (needs the DB)")
    mode.add_argument("--live", action="store_true",
                      help="LIVE recording into the gold root; needs --approval-token")
    ap.add_argument("--approval-token", default=None)
    args = ap.parse_args(argv)

    live = live_gate(args.live, args.approval_token)
    assert_disjoint()
    if live or args.mock_pipeline:
        if args.session is None:
            raise SystemExit("REFUSING: a recording mode needs --session")
        return record_session(args.session, live)

    rows = plan()
    for r in rows:
        if args.session is not None and r["session"] != args.session:
            continue
        print(f"session {r['session']}  {r['version']}  runs {r['runs']}  calls "
              f"{r['calls_min']}/{r['calls_mean']:.0f}/{r['calls_max']} (min/mean/max)  "
              f"sub-cap {r['sub_cap']}  effective cap now {r['effective_cap_now']}")
        for s in r["segments"]:
            print(f"    {s}  est. first-call prompt_tokens {r['est_first_call_prompt_tokens'][s]}"
                  f"  items {', '.join(r['items'][s])}")
    tot = sum(r["runs"] for r in rows)
    print(f"TOTAL runs {tot}; calls {sum(r['calls_min'] for r in rows)}/"
          f"{sum(r['calls_mean'] for r in rows):.0f}/{sum(r['calls_max'] for r in rows)}; "
          f"sub-caps sum {sum(r['sub_cap'] for r in rows)}; pass cap {PASS_CAP} binds; "
          f"spent so far {load_spend()}  [PLAN ONLY -- no call, no write]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
