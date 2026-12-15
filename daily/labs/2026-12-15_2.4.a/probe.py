"""probe.py: raw HTTP checks for gap lab 2.4.a. Standard library only, so you see the real status codes and headers.

  python probe.py meta                              GET the protected resource metadata
  python probe.py call TOOL '{"arg": 1}' [--case read | --token TOKEN]
  python probe.py matrix                            Task 2: every token case against list_devices

--case asks the lab IdP (idp.py) for a token: read, write, no-scope, expired, wrong-aud, wrong-iss,
rogue-key, alg-none, hs256. Without --case or --token the request carries no Authorization header.
Put --legacy first to speak 2025-11-25 (SDK v1 servers, or a client that sends no Mcp-Name header):
  python probe.py --legacy call add_vlan '{...}' --case read
"""
import argparse
import base64
import json
import os
import urllib.error
import urllib.request
from urllib.parse import urlsplit

URL = os.environ.get("NETINV_URL", "http://127.0.0.1:8000/mcp")
IDP = os.environ.get("IDP_ISSUER", "http://127.0.0.1:9000")
MODERN, LEGACY = "2026-07-28", "2025-11-25"
EXPECTED = {"(none)": 401, "read": 200, "write": 200, "no-scope": 403, "expired": 401, "wrong-aud": 401,
            "wrong-iss": 401, "rogue-key": 401, "alg-none": 401, "hs256": 401}
opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))      # never send lab traffic to a proxy


def http(url, data=None, headers=None):
    try:
        with opener.open(urllib.request.Request(url, data=data, headers=headers or {}), timeout=10) as r:
            return r.status, r.headers, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, e.read().decode()


def lab_token(case):
    status, _, body = http(f"{IDP}/lab/token?case={case}")
    if status != 200:
        raise SystemExit(body)
    return body


def call(tool, arguments, token=None, legacy=False, b64_name=False):
    """One tools/call. Modern (2026-07-28) is a single POST; legacy (2025-11-25) needs initialize and a session first."""
    auth = {"Authorization": f"Bearer {token}"} if token else {}
    base = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", **auth}
    client = {"name": "probe", "version": "1"}
    request = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": arguments}}
    if not legacy:
        request["params"]["_meta"] = {"io.modelcontextprotocol/protocolVersion": MODERN,
                                      "io.modelcontextprotocol/clientInfo": client,
                                      "io.modelcontextprotocol/clientCapabilities": {}}
        name = f"=?base64?{base64.b64encode(tool.encode()).decode()}?=" if b64_name else tool
        return http(URL, json.dumps(request).encode(),
                    {**base, "MCP-Protocol-Version": MODERN, "Mcp-Method": "tools/call", "Mcp-Name": name})
    init = {"jsonrpc": "2.0", "id": 0, "method": "initialize",
            "params": {"protocolVersion": LEGACY, "capabilities": {}, "clientInfo": client}}
    status, headers, body = http(URL, json.dumps(init).encode(), base)
    if status != 200:
        return status, headers, body
    base |= {"MCP-Protocol-Version": LEGACY, "Mcp-Session-Id": headers.get("Mcp-Session-Id", "")}
    http(URL, b'{"jsonrpc": "2.0", "method": "notifications/initialized"}', base)
    return http(URL, json.dumps(request).encode(), base)


def show(status, headers, body):
    print(f"HTTP {status}")
    if headers.get("WWW-Authenticate"):
        print("WWW-Authenticate:", headers["WWW-Authenticate"])
    for line in body.splitlines():                      # Streamable HTTP may answer as an SSE stream
        line = line.removeprefix("data: ")
        if line.startswith("{"):
            doc = json.loads(line)
            result = doc.get("result")
            if result and "content" in result:
                print(f"isError={result.get('isError', False)}", " | ".join(c.get("text", "") for c in result["content"]))
            else:
                print(json.dumps(doc))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--legacy", action="store_true", help="speak protocol 2025-11-25")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("meta")
    sub.add_parser("matrix")
    c = sub.add_parser("call")
    c.add_argument("tool")
    c.add_argument("arguments", nargs="?", default="{}")
    c.add_argument("--b64-name", action="store_true", help="send Mcp-Name base64-encoded, as the spec allows (Task 5)")
    g = c.add_mutually_exclusive_group()
    g.add_argument("--case")
    g.add_argument("--token")
    a = p.parse_args()
    if a.cmd == "meta":
        u = urlsplit(URL)
        status, _, body = http(f"{u.scheme}://{u.netloc}/.well-known/oauth-protected-resource{u.path}")
        print(f"HTTP {status}")
        print(json.dumps(json.loads(body), indent=2) if status == 200 else body)
    elif a.cmd == "call":
        show(*call(a.tool, json.loads(a.arguments), a.token or (lab_token(a.case) if a.case else None), a.legacy, a.b64_name))
    else:
        bad = 0
        for case, want in EXPECTED.items():
            got = call("list_devices", {}, None if case == "(none)" else lab_token(case), a.legacy)[0]
            bad += got != want
            print(f"{case:10} expected {want}  got {got}  {'ok' if got == want else '<-- FAIL'}")
        raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
