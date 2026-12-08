"""check.py: a tiny MCP client for verifying the lab tasks (works with mcp 1.x and 2.x).

Usage:
  python check.py [--server server.py] [--stdio | --http URL] tools
  python check.py ... call NAME ['{"arg": "value"}']
  python check.py ... resources
  python check.py ... read URI

Default connection is in-memory (imports server.py and talks to its `mcp` object).
--stdio launches `python server.py` as a subprocess. --http connects to a running
Streamable HTTP server, e.g. --http http://127.0.0.1:8000/mcp
"""
import argparse
import asyncio
import importlib.metadata
import importlib.util
import json
import sys
from contextlib import asynccontextmanager
from pathlib import Path

import mcp

V2 = hasattr(mcp, "Client")
SDK = importlib.metadata.version("mcp")


def g(obj, snake, camel):
    """Read a field by its v2 (snake_case) or v1 (camelCase) attribute name."""
    return getattr(obj, snake, None) if hasattr(obj, snake) else getattr(obj, camel, None)


def load_app(path: Path):
    spec = importlib.util.spec_from_file_location("lab_server", path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(path.parent))
    spec.loader.exec_module(mod)
    return mod.mcp


@asynccontextmanager
async def connect(args):
    server = Path(args.server).resolve()
    if V2:
        from mcp import Client, StdioServerParameters

        if args.http:
            target = args.http
        elif args.stdio:
            target = StdioServerParameters(command=sys.executable, args=[str(server)], cwd=str(server.parent))
        else:
            target = load_app(server)
        async with Client(target) as c:
            print(f"# mcp {SDK} | protocol {c.protocol_version}")
            yield c
        return

    from mcp import ClientSession, StdioServerParameters

    if args.http:
        from mcp.client.streamable_http import streamablehttp_client

        async with streamablehttp_client(args.http) as (r, w, _):
            async with ClientSession(r, w) as s:
                init = await s.initialize()
                print(f"# mcp {SDK} | protocol {init.protocolVersion}")
                yield s
    elif args.stdio:
        from mcp.client.stdio import stdio_client

        params = StdioServerParameters(command=sys.executable, args=[str(server)], cwd=str(server.parent))
        async with stdio_client(params) as (r, w):
            async with ClientSession(r, w) as s:
                init = await s.initialize()
                print(f"# mcp {SDK} | protocol {init.protocolVersion}")
                yield s
    else:
        from mcp.shared.memory import create_connected_server_and_client_session

        async with create_connected_server_and_client_session(load_app(server)._mcp_server) as s:
            print(f"# mcp {SDK} | in-memory")
            yield s


def dump(label, value):
    print(f"{label}: {json.dumps(value, default=str)}")


async def run(args):
    errors = (mcp.MCPError,) if V2 else (__import__("mcp.shared.exceptions", fromlist=["McpError"]).McpError,)
    async with connect(args) as c:
        try:
            if args.cmd == "tools":
                for t in (await c.list_tools()).tools:
                    print(f"== {t.name}: {t.description}")
                    dump("input_schema ", g(t, "input_schema", "inputSchema"))
                    dump("output_schema", g(t, "output_schema", "outputSchema"))
            elif args.cmd == "call":
                r = await c.call_tool(args.name, json.loads(args.arguments))
                print(f"is_error: {g(r, 'is_error', 'isError')}")
                dump("structured_content", g(r, "structured_content", "structuredContent"))
                for i, block in enumerate(r.content):
                    print(f"content[{i}] {block.type}: {getattr(block, 'text', '')}")
            elif args.cmd == "resources":
                for res in (await c.list_resources()).resources:
                    print(f"resource: {res.uri} | name={res.name} | mime={g(res, 'mime_type', 'mimeType')}")
                tpl = await c.list_resource_templates()
                for t in g(tpl, "resource_templates", "resourceTemplates"):
                    print(f"template: {g(t, 'uri_template', 'uriTemplate')} | name={t.name} | mime={g(t, 'mime_type', 'mimeType')}")
            elif args.cmd == "read":
                r = await c.read_resource(args.uri)
                for item in r.contents:
                    print(f"[{g(item, 'mime_type', 'mimeType')}] {getattr(item, 'text', '<blob>')}")
        except errors as e:
            print(f"JSON-RPC error {e.error.code}: {e.error.message}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--server", default=str(Path(__file__).with_name("server.py")))
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--stdio", action="store_true", help="launch the server as a subprocess")
    mode.add_argument("--http", metavar="URL", help="connect to a Streamable HTTP server")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("tools")
    call = sub.add_parser("call")
    call.add_argument("name")
    call.add_argument("arguments", nargs="?", default="{}")
    sub.add_parser("resources")
    read = sub.add_parser("read")
    read.add_argument("uri")
    asyncio.run(run(p.parse_args()))


if __name__ == "__main__":
    main()
