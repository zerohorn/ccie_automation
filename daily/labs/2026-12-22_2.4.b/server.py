"""vlanops: VLAN change tools that ask the user before they act (gap lab 2.4.b).

Exam pins: fastmcp 3.2.4, mcp 1.27.1, protocol 2025-11-25.
Run:  python server.py            (stdio)
      python server.py --http     (Streamable HTTP on 127.0.0.1:8000/mcp)
Test: python check.py [1 2 3] [--show]      python check.py --http
"""

import asyncio
import copy
import json
import sys
from pathlib import Path
from typing import Annotated, Literal

from fastmcp import Context, FastMCP
from fastmcp.exceptions import ToolError
from fastmcp.server.elicitation import (  # noqa: F401  (you will need these)
    AcceptedElicitation,
    CancelledElicitation,
    DeclinedElicitation,
)
from mcp.types import ClientCapabilities, ElicitationCapability  # noqa: F401
from pydantic import BaseModel, Field, ValidationError  # noqa: F401

SEED = json.loads(Path(__file__).with_name("inventory.json").read_text())
INV = copy.deepcopy(SEED)
ASK_TIMEOUT = 120.0  # seconds to wait for the user; check.py lowers it

Site = Literal["hq", "dc1", "branch1"]
VlanName = Annotated[str, Field(max_length=32, pattern=r"^[A-Za-z0-9_-]+$")]

mcp = FastMCP("vlanops")


class ChangeResult(BaseModel):
    status: Literal["applied", "no_change", "declined", "cancelled"]
    detail: str
    switches: list[str] = []


def reset() -> None:
    """check.py calls this between scenarios."""
    INV.clear()
    INV.update(copy.deepcopy(SEED))


def switches_at(site: str) -> list[dict]:
    return [s for s in INV["switches"] if s["site"] == site]


@mcp.tool
def list_vlans(site: Site) -> dict[str, dict[str, str]]:
    """VLANs per switch at a site. Read-only, never asks the user."""
    return {s["name"]: s["vlans"] for s in switches_at(site)}


# ---------------------------------------------------------------- Task 1
def require_elicitation(ctx: Context) -> None:
    """Refuse before asking if the client never declared elicitation."""
    # TODO Task 1: raise ToolError(...) when the client can't elicit.
    return None


async def ask(ctx: Context, message: str, response_type, **kwargs):
    """ctx.elicit with a deadline. No answer in time counts as cancel."""
    # TODO Task 1: add the ASK_TIMEOUT deadline.
    return await ctx.elicit(message, response_type=response_type, **kwargs)


@mcp.tool
async def delete_vlan(vlan_id: int, site: Site, ctx: Context) -> ChangeResult:
    """Delete a VLAN from every switch at a site. Asks the user first."""
    # TODO Task 1
    raise NotImplementedError("delete_vlan")


# ---------------------------------------------------------------- Task 2
class VlanDetails(BaseModel):
    """TODO Task 2: the form the user fills in when add_vlan gets no name."""


@mcp.tool
async def add_vlan(
    vlan_id: Annotated[int, Field(ge=2, le=4094)],
    site: Site,
    ctx: Context,
    name: VlanName | None = None,
) -> ChangeResult:
    """Add a VLAN to every switch at a site. Asks for a name if none is given."""
    # TODO Task 2
    raise NotImplementedError("add_vlan")


# ---------------------------------------------------------------- Task 3
@mcp.tool
async def shutdown_ports(switch: str, ctx: Context) -> ChangeResult:
    """Shut access ports on one switch. The user picks which ones."""
    # TODO Task 3
    raise NotImplementedError("shutdown_ports")


# ---------------------------------------------------------------- Task 5
def main() -> None:
    if "--http" in sys.argv:
        # Platform team template for every HTTP MCP server ("scales behind the LB").
        mcp.run(
            transport="http",
            host="127.0.0.1",
            port=8000,
            show_banner=False,
            stateless_http=True,
            json_response=True,
        )
    else:
        mcp.run(show_banner=False)


if __name__ == "__main__":
    main()
