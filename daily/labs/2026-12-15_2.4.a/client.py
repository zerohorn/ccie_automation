"""client.py: an MCP client for gap lab 2.4.a (SDK v2, mcp 2.3.0).

  python client.py stdio TOOL '{"arg": 1}'    launches server.py over stdio (Task 3). Works as shipped
  python client.py oauth TOOL '{"arg": 1}'    discovers the IdP, gets a token, calls the tool (Task 4). You finish it

The oauth mode prints every HTTP exchange, so you can watch 401 -> metadata -> token -> retry.
"""
import asyncio
import json
import logging
import os
import sys

import httpx2

from mcp import Client, StdioServerParameters
from mcp.client.auth import OAuthFlowError
from mcp.client.streamable_http import streamable_http_client

URL = os.environ.get("NETINV_URL", "http://127.0.0.1:8000/mcp")
ISSUER = os.environ.get("IDP_ISSUER", "http://127.0.0.1:9000")
logging.getLogger("mcp.client.auth").setLevel(logging.CRITICAL)      # we print the OAuth error ourselves


class MemoryStorage:
    """The TokenStorage protocol: four async methods, nothing persisted."""

    def __init__(self):
        self.tokens = self.client_info = None

    async def get_tokens(self):
        return self.tokens

    async def set_tokens(self, tokens):
        self.tokens = tokens

    async def get_client_info(self):
        return self.client_info

    async def set_client_info(self, client_info):
        self.client_info = client_info


# --- Task 4: build the OAuth provider --------------------------------------
def build_auth(storage):
    raise NotImplementedError("Task 4: return a ClientCredentialsOAuthProvider")


async def trace(response):
    req = response.request
    bearer = req.headers.get("authorization", "").lower().startswith("bearer ")
    print(f"  {req.method:4} {req.url.path:42} {response.status_code}  "
          f"{'token' if bearer else '-':5}  {req.headers.get('mcp-method', '')} {req.headers.get('mcp-name', '')}".rstrip())


async def call(client, tool, arguments):
    print("protocol", client.protocol_version)
    result = await client.call_tool(tool, arguments)
    print(f"is_error={result.is_error}", " | ".join(getattr(c, "text", "") for c in result.content))


async def main(mode, tool, arguments="{}"):
    arguments = json.loads(arguments)
    if mode == "stdio":
        # The SDK hands the child only a short allow-list of variables, so pass NETINV_* on purpose.
        env = {k: v for k, v in os.environ.items() if k.startswith("NETINV_")}
        async with Client(StdioServerParameters(command=sys.executable, args=["server.py"], env=env)) as client:
            return await call(client, tool, arguments)
    storage = MemoryStorage()
    async with httpx2.AsyncClient(auth=build_auth(storage), event_hooks={"response": [trace]}) as http:
        async with Client(streamable_http_client(URL, http_client=http)) as client:
            await call(client, tool, arguments)
    print("token scope:", storage.tokens.scope)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("stdio", "oauth"):
        raise SystemExit(__doc__)
    try:
        asyncio.run(main(*sys.argv[1:4]))
    except* OAuthFlowError as group:
        leaf = group
        while isinstance(leaf, BaseExceptionGroup):
            leaf = leaf.exceptions[0]
        raise SystemExit(f"{type(leaf).__name__}: {leaf}")
