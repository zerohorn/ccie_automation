"""ask.py: a terminal host for vlanops that answers elicitations (gap lab 2.4.b, Task 4 starter).

  python ask.py delete_vlan '{"vlan_id": 20, "site": "hq"}'          (stdio: starts server.py)
  python ask.py --url http://127.0.0.1:8000/mcp add_vlan '{"vlan_id": 40, "site": "hq"}'

Enter keeps a field's default. Ctrl-D or Ctrl-C at any prompt = cancel.
"""

import asyncio
import json
import re
import sys
from urllib.parse import urlsplit

from fastmcp import Client
from fastmcp.client.elicitation import ElicitResult

SERVER = {"name": "?"}  # filled in after initialize


class Cancelled(Exception):
    pass


async def read(prompt: str) -> str:
    """input() in a thread so the event loop keeps running. EOF/Ctrl-C -> Cancelled."""
    try:
        return await asyncio.to_thread(input, prompt)
    except (EOFError, KeyboardInterrupt):
        raise Cancelled from None


def options(prop: dict) -> list[tuple[str, str]] | None:
    """(value, label) pairs for the four enum shapes in spec 2025-11-25, else None.

    single untitled: {"type": "string", "enum": [...]}
    single titled:   {"type": "string", "oneOf": [{"const": v, "title": t}, ...]}
    multi untitled:  {"type": "array", "items": {"enum": [...]}}
    multi titled:    {"type": "array", "items": {"anyOf": [{"const": v, "title": t}, ...]}}
    """
    src = prop.get("items", {}) if prop.get("type") == "array" else prop
    if "enum" in src:
        return [(v, v) for v in src["enum"]]
    for key in ("oneOf", "anyOf"):
        if key in src:
            return [(o["const"], o.get("title", o["const"])) for o in src[key]]
    return None


def coerce(prop: dict, raw: str):
    """Turn typed text into the JSON value the schema asks for. ValueError = ask again."""
    kind, opts = prop.get("type"), options(prop)
    if opts:
        picks = [p.strip() for p in raw.split(",") if p.strip()] if kind == "array" else [raw]
        values = []
        for p in picks:
            if p.isdigit() and 1 <= int(p) <= len(opts):
                values.append(opts[int(p) - 1][0])
            elif p in [v for v, _ in opts]:
                values.append(p)
            else:
                raise ValueError(f"{p!r} is not one of the choices")
        return values if kind == "array" else values[0]
    if kind == "boolean":
        if raw.lower() in ("y", "yes", "true"):
            return True
        if raw.lower() in ("n", "no", "false"):
            return False
        raise ValueError("answer y or n")
    if kind in ("integer", "number"):
        value = int(raw) if kind == "integer" else float(raw)
        if "minimum" in prop and value < prop["minimum"] or "maximum" in prop and value > prop["maximum"]:
            raise ValueError(f"must be between {prop.get('minimum')} and {prop.get('maximum')}")
        return value
    if "maxLength" in prop and len(raw) > prop["maxLength"]:
        raise ValueError(f"at most {prop['maxLength']} characters")
    if "pattern" in prop and not re.search(prop["pattern"], raw):
        raise ValueError(f"must match {prop['pattern']}")
    return raw


async def prompt_field(key: str, prop: dict, required: bool):
    """Ask for one property. Returns the value, or None to leave it out."""
    # TODO Task 4: show title (mark required), choices, description and default;
    # Enter keeps the default; re-ask on ValueError from coerce().
    raise NotImplementedError("prompt_field")


async def handler(message, response_type, params, context):
    """Answer one elicitation/create request. Return an ElicitResult."""
    # TODO Task 4 (see the page for the rules this must follow).
    raise NotImplementedError("handler not written yet")


async def main() -> None:
    args = sys.argv[1:]
    target = "server.py"
    if args and args[0] == "--url":
        target, args = args[1], args[2:]
    if not args:
        sys.exit(__doc__)
    tool, arguments = args[0], json.loads(args[1]) if len(args) > 1 else {}
    async with Client(target, elicitation_handler=handler) as client:
        SERVER["name"] = client.initialize_result.serverInfo.name
        res = await client.call_tool(tool, arguments, raise_on_error=False)
    body = res.structured_content if res.structured_content else res.content[0].text
    print(f"\nResult{' (tool error)' if res.is_error else ''}: {json.dumps(body) if isinstance(body, dict) else body}")


if __name__ == "__main__":
    asyncio.run(main())
