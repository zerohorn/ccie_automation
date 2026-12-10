#!/usr/bin/env python3
"""Local mock of the slice of the Secure Firewall Management Center (FMC) REST API
used in the 3.1-fmc gap lab. Standard library only. NOT Cisco code.

Tags in the comments:
  [doc]  follows the FMC 10.0 REST API Quick Start Guide or Cisco tech note 215918
  [mock] an approximation; confirm against a real FMC (dCloud) before relying on it

Run:   python3 mock_fmc.py            (listens on 127.0.0.1:18443, plain HTTP)
Knobs (environment variables, defaults in brackets):
  MOCK_PORT [18443]  MOCK_USER [apiuser]  MOCK_PASS [C1sco12345]
  MOCK_TOKEN_TTL [1800 s]   MOCK_MAX_REFRESH [3]
  MOCK_GET_LIMIT [300] GETs per MOCK_RATE_WINDOW [60 s] per client IP
  MOCK_MAX_CONN [10] concurrent requests per client IP
  MOCK_WRITE_DELAY [0.2 s] how long one POST/PUT/DELETE holds the write slot
Debug (no auth): GET /mock/stats, POST /mock/reset
"""
import base64
import collections
import json
import math
import os
import sys
import threading
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

PORT = int(os.environ.get("MOCK_PORT", 18443))
USER = os.environ.get("MOCK_USER", "apiuser")
PASS = os.environ.get("MOCK_PASS", "C1sco12345")
TTL = float(os.environ.get("MOCK_TOKEN_TTL", 1800))          # [doc] valid 30 minutes
MAX_REFRESH = int(os.environ.get("MOCK_MAX_REFRESH", 3))      # [doc] refreshed up to three times
GET_LIMIT = int(os.environ.get("MOCK_GET_LIMIT", 300))        # [doc] 300 GET/min per IP (10.0; 120 before 7.6)
RATE_WINDOW = float(os.environ.get("MOCK_RATE_WINDOW", 60))
MAX_CONN = int(os.environ.get("MOCK_MAX_CONN", 10))           # [doc] 10 concurrent connections per IP
WRITE_DELAY = float(os.environ.get("MOCK_WRITE_DELAY", 0.2))  # [mock]
MAX_PAYLOAD = 2048000                                         # [doc] larger payload -> 422

DOMAIN_UUID = "6b0c3a52-9d6e-4c7b-8f1a-0000000000aa"          # [mock] value
PLATFORM = "/api/fmc_platform/v1"
CONFIG = f"/api/fmc_config/v1/domain/{DOMAIN_UUID}"

LOCK = threading.Lock()
WRITE_SLOT = threading.Lock()   # [doc] one non-GET at a time
STATS = collections.Counter()
GET_TIMES = collections.defaultdict(collections.deque)
ACTIVE = collections.Counter()
TOKENS = {}      # access token -> {"expires": t, "refresh": refresh token}
REFRESH = {}     # refresh token -> {"count": n}
OBJECTS = {}


def seed():
    OBJECTS.clear()
    OBJECTS["networks"] = [
        {"id": str(uuid.uuid4()), "name": f"NET-{i:03d}", "type": "Network",
         "value": f"10.{i}.0.0/24", "description": f"site {i} user LAN", "overridable": False}
        for i in range(1, 61)
    ]
    OBJECTS["hosts"] = [
        {"id": str(uuid.uuid4()), "name": f"SRV-CORE-{i:02d}", "type": "Host",
         "value": f"172.16.0.{i}", "description": "core service", "overridable": False}
        for i in range(1, 6)
    ]
    TOKENS.clear()
    REFRESH.clear()
    STATS.clear()


def error_body(description):
    # [doc] shape of the guide's example error; the description texts are [mock] except
    # the 429 and 422 sentences, which quote the guide
    return {"error": {"category": "FRAMEWORK", "messages": [{"description": description}],
                      "severity": "ERROR"}}


def new_tokens(count):
    access, refresh = str(uuid.uuid4()), str(uuid.uuid4())
    TOKENS[access] = {"expires": time.time() + TTL, "refresh": refresh}
    REFRESH[refresh] = {"count": count}
    return access, refresh


class Handler(BaseHTTPRequestHandler):
    server_version = "mock-fmc/0.1"

    def log_message(self, fmt, *args):
        sys.stderr.write(f"{time.strftime('%H:%M:%S')} {self.command} {self.path} -> {args[1] if len(args) > 1 else ''}\n")

    # ---------- helpers ----------
    def send_json(self, status, body=None, headers=None):
        data = b"" if body is None else json.dumps(body).encode()
        self.send_response(status)
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        if body is not None:
            self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        if data:
            self.wfile.write(data)

    def read_body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return self.rfile.read(n) if n else b""

    def authed(self):
        tok = self.headers.get("X-auth-access-token")   # [doc] header on every call
        info = TOKENS.get(tok)
        if not info or info["expires"] < time.time():
            STATS["rejected_401"] += 1
            self.send_json(401, error_body("Invalid session"))      # [mock] wording
            return False
        return True

    def dispatch(self, method):
        ip = self.client_address[0]
        with LOCK:
            ACTIVE[ip] += 1
            too_many_conn = ACTIVE[ip] > MAX_CONN
        try:
            if too_many_conn:
                STATS["rejected_429"] += 1
                return self.send_json(429, error_body("Too many requests were sent to the API."))
            getattr(self, "do_" + method + "_")()
        finally:
            with LOCK:
                ACTIVE[ip] -= 1

    def do_GET(self):
        self.dispatch("get")

    def do_POST(self):
        self.dispatch("post")

    # ---------- GET ----------
    def do_get_(self):
        url = urlsplit(self.path)
        if url.path == "/mock/stats":
            return self.send_json(200, dict(STATS))
        ip = self.client_address[0]
        now = time.time()
        with LOCK:
            q = GET_TIMES[ip]
            while q and q[0] < now - RATE_WINDOW:
                q.popleft()
            limited = len(q) >= GET_LIMIT
            if not limited:
                q.append(now)
        if limited:
            STATS["rejected_429"] += 1
            return self.send_json(429, error_body("Too many requests were sent to the API."))  # [doc] text
        if not self.authed():
            return
        kind = url.path.removeprefix(CONFIG + "/object/")
        if kind not in OBJECTS:
            return self.send_json(404, error_body("Resource not found"))   # [mock]
        STATS["gets"] += 1
        qs = {k: v[-1] for k, v in parse_qs(url.query).items()}
        offset = int(qs.get("offset", 0))
        limit = min(int(qs.get("limit", 25)), 1000)          # [doc] 25 per page, up to 1000
        expanded = qs.get("expanded", "false").lower() == "true"  # [mock] accepts True/true
        rows = OBJECTS[kind]
        page = rows[offset:offset + limit]
        base = f"http://{self.headers.get('Host')}{CONFIG}/object/{kind}"
        items = []
        for o in page:
            ref = {"id": o["id"], "name": o["name"], "type": o["type"],
                   "links": {"self": f"{base}/{o['id']}"}}       # [mock] reference shape
            items.append({**o, "links": ref["links"]} if expanded else ref)
        body = {"links": {"self": f"{base}?offset={offset}&limit={limit}"},
                "paging": {"offset": offset, "limit": limit, "count": len(rows),
                           "pages": math.ceil(len(rows) / limit) if limit else 0}}  # [mock] fields
        if items:
            body["items"] = items   # [mock] key left out when the page is empty
        self.send_json(200, body)

    # ---------- POST ----------
    def do_post_(self):
        url = urlsplit(self.path)
        if url.path == "/mock/reset":
            seed()
            return self.send_json(200, {"reset": True})
        if url.path == PLATFORM + "/auth/generatetoken":
            return self.generate_token()
        if url.path == PLATFORM + "/auth/refreshtoken":
            return self.refresh_token()
        raw = self.read_body()
        if len(raw) > MAX_PAYLOAD:
            return self.send_json(422, error_body("The payload is too large."))  # [doc]
        if not self.authed():
            return
        kind = url.path.removeprefix(CONFIG + "/object/")
        if kind != "hosts":
            return self.send_json(404, error_body("Resource not found"))   # [mock]
        if not WRITE_SLOT.acquire(blocking=False):
            STATS["rejected_429"] += 1
            return self.send_json(429, error_body(
                "Parallel add/update/delete operations are blocked. Please retry the request."))  # [doc] text
        try:
            time.sleep(WRITE_DELAY)
            STATS["writes"] += 1
            try:
                payload = json.loads(raw or b"null")
            except ValueError:
                return self.send_json(422, error_body("Invalid JSON"))   # [mock] wording
            bulk = parse_qs(url.query).get("bulk", ["false"])[-1].lower() == "true"
            if isinstance(payload, list) and not bulk:
                return self.send_json(400, error_body("Send a list only with bulk=true"))  # [mock]
            batch = payload if isinstance(payload, list) else [payload]
            names = {o["name"] for o in OBJECTS["hosts"]}
            for p in batch:
                if not isinstance(p, dict) or not p.get("name") or not p.get("value"):
                    return self.send_json(400, error_body("name and value are mandatory"))  # [mock]
                if p["name"] in names:
                    return self.send_json(400, error_body(
                        f"The object name {p['name']} already exists. Enter a new name."))  # [mock]
            created = []
            for p in batch:
                obj = {"id": str(uuid.uuid4()), "name": p["name"], "type": "Host",
                       "value": p["value"], "description": p.get("description", ""),
                       "overridable": bool(p.get("overridable", False))}
                OBJECTS["hosts"].append(obj)
                created.append(obj)
            STATS["hosts_created"] += len(created)
            self.send_json(201, created if bulk else created[0])   # [mock] bulk body shape
        finally:
            WRITE_SLOT.release()

    def generate_token(self):
        auth = self.headers.get("Authorization", "")
        ok = False
        if auth.startswith("Basic "):
            try:
                user, _, pw = base64.b64decode(auth[6:]).decode().partition(":")
                ok = (user, pw) == (USER, PASS)
            except ValueError:
                ok = False
        if not ok:
            STATS["rejected_401"] += 1
            return self.send_json(401, error_body("Invalid credentials"))  # [mock] wording
        with LOCK:
            access, refresh = new_tokens(0)
        STATS["logins"] += 1
        domains = json.dumps([{"name": "Global", "uuid": DOMAIN_UUID}])
        # [doc] 204, blank body, tokens and domain in response headers
        self.send_json(204, None, {"X-auth-access-token": access, "X-auth-refresh-token": refresh,
                                   "DOMAIN_UUID": DOMAIN_UUID, "global": DOMAIN_UUID,
                                   "DOMAINS": domains})

    def refresh_token(self):
        access = self.headers.get("X-auth-access-token")
        refresh = self.headers.get("X-auth-refresh-token")
        with LOCK:
            info = TOKENS.get(access)
            r = REFRESH.get(refresh)
            if not info or info["refresh"] != refresh or not r or r["count"] >= MAX_REFRESH:
                STATS["rejected_401"] += 1
                return self.send_json(401, error_body("Invalid refresh token"))  # [mock] wording
            del TOKENS[access]            # [doc] original token no longer valid after a refresh
            del REFRESH[refresh]
            new_access, new_refresh = new_tokens(r["count"] + 1)
        STATS["refreshes"] += 1
        self.send_json(204, None, {"X-auth-access-token": new_access,      # [mock] 204 + new pair
                                   "X-auth-refresh-token": new_refresh,
                                   "DOMAIN_UUID": DOMAIN_UUID})


if __name__ == "__main__":
    seed()
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"mock FMC on http://127.0.0.1:{PORT}  user={USER}  ttl={TTL}s  "
          f"max_refresh={MAX_REFRESH}  get_limit={GET_LIMIT}/{RATE_WINDOW}s", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
