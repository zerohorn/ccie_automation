# Gap lab 2.4-core: MCP server fundamentals (2026-12-08)

Page: `daily/pages/2026-12-08_gaplab_2.4-core_mcp-tools-resources-structured-io.html`

You build `netinv`, an MCP server over a small HORNLAB01 inventory: three tools, one static resource and one resource template. No device access is needed. The stretch task optionally calls RESTCONF on router1.

## Files

| File | What it is |
| --- | --- |
| `server.py` | Starter. Imports, the data loader, the `mcp` server object and empty task sections. You write the tools and resources here |
| `inventory.json` | Sample data. Only router1's address comes from `lab-environment.md`; edit the others to match your lab if you care |
| `check.py` | A small MCP client for the Verification steps. It works with mcp 1.x and 2.x, and connects in-memory, over stdio or over Streamable HTTP |
| `requirements.txt` | The SDK version this lab was tested on |

Solutions are only on the page, in the collapsed blocks.

## Run steps (Candidate Workstation)

```bash
cd ~/ccie_automation && git pull
cd daily/labs/2026-12-08_2.4-core
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt          # mcp 2.3.0 (SDK v2)
python check.py tools                    # starter: prints the protocol line and no tools
```

If you want to practise on SDK v1 instead (the v1.2 workstation package list isn't published, so either is possible):

```bash
pip install "mcp>=1.28,<2"               # tested: 1.30.0
# then swap the three import/constructor lines marked "v1:" in server.py
```

## check.py cheat sheet

```bash
python check.py tools                                   # tools/list with input and output schemas
python check.py call get_device '{"hostname": "router1"}'
python check.py resources                               # resources/list + resources/templates/list
python check.py read inventory://devices/switch1
python check.py --stdio tools                           # launches python server.py as a subprocess
python check.py --http http://127.0.0.1:8000/mcp tools  # after: python server.py http
```

Tested here (2026-12-08): Python 3.13.18, mcp 2.3.0 with pydantic 2.13.5, and mcp 1.30.0 with pydantic 2.14.4.
