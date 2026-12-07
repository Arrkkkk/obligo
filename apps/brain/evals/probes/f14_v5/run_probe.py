"""F14 `v5` probe -- recorder. Executes PREREGISTRATION.md; decides nothing.

MOCK IS THE DEFAULT. A live run requires BOTH `--live` AND `--confirm-cap 45`;
anything else runs against an httpx.MockTransport. The reviewer's 2026-12-07
approval (R6) covers building this script and a MOCK dry run ONLY -- live calls
need a separate confirmation, and this module must never be the thing that
quietly makes one.

Fixed by PREREGISTRATION.md, not by this file:

* **Order (§5): controls first.** `C03-192` (negative control) -> `C14-095`
  (F14 target) -> `C11-094` (temporal control) -> `C17-006` -> `C04-017`.
  **A negative control that does not HOLD is a HARD HALT before any other arm.**
* **Cap (§6): 45 calls = the structural ceiling** (15 invocations x at most 1
  extraction + `MAX_REPAIRS = 2` batched repair calls). Enforced by
  `record.Budget`; exhaustion is checked at the start of each run, so if it ever
  fires one of the documented invariants is false.
* **`v5` IS INJECTED, NOT ACTIVATED.** It is read from `f14_v5/v5.yaml` (never
  `prompts/extraction/`), its sha256 is checked against the reviewed fingerprint
  before use, and `registry.yaml` is not touched.
* **Status errors (rule (a), NARROWED by reviewer ruling M1, 2026-12-08, before
  any call).** ONLY an HTTP 400 isolates a segment as §6.1 "unobtainable": it is
  reported, that segment's remaining runs are not attempted, the probe continues,
  and NO request parameter changes. (On `C03-192` this leaves fewer than 3 runs,
  so the negative control is INCOMPLETE and the probe halts.) ANY OTHER status
  error -- 401, 402, 403, 5xx, or a 429 that survives the harness's own retries
  (which the harness returns as a `FAILED` outcome, not an exception) -- HALTS
  the probe immediately. In every case the errored call is charged, and the
  ledger and all recorded cassettes persist. As first built, every non-429
  status error isolated the segment; that was wider than the ruling.
* **The cap is enforced PER REQUEST as well as per run.** `record.Budget` checks
  exhaustion only at the start of a run, so 429 retries inside the last run could
  have carried spend past 45. `CallCap` refuses to send request 46.

Reused from `temporal_v4/run_probe.py` BY IMPORT (that file is not modified):
the structural mock guard `is_mock` (`responses[0].json.id == "dry"`), the TPM
gate `assert_tpm_or_halt` (keyed on non-empty `ceiling_observations`, never on
the pre-seeded `ceiling`), the catalogue check, and `pool_segments`.

THE LEDGER: one key per attempt (`attempt<N>`), MERGED into `_spend.json` rather
than replacing it, and written in a `finally` so it persists on EVERY exit path
-- normal completion, halt, SystemExit from a gate, or an exception. Both ledger
defects in `recordings/batch0506/RESULTS.md` (a replaced ledger; a reused key)
were aggregates that reconciled while a row was lost.
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import importlib.util
import json
import os
import pathlib
import sys
from typing import Callable
from uuid import UUID

import httpx

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / "apps/brain"))
sys.path.insert(0, str(ROOT / "apps/brain/src"))

from evals.harness import record  # noqa: E402
from obligo_brain.prompts import registry as prompt_registry  # noqa: E402


def _load_sibling(probe: str, name: str):
    path = ROOT / f"apps/brain/evals/probes/{probe}/{name}.py"
    spec = importlib.util.spec_from_file_location(f"_{probe}_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T4 = _load_sibling("temporal_v4", "run_probe")

MODEL_ID = T4.MODEL_ID                     # openai/gpt-oss-120b, unchanged
GUIDELINE_VERSION = "v0.68"
PROMPT_VERSION = "v5"
RUNS = 3                                   # temporal_v4's RUNS; PREREGISTRATION §6
CONFIRMED_CAP = 45                         # PREREGISTRATION §6, R6
V5_PATH = HERE / "v5.yaml"
V5_SHA256 = "cf3589ae20b73d82be53681e756154bd37519ccb11a39623cc363076a6c8fa72"
LIVE_ROOT = HERE / "v5"
LIVE_LEDGER = HERE / "_spend.json"

NEGATIVE_CONTROL = "C03-192"
# (segment, doc, role) in PREREGISTRATION §5's order. NOT to be reordered.
ARMS: list[tuple[str, str, str]] = [
    ("C03-192", "C03", "negative_control"),
    ("C14-095", "C14", "f14_target"),
    ("C11-094", "C11", "temporal_control"),
    ("C17-006", "C17", "temporal_target"),
    ("C04-017", "C04", "temporal_target"),
]

# Canned mock reply. `id == "dry"` is what T4.is_mock keys on. The obligor is
# deliberately POPULATED so the negative-control gate HOLDS and a dry run walks
# the whole order; a mock with an empty obligor is how the tests exercise the
# halt instead.
_CANNED = {
    "id": "dry", "object": "chat.completion", "created": 0, "model": MODEL_ID,
    "choices": [{"index": 0, "finish_reason": "stop", "message": {
        "role": "assistant",
        "content": json.dumps({"obligations": [{
            "span_text": "MOCK DRY RUN", "modality": "MUST", "obligor_alias": "MOCK",
            "obligee_alias": "", "action": "PROVIDE", "object_class": "x",
            "object_raw_text": "DRY", "temporal_raw": None,
            "condition_raws": [], "confidence": 0.5}]})}}],
    "usage": {"prompt_tokens": 10, "completion_tokens": 10, "total_tokens": 20},
}

PROVIDER_HOSTS = ("api.groq.com", "groq.com", "api.openai.com", "openai.com")


class CapExceeded(RuntimeError):
    """Raised BEFORE a request that would exceed the cap is sent."""


class CallCap:
    """Counts every request sent through `wrap()`ed transports, across runs AND
    across the harness's 429 retry attempts, and refuses the one that would make
    the cumulative count exceed `cap`. `start` is spend already charged."""

    def __init__(self, cap: int, start: int = 0) -> None:
        self.cap, self.sent = cap, start

    def wrap(self, factory: Callable[[], httpx.BaseTransport]) -> Callable[[], httpx.BaseTransport]:
        cap = self

        class _Guarded(httpx.BaseTransport):
            def __init__(self) -> None:
                self._inner = factory()

            def handle_request(self, request: httpx.Request) -> httpx.Response:
                if cap.sent >= cap.cap:
                    raise CapExceeded(f"request {cap.sent + 1} would exceed the cap of {cap.cap}")
                cap.sent += 1
                return self._inner.handle_request(request)

        return _Guarded


def mock_transport_factory():
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json=_CANNED,
                              headers={"x-ratelimit-limit-tokens": "8000"})
    return httpx.MockTransport(handler)


# --- mode ------------------------------------------------------------------

class LiveRefused(SystemExit):
    pass


def parse_mode(argv: list[str] | None) -> argparse.Namespace:
    """Mock unless BOTH --live and --confirm-cap 45. Refusal happens HERE,
    before any import of a provider, any pool read and any network."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--confirm-cap", type=int, default=None)
    ap.add_argument("--root", type=pathlib.Path, default=None,
                    help="MOCK ONLY: where dry-run cassettes and ledger go")
    args = ap.parse_args(argv)
    if args.live:
        if args.confirm_cap != CONFIRMED_CAP:
            raise LiveRefused(
                f"REFUSING LIVE: --live requires --confirm-cap {CONFIRMED_CAP} "
                f"(got {args.confirm_cap!r}). Mock is the default."
            )
        if args.root is not None:
            raise LiveRefused("REFUSING LIVE: --root is for mock runs only; live writes "
                              f"to {LIVE_ROOT}")
    else:
        if args.root is None:
            args.root = HERE / "_dryrun"
        # Check the paths the mock WRITES (root/v5 and root/_spend.json), not
        # just `root`: a first version compared `root` alone, so `--root <this
        # dir>` would have put dry cassettes straight into the live root.
        live = LIVE_ROOT.resolve()
        cas_root = (args.root / "v5").resolve()
        if (cas_root == live or live in cas_root.parents or cas_root in live.parents
                or (args.root / "_spend.json").resolve() == LIVE_LEDGER.resolve()):
            raise SystemExit("a mock run must NEVER write under the live root")
    return args


# --- guards ----------------------------------------------------------------

def refuse_mocks(root: pathlib.Path) -> None:
    """The live-path guard: any `id == "dry"` cassette under `root` would be
    SKIPPED as already-good by `_already_good`, so the live run refuses to start."""
    stray = [p for p in root.glob("*/run*.json") if T4.is_mock(p)]
    if stray:
        raise SystemExit(
            f"REFUSING TO START: {len(stray)} dry-run cassette(s) in the LIVE root "
            f"would be SKIPPED as already-good: {[str(p) for p in stray[:3]]}"
        )


def check_fingerprint(path: pathlib.Path = V5_PATH) -> str:
    got = hashlib.sha256(path.read_bytes()).hexdigest()
    if got != V5_SHA256:
        raise SystemExit(f"v5.yaml is not the reviewed wording: sha256 {got} != {V5_SHA256}")
    return got


@contextlib.contextmanager
def injected_v5(path: pathlib.Path = V5_PATH):
    """Patch the loader for the extraction task only, exactly as the v4 probes
    did, from `f14_v5/v5.yaml`. Repair keeps its registry default."""
    import yaml
    check_fingerprint(path)
    real_load = prompt_registry.load
    data = yaml.safe_load(path.read_text())
    assert data["version"] == PROMPT_VERSION, data["version"]

    def fake_load(task, *, environment="default"):
        if task != "extraction":
            return real_load(task, environment=environment)
        system, user_template = data["system"], data["user_template"]
        return prompt_registry.Prompt(
            id=data["id"], version=data["version"], created=data["created"],
            system=system, user_template=user_template,
            model_constraints=data["model_constraints"],
            expected_schema=data.get("expected_schema", ""),
            changelog=tuple(data.get("changelog", [])),
            prompt_hash=hashlib.sha256(f"{system}\x00{user_template}".encode()).hexdigest(),
        )

    prompt_registry.load = fake_load
    try:
        yield fake_load("extraction")
    finally:
        prompt_registry.load = real_load


class SocketAudit:
    """Records every Python-level `socket.connect`/`getaddrinfo`, and RAISES on
    any model-provider host. Scope stated rather than implied: libpq (the
    Postgres driver used by the fixtures) opens its sockets in C, so database
    traffic is NOT visible here -- this audits Python-level network use only."""

    def __init__(self) -> None:
        self.connects: list[object] = []
        self.lookups: list[str] = []

    def __enter__(self):
        import socket
        self._socket = socket
        self._orig_connect = socket.socket.connect
        self._orig_gai = socket.getaddrinfo
        audit = self

        def guarded_gai(host, *a, **k):
            h = str(host or "")
            audit.lookups.append(h)
            if any(h == p or h.endswith("." + p) for p in PROVIDER_HOSTS):
                raise RuntimeError(f"BLOCKED: name lookup for model provider {h!r}")
            return audit._orig_gai(host, *a, **k)

        def guarded_connect(sock, address):
            audit.connects.append(address)
            host = address[0] if isinstance(address, tuple) else str(address)
            if any(str(host).endswith(p) for p in PROVIDER_HOSTS):
                raise RuntimeError(f"BLOCKED: connect to model provider {host!r}")
            return audit._orig_connect(sock, address)

        socket.getaddrinfo = guarded_gai
        socket.socket.connect = guarded_connect
        return self

    def __exit__(self, *exc):
        self._socket.getaddrinfo = self._orig_gai
        self._socket.socket.connect = self._orig_connect
        return False


# --- ledger ----------------------------------------------------------------

def save_ledger(path: pathlib.Path, entry: dict) -> str:
    """MERGE, one key per attempt. Returns the key written."""
    prior = json.loads(path.read_text())["attempts"] if path.exists() else {}
    key = f"attempt{1 + sum(1 for k in prior if k.startswith('attempt'))}"
    prior[key] = entry
    total = sum(int(v.get("calls", 0)) for v in prior.values() if not v.get("dry_run"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"live_calls_total": total, "attempts": prior}, indent=2))
    return key


# --- the negative-control gate ---------------------------------------------

def negative_control_holds(root: pathlib.Path) -> tuple[bool, str]:
    """PREREGISTRATION §3, applied to what was just recorded. Delegates to the
    scorer so the gate and the score can never disagree."""
    sp = _load_sibling("f14_v5", "score_probe")
    cas = []
    for run in range(1, RUNS + 1):
        p = root / NEGATIVE_CONTROL / f"run{run}.json"
        if p.exists():
            cas.append(json.loads(p.read_text()))
    verdict, detail = sp.negative_control(cas, expected_runs=RUNS)
    return verdict == "CONTROL HOLDS", f"{verdict}: {detail}"


# --- the executor (pure orchestration; tests drive it directly) -------------

def execute(*, budget: record.Budget, root: pathlib.Path, segments: dict[str, str],
            record_run: Callable[[str, str, int], record.RunOutcome],
            ledger_path: pathlib.Path, dry_run: bool,
            tpm_gate: Callable[[], None] | None = None) -> dict:
    """Runs PREREGISTRATION §5's order. The ledger is written in `finally`."""
    state = {"halted": None, "recorded": 0, "skipped": 0, "unobtainable": {},
             "attempted": [], "tpm_checked": False, "exit": "running"}
    try:
        for seg, _doc, role in ARMS:
            for run in range(1, RUNS + 1):
                if seg in state["unobtainable"]:
                    break
                try:
                    out = record_run(seg, segments[seg], run)
                except record.BudgetExhausted as exc:
                    state["halted"] = f"cap: {exc}"
                    break
                except httpx.HTTPStatusError as exc:
                    code = exc.response.status_code
                    if code == 400:
                        # M1 / rule (a): ONLY a 400 isolates (§6.1 unobtainable,
                        # no parameter changed); the probe continues.
                        body = ""
                        with contextlib.suppress(Exception):
                            body = exc.response.text[:300]
                        state["unobtainable"][seg] = f"HTTP 400 run{run}: {body}"
                        break
                    # M1: any other status error HALTS. Status code only -- the
                    # body is not recorded, so nothing auth-related is echoed.
                    state["halted"] = f"HTTP {code} on {seg} run{run} (M1: non-400 status error halts)"
                    break
                state["attempted"].append((seg, run, out.status, out.calls))
                if out.status == "RECORDED":
                    state["recorded"] += 1
                    if tpm_gate is not None and not state["tpm_checked"]:
                        tpm_gate()
                        state["tpm_checked"] = True
                elif out.status == "SKIPPED":
                    state["skipped"] += 1
                elif out.status == "FAILED":
                    # The harness returns FAILED only when a 429 survives its own
                    # retries (record.py). M1: that HALTS, it does not isolate.
                    state["halted"] = f"HTTP 429 survived the harness's retries on {seg} run{run}: {out.detail}"
                    break
            if state["halted"]:
                break
            if role == "negative_control":
                ok, why = negative_control_holds(root)
                state["negative_control"] = why
                if not ok:
                    state["halted"] = f"negative control did not HOLD -- {why}"
                    break
        state["exit"] = "halted" if state["halted"] else "complete"
        return state
    except BaseException as exc:
        state["exit"] = f"exception: {type(exc).__name__}: {exc}"
        raise
    finally:
        state["calls"] = budget.used
        state["cap"] = budget.max_calls
        state["dry_run"] = dry_run
        state["ledger_key"] = save_ledger(ledger_path, {
            "calls": budget.used, "cap": budget.max_calls, "dry_run": dry_run,
            "prompt_version": PROMPT_VERSION, "guideline_version": GUIDELINE_VERSION,
            "recorded": state["recorded"], "skipped": state["skipped"],
            "unobtainable": state["unobtainable"], "halted": state["halted"],
            "exit": state["exit"], "attempted": state["attempted"],
        })


# --- main --------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    args = parse_mode(argv)               # refuses live BEFORE anything else
    live = bool(args.live)
    root = LIVE_ROOT if live else args.root / "v5"
    ledger = LIVE_LEDGER if live else args.root / "_spend.json"
    check_fingerprint()

    segments = T4.pool_segments()
    for seg, _, _ in ARMS:
        assert seg in segments, f"{seg} not in the pool"

    if live:
        refuse_mocks(root)
        T4.catalogue_check()
        transport_factory = lambda: httpx.HTTPTransport()  # noqa: E731
    else:
        # The adapter refuses to build a request without GROQ_API_KEY. The dry
        # run is launched with provider keys REMOVED, so a non-secret placeholder
        # is set in-process; a real provider would reject it, and the mock
        # transport never sends it anywhere.
        os.environ.setdefault("GROQ_API_KEY", "dry-run-placeholder-not-a-key")
        transport_factory = mock_transport_factory

    from evals.harness import fixtures, ratelimit

    per_doc: dict[str, list[tuple[str, str]]] = {}
    for seg, doc, _ in ARMS:
        per_doc.setdefault(doc, []).append((seg, segments[seg]))

    budget = record.Budget(max_calls=CONFIRMED_CAP)
    window = ratelimit.TokenWindow()
    call_cap = CallCap(CONFIRMED_CAP, start=budget.used)
    transport_factory = call_cap.wrap(transport_factory)
    print(f"mode: {'LIVE' if live else 'MOCK'}; cap {CONFIRMED_CAP}; root {root}")
    with fixtures.document_fixtures(per_doc) as fx, injected_v5() as p:
        print(f"prompt injected: extraction {p.version} (hash {p.prompt_hash[:12]})")
        doc_of = {s: d for s, d, _ in ARMS}

        def invoke(segment_id: str, chat_model):
            from obligo_brain.graphs.pipeline import run_pipeline
            from obligo_brain.platform.tenancy.context import TenantContext
            doc = doc_of[segment_id]
            TenantContext.set(UUID(str(fx[doc].org_id)))
            try:
                return run_pipeline(str(fx[doc].segment_uuids[segment_id]),
                                    str(fx[doc].org_id), chat_model=chat_model)
            finally:
                TenantContext.clear()

        session = record.RecordingSession(
            budget=budget, window=window, invoke=invoke,
            transport_factory=transport_factory, model_id=MODEL_ID,
            prompt_version=PROMPT_VERSION, guideline_version=GUIDELINE_VERSION,
            root=root,
        )
        state = execute(budget=budget, root=root, segments=segments,
                        record_run=session.record_run, ledger_path=ledger,
                        dry_run=not live, tpm_gate=lambda: T4.assert_tpm_or_halt(window))
    print(json.dumps({k: v for k, v in state.items() if k != "attempted"}, indent=1, default=str))
    return 2 if state["halted"] else 0


if __name__ == "__main__":
    sys.exit(main())
