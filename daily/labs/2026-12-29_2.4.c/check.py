"""Checks for gap lab 2.4.c (netchange). Plays the MCP client and reads the trails.

    python check.py              Tasks 1-4 (Task 3 also starts server.py over stdio)
    python check.py 2 4 -v       some tasks; -v prints log messages and audit lines
    python check.py --http       Task 2 over HTTP: start `python server.py --http` first

Exam pins: fastmcp 3.2.4, mcp 1.27.1. Each scenario starts from inventory.json.
"""

import asyncio
import contextlib
import datetime as dt
import hashlib
import json
import logging
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TMP = Path(tempfile.mkdtemp(prefix="netchange-check-"))
os.environ["NETCHANGE_AUDIT"] = str(TMP / "import-audit.jsonl")
os.environ["NETCHANGE_OPS_LOG"] = str(TMP / "import-ops.log")
os.environ.setdefault("FASTMCP_LOG_LEVEL", "CRITICAL")
os.environ.setdefault("FASTMCP_SHOW_SERVER_BANNER", "false")
sys.path.insert(0, str(HERE))

from fastmcp import Client  # noqa: E402
from fastmcp.client.transports import PythonStdioTransport  # noqa: E402
from mcp.types import Implementation  # noqa: E402

import audit_store  # noqa: E402
import server as srv  # noqa: E402
from ops_logging import setup_ops_logging  # noqa: E402

VERBOSE = "-v" in sys.argv
INFO = Implementation(name="check.py", version="1.0")
SECRET = "N3tW0rk-RO-7731"
RESULTS: list[tuple[str, bool, str]] = []


def record(name: str, ok: bool, why: str = "") -> None:
    RESULTS.append((name, ok, why))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + ("" if ok else f"\n      -> {why}"))


def fresh(tag: str) -> Path:
    """Reset inventory and point the server at an empty audit file."""
    srv.reset()
    path = TMP / f"{tag}.jsonl"
    path.unlink(missing_ok=True)
    srv.AUDIT = audit_store.AuditStore(path)
    return path


def as_user(user: str | None) -> None:
    if user is None:
        os.environ.pop("NETCHANGE_USER", None)
    else:
        os.environ["NETCHANGE_USER"] = user


async def run(calls, level=None, transport=None, auth=None):
    """Run (tool, args) calls in one session. Returns (results, log messages, session id)."""
    logs, results = [], []

    async def on_log(m):
        logs.append(m)
        if VERBOSE:
            print(f"      log {m.level:<8} {m.logger}: {json.dumps(m.data)}")

    client = Client(transport or srv.mcp, log_handler=on_log, client_info=INFO, auth=auth)
    async with client:
        if level:
            await client.set_logging_level(level)
        for tool, args in calls:
            results.append(await client.call_tool(tool, args, raise_on_error=False))
        sid = client.transport.get_session_id() if hasattr(client.transport, "get_session_id") else None
    return results, logs, sid


def text(result) -> str:
    return " ".join(getattr(c, "text", "") for c in result.content)


def data(m) -> dict:
    return m.data if isinstance(m.data, dict) else {"msg": m.data}


def extra(m) -> dict:
    return data(m).get("extra") or {}


def lines(path: Path) -> list[dict]:
    if not path.exists():
        return []
    out = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
    if VERBOSE:
        for r in out:
            print("      audit", json.dumps(r, sort_keys=True))
    return out


# ------------------------------------------------------------------ Task 1
async def task1() -> None:
    fresh("t1")
    as_user("matt")
    hq = ["hq-acc-01", "hq-acc-02"]

    res, logs, _ = await run([("delete_vlan", {"vlan_id": 20, "site": "hq"})])
    infos = [m for m in logs if m.level == "info"]
    warns = [m for m in logs if m.level == "warning"]
    ok = (
        not res[0].is_error
        and logs
        and all(m.logger == "netchange.change" for m in logs)
        and any(extra(m).get("vlan_id") == 20 and extra(m).get("site") == "hq"
                and extra(m).get("switches") == hq for m in infos)
        and len(warns) == 1
        and sorted(extra(warns[0]).get("ports", [])) == ["hq-acc-01 Gi1/0/3", "hq-acc-02 Gi1/0/2"]
        and not [m for m in logs if m.level == "debug"]
    )
    record("1a delete_vlan 20 hq, default level: info + one port warning, no debug", bool(ok),
           f"got {[(m.level, m.logger, extra(m)) for m in logs]} / {text(res[0])[:120]}")

    fresh("t1")
    res, logs, _ = await run([("delete_vlan", {"vlan_id": 20, "site": "hq"})], level="debug")
    dbg = [m for m in logs if m.level == "debug"]
    ok = sorted(extra(m).get("switch") for m in dbg) == hq and all(m.logger == "netchange.change" for m in dbg)
    record("1b setLevel debug: one debug per switch with extra.switch", ok,
           f"debug messages: {[(m.logger, extra(m)) for m in dbg]}")

    fresh("t1")
    res, logs, _ = await run([("delete_vlan", {"vlan_id": 20, "site": "hq"})], level="warning")
    ok = not res[0].is_error and [m.level for m in logs] == ["warning"]
    record("1c setLevel warning: only the warning arrives", ok, f"levels: {[m.level for m in logs]}")

    fresh("t1")
    res, logs, _ = await run([("delete_vlan", {"vlan_id": 99, "site": "branch1"})])
    ok = not res[0].is_error and any(m.level == "info" for m in logs) and not any(m.level == "warning" for m in logs)
    record("1d delete_vlan 99 branch1 (no ports use it): info, no warning", ok,
           f"levels: {[m.level for m in logs]} / {text(res[0])[:120]}")

    fresh("t1")
    res, logs, _ = await run([("rotate_community", {"switch": "dc1-leaf-01", "community": SECRET})])
    blob = json.dumps([data(m) for m in logs])
    ok = (
        not res[0].is_error
        and any(m.level == "info" and m.logger == "netchange.change"
                and extra(m).get("switch") == "dc1-leaf-01" for m in logs)
        and SECRET not in blob
    )
    record("1e rotate_community: info for the switch, value in no log message", ok,
           "value leaked to the client" if SECRET in blob else f"got {[(m.level, m.logger, extra(m)) for m in logs]}")


# ------------------------------------------------------------------ Task 2
KEYS = {"ts", "request_id", "session", "client", "principal", "tool", "args", "outcome", "error_type", "duration_ms"}


def utc(ts) -> bool:
    try:
        t = dt.datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
        return t.utcoffset() == dt.timedelta(0)
    except ValueError:
        return False


async def task2() -> None:
    path = fresh("t2")
    as_user("matt")
    res, _, _ = await run([("list_vlans", {"site": "hq"})])
    recs = lines(path)
    r = recs[0] if len(recs) == 1 else {}
    ok = (
        len(recs) == 1
        and KEYS <= set(r)
        and r["tool"] == "list_vlans" and r["args"] == {"site": "hq"}
        and r["outcome"] == "ok" and r["error_type"] is None
        and r["principal"] == "local:matt" and r["client"] == "check.py/1.0"
        and utc(r["ts"]) and isinstance(r["duration_ms"], (int, float)) and r["duration_ms"] >= 0
        and isinstance(r["request_id"], str)
        and isinstance(r["session"], str) and len(r["session"]) == 16
    )
    record("2a list_vlans: one record with every field, UTC time", ok,
           f"{len(recs)} record(s); missing {sorted(KEYS - set(r))}; got {r}")

    path = fresh("t2")
    calls = [
        ("delete_vlan", {"vlan_id": 77, "site": "hq"}),        # ToolError from the tool
        ("delete_vlan", {"vlan_id": "abc", "site": "hq"}),     # bad arguments
        ("drop_all_vlans", {}),                                 # unknown tool
    ]
    res, _, _ = await run(calls)
    recs = lines(path)
    got = [(r.get("tool"), r.get("outcome"), r.get("error_type")) for r in recs]
    want = [("delete_vlan", "error", "ToolError"), ("delete_vlan", "error", "ValidationError"),
            ("drop_all_vlans", "error", "NotFoundError")]
    ok = got == want and all(x.is_error for x in res)
    record("2b failed calls are audited too: ToolError, bad args, unknown tool", ok, f"records: {got}")

    path = fresh("t2")
    as_user("guest")
    res, _, _ = await run([("delete_vlan", {"vlan_id": 20, "site": "hq"})])
    recs = lines(path)
    ok = (
        len(recs) == 1 and recs[0].get("outcome") == "denied" and recs[0].get("error_type") == "Denied"
        and recs[0].get("principal") == "local:guest"
        and res[0].is_error and "may not make changes" in text(res[0])
        and "20" in srv.INV["switches"][0]["vlans"]
    )
    record("2c guest delete_vlan: outcome denied, client still sees the refusal", ok,
           f"records: {recs} / client: {text(res[0])[:100]}")
    as_user("matt")

    path = fresh("t2")
    res, _, sid = await run([("rotate_community", {"switch": "hq-acc-01", "community": SECRET}),
                             ("list_vlans", {"site": "dc1"})])
    recs = lines(path)
    raw = path.read_text(encoding="utf-8") if path.exists() else ""
    ok = (
        len(recs) == 2 and recs[0].get("args") == {"switch": "hq-acc-01", "community": "***"}
        and SECRET not in raw
        and recs[0].get("session") == recs[1].get("session")
    )
    record("2d rotate_community: community stored as ***, one session hash per session", ok,
           "value in the audit file" if SECRET in raw else f"records: {recs}")

    sample = {"switch": "r1", "auth": {"Password": "p1", "users": [{"name": "a", "token": "t1"}]}, "key": None}
    before = json.dumps(sample, sort_keys=True)
    out = srv.redact(sample)
    ok = (
        out == {"switch": "r1", "auth": {"Password": "***", "users": [{"name": "a", "token": "***"}]}, "key": "***"}
        and json.dumps(sample, sort_keys=True) == before
    )
    record("2e redact(): nested dicts and lists, any key case, input not changed", ok, f"redact() returned {out}")


async def task2_http() -> None:
    from fastmcp.client.transports import StreamableHttpTransport

    url = "http://127.0.0.1:8000/mcp"
    path = Path(os.environ.get("NETCHANGE_AUDIT_HTTP", HERE / "audit.jsonl"))
    start = len(lines(path))
    try:
        res, logs, sid = await run([("rotate_community", {"switch": "branch1-acc-01", "community": SECRET})],
                                   transport=StreamableHttpTransport(url), auth="tok-ops")
    except Exception as exc:
        record("2h server.py --http reachable", False, f"{type(exc).__name__}: {exc}. Start it first.")
        return
    res2, _, sid2 = await run([("delete_vlan", {"vlan_id": 20, "site": "hq"})],
                              transport=StreamableHttpTransport(url), auth="tok-noc")
    new = lines(path)[start:]
    want_s1 = hashlib.sha256(sid.encode()).hexdigest()[:16] if sid else None
    ok = (
        len(new) == 2
        and new[0].get("principal") == "oauth:ops-bot" and new[0].get("outcome") == "ok"
        and new[1].get("principal") == "oauth:noc-view" and new[1].get("outcome") == "denied"
        and new[0].get("session") == want_s1 and new[0].get("session") != new[1].get("session")
        and bool(sid) and sid not in path.read_text()
    )
    record("2h HTTP: principal from the token, session = sha256(Mcp-Session-Id)[:16]", ok,
           f"new records in {path}: {new}")
    ok = any(m.level == "info" for m in logs) and not res[0].is_error
    record("2i HTTP: log messages reach the client on the call's stream", ok, f"levels: {[m.level for m in logs]}")


# ------------------------------------------------------------------ Task 3
class ParseErrors(logging.Handler):
    """Collect the mcp stdio client's 'Failed to parse JSONRPC message' events."""

    def __init__(self) -> None:
        super().__init__()
        self.lines: list[str] = []
        self.target = logging.getLogger("mcp.client.stdio")
        self.target.addHandler(self)
        self.target.propagate = False  # keep the tracebacks off the screen

    def emit(self, rec: logging.LogRecord) -> None:
        exc = rec.exc_info[1] if rec.exc_info else None
        hit = re.search(r"input_value=('.*?'), input_type", str(exc)) if exc else None
        self.lines.append(hit.group(1) if hit else rec.getMessage())

    def close(self) -> None:
        self.target.removeHandler(self)
        self.target.propagate = True
        super().close()


async def task3() -> None:
    env = {
        "PATH": os.environ.get("PATH", ""),
        "NETCHANGE_USER": "matt",
        "NETCHANGE_AUDIT": str(TMP / "t3-stdio-audit.jsonl"),
        "NETCHANGE_OPS_LOG": str(TMP / "t3-stdio-ops.log"),
        "FASTMCP_LOG_LEVEL": "ERROR",
        "PYTHONUNBUFFERED": "1",
    }
    tr = PythonStdioTransport(str(HERE / "server.py"), python_cmd=sys.executable, env=env, cwd=str(HERE))
    bad = ParseErrors()
    try:
        async with asyncio.timeout(10):
            res, logs, _ = await run([("list_vlans", {"site": "hq"}),
                                      ("delete_vlan", {"vlan_id": 20, "site": "hq"})], transport=tr)
        ok = not res[1].is_error and not bad.lines
        why = (f"result came back, but the client dropped {len(bad.lines)} line(s) it could not parse: "
               + " | ".join(bad.lines) + f"; log levels received: {[m.level for m in logs]}")
    except TimeoutError:
        ok = False
        why = ("no delete_vlan result within 10 s (list_vlans came back). Lines the client could not parse: "
               + (" | ".join(bad.lines) or "none"))
    finally:
        bad.close()
    record("3a stdio host: delete_vlan result in 10 s, every server message readable", ok, why)

    log_path = TMP / "t3-ops.log"
    log_path.unlink(missing_ok=True)
    srv.LOG = setup_ops_logging(str(log_path))
    fresh("t3")
    as_user("matt")
    with contextlib.redirect_stdout(open(os.devnull, "w")):
        await run([("rotate_community", {"switch": "hq-acc-02", "community": SECRET})])
    for h in srv.LOG.handlers:
        h.flush()
    body = log_path.read_text(encoding="utf-8") if log_path.exists() else ""
    ok = SECRET not in body and "push to hq-acc-02" in body and "rotate_community on hq-acc-02" in body
    record("3b ops.log has the push and rotate lines, without the community", ok,
           "ops.log contains the community:\n         " + "\n         ".join(
               x for x in body.splitlines() if SECRET in x) if SECRET in body else f"ops.log: {body[-300:]!r}")


# ------------------------------------------------------------------ Task 4
def task4() -> None:
    p = TMP / "t4.jsonl"
    p.unlink(missing_ok=True)
    store = audit_store.AuditStore(p)
    for i in range(3):
        store.append({"tool": "list_vlans", "args": {"site": "hq"}, "outcome": "ok", "n": i})
    recs = lines(p)
    ok = (
        [r.get("seq") for r in recs] == [1, 2, 3]
        and recs[0].get("prev") == audit_store.GENESIS
        and all(recs[i]["prev"] == recs[i - 1].get("hash") for i in range(1, 3))
        and all(isinstance(r.get("hash"), str) and len(r["hash"]) == 64 for r in recs)
    )
    record("4a three appends: seq 1-3, prev links each hash", ok,
           f"seq/prev/hash: {[(r.get('seq'), str(r.get('prev'))[:8], str(r.get('hash'))[:8]) for r in recs]}")

    v = audit_store.verify(p)
    record("4b verify() on an intact file: OK: 3 records", v == (True, "OK: 3 records"), f"verify() = {v}")

    store2 = audit_store.AuditStore(p)  # server restart
    store2.append({"tool": "delete_vlan", "outcome": "ok"})
    store2.append({"tool": "list_vlans", "outcome": "ok"})
    recs = lines(p)
    ok = [r.get("seq") for r in recs] == [1, 2, 3, 4, 5] and audit_store.verify(p) == (True, "OK: 5 records")
    record("4c restart: a new AuditStore continues the chain (seq 4, 5)", ok,
           f"seq: {[r.get('seq') for r in recs]}, verify: {audit_store.verify(p)}")

    good = p.read_text(encoding="utf-8").splitlines()

    def tampered(tag: str, new_lines: list[str], want_line: int) -> None:
        q = TMP / f"t4-{tag}.jsonl"
        q.write_text("\n".join(new_lines) + "\n", encoding="utf-8")
        ok_, why = audit_store.verify(q)
        record(f"4d {tag}: verify() fails and names line {want_line}",
               (not ok_) and f"line {want_line}" in why, f"verify() = {(ok_, why)}")

    edited = list(good)
    r2 = json.loads(edited[1])
    r2["outcome"] = "denied"
    edited[1] = audit_store.canonical(r2)
    tampered("edited record 2", edited, 2)
    tampered("deleted record 3", good[:2] + good[3:], 3)
    tampered("swapped records 4 and 5", good[:3] + [good[4], good[3]], 4)

    cli = [sys.executable, str(HERE / "audit_store.py"), "verify"]
    rc_good = subprocess.run(cli + [str(p)], capture_output=True).returncode
    rc_bad = subprocess.run(cli + [str(TMP / "t4-edited record 2.jsonl")], capture_output=True).returncode
    record("4e CLI: audit_store.py verify exits 0 intact, 1 broken", (rc_good, rc_bad) == (0, 1),
           f"exit codes {(rc_good, rc_bad)}")


async def main() -> None:
    picked = [a for a in sys.argv[1:] if a in {"1", "2", "3", "4"}] or ["1", "2", "3", "4"]
    if "--http" in sys.argv:
        await task2_http()
    else:
        for t in picked:
            print(f"--- Task {t}")
            if t == "4":
                task4()
            else:
                await {"1": task1, "2": task2, "3": task3}[t]()
    passed = sum(ok for _, ok, _ in RESULTS)
    print(f"\n{passed}/{len(RESULTS)} passed")


if __name__ == "__main__":
    asyncio.run(main())
