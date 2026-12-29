# Gap lab 2026-12-29: 2.4.c MCP logging and auditing

Starter files for the page `daily/pages/2026-12-29_gaplab_2.4.c_mcp-logging-auditing.html`. No solutions here; they are only in the page's collapsed blocks.

| File | What it is | Task |
| --- | --- | --- |
| `server.py` | `netchange` FastMCP server: `list_vlans`, `delete_vlan`, `rotate_community`. Tools work; client logging, `principal()` for tokens, `redact()` and `AuditMiddleware` are TODO. `--http` adds two static lab tokens. | 1, 2 |
| `devices.py` | Fake device layer (a teammate's): "pushes" config lines into the in-memory inventory. | 3 |
| `ops_logging.py` | Operator log to `ops.log` with a redaction filter (a teammate's). | 3 |
| `audit_store.py` | JSON Lines audit store. Works; Task 4 adds the hash chain and `verify()`. | 4 |
| `check.py` | Plays the client, then reads the log messages, `audit.jsonl` and `ops.log`. | all |
| `raw_stdio.sh` | Talks to `server.py` over stdio with no SDK and prints the start of each stdout line. | 3 |
| `inventory.json` | 4 switches, 3 sites (same as the 2.4.b lab). Kept in memory, so every start is clean. | |
| `requirements.txt` | Exam pins from the v1.2 package list: fastmcp 3.2.4, mcp 1.27.1, pydantic 2.13.4. | |

## Setup (Candidate Workstation)

```bash
git pull
cd daily/labs/2026-12-29_2.4.c
fastmcp version              # already 3.2.4 / 1.27.1? then skip the venv
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python check.py              # Tasks 1-4: 19 checks (Task 3 also starts server.py over stdio)
python check.py 2 -v         # Task 2 only, print every log message and audit record
python server.py --http &    # Task 2 over HTTP (127.0.0.1:8000/mcp)
python check.py --http       # 2 checks; reads ./audit.jsonl
NETCHANGE_USER=matt python server.py        # stdio, for a host or the Task 3 diagnostic
python audit_store.py verify audit.jsonl    # Task 4
```

A starter run prints `0/19 passed`. `check.py` points the server at temporary `audit.jsonl` and `ops.log` files; a server you start yourself writes them in this folder (`NETCHANGE_AUDIT`, `NETCHANGE_OPS_LOG` override the paths). Writers default to `local:matt,oauth:ops-bot` (`NETCHANGE_WRITERS`).

The SNMP community values and the inventory are made up. Tested in a container on Python 3.13.18 with the exam pins (plus pyjwt 2.12.1, starlette 1.0.0, uvicorn 0.46.0, httpx 0.28.1 from the same list). Not tested on the CWS itself. On HTTP, the server's stderr shows `Error in standalone SSE writer ... ClosedResourceError` when a client disconnects; that is SDK noise, not your code.
