"""netinv: the 2.4-core MCP server, now to be protected (gap lab 2.4.a, 2026-12-15).

The tools already work and anyone who can reach the port can use them, including add_vlan.
You add authentication and authorization in Tasks 1, 2, 3 and 5 of the page.
Tested SDK: mcp 2.3.0. On mcp 1.x swap the lines marked "v1:".
"""
import json
import os
import sys
from pathlib import Path
from typing import Annotated, Literal

from pydantic import Field

from mcp.server import MCPServer                                   # v1: from mcp.server.fastmcp import FastMCP
from mcp.server.mcpserver.exceptions import ToolError              # v1: from mcp.server.fastmcp.exceptions import ToolError

RESOURCE = os.environ.get("NETINV_URL", "http://127.0.0.1:8000/mcp")   # the exact URL clients connect to
ISSUER = os.environ.get("IDP_ISSUER", "http://127.0.0.1:9000")         # the authorization server we trust

DEVICES = {d["hostname"]: d for d in json.loads(Path(__file__).with_name("inventory.json").read_text())["devices"]}
VLANS: dict[str, dict[int, str]] = {}


# --- Tasks 1 and 2: token verifier and AuthSettings ------------------------


mcp = MCPServer("netinv")                                          # v1: mcp = FastMCP("netinv")


# --- Task 3: require_scope() helper ----------------------------------------


@mcp.tool()
def list_devices(platform: Literal["cat8000v", "iosvl2", "n9kv"] | None = None) -> list[str]:
    """List device hostnames, optionally for one platform."""
    return [h for h, d in DEVICES.items() if platform in (None, d["platform"])]


@mcp.tool()
def add_vlan(hostname: str, vlan_id: Annotated[int, Field(ge=1, le=4094, strict=True)], name: str) -> str:
    """Add a VLAN to a device (in memory only)."""
    if hostname not in DEVICES:
        raise ToolError(f"unknown device {hostname}")
    VLANS.setdefault(hostname, {})[vlan_id] = name
    return f"VLAN {vlan_id} ({name}) added to {hostname}"


# --- Task 5: scope challenge middleware ------------------------------------


if __name__ == "__main__":
    if sys.argv[1:] == ["http"]:
        mcp.run(transport="streamable-http")                       # http://127.0.0.1:8000/mcp
    else:
        mcp.run()                                                  # stdio
