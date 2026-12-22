"""check.py: scripted-user verification for the vlanops lab (gap lab 2.4.b).

  python check.py                  all tasks, in-memory (imports server.py)
  python check.py 1 3              only tasks 1 and 3
  python check.py --show           also print each elicitation request
  python check.py --http URL       task 5: run the HTTP subset against a running server

Each scenario plays the user: it answers every elicitation/create request
with a scripted reply (accept + content, decline, cancel, or no answer).
Where a scenario expects a refusal, it must be your own ToolError: an
unhandled exception ("Error calling tool ...") fails the check.
"""

import asyncio
import json
import sys

from fastmcp import Client
from fastmcp.client.elicitation import ElicitResult

SHOW = "--show" in sys.argv
CALL_TIMEOUT = 10  # seconds per tool call


class User:
    """Scripted user. replies: list of dicts (accept content), 'decline', 'cancel', 'silent'."""

    def __init__(self, *replies):
        self.replies = list(replies)
        self.requests = []

    async def __call__(self, message, response_type, params, context):
        self.requests.append(params)
        if SHOW:
            print("      elicitation/create:", json.dumps(params.model_dump(exclude_none=True, by_alias=True)))
        reply = self.replies.pop(0) if self.replies else "cancel"
        if reply == "silent":
            await asyncio.sleep(3)  # longer than ASK_TIMEOUT (1 s in this scenario)
            reply = "cancel"
        if reply in ("decline", "cancel"):
            return ElicitResult(action=reply)
        return ElicitResult(action="accept", content=reply)


def data(res):
    return res.structured_content or {}


def refused(res):
    """A deliberate refusal: your own ToolError text, not an unhandled exception
    (FastMCP reports those as "Error calling tool '<name>': ...")."""
    text = res.content[0].text if res.content else ""
    return res.is_error and not text.startswith("Error calling tool")


async def call(client, tool, args):
    try:
        return await asyncio.wait_for(client.call_tool(tool, args, raise_on_error=False), CALL_TIMEOUT)
    except TimeoutError:
        return None


RESULTS = []


def report(name, ok, why=""):
    RESULTS.append(ok)
    print(f"  {'PASS' if ok else 'FAIL'}  {name}" + ("" if ok else f"  <- {why}"))


async def run(server, name, tool, args, user, expect, handler=True):
    """expect(res, user, inv) -> (ok, why)."""
    if isinstance(server, str):  # Task 5: a URL
        target, inv = server, None
    else:  # the imported server module
        server.reset()
        target, inv = server.mcp, server.INV
    client = Client(target, elicitation_handler=user) if handler else Client(target)
    async with client:
        res = await call(client, tool, args)
    if res is None:
        return report(name, False, f"TIMEOUT: no tool result in {CALL_TIMEOUT} s")
    try:
        ok, why = expect(res, user, inv)
    except Exception as exc:  # broken expectation = fail, show what came back
        ok, why = False, f"{type(exc).__name__}: {exc}"
    if not ok:
        text = res.content[0].text if res.content else ""
        why = f"{why} | is_error={res.is_error} text={text[:160]!r}"
    report(name, ok, why)


def vlans(inv, sw):
    return next(s for s in inv["switches"] if s["name"] == sw)["vlans"]


def port(inv, sw, p):
    s = next(s for s in inv["switches"] if s["name"] == sw)
    return next(x for x in s["ports"] if x["name"] == p)["status"]


def schema(user, i=0):
    return user.requests[i].requestedSchema


async def task1(srv):
    print("Task 1: confirm before delete_vlan")
    a = {"vlan_id": 20, "site": "hq"}
    await run(srv, "accept yes -> applied, VLAN 20 gone from both hq switches", "delete_vlan", a, User({"value": True}),
              lambda r, u, inv: (data(r).get("status") == "applied" and "20" not in vlans(inv, "hq-acc-01")
                                 and "20" not in vlans(inv, "hq-acc-02"), "status/inventory"))
    await run(srv, "message names both switches, schema is one boolean", "delete_vlan", a, User({"value": True}),
              lambda r, u, inv: ("hq-acc-01" in u.requests[0].message and "hq-acc-02" in u.requests[0].message
                                 and schema(u)["properties"]["value"]["type"] == "boolean", "message/schema"))
    await run(srv, "accept no -> no_change, VLAN 20 kept", "delete_vlan", a, User({"value": False}),
              lambda r, u, inv: (data(r).get("status") == "no_change" and "20" in vlans(inv, "hq-acc-01"), "status"))
    await run(srv, "decline -> declined, VLAN 20 kept", "delete_vlan", a, User("decline"),
              lambda r, u, inv: (data(r).get("status") == "declined" and "20" in vlans(inv, "hq-acc-01"), "status"))
    await run(srv, "cancel -> cancelled, VLAN 20 kept", "delete_vlan", a, User("cancel"),
              lambda r, u, inv: (data(r).get("status") == "cancelled" and "20" in vlans(inv, "hq-acc-01"), "status"))
    old = getattr(srv, "ASK_TIMEOUT", None)
    srv.ASK_TIMEOUT = 1.0
    await run(srv, "no answer -> cancelled after ASK_TIMEOUT, VLAN 20 kept", "delete_vlan", a, User("silent"),
              lambda r, u, inv: (data(r).get("status") == "cancelled" and "20" in vlans(inv, "hq-acc-01"), "status"))
    srv.ASK_TIMEOUT = old
    await run(srv, "client without elicitation -> tool error, nothing sent, VLAN kept", "delete_vlan", a, None,
              lambda r, u, inv: (refused(r) and "20" in vlans(inv, "hq-acc-01"), "expected your own refusal before any elicitation"),
              handler=False)
    await run(srv, "unknown VLAN -> tool error, no elicitation", "delete_vlan", {"vlan_id": 555, "site": "hq"}, User(),
              lambda r, u, inv: (refused(r) and not u.requests, "must fail before asking"))


async def task2(srv):
    print("Task 2: ask for missing add_vlan details")
    await run(srv, "name given -> applied, no elicitation", "add_vlan", {"vlan_id": 30, "site": "hq", "name": "PRINTERS"}, User(),
              lambda r, u, inv: (data(r).get("status") == "applied" and not u.requests
                                 and vlans(inv, "hq-acc-02").get("30") == "PRINTERS", "status/requests"))
    a = {"vlan_id": 30, "site": "hq"}
    await run(srv, "no name -> form: name required, description/voice have defaults", "add_vlan", a, User({"name": "PRINTERS"}),
              lambda r, u, inv: (schema(u)["required"] == ["name"]
                                 and schema(u)["properties"]["description"].get("default") == ""
                                 and schema(u)["properties"]["voice"].get("default") is False
                                 and "pattern" in schema(u)["properties"]["name"]
                                 and vlans(inv, "hq-acc-01").get("30") == "PRINTERS", "schema/inventory"))
    await run(srv, "bad name then good name -> re-asked once, applied", "add_vlan", a,
              User({"name": "bad name!"}, {"name": "GUESTS"}),
              lambda r, u, inv: (len(u.requests) == 2 and vlans(inv, "hq-acc-01").get("30") == "GUESTS", "requests/inventory"))
    await run(srv, "bad name twice -> tool error, no change", "add_vlan", a,
              User({"name": "bad name!"}, {"name": "x" * 40}),
              lambda r, u, inv: (refused(r) and len(u.requests) == 2 and "30" not in vlans(inv, "hq-acc-01"), "error/inventory"))
    await run(srv, "decline -> declined, no change", "add_vlan", a, User("decline"),
              lambda r, u, inv: (data(r).get("status") == "declined" and "30" not in vlans(inv, "hq-acc-01"), "status"))
    await run(srv, "existing VLAN -> tool error, no elicitation", "add_vlan", {"vlan_id": 10, "site": "hq"}, User(),
              lambda r, u, inv: (refused(r) and not u.requests, "must fail before asking"))


async def task3(srv):
    print("Task 3: pick ports to shut (multi-select)")
    a = {"switch": "hq-acc-01"}

    def offered(u):
        items = schema(u)["properties"]["value"]["items"]["anyOf"]
        return [i["const"] for i in items], [i["title"] for i in items]

    await run(srv, "offer = up access ports with titles, uplink not offered", "shutdown_ports", a, User({"value": ["Gi1/0/1"]}),
              lambda r, u, inv: (offered(u)[0] == ["Gi1/0/1", "Gi1/0/2", "Gi1/0/3"]
                                 and all("VLAN" in t for t in offered(u)[1]), f"offered {offered(u)}"))
    await run(srv, "pick Gi1/0/1 -> applied, only that port admin-down", "shutdown_ports", a, User({"value": ["Gi1/0/1"]}),
              lambda r, u, inv: (data(r).get("status") == "applied" and port(inv, "hq-acc-01", "Gi1/0/1") == "admin-down"
                                 and port(inv, "hq-acc-01", "Gi1/0/2") == "up", "status/ports"))
    await run(srv, "pick nothing -> no_change", "shutdown_ports", a, User({"value": []}),
              lambda r, u, inv: (data(r).get("status") == "no_change", "status"))
    await run(srv, "client returns the uplink (not offered) -> tool error, nothing shut", "shutdown_ports", a,
              User({"value": ["Gi1/0/24"]}),
              lambda r, u, inv: (refused(r) and port(inv, "hq-acc-01", "Gi1/0/24") == "up", "uplink was shut or no error"))
    await run(srv, "unknown switch -> tool error, no elicitation", "shutdown_ports", {"switch": "nope"}, User(),
              lambda r, u, inv: (refused(r) and not u.requests, "must fail before asking"))


async def task5(url):
    print(f"Task 5: elicitation over Streamable HTTP at {url}")
    # Over HTTP the checks look at the tool result only.
    await run(url, "delete_vlan decline round trip", "delete_vlan", {"vlan_id": 20, "site": "hq"}, User("decline"),
              lambda r, u, inv: (data(r).get("status") == "declined", "status"))
    await run(url, "add_vlan 300 dc1 via form", "add_vlan", {"vlan_id": 300, "site": "dc1"}, User({"name": "LAB300"}),
              lambda r, u, inv: (data(r).get("status") == "applied", "status"))
    await run(url, "delete_vlan 300 dc1 accept yes (cleans up)", "delete_vlan", {"vlan_id": 300, "site": "dc1"},
              User({"value": True}), lambda r, u, inv: (data(r).get("status") == "applied", "status"))


async def main():
    args = [a for a in sys.argv[1:] if a != "--show"]
    if "--http" in args:
        url = args[args.index("--http") + 1] if len(args) > args.index("--http") + 1 else "http://127.0.0.1:8000/mcp"
        await task5(url)
    else:
        import server  # noqa: E402  (the module under test)

        tasks = {"1": task1, "2": task2, "3": task3}
        for key in [a for a in args if a in tasks] or list(tasks):
            await tasks[key](server)
    print(f"\n{sum(RESULTS)}/{len(RESULTS)} passed")
    sys.exit(0 if all(RESULTS) else 1)


if __name__ == "__main__":
    asyncio.run(main())
