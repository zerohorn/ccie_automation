"""netchange: VLAN and SNMP change tools that leave a trail (gap lab 2.4.c).

Exam pins: fastmcp 3.2.4, mcp 1.27.1, protocol 2025-11-25.
Run:  NETCHANGE_USER=matt python server.py      (stdio)
      python server.py --http                   (Streamable HTTP, 127.0.0.1:8000/mcp)
Test: python check.py [1 2 3 4] [-v]            python check.py --http
"""

import copy
import hashlib  # noqa: F401  (Task 2)
import json
import os
import sys
import time  # noqa: F401  (Task 2)
from pathlib import Path
from typing import Any, Literal

from fastmcp import Context, FastMCP
from fastmcp.exceptions import ToolError
from fastmcp.server.dependencies import get_access_token  # noqa: F401  (Task 2)
from fastmcp.server.middleware import Middleware, MiddlewareContext  # noqa: F401
from pydantic import BaseModel

import devices
from audit_store import AuditStore
from ops_logging import setup_ops_logging

SEED = json.loads(Path(__file__).with_name("inventory.json").read_text())
INV = copy.deepcopy(SEED)
AUDIT = AuditStore(os.environ.get("NETCHANGE_AUDIT", "audit.jsonl"))
LOG = setup_ops_logging(os.environ.get("NETCHANGE_OPS_LOG", "ops.log"))

Site = Literal["hq", "dc1", "branch1"]
SECRET_KEYS = {"community", "secret", "password", "token", "key"}


class Denied(ToolError):
    """The caller may not make this change."""


class ChangeResult(BaseModel):
    status: Literal["applied", "no_change"]
    detail: str
    switches: list[str] = []


def reset() -> None:
    """check.py calls this between scenarios."""
    INV.clear()
    INV.update(copy.deepcopy(SEED))


def switches_at(site: str) -> list[dict]:
    return [s for s in INV["switches"] if s["site"] == site]


def find_switch(name: str) -> dict:
    for s in INV["switches"]:
        if s["name"] == name:
            return s
    raise ToolError(f"Unknown switch {name!r}. No change made.")


# ---------------------------------------------------------------- Task 2
def principal(ctx: Context | None) -> str:
    """Who is calling: 'oauth:<sub>' over HTTP, 'local:<user>' on stdio."""
    # TODO Task 2: 'oauth:<sub>' (or client_id) when the request carries a token
    user = os.environ.get("NETCHANGE_USER")
    return f"local:{user}" if user else "anonymous"


def redact(value: Any) -> Any:
    """Copy of value with every SECRET_KEYS entry replaced by '***'."""
    # TODO Task 2
    return value


def require_writer(ctx: Context) -> str:
    who = principal(ctx)
    writers = os.environ.get("NETCHANGE_WRITERS", "local:matt,oauth:ops-bot").split(",")
    if who not in writers:
        raise Denied(f"{who} may not make changes. No change made.")
    return who


def lab_auth():
    """Static lab tokens for --http. The 2.4.a lab replaced this with a JWT verifier."""
    if "--http" not in sys.argv:
        return None
    from fastmcp.server.auth.providers.jwt import StaticTokenVerifier

    return StaticTokenVerifier(
        tokens={
            "tok-ops": {"client_id": "ops-bot", "sub": "ops-bot", "scopes": ["netchange"]},
            "tok-noc": {"client_id": "noc-view", "sub": "noc-view", "scopes": ["netchange"]},
        },
        required_scopes=["netchange"],
    )


mcp = FastMCP("netchange", auth=lab_auth())  # TODO Task 1: default client log level


class AuditMiddleware(Middleware):
    """One audit record per tools/call, whatever the outcome."""

    async def on_call_tool(self, context: MiddlewareContext, call_next):
        # TODO Task 2
        return await call_next(context)


mcp.add_middleware(AuditMiddleware())


# ---------------------------------------------------------------- tools
@mcp.tool
def list_vlans(site: Site) -> dict[str, dict[str, str]]:
    """VLANs per switch at a site. Read-only."""
    return {s["name"]: s["vlans"] for s in switches_at(site)}


@mcp.tool
async def delete_vlan(vlan_id: int, site: Site, ctx: Context) -> ChangeResult:
    """Delete a VLAN from every switch at a site."""
    who = require_writer(ctx)
    targets = [s for s in switches_at(site) if str(vlan_id) in s["vlans"]]
    if not targets:
        raise ToolError(f"VLAN {vlan_id} does not exist at {site}. No change made.")
    names = [s["name"] for s in targets]
    ports = [f"{s['name']} {p['name']}" for s in targets for p in s["ports"] if p["vlan"] == vlan_id]
    # TODO Task 1: tell the client what is about to happen (and warn about ports)
    for s in targets:
        devices.remove_vlan(s, vlan_id)
        # TODO Task 1: one debug message per switch
    LOG.info("delete_vlan %s at %s by %s on %s", vlan_id, site, who, ",".join(names))
    return ChangeResult(status="applied", detail=f"VLAN {vlan_id} deleted.", switches=names)


@mcp.tool
async def rotate_community(switch: str, community: str, ctx: Context) -> ChangeResult:
    """Replace the SNMP read-only community on one switch.

    Lab construct: a real server would read the value from Vault (5.4) or use
    URL elicitation (2.4.b), so the model never sees it.
    """
    who = require_writer(ctx)
    sw = find_switch(switch)
    devices.set_ro_community(sw, community)
    LOG.info("rotate_community on %s by %s: snmp-server community %s RO", switch, who, community)
    # TODO Task 1: tell the client it's done, without the value
    return ChangeResult(status="applied", detail=f"Community rotated on {switch}.", switches=[switch])


# ---------------------------------------------------------------- run
def main() -> None:
    if "--http" in sys.argv:
        mcp.run(transport="http", host="127.0.0.1", port=8000, show_banner=False)
    else:
        mcp.run(show_banner=False)


if __name__ == "__main__":
    main()
