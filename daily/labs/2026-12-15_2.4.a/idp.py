"""idp.py: a tiny OAuth authorization server for gap lab 2.4.a. LAB USE ONLY.

Listens on http://127.0.0.1:9000 (change with IDP_PORT). Needs only what `pip install mcp` pulls in.

  GET  /.well-known/oauth-authorization-server   RFC 8414 metadata
  GET  /jwks.json                                public signing key
  POST /token                                    client_credentials grant, honours `resource` (RFC 8707)
  POST /introspect                               RFC 7662 introspection (for the stretch task)
  GET  /lab/token?case=...                       lab helper: hands out good and deliberately bad tokens

Clients (id / secret / scopes they may ask for):
  netops-agent   / lab-secret-1 / netinv:read netinv:write
  noc-dashboard  / lab-secret-2 / netinv:read
"""
import base64
import hashlib
import hmac
import json
import os
import sys
import time
import uuid

import jwt
import uvicorn
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from starlette.applications import Starlette
from starlette.responses import JSONResponse, PlainTextResponse
from starlette.routing import Route

PORT = int(os.environ.get("IDP_PORT", "9000"))
ISSUER = f"http://127.0.0.1:{PORT}"
RESOURCE = os.environ.get("NETINV_URL", "http://127.0.0.1:8000/mcp")
TTL = int(os.environ.get("TOKEN_TTL", "600"))
SCOPES = ["netinv:read", "netinv:write"]
CLIENTS = {
    "netops-agent": ("lab-secret-1", {"netinv:read", "netinv:write"}),
    "noc-dashboard": ("lab-secret-2", {"netinv:read"}),
}
KEY = rsa.generate_private_key(public_exponent=65537, key_size=2048)
ROGUE = rsa.generate_private_key(public_exponent=65537, key_size=2048)
KID = f"lab-{uuid.uuid4().hex[:8]}"                         # new key id per start, like a real rotation


def log(text):
    print(f"[idp] {text}", file=sys.stderr, flush=True)


def mint(client_id, scope, *, aud=RESOURCE, iss=ISSUER, ttl=TTL, key=KEY):
    now = int(time.time())
    claims = {"iss": iss, "sub": client_id, "client_id": client_id, "aud": aud, "scope": scope,
              "iat": now, "exp": now + ttl, "jti": uuid.uuid4().hex}
    return jwt.encode(claims, key, algorithm="RS256", headers={"kid": KID, "typ": "at+jwt"})


def b64(raw):
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()


def forged(alg):
    """alg=none, or HS256 signed with the PUBLIC key: the classic algorithm-confusion token."""
    _, payload, _ = mint("netops-agent", " ".join(SCOPES)).split(".")
    head = b64(json.dumps({"alg": alg, "kid": KID, "typ": "at+jwt"}).encode())
    if alg == "none":
        return f"{head}.{payload}."
    pem = KEY.public_key().public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo)
    return f"{head}.{payload}.{b64(hmac.new(pem, f'{head}.{payload}'.encode(), hashlib.sha256).digest())}"


CASES = {
    "read": lambda: mint("noc-dashboard", "netinv:read"),
    "write": lambda: mint("netops-agent", "netinv:read netinv:write"),
    "no-scope": lambda: mint("noc-dashboard", "billing:read"),
    "expired": lambda: mint("netops-agent", "netinv:read", ttl=-120),
    "wrong-aud": lambda: mint("netops-agent", "netinv:read netinv:write", aud="https://fmc.lab.local/api"),
    "wrong-iss": lambda: mint("netops-agent", "netinv:read netinv:write", iss="http://127.0.0.1:9999"),
    "rogue-key": lambda: mint("netops-agent", "netinv:read netinv:write", key=ROGUE),
    "alg-none": lambda: forged("none"),
    "hs256": lambda: forged("HS256"),
}


async def metadata(request):
    log("GET authorization server metadata")
    return JSONResponse({
        "issuer": ISSUER, "authorization_endpoint": f"{ISSUER}/authorize", "token_endpoint": f"{ISSUER}/token",
        "jwks_uri": f"{ISSUER}/jwks.json", "introspection_endpoint": f"{ISSUER}/introspect",
        "scopes_supported": SCOPES, "response_types_supported": ["code"],
        "grant_types_supported": ["client_credentials"],
        "token_endpoint_auth_methods_supported": ["client_secret_basic", "client_secret_post"],
    })


async def jwks(request):
    log("GET JWKS")
    key = jwt.algorithms.RSAAlgorithm.to_jwk(KEY.public_key(), as_dict=True)
    return JSONResponse({"keys": [{**key, "kid": KID, "use": "sig", "alg": "RS256"}]})


def client_auth(request, form):
    header = request.headers.get("authorization", "")
    if header.lower().startswith("basic "):
        cid, _, secret = base64.b64decode(header[6:]).decode().partition(":")
    else:
        cid, secret = form.get("client_id", ""), form.get("client_secret", "")
    known = CLIENTS.get(cid)
    return cid if known and hmac.compare_digest(known[0], secret) else None


async def token(request):
    form = await request.form()
    cid = client_auth(request, form)
    if not cid:
        return JSONResponse({"error": "invalid_client"}, 401, {"WWW-Authenticate": "Basic"})
    if form.get("grant_type") != "client_credentials":
        return JSONResponse({"error": "unsupported_grant_type"}, 400)
    resource = form.get("resource")
    asked = set((form.get("scope") or "netinv:read").split())
    log(f"POST /token client={cid} scope={' '.join(sorted(asked))!r} resource={resource!r}")
    if resource != RESOURCE:
        return JSONResponse({"error": "invalid_target", "error_description": f"unknown resource {resource}"}, 400)
    if not asked <= CLIENTS[cid][1]:
        return JSONResponse({"error": "invalid_scope"}, 400)
    scope = " ".join(sorted(asked))
    return JSONResponse({"access_token": mint(cid, scope), "token_type": "Bearer", "expires_in": TTL, "scope": scope},
                        headers={"Cache-Control": "no-store"})


async def introspect(request):
    form = await request.form()
    if not client_auth(request, form):
        return JSONResponse({"error": "invalid_client"}, 401, {"WWW-Authenticate": "Basic"})
    try:
        claims = jwt.decode(form.get("token", ""), KEY.public_key(), algorithms=["RS256"], options={"verify_aud": False})
    except jwt.InvalidTokenError:
        return JSONResponse({"active": False})
    return JSONResponse({"active": True, "token_type": "Bearer", **claims})


async def lab_token(request):
    case = request.query_params.get("case", "read")
    if case not in CASES:
        return PlainTextResponse(f"unknown case, use one of: {', '.join(CASES)}\n", 404)
    return PlainTextResponse(CASES[case]())


app = Starlette(routes=[
    Route("/.well-known/oauth-authorization-server", metadata), Route("/jwks.json", jwks),
    Route("/token", token, methods=["POST"]), Route("/introspect", introspect, methods=["POST"]),
    Route("/lab/token", lab_token),
])

if __name__ == "__main__":
    log(f"issuer {ISSUER}, tokens valid {TTL}s, audience {RESOURCE}")
    uvicorn.run(app, host="127.0.0.1", port=PORT, log_level="warning")
