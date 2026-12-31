#!/usr/bin/env python3
"""mock_restconf.py - a tiny RESTCONF server for the 1.5 diagnose lab (T4).

NOT IOS XE. It serves one YANG list, ietf-interfaces:interfaces/interface
(with ietf-ip:ipv4), over plain HTTP on 127.0.0.1, and follows the RFC 8040
rules the task depends on:

  PUT   on a list entry or leaf  -> create (201) or REPLACE the target (204)
  PATCH on a list entry or leaf  -> MERGE the body into the target (204);
                                    404 if the target doesn't exist
  GET                            -> 200 with the current data

Run:   python mock_restconf.py            (port 8080, state resets on restart)
Auth:  HTTP Basic, RESTCONF_USER / RESTCONF_PASS (defaults admin / Lab-Rest-1)

Every line the mock writes to stderr starts with [mock].
"""
from __future__ import annotations

import argparse
import base64
import copy
import json
import os
import sys
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote

ROOT = "/restconf/data/ietf-interfaces:interfaces"
MEDIA = "application/yang-data+json"
ETH = "iana-if-type:ethernetCsmacd"
LOOP = "iana-if-type:softwareLoopback"

SEED = [
    {"name": "GigabitEthernet1", "description": "MGMT - do not touch", "type": ETH, "enabled": True,
     "ietf-ip:ipv4": {"address": [{"ip": "10.0.0.251", "netmask": "255.255.255.0"}]}},
    {"name": "GigabitEthernet2", "description": "to switch1", "type": ETH, "enabled": True,
     "ietf-ip:ipv4": {"address": [{"ip": "192.168.12.1", "netmask": "255.255.255.0"}]}},
    {"name": "GigabitEthernet3", "description": "to router2", "type": ETH, "enabled": True,
     "ietf-ip:ipv4": {"address": [{"ip": "192.168.13.1", "netmask": "255.255.255.252"}]}},
    {"name": "GigabitEthernet4", "description": "spare", "type": ETH, "enabled": False},
    {"name": "Loopback0", "description": "router-id", "type": LOOP, "enabled": True,
     "ietf-ip:ipv4": {"address": [{"ip": "10.255.0.1", "netmask": "255.255.255.255"}]}},
]

STATE: dict[str, dict] = {}


def log(msg: str) -> None:
    ts = datetime.now(timezone.utc).strftime("%H:%M:%S")
    print(f"[mock] {ts} {msg}", file=sys.stderr, flush=True)


def merge(target: dict, patch: dict) -> None:
    """RFC 8040 plain patch: merge children; list entries merge by key."""
    for key, value in patch.items():
        if isinstance(value, dict) and isinstance(target.get(key), dict):
            merge(target[key], value)
        elif isinstance(value, list) and isinstance(target.get(key), list):
            for item in value:
                k = "ip" if "ip" in item else "name"
                match = next((t for t in target[key] if t.get(k) == item.get(k)), None)
                if match is None:
                    target[key].append(copy.deepcopy(item))
                else:
                    merge(match, item)
        else:
            target[key] = copy.deepcopy(value)


def error(tag: str, message: str, etype: str = "application") -> dict:
    return {"ietf-restconf:errors": {"error": [
        {"error-type": etype, "error-tag": tag, "error-message": message}]}}


class Handler(BaseHTTPRequestHandler):
    server_version = "mock-restconf/1.0"

    def log_message(self, fmt, *args):  # quiet default access log
        pass

    # plumbing -----------------------------------------------------------
    def reply(self, code: int, body: dict | None = None) -> None:
        data = b"" if body is None else json.dumps(body, indent=2).encode()
        self.send_response(code)
        if code == 401:
            self.send_header("WWW-Authenticate", 'Basic realm="restconf"')
        if data:
            self.send_header("Content-Type", MEDIA)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
        log(f"{self.command} {unquote(self.path)} -> {code}")

    def authorized(self) -> bool:
        want = f"{os.environ.get('RESTCONF_USER', 'admin')}:{os.environ.get('RESTCONF_PASS', 'Lab-Rest-1')}"
        got = self.headers.get("Authorization", "")
        if got.startswith("Basic ") and base64.b64decode(got[6:]).decode(errors="replace") == want:
            return True
        self.reply(401, error("access-denied", "authentication failed", "protocol"))
        return False

    def target(self) -> tuple[str | None, str | None] | None:
        """Return (interface name, leaf) for the request path, or None if unknown."""
        path = self.path.split("?")[0]
        if path in (ROOT, ROOT + "/"):
            return (None, None)
        prefix = ROOT + "/interface="
        if not path.startswith(prefix):
            return None
        rest = path[len(prefix):]
        name, _, leaf = rest.partition("/")
        return (unquote(name), leaf or None)

    def body(self) -> dict | None:
        try:
            n = int(self.headers.get("Content-Length", 0))
            return json.loads(self.rfile.read(n) or b"null")
        except json.JSONDecodeError:
            self.reply(400, error("malformed-message", "body is not valid JSON", "protocol"))
            return None

    @staticmethod
    def entry_from(body: dict) -> dict | None:
        item = body.get("ietf-interfaces:interface") if isinstance(body, dict) else None
        if isinstance(item, list) and len(item) == 1:
            item = item[0]
        return item if isinstance(item, dict) else None

    # methods ------------------------------------------------------------
    def do_GET(self):
        if not self.authorized():
            return
        t = self.target()
        if t is None:
            return self.reply(404, error("invalid-value", "uri keypath not found"))
        name, leaf = t
        if name is None:
            return self.reply(200, {"ietf-interfaces:interfaces": {"interface": list(STATE.values())}})
        if name not in STATE:
            return self.reply(404, error("invalid-value", "uri keypath not found"))
        if leaf:
            if leaf not in STATE[name]:
                return self.reply(404, error("invalid-value", "uri keypath not found"))
            return self.reply(200, {f"ietf-interfaces:{leaf}": STATE[name][leaf]})
        return self.reply(200, {"ietf-interfaces:interface": STATE[name]})

    def do_PUT(self):
        self.write(replace=True)

    def do_PATCH(self):
        self.write(replace=False)

    def write(self, replace: bool) -> None:
        if not self.authorized():
            return
        t = self.target()
        if t is None or t[0] is None:
            return self.reply(405 if t else 404, error("operation-not-supported", "use an interface entry"))
        name, leaf = t
        body = self.body()
        if body is None:
            return
        if leaf:
            if name not in STATE:
                return self.reply(404, error("invalid-value", "uri keypath not found"))
            key = f"ietf-interfaces:{leaf}"
            if not isinstance(body, dict) or key not in body:
                return self.reply(400, error("malformed-message", f"expected {key}"))
            STATE[name][leaf] = body[key]
            return self.reply(204)
        item = self.entry_from(body)
        if item is None:
            return self.reply(400, error("malformed-message", "expected ietf-interfaces:interface"))
        if item.get("name") != name:
            return self.reply(400, error("invalid-value", "key leaf in body does not match the URI"))
        if replace:
            created = name not in STATE
            if "type" not in item:
                return self.reply(400, error("data-missing", "mandatory leaf 'type' missing"))
            STATE[name] = copy.deepcopy(item)          # the whole entry is replaced
            return self.reply(201 if created else 204)
        if name not in STATE:
            return self.reply(404, error("invalid-value", "uri keypath not found"))
        merge(STATE[name], item)                        # merged into what is there
        return self.reply(204)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--port", type=int, default=8080)
    args = ap.parse_args()
    for item in SEED:
        STATE[item["name"]] = copy.deepcopy(item)
    srv = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    log(f"RESTCONF mock on http://127.0.0.1:{args.port}{ROOT} ({len(STATE)} interfaces)")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        log("stopped")


if __name__ == "__main__":
    main()
