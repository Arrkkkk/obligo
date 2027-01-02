"""Records the GOLD after-change pass: 26 segments, 78 runs, cap 234, policy "flag" (2027-01-01).

2027-01-01: copy of `../batch08_after/run_recording.py`, edited only for the gold
after-change pass. PRE-REGISTERED in `PREREGISTRATION.md` (same directory),
committed before this file; that document is the authority on scope, caps and
reading rules.

DEFAULT BEHAVIOUR IS A PLAN-ONLY DRY RUN, as in the template.

* `--copy-unaffected` is OFFLINE: no model call, no provider, no corpus import,
  no database. It byte-copies every gold cassette of a segment NOT in scope from
  the gold root into `ROOT_GOLD_AFTER`, refuses to overwrite anything, checks
  every header against the committed items, re-reads every copy byte-for-byte,
  and never fills a missing run.
* `--mock-pipeline` runs the real pipeline, under `unmapped_temporal_policy="flag"`,
  against a MockTransport into a temporary directory (corpus pool + database).
* `--live` records into `ROOT_GOLD_AFTER` only, with `--approval-token` equal to
  the single `APPROVAL_TOKEN:` line of the committed PREREGISTRATION.md; zero
  lines refuse, and `PENDING` refuses.

Differences from the batch 8 after-fix recorder: 8 sessions (one per stamp,
cu12 precedent) over the 26 affected segments; 4 mixed-stamp exemptions;
own ledger `_spend_gold_after.json`, pass `gold-after-change`, cap 234; own
root; the batch08_after root is refused too; MAX_FATAL_SEGMENTS 5; the root
guard also admits the byte-copied cassettes of the unaffected segments.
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
ROOT_BASELINE = EVALS / "cassettes" / "batch08_baseline"   # the baseline pass's root: REFUSED here
ROOT_B8_AFTER = EVALS / "cassettes" / "batch08_after"      # the batch 8 after-fix root: REFUSED here
ROOT_GOLD_AFTER = EVALS / "cassettes" / "gold_after"       # 2027-01-01: this pass's own root
PREREG = HERE / "PREREGISTRATION.md"
POLICY = "flag"                                            # unmapped_temporal_policy for this pass
MARKER_NAME = "_policy_marker.json"   # must equal evals.harness.run_scoring.POLICY_MARKER_NAME

MODEL_ID = "openai/gpt-oss-120b"
PROMPT_VERSION = "v3"
RUNS = 3
PASS_CAP = 234
EXPECTED_TPM = 8_000
SPEND_FILE = HERE / "_spend_gold_after.json"
PASS_NAME = "gold-after-change"
MAX_FATAL_SEGMENTS = 5          # proposed in the pre-registration §5 (about 2 of 6, scaled to 26)
KNOWN_FATAL: dict[str, str] = {}

# (guideline_version, sub_cap, [segment_id, ...]) -- reviewer's order (S1, S2).
SESSIONS: list[tuple[str, int, list[str]]] = [
    ("v0.28", 54, ["C04-087", "C11-094", "C14-076", "C17-021", "E03-005", "E07-010"]),
    ("v0.38", 9, ["C22-022"]),
    ("v0.41", 45, ["C02-045", "C05-027", "C13-017", "C13-041", "C14-044"]),
    ("v0.48", 9, ["C04-117"]),
    ("v0.62", 18, ["C02-047", "C04-072"]),
    ("v0.64", 9, ["E02-006"]),
    ("v0.65", 18, ["C10-025", "E03-022"]),
    ("v0.68", 72, ["C04-017", "C04-045", "C04-063", "C06-018", "C14-040", "C14-080",
                   "C17-006", "C20-005"]),
]
# 2026-12-31: no segment may carry mixed item stamps in this pass.
# Each mixed segment is recorded at its existing gold cassette stamp (pre-registration §2).
MIXED_STAMP_EXEMPTIONS: dict[str, tuple[str, dict[str, str]]] = {
    "C04-117": ("v0.48", {"C04-01": "v0.28", "C04-02": "v0.48", "C04-06": "v0.53"}),
    "C11-094": ("v0.28", {"C11-01": "v0.28", "C11-02": "v0.53", "C11-03": "v0.55"}),
    "C14-076": ("v0.28", {"C14-01": "v0.28", "C14-02": "v0.28", "C14-06": "v0.57"}),
    "E02-006": ("v0.64", {"E02-01": "v0.64", "E02-02": "v0.65"}),
}
# 2027-01-01: the pass is exactly these six segments x RUNS; anything else refuses.
EXPECTED_SEGMENTS = (
    "C02-045", "C02-047", "C04-017", "C04-045", "C04-063", "C04-072", "C04-087", "C04-117",
    "C05-027", "C06-018", "C10-025", "C11-094", "C13-017", "C13-041", "C14-040", "C14-044",
    "C14-076", "C14-080", "C17-006", "C17-021", "C20-005", "C22-022", "E02-006", "E03-005",
    "E03-022", "E07-010",
)
EXPECTED_RUNS = 3

# 2027-01-02: make-up sessions, selected by ABSENCE only (pre-registration amendment).
# Explicit (segment, run) lists, recorded in this order; inside the 78 pre-registered
# runs, so the pass cap stays PASS_CAP. Separately gated by the MAKEUP_TOKEN line.
MAKEUP_SESSIONS: dict[int, tuple[str, int, list[tuple[str, int]]]] = {
    9: ("v0.28", 9, [("C17-021", 1), ("C17-021", 2), ("C17-021", 3)]),
    10: ("v0.68", 15, [("C06-018", 3), ("C14-040", 3), ("C14-080", 3), ("C17-006", 3),
                       ("C20-005", 3)]),
}
MAKEUP_CAP = 24


def assert_makeup_scope(makeup=MAKEUP_SESSIONS, sessions=SESSIONS) -> None:
    """Make-up scope is exactly 8 runs, sub-caps summing to MAKEUP_CAP, each run at
    its segment's main-session stamp and inside the pre-registered runs."""
    stamp = {seg: ver for ver, _, ss in sessions for seg in ss}
    pairs = [pr for _, _, prs in makeup.values() for pr in prs]
    if sorted(makeup) != [9, 10] or len(pairs) != 8 or len(set(pairs)) != 8:
        raise SystemExit(f"REFUSING: make-up scope must be sessions 9, 10 with 8 runs, got {makeup}")
    if sum(sub for _, sub, _ in makeup.values()) != MAKEUP_CAP:
        raise SystemExit(f"REFUSING: make-up sub-caps must sum to {MAKEUP_CAP}")
    for ver, _, prs in makeup.values():
        for seg, run in prs:
            if seg not in EXPECTED_SEGMENTS or not 1 <= run <= EXPECTED_RUNS or stamp[seg] != ver:
                raise SystemExit(f"REFUSING: make-up run {seg} run{run} at {ver} is out of scope")


def session_spec(n: int, sessions=SESSIONS, makeup=MAKEUP_SESSIONS):
    """(guideline_version, sub_cap, segments, [(segment, run), ...]) in recording order.
    Sessions 1-8: run-by-run over their segments, exactly as before."""
    if n in makeup:
        ver, sub, pairs = makeup[n]
        return ver, sub, list(dict.fromkeys(seg for seg, _ in pairs)), list(pairs)
    ver, sub, segs = sessions[n - 1]
    return ver, sub, list(segs), [(seg, run) for run in range(1, RUNS + 1) for seg in segs]


def assert_scope(sessions=SESSIONS, runs: int = RUNS) -> None:
    segs = [s for _, _, ss in sessions for s in ss]
    if sorted(segs) != sorted(EXPECTED_SEGMENTS) or len(segs) != len(EXPECTED_SEGMENTS):
        raise SystemExit(f"REFUSING: pass scope must be exactly {list(EXPECTED_SEGMENTS)}, "
                         f"got {segs}")
    if runs != EXPECTED_RUNS:
        raise SystemExit(f"REFUSING: pass must record exactly {EXPECTED_RUNS} runs, got {runs}")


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
        return {"pass": PASS_NAME, "pass_cap": PASS_CAP, "pass_calls_used": 0, "sessions": {}}
    led = json.loads(path.read_text())
    if led.get("pass") != PASS_NAME or int(led.get("pass_cap", -1)) != PASS_CAP:
        raise SystemExit(
            f"REFUSING: {path} is not this pass's ledger (pass={led.get('pass')!r}, "
            f"pass_cap={led.get('pass_cap')!r}); no other pass's ledger is ever mixed in."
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


_MAKEUP_LINE = re.compile(r"^MAKEUP_TOKEN: (\S+)\s*$", re.M)


def read_makeup_token(prereg: pathlib.Path = PREREG) -> str:
    """2027-01-02: the make-up sessions' own token line; never the APPROVAL_TOKEN line."""
    hits = _MAKEUP_LINE.findall(prereg.read_text())
    if len(hits) != 1:
        raise SystemExit(f"REFUSING: expected exactly one MAKEUP_TOKEN line in {prereg}, "
                         f"found {len(hits)}")
    if hits[0] == "PENDING":
        raise SystemExit("REFUSING LIVE: the MAKEUP_TOKEN line is PENDING")
    return hits[0]


def live_gate(live: bool, token: str | None, prereg: pathlib.Path = PREREG,
              session: int | None = None) -> bool:
    """True only for an explicitly requested live run with the pre-registered token.
    Sessions 1-8 match the APPROVAL_TOKEN line only; make-up sessions the MAKEUP_TOKEN
    line only."""
    if not live:
        if token is not None:
            raise SystemExit("REFUSING: --approval-token given without --live")
        return False
    if not token:
        raise SystemExit("REFUSING LIVE: --live requires --approval-token")
    if token == "PENDING":   # 2026-12-31: belt and braces; PENDING is never a token
        raise SystemExit("REFUSING LIVE: PENDING is not an approval token")
    want = (read_makeup_token(prereg) if session in MAKEUP_SESSIONS
            else read_approval_token(prereg))
    if token != want:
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
                    f"{seg}: mixed-stamp exemption expects {want_items} at {want_ver}, "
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


def plan_makeup(cpr: list[int], makeup=MAKEUP_SESSIONS,
                ledger_path: pathlib.Path = SPEND_FILE) -> list[dict]:
    """Plan rows for the make-up sessions; `cpr` is calls per run from the gold basis."""
    spent = load_spend(ledger_path)
    mean = statistics.mean(cpr)
    rows = []
    for n, (ver, sub, pairs) in sorted(makeup.items()):
        rows.append({
            "session": n, "version": ver, "pairs": list(pairs), "runs": len(pairs),
            "calls_min": len(pairs) * min(cpr), "calls_mean": len(pairs) * mean,
            "calls_max": len(pairs) * max(cpr), "sub_cap": sub,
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


def guard_foreign_cassettes(segs: list[str], ver: str,
                            root: pathlib.Path | None = None) -> None:
    root = ROOT_GOLD_AFTER if root is None else root
    bad = []
    for seg in segs:
        for p in sorted((root / seg).glob("run*.json")):
            c = json.loads(p.read_text())
            if (c["guideline_version"], c["prompt_version"], c["model_id"]) != (
                    ver, PROMPT_VERSION, MODEL_ID):
                bad.append(f"{p.relative_to(root.parent)} ({c['guideline_version']}, "
                           f"{c['prompt_version']}, {c['model_id']})")
    if bad:
        raise SystemExit(f"REFUSING: foreign cassette(s) in scope would be overwritten: {bad}")


def guard_after_root_no_mock(root: pathlib.Path | None = None) -> None:
    """The gold-root mock guard, applied to this pass's own root."""
    root = ROOT_GOLD_AFTER if root is None else root
    old = _batch0506()
    stray = [p for p in root.glob("*/run*.json") if old._is_mock(p)]
    if stray:
        raise SystemExit(f"REFUSING TO START: {len(stray)} dry-run cassette(s) in the gold_after root")


def marker_payload() -> dict:
    return {"pass": PASS_NAME, "unmapped_temporal_policy": POLICY}


def guard_root(root: pathlib.Path | None = None, gold: pathlib.Path | None = None) -> None:
    """2027-01-01: refuse the gold or baseline root; refuse a marker for another
    policy or pass; refuse any file that is neither the marker nor a scope
    cassette (anything left by a previous or different pass)."""
    root = ROOT_GOLD_AFTER if root is None else root
    gold = GOLD if gold is None else gold
    r = root.resolve()
    if r in (GOLD.resolve(), gold.resolve(), ROOT_BASELINE.resolve(), ROOT_B8_AFTER.resolve()):
        raise SystemExit(f"REFUSING: {root} is the gold, baseline or batch08_after root, "
                         "not this pass's root")
    if not root.exists():
        return
    marker = root / MARKER_NAME
    if marker.exists():
        try:
            got = json.loads(marker.read_text())
        except json.JSONDecodeError:
            raise SystemExit(f"REFUSING: unreadable policy marker {marker}")
        if got != marker_payload():
            raise SystemExit(f"REFUSING: policy marker {marker} is {got}, "
                             f"this pass is {marker_payload()}")
    allowed = {(seg, f"run{n}.json") for seg in EXPECTED_SEGMENTS
               for n in range(1, EXPECTED_RUNS + 1)}
    # plus the byte-copied cassettes: exactly the unaffected gold files that exist
    allowed |= {(seg, name) for seg, name in unaffected_gold_files(gold)}
    allowed_dirs = {seg for seg, _ in allowed}
    stray = []
    for p in sorted(root.rglob("*")):
        if p.is_dir():
            if p.parent == root and p.name in allowed_dirs:
                continue
            stray.append(str(p.relative_to(root)))
            continue
        rel = p.relative_to(root).parts
        if rel == (MARKER_NAME,) or (len(rel) == 2 and (rel[0], rel[1]) in allowed):
            continue
        stray.append(str(p.relative_to(root)))
    if stray:
        raise SystemExit(f"REFUSING: {len(stray)} file(s) in {root} are not this pass's: {stray}")


def unaffected_gold_files(gold: pathlib.Path | None = None) -> list[tuple[str, str]]:
    """(segment_id, runN.json) for every gold cassette of a segment NOT in scope.
    Only names are listed; nothing is read. A missing run is simply absent."""
    gold = GOLD if gold is None else gold
    if not gold.exists():
        return []
    return sorted((d.name, p.name) for d in gold.iterdir()
                  if d.is_dir() and d.name not in EXPECTED_SEGMENTS
                  for p in d.glob("run*.json"))


def write_marker(root: pathlib.Path | None = None,
                 gold: pathlib.Path | None = None) -> pathlib.Path:
    """Writes this pass's policy marker. Refuses to overwrite a different one."""
    root = ROOT_GOLD_AFTER if root is None else root
    guard_root(root, gold)
    root.mkdir(parents=True, exist_ok=True)
    marker = root / MARKER_NAME
    if not marker.exists():
        marker.write_text(json.dumps(marker_payload(), indent=2, sort_keys=True) + "\n")
    return marker


def guard_no_resume(segs: list[str], n: int, root: pathlib.Path | None = None,
                    ledger_path: pathlib.Path | None = None) -> None:
    """2026-12-31 no-resume ruling, applied PER SESSION (2027-01-02): a halted
    session is never continued under the same token. A live start of session `n`
    refuses if the root already holds a cassette for one of this session's own
    segments, or if the ledger already has an entry or spend for session `n`.
    Other sessions' cassettes and ledger spend do not refuse."""
    root = ROOT_GOLD_AFTER if root is None else root
    path = SPEND_FILE if ledger_path is None else ledger_path
    led = load_ledger(path)
    n_cas = sum(len(list((root / seg).glob("run*.json"))) for seg in segs)
    n_inv = len([k for k in led["sessions"] if k.startswith(f"session{n}-")])
    used = prior_spend_this_session(n, path)
    if n_cas or n_inv or used > 0:
        raise SystemExit(f"REFUSING LIVE (no resume): session {n}: {n_cas} cassette(s) "
                         f"in root, {n_inv} ledger invocation(s), {used} call(s) used")


def guard_makeup_preconditions(n: int, root: pathlib.Path | None = None,
                               makeup=MAKEUP_SESSIONS) -> None:
    """2027-01-02: a make-up session starts only from the exact state it was
    pre-registered against. Session 9: no directory for its segment. Session 10:
    runs before the make-up run present, the make-up run absent."""
    root = ROOT_GOLD_AFTER if root is None else root
    _, _, pairs = makeup[n]
    first: dict[str, int] = {}
    for seg, run in pairs:
        first[seg] = min(run, first.get(seg, run))
    bad = []
    for seg, run in first.items():
        if run == 1:
            if (root / seg).exists():
                bad.append(f"{seg}: directory exists")
            continue
        have = {p.name for p in (root / seg).glob("run*.json")}
        want = {f"run{k}.json" for k in range(1, run)}
        if have != want:
            bad.append(f"{seg}: holds {sorted(have)}, expected {sorted(want)}")
    if bad:
        raise SystemExit(f"REFUSING LIVE: session {n} preconditions do not hold: {bad}")


def guard_makeup_no_resume(n: int, root: pathlib.Path | None = None,
                           ledger_path: pathlib.Path | None = None,
                           makeup=MAKEUP_SESSIONS) -> None:
    """Per-session no-resume for a make-up session: refuses on its own (segment, run)
    cassettes, or on a ledger entry or spend under its own `session{n}-` prefix."""
    root = ROOT_GOLD_AFTER if root is None else root
    path = SPEND_FILE if ledger_path is None else ledger_path
    led = load_ledger(path)
    _, _, pairs = makeup[n]
    n_cas = sum((root / seg / f"run{run}.json").exists() for seg, run in pairs)
    n_inv = len([k for k in led["sessions"] if k.startswith(f"session{n}-")])
    used = prior_spend_this_session(n, path)
    if n_cas or n_inv or used > 0:
        raise SystemExit(f"REFUSING LIVE (no resume): session {n}: {n_cas} cassette(s) "
                         f"in root, {n_inv} ledger invocation(s), {used} call(s) used")


def write_session_entry(n: int, ver: str, spent: int, used: int, invocations: int,
                        dead: dict, halted: str | None,
                        path: pathlib.Path | None = None) -> int:
    """Writes this session's ledger entry (the same fields as before); returns the
    new pass total."""
    path = SPEND_FILE if path is None else path
    led = load_ledger(path)
    attempt = 1 + sum(1 for k in led["sessions"] if k.startswith(f"session{n}-attempt"))
    save_spend(spent + used, {f"session{n}-attempt{attempt}": {
        "guideline_version": ver, "recording_calls": used,
        "catalogue_calls_charged": 0,
        "invocations": invocations,
        "isolated": dead, "halted": halted}}, path)
    return spent + used


def run_then_record_ledger(body, progress, n: int, ver: str, spent: int, live: bool,
                           path: pathlib.Path | None = None):
    """2027-01-02: runs `body()`. If it raises while live, this session's ledger
    entry is still written (calls and invocations so far; `halted` is the exception
    CLASS NAME only, no message), then the exception is re-raised."""
    try:
        return body()
    except BaseException as exc:
        if live:
            used, invocations, dead = progress()
            write_session_entry(n, ver, spent, used, invocations, dead,
                                type(exc).__name__, path)
        raise


_HEADER = ("segment_id", "run", "model_id", "prompt_version", "segment_sha256",
           "guideline_version")


def copy_unaffected(gold: pathlib.Path | None = None, root: pathlib.Path | None = None,
                    items: dict | None = None) -> dict:
    """OFFLINE byte-copy of the unaffected segments' gold cassettes into this pass's
    root (pre-registration §4). No model call, no provider, no corpus, no database.

    Refuses BEFORE writing anything if any destination exists or any header
    disagrees with the committed items (segment_id, run, model_id, prompt_version,
    segment_sha256). guideline_version is disclosed by count, not refused (F16).
    After copying, every copy is re-read and must equal its source byte-for-byte.
    Never fills a missing run. Returns counts only."""
    import hashlib
    gold = GOLD if gold is None else gold
    root = ROOT_GOLD_AFTER if root is None else root
    items = items if items is not None else load_items()
    guard_root(root, gold)
    seg_sha: dict[str, str] = {}
    seg_vers: dict[str, set[str]] = {}
    for d in items.values():
        seg_sha.setdefault(d["segment_id"],
                           hashlib.sha256(d["segment_text"].encode("utf-8")).hexdigest())
        seg_vers.setdefault(d["segment_id"], set()).add(d["guideline_version"])
    plan_: list[tuple[pathlib.Path, pathlib.Path]] = []
    problems: list[str] = []
    gv = {"all": 0, "some": 0, "none": 0}
    for seg, name in unaffected_gold_files(gold):
        src, dst = gold / seg / name, root / seg / name
        if dst.exists():
            problems.append(f"{seg}/{name}: destination exists")
            continue
        h = json.loads(src.read_text())
        missing = [k for k in _HEADER if k not in h]
        if missing:
            problems.append(f"{seg}/{name}: header lacks {missing}")
            continue
        if seg not in seg_sha:
            problems.append(f"{seg}/{name}: no committed item for this segment")
            continue
        if (h["segment_id"], int(h["run"])) != (seg, int(name[3:-5])):
            problems.append(f"{seg}/{name}: segment_id/run disagree with the path")
        if (h["model_id"], h["prompt_version"]) != (MODEL_ID, PROMPT_VERSION):
            problems.append(f"{seg}/{name}: model_id/prompt_version mismatch")
        if h["segment_sha256"] != seg_sha[seg]:
            problems.append(f"{seg}/{name}: segment_sha256 mismatch")
        vs = seg_vers[seg]
        gv["all" if vs == {h["guideline_version"]} else
           "some" if h["guideline_version"] in vs else "none"] += 1
        plan_.append((src, dst))
    if problems:
        raise SystemExit(f"REFUSING COPY: {len(problems)} problem(s), nothing written: {problems}")
    write_marker(root, gold)
    for src, dst in plan_:
        dst.parent.mkdir(parents=True, exist_ok=True)
        with open(dst, "xb") as fh:               # "x": never overwrite
            fh.write(src.read_bytes())
    bad = [str(dst.relative_to(root)) for src, dst in plan_
           if dst.read_bytes() != src.read_bytes()]
    if bad:
        raise SystemExit(f"REFUSING: {len(bad)} copied file(s) differ from source: {bad}")
    return {"copied": len(plan_), "segments": len({d.parent.name for _, d in plan_}),
            "guideline_version_matches_all_items": gv["all"],
            "guideline_version_matches_some_items": gv["some"],
            "guideline_version_matches_no_item": gv["none"]}


def live_root() -> pathlib.Path:
    """The live cassette root: always ROOT_GOLD_AFTER, never the gold or baseline root."""
    return ROOT_GOLD_AFTER


def record_session(n: int, live: bool) -> int:
    import tempfile
    from uuid import UUID

    import httpx

    sys.path.insert(0, str(ROOT / "apps/brain"))
    sys.path.insert(0, str(ROOT / "apps/brain/src"))
    from evals.harness import fixtures, ratelimit, record
    from obligo_brain.prompts import registry as prompt_registry

    old = _batch0506()
    ver, sub_cap, segs, pairs = session_spec(n)
    makeup = n in MAKEUP_SESSIONS
    assert_scope()
    assert_disjoint()
    assert_makeup_scope()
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
        guard_root()
        guard_after_root_no_mock()
        guard_foreign_cassettes(segs, ver)
        if makeup:
            guard_makeup_preconditions(n)
            guard_makeup_no_resume(n)
        else:
            guard_no_resume(segs, n)
        spent, prior = load_spend(), prior_spend_this_session(n)
    else:
        spent, prior = 0, 0
    effective = effective_cap(sub_cap, prior, spent)
    shape = (f"make-up, {len(pairs)} runs {pairs}" if makeup
             else f"{len(segs)} segments x {RUNS} runs")
    print(f"session {n}: guideline {ver}, {shape}; sub-cap {sub_cap} "
          f"- {prior} = {sub_cap - prior}; pass cap {PASS_CAP} - {spent} = {PASS_CAP - spent} "
          f"-> EFFECTIVE CAP {effective}  [{'LIVE' if live else 'MOCK PIPELINE, no provider'}]")
    if effective <= 0:
        raise SystemExit("HALT: cap reached. No resume; a top-up is its own pass.")
    root = live_root() if live else pathlib.Path(tempfile.mkdtemp(prefix="gold_after_mock_"))
    write_marker(root)                   # before the first call, provider request included
    if live:
        old.catalogue_check()            # GET /openai/v1/models -- a provider request

    budget = record.Budget(max_calls=effective)
    window = ratelimit.TokenWindow()
    transport_factory = (lambda: httpx.HTTPTransport()) if live else old.mock_transport_factory
    per_doc: dict[str, list[tuple[str, str]]] = {}
    for seg in segs:
        per_doc.setdefault(doc_of(seg), []).append((seg, segments[seg]))

    halted = None
    dead: dict[str, str] = dict(KNOWN_FATAL)
    state: dict = {"session": None}

    def body():
        nonlocal halted
        with fixtures.document_fixtures(per_doc) as fx:
            def invoke(segment_id: str, chat_model):
                from obligo_brain.graphs.pipeline import run_pipeline
                from obligo_brain.platform.tenancy.context import TenantContext
                f = fx[doc_of(segment_id)]
                TenantContext.set(UUID(str(f.org_id)))
                try:
                    return run_pipeline(str(f.segment_uuids[segment_id]), str(f.org_id),
                                        chat_model=chat_model, unmapped_temporal_policy=POLICY)
                finally:
                    TenantContext.clear()

            session = record.RecordingSession(
                budget=budget, window=window, invoke=invoke, transport_factory=transport_factory,
                model_id=MODEL_ID, prompt_version=PROMPT_VERSION, guideline_version=ver, root=root,
            )
            state["session"] = session
            checked_tpm = False
            for seg, run in pairs:          # run-by-run order, as the nested loop was
                if seg in dead:
                    continue
                try:
                    out = session.record_run(seg, segments[seg], run)
                except record.BudgetExhausted as exc:
                    halted = str(exc)
                    print(f"  *** HARD HALT: {exc}")
                    break
                except httpx.HTTPStatusError as exc:
                    body_ = ""
                    try:
                        body_ = exc.response.text[:800]
                    except Exception:
                        pass
                    print(f"  *** FATAL {exc.response.status_code} on {seg} run{run}: {body_}")
                    dead[seg] = f"HTTP {exc.response.status_code} run{run}: {body_[:200]}"
                    if len(dead) >= MAX_FATAL_SEGMENTS:
                        halted = f"{len(dead)} segments failed fatally ({sorted(dead)})"
                        print(f"  *** HARD HALT: {halted}")
                        break
                    continue
                print(f"  {seg} run{run}: {out.status} calls={out.calls} attempts={out.attempts}")
                if not checked_tpm and out.status == "RECORDED":
                    old.assert_tpm_or_halt(window)
                    checked_tpm = True

    def progress():
        sess = state["session"]
        inv = 0 if sess is None else len([o for o in sess.outcomes if o.status == "RECORDED"])
        return budget.used, inv, dead

    run_then_record_ledger(body, progress, n, ver, spent, live)
    session = state["session"]

    print(f"\n=== {session.summary()} ===")
    if not window.ceiling_observations and budget.used > 0:
        raise SystemExit("HALT: calls made but no rate-limit header observed; TPM unmeasured.")
    if live:
        write_session_entry(n, ver, spent, budget.used,
                            len([o for o in session.outcomes if o.status == "RECORDED"]),
                            dead, halted)
        print(f"pass spend: {spent + budget.used}/{PASS_CAP} calls")
    else:
        print(f"mock cassettes written to {root} (NOT a committed root)")
    if halted:
        print("HALTED -- this pass is not resumed; any top-up is its own pass.")
        return 2
    return 0


# ---------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--session", type=int,
                    choices=range(1, len(SESSIONS) + len(MAKEUP_SESSIONS) + 1),
                    help="session number; omit for the plan of all sessions")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--mock-pipeline", action="store_true",
                      help="run the pipeline on a MockTransport into a temp dir (needs the DB)")
    mode.add_argument("--live", action="store_true",
                      help="LIVE recording into the gold_after root; needs --approval-token")
    mode.add_argument("--copy-unaffected", action="store_true",
                      help="OFFLINE byte-copy of the unaffected gold segments into the gold_after root")
    ap.add_argument("--approval-token", default=None)
    args = ap.parse_args(argv)

    live = live_gate(args.live, args.approval_token, session=args.session)
    assert_scope()
    assert_disjoint()
    assert_makeup_scope()
    if args.copy_unaffected:
        if args.session is not None:
            raise SystemExit("REFUSING: --copy-unaffected takes no --session")
        counts = copy_unaffected()
        print(f"copy-unaffected: {counts}  [OFFLINE -- no call]")
        return 0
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
    cpr, _ = recorded_basis()
    mrows = plan_makeup(cpr)
    for r in mrows:
        if args.session is not None and r["session"] != args.session:
            continue
        print(f"session {r['session']}  {r['version']}  make-up runs {r['runs']}  calls "
              f"{r['calls_min']}/{r['calls_mean']:.0f}/{r['calls_max']} (min/mean/max)  "
              f"sub-cap {r['sub_cap']}  effective cap now {r['effective_cap_now']}")
        for seg, run in r["pairs"]:
            print(f"    {seg}  run{run}")
    print(f"MAKE-UP runs {sum(r['runs'] for r in mrows)}; sub-caps sum "
          f"{sum(r['sub_cap'] for r in mrows)} (cap {MAKEUP_CAP}); inside pass cap {PASS_CAP}  "
          f"[PLAN ONLY -- no call, no write]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
