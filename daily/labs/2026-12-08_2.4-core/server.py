"""netinv: an MCP server over the HORNLAB01 inventory (gap lab 2.4-core, 2026-12-08).

Starter file. You add the tools and resources in Tasks 1-5 of the page.
Tested SDK: mcp 2.3.0 (v2, class MCPServer). On mcp 1.x, swap the import lines
marked "v1:" and see the v1/v2 table on the page.
"""
import json
import os
import sys
from pathlib import Path
from typing import Annotated, Literal  # noqa: F401  (you'll need these)

from pydantic import BaseModel, Field  # noqa: F401

from mcp.server import MCPServer                                    # v1: from mcp.server.fastmcp import FastMCP
from mcp.server.mcpserver.exceptions import ResourceNotFoundError, ToolError  # noqa: F401
# v1: from mcp.server.fastmcp.exceptions import ResourceError, ToolError

INVENTORY = Path(os.environ.get("NETINV_FILE", Path(__file__).with_name("inventory.json")))
DEVICES: dict[str, dict] = {d["hostname"]: d for d in json.loads(INVENTORY.read_text())["devices"]}

Platform = Literal["cat8000v", "iosvl2", "n9kv"]

mcp = MCPServer("netinv", instructions="Read-only lab inventory plus an in-memory VLAN change tool.")
# v1: mcp = FastMCP("netinv", instructions="...")


# --- Task 1: list_devices -------------------------------------------------


# --- Task 2: Device model + get_device ------------------------------------


# --- Task 3: add_vlan with constrained inputs and ToolError ---------------


# --- Task 4: resources -----------------------------------------------------


# --- Task 5: transports ----------------------------------------------------
if __name__ == "__main__":
    mcp.run()  # stdio. Task 5 adds an "http" option.
