# Gap lab 2.4.a: MCP authentication and authorization (2026-12-15)

Page: `daily/pages/2026-12-15_gaplab_2.4.a_mcp-authn-authz.html`

You protect `netinv`, the MCP server from gap lab 2.4-core. Right now anyone who can reach its port can call `add_vlan`. By the end it checks JWTs from a separate authorization server, applies scopes per tool, and tells clients which scope they're missing. Everything runs on the workstation. No devices are touched.

## Files

| File | What it is |
| --- | --- |
| `server.py` | Starter: two working tools, no security. You add the rest |
| `client.py` | MCP client. `stdio` mode works as shipped; you finish `oauth` mode in Task 4 |
| `probe.py` | Raw HTTP checks with the standard library, so you see status codes and `WWW-Authenticate` |
| `idp.py` | Mock authorization server on port 9000: RFC 8414 metadata, JWKS, `/token` (client credentials, honours `resource`), `/introspect`, and `/lab/token?case=...` for good and deliberately bad tokens. **Lab use only**: plain HTTP, fixed secrets |
| `inventory.json` | Sample data from 2.4-core |
| `requirements.txt` | Versions this lab was tested on |

Solutions are only on the page, in the collapsed blocks.

## Run steps (Candidate Workstation)

```bash
cd ~/ccie_automation && git pull
cd daily/labs/2026-12-15_2.4.a
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# terminal 1: the authorization server (from Task 2 on)
python idp.py
# terminal 2: the MCP server
python server.py http
# terminal 3: checks
python probe.py call add_vlan '{"hostname": "switch1", "vlan_id": 20, "name": "IOT"}'   # works with no token: the problem
```

Ports are 8000 (MCP) and 9000 (IdP), both on 127.0.0.1. Use `127.0.0.1` in every URL, not `localhost`: the resource identifier is compared as a string.

`idp.py` makes a new signing key each time it starts. If you restart it, old tokens fail, and `server.py` can take up to 30 s to fetch the new key.

## Variables

| Variable | Used by | Default |
| --- | --- | --- |
| `NETINV_TOKEN` | server.py (Task 1) | none |
| `NETINV_LOCAL_SCOPES` | server.py over stdio (Task 3) | you choose the default |
| `CLIENT_ID`, `CLIENT_SECRET` | client.py (Task 4) | none; lab values are in the `idp.py` docstring |
| `NETINV_URL`, `IDP_ISSUER` | all | `http://127.0.0.1:8000/mcp`, `http://127.0.0.1:9000` |
| `IDP_PORT`, `TOKEN_TTL` | idp.py | 9000, 600 s |

## SDK v1

Swap the lines marked `v1:` in `server.py` and put `--legacy` first on every `probe.py` command, for example `python probe.py --legacy matrix`. `client.py` is v2 only.

Tested here (2026-12-15): Python 3.13.18, mcp 2.3.0 and 1.30.0, PyJWT 2.15.1.
