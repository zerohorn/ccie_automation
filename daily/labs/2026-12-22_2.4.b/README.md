# Gap lab 2026-12-22: 2.4.b MCP elicitations

Starter files for the page `daily/pages/2026-12-22_gaplab_2.4.b_mcp-elicitations.html`. No solutions here; they are only in the page's collapsed blocks.

| File | What it is |
| --- | --- |
| `server.py` | `vlanops` FastMCP server. `list_vlans` works; `delete_vlan`, `add_vlan`, `shutdown_ports` and two helpers are TODO. `main()` holds the platform team's HTTP template (Task 5). |
| `check.py` | Scripted user. Answers every `elicitation/create` with accept, decline, cancel or silence and checks the result and the inventory. |
| `ask.py` | Terminal host for Task 4. `read()`, `options()`, `coerce()` and `main()` work; `prompt_field()` and `handler()` are TODO. |
| `inventory.json` | 4 switches, 3 sites. Kept in memory: every server start (and every check scenario) begins from this file. |
| `requirements.txt` | Exam pins from the v1.2 package list: fastmcp 3.2.4, mcp 1.27.1, pydantic 2.13.4. |

## Setup (Candidate Workstation)

```bash
git pull
cd daily/labs/2026-12-22_2.4.b
fastmcp version              # already 3.2.4 / 1.27.1? then skip the venv
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python check.py              # all in-memory checks (Tasks 1-3): 19 scenarios
python check.py 2 --show     # Task 2 only, print each elicitation request
python ask.py delete_vlan '{"vlan_id": 20, "site": "hq"}'     # Task 4, stdio
python server.py --http &    # Task 5
python check.py --http       # 3 scenarios over http://127.0.0.1:8000/mcp
```

A starter run prints `0/19 passed`. Each task's checks pass when that task is done. A refusal only counts if it's your own `ToolError` text: an unhandled exception shows up as `Error calling tool '<name>': ...` and fails.

Tested in a container on Python 3.13.18 with the pins above. Not tested on the CWS itself.
