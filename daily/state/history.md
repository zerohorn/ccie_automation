# History (v1.2 tutor): one entry per run

date | type | unit | title | file | artifact URL | questions asked (full text) | link audit counts

## 2026-12-04 (Friday recall)

- Date: 2026-12-04
- Type: recall
- Unit: wb-ch1-2 (workbook Ch 1 all 10 items; Ch 2 Video 2a, Tasks 2.1–2.3)
- Title: Recall Quiz Dec 4 (page h1 "Recall Quiz, Friday 4 December 2026")
- File: daily/pages/2026-12-04_recall_wb-ch1-2_click-typer-graphql-restx.html
- Artifact: https://claude.ai/artifact/HBTeyAjEHHBFhK3ETFF4Sv
- Pace check: ON TRACK, 0 weeks behind. Current chapter Ch 2 (wip, 4/7). Next checkpoint 2027-01-03 "Data models done": 20 items left (Ch 2 ×3, Ch 3 ×6, Ch 4 ×5, Ch 6 ×6) in 4.3 wk = 4.7 items/wk. Later blocks need 8.5 (to Jan 31, 34 items), 8.3 (to Feb 28, 33 items), 9.3/wk (to Mar 21, 28 items). Pushed back: bank slack in December. Done column blank for all 14 done items, so velocity can't be measured yet.
- Weighting: no Done dates, no Notes, no Pass 2 entries in the tracker, so Ch 2 was treated as most recent (5 questions) and Ch 1 as older (7 questions). No gap labs in history yet, so no gap-lab questions.
- Questions asked (full text):
  1. (Video 2a / Task 2.1 · 2.1) Api(app, prefix="/api/v1"), ns = api.namespace("devices"), @ns.route("/<string:hostname>"). Which URL does GET for r1 use, where are the Swagger UI and the spec served, and what does /api/v1/devices/r1/ return? (answer: /api/v1/devices/r1; UI at /, spec /api/v1/swagger.json; trailing slash and /api/v1/ are 404; doc= defaults to the root, prefix doesn't move it)
  2. (Task 2.2 · 2.1) @ns.marshal_with(device, code=201) on post() that returns create_device(api.payload): test expects 201 and gets 200. Why, and the one-line fix? (answer: code= is documentation only; return obj, 201)
  3. (Task 2.3 · 2.1, 5.1.a) Model with required hostname and mgmt_ip; @ns.expect(device); POST {"hostname": "r2"} returns 201. Why, two fixes, the fixed response, and why RESTX_VALIDATE=True at the end of the file changes nothing? (answer: validate defaults False; expect(..., validate=True) / Api(validate=True) / RESTX_VALIDATE set before Api() is built; 400 {"errors": {"mgmt_ip": "'mgmt_ip' is a required property"}, "message": "Input payload validation failed"})
  4. (Task 2.3 · 2.1, 5.1) marshal_with(device) on a record {"hostname","mgmt_ip","password"}: what JSON goes out? (answer: hostname, site null, mgmt_ip; password dropped; skip_none / default=)
  5. (Task 2.3 · 5.5) authorizations apikey + security="apikey": Swagger shows a lock, curl without header gets 200. Why, and how to enforce 401? (answer: documentation only; decorator via method_decorators with hmac.compare_digest + abort(401))
  6. (Task 1.1 / Quiz 1 · 2.2) Click required --host and Choice --fmt: exit code and error line for `cli --fmt json` and `cli --host r1 --fmt xml`, and for --help? (answer: 2 / "Missing option '--host'." and "Invalid value for '--fmt': 'xml' is not one of 'json', 'yaml'."; --help 0; Abort 1)
  7. (Task 1.3 · 2.2) Write --token from LAB_TOKEN else hidden prompt, env var shown in help; with LAB_TOKEN set and --token cli, which wins, any prompt? (answer: envvar=, prompt=True, hide_input=True, show_envvar=True; command line > envvar > default_map > default; no prompt)
  8. (Task 1.4 · 2.2) Group callback does ctx.obj["base_url"] = base_url; `cli show` crashes: exception, fix, and why `cli show --base-url https://x` fails after the fix? (answer: TypeError 'NoneType' object does not support item assignment; ctx.ensure_object(dict) or cli(obj={}); group options go before the subcommand → "No such option '--base-url'." exit 2)
  9. (Task 1.5 · 2.2) Typer main(hostname: str, port: int = 830, verbose: bool = False): `python app.py --hostname r1` fails. Error, right invocation, and how to make --hostname a required option? (answer: "No such option: --hostname" exit 2; `app.py r1 --port 22 --verbose`; Annotated[str, typer.Option()] with no default)
  10. (Task 1.2 · 2.3.a) requests.post(..., data={"hostname": "r1"}) gets 415 and the script prints the error JSON as success. Two bugs? (answer: data= form-encodes, use json=; check raise_for_status / status_code, r.json() success ≠ request success)
  11. (Video 1b / Task 1.7 · 2.3.b) GraphQL client checks status_code == 200 then reads r.json()["data"]; a field typo gives KeyError: 'data' on an application/json server. Why, and what to check? (answer: legacy application/json servers may 2xx validation errors; errors before execution → no data key; check body.get("errors") and raise ClickException)
  12. (Task 1.6 · 2.3.b) Bruno query `{ device_list(name: $name) ... }` + Variables {"name": "r1"} → "Variable '$name' is not defined." Fix, and what does $name: String do against a String! argument? (answer: declare in a named operation, shorthand can't declare variables; "Variable '$name' of type 'String' used in position expecting type 'String!'.")
- Verification: every snippet and error string ran in this session (Python 3.13.18, click 8.5.1, typer 0.29.3, Flask 3.1.3, flask-restx 1.3.2, requests 2.34.2, graphql-core 3.3.2) via Flask test client, CliRunner, a local http.server and graphql_sync.
- Version flags: Click docs 8.6.x vs tested 8.5.1; Flask-RESTX docs 1.1.1.dev vs tested 1.3.2; Python pin 3.13.9 vs 3.13.18. Workstation package versions unknown.
- Unverified claims flagged on page: error wording on the v1.2 workstation (Typer, graphql-core quote style); Q11 status behavior not tested against NetBox 4.5.8; Bruno pane names from docs only.
- v1.2 package list check: NOT available. Both CLN URLs return a JavaScript shell to curl; WebFetch permission was not granted (unattended run); search shows no pyproject.toml or uv.lock. MCP SDK stays unpinned.
- Gap queue sync: no workbook chapter added for any gap unit; no `!`, `weak:` or `covered by workbook` edits. No unit eligible (every prerequisite needs WB Ch 2 done or later chapters); next gap lab (Tue 2026-12-08) = 2.4-core with a JSON Schema/OpenAPI primer unless Ch 2 is done by then.
- State bootstrapped this run: link-library.md seeded from the v1.1 archive (642 candidate URLs, 3 dead); history.md created.
- Link audit: 17 ✅ · 1 🔎 · 0 removed

## 2026-12-08 (Tuesday gap lab)

- Date: 2026-12-08
- Type: gaplab
- Unit: 2.4-core (gap unit 1 of 14), Build
- Title: MCP Server Fundamentals Lab (page h1 "MCP server fundamentals: tools, resources and structured I/O")
- File: daily/pages/2026-12-08_gaplab_2.4-core_mcp-tools-resources-structured-io.html
- Starter files: daily/labs/2026-12-08_2.4-core/ (server.py starter, check.py verification client for mcp 1.x and 2.x, inventory.json sample data, requirements.txt mcp==2.3.0, README.md)
- Artifact: https://claude.ai/artifact/FgyfLqTmqixsPykQhzaH5o
- Unit selection: no unit eligible (WB Ch 2 still wip 4/7; every prerequisite needs Ch 2 or later), so took the first unit, 2.4-core, with a JSON Schema / OpenAPI primer for the open Ch 2 items. No `!`, `weak:` or `covered by workbook` edits; no new workbook chapter covers any gap unit.
- Tasks: T1 list_devices (Literal enum, optional param) · T2 get_device -> Device (Pydantic outputSchema, structuredContent + text copy, ToolError) · T3 add_vlan (Field ge/le/max_length/pattern/strict, error ladder) · T4 resource inventory://devices + template inventory://devices/{hostname}, ResourceNotFoundError -32602 · T5 stdio + Streamable HTTP + raw curl tools/call (2026-07-28 _meta + Mcp-Method/Mcp-Name) · Stretch: RESTCONF-backed get_interfaces on router1 (no solution, unverified).
- Verification: every solution block was re-extracted from the page, assembled into the starter and run with check.py (in-memory, --stdio, --http) on mcp 2.3.0 (pydantic 2.13.5, Python 3.13.18); v1 diff run on mcp 1.30.0 (pydantic 2.14.4) in-memory, stdio and HTTP. Raw curl over HTTP captured. flask-restx 1.3.2 used for the primer and spaced questions.
- Findings worth reusing: v2 crash text is "Error executing tool X" only, v1.30.0 appends str(exc); unknown tool → isError "Unknown tool: X" in both SDKs (spec example shows -32602); v1.30.0 ResourceError → JSON-RPC code 0, v2 ResourceNotFoundError → -32602; Pydantic lax coerces "20" → 20 unless strict=True, Flask-RESTX (jsonschema) rejects it with 400; missing Mcp-Method header → -32020, missing _meta → -32602; stray print() on a stdio server made the v2 client log Invalid JSON but the call completed.
- Questions asked (full text):
  1. (2.4.e) A tool is annotated -> list[str] and returns three hostnames. What's in outputSchema, what's in structuredContent, and how many content blocks are there? (answer: object schema with required "result" string array; {"result": [...]}; three text blocks)
  2. (2.4.e) The model sends vlan_id: 5000 to a tool bounded 1–4094. JSON-RPC error or result, and what does the model read? (answer: result, isError true, "Input should be less than or equal to 4094")
  3. (2.4 core) A tool raises KeyError('secret'). What reaches the client on mcp 2.3.0, and on 1.30.0? (answer: v2 "Error executing tool X"; v1 "Error executing tool X: 'secret'"; use ToolError)
  4. (2.4 core) Under 2026-07-28, resources/read hits a missing record. What must the server send, and never send? (answer: JSON-RPC -32602, clients also accept -32002; never empty contents)
  5. (Spaced, WB Task 2.3 · 2.1) Flask-RESTX fields.Integer(required=True, min=1, max=4094): what's in swagger.json, and which spec version is it? (answer: definitions {"type":"integer","minimum":1,"maximum":4094}, field in required; "swagger": "2.0")
  6. (Spaced, WB Task 2.3 · 2.1, 5.1.a) {"vlan_id": "20"} goes to Flask-RESTX with validate=True, and to Task 3's tool without strict=True. Results? (answer: RESTX 400 {"errors": {"vlan_id": "'20' is not of type 'integer'"}, "message": "Input payload validation failed"}; MCP accepts as 20)
  - Spaced-question note: no history entries were 7–21 days old, so both came from done WB Ch 2 items.
- SDK pin status: v1.2 package list still NOT published (CLN equipment list page is a JS shell to WebFetch; no pyproject.toml/uv.lock seen in search). Current stable used: mcp 2.3.0 (released 2026-10-02); v1 line 1.30.0 (2026-09-07). mcp 2.0.0 and spec 2026-07-28 both dated 2026-07-28. Page teaches both v1 and v2 deltas.
- Unverified claims flagged on page: workstation SDK version; mcp dev / Inspector (Node.js) on the CWS; stretch RESTCONF tool; Pydantic error wording on Python 3.13.9; unknown-tool behavior is SDK-specific.
- Link audit: 20 ✅ · 2 🔎 · 0 removed
- Next: Thu 2026-12-10 = 3.1-fmc (first remaining unit; still not eligible unless Ch 2 is done, so add a Ch 2 primer if needed). MCP units are not back to back: 2.4.a after 3.1-fmc.

## 2026-12-10 (Thursday gap lab)

- Date: 2026-12-10
- Type: gaplab
- Unit: 3.1-fmc (gap unit 2 of 14), Modify/Troubleshoot
- Title: FMC REST API Scripts Lab (page h1 "FMC REST API scripts: tokens, paging and the three 429s")
- File: daily/pages/2026-12-10_gaplab_3.1-fmc_fmc-api-scripts.html
- Starter files: daily/labs/2026-12-10_3.1-fmc/ (fmc_client.py broken client, list_networks.py, import_hosts.py + hosts.csv (40 hosts), drift_watch.py, mock_fmc.py stdlib FMC mock with [doc]/[mock] tags, mock_openapi.json OpenAPI 3.0.3 of the mock, requirements.txt, README.md)
- Artifact: https://claude.ai/artifact/GWDdQSRf7rxrM2S7L3JHQu
- Unit selection: no unit eligible (WB Ch 2 still wip 4/7; 3.1-fmc needs WB Ch 1-2), so took the first remaining unit, 3.1-fmc, with an OpenAPI primer (API Explorer "Download Spec" + jq on mock_openapi.json) for the open Ch 2 items (Video 2b, Task 2.4). No `!`, `weak:` or `covered by workbook` edits; no workbook chapter covers any gap unit. Not an MCP unit, so 2.4.a can follow.
- Tasks: T1 Troubleshoot: client reads tokens from r.json() (204, empty body -> requests.exceptions.JSONDecodeError), then sends Authorization: Bearer (-> 401); fix = X-auth-* response headers + X-auth-access-token request header · T2 Troubleshoot: report shows 25 of 60 with blank values; fix = offset/limit loop (limit up to 1000) + expanded=true · T3 Troubleshoot: ThreadPoolExecutor(8) import -> 429 "Parallel add/update/delete operations are blocked" on 39 of 40; fix = one bulk=true POST (chunks <= 1000) · T4 Modify: request() wrapper with refresh on 401 (3 refreshes then generatetoken) and 429 back-off (Retry-After else 1-16 s) · Stretch (no solution): idempotent import + deploy via API Explorer spec (unverified).
- Verification: every seeded bug reproduced on the mock (JSONDecodeError; 401; total 25; created 1 of 40 with 39 x 429). Solution diffs were re-extracted from the published HTML, applied with patch to fresh starters and run: domain + "networks reachable: True"; total 60 (PAGE=1000/25/20); created 40 of 40 with 1 write; TTL=4 s mock: "completed 30 polls", stats logins 2 / refreshes 6 / rejected_401 7; GET limit 10 per 5 s: 40 GETs ok with 9 x 429 absorbed (~21 s). Python 3.13.18, requests 2.34.2, jq 1.7, openapi-spec-validator 0.9.0, Click 8.5.0.
- Findings worth reusing: FMC 10.0 GET limit is 300/min per IP (120 before 7.6, so older docs and the v1.1 notes say 120); writes are one at a time (429 "Too Many Writes"); 10 concurrent connections per IP; payload > 2,048,000 bytes -> 422. 10.0 guide still says bulk rule posting is "only available for access rules" while the hosts POST lists a bulk parameter. Tech note 221075 calls the API OAuth 2.0; the 10.0 guide's flow is Basic -> token headers. requests sends params={"expanded": True} as expanded=True.
- Questions asked (full text):
  1. (3.1 FMC) A script does token = r.json()["access_token"] right after generatetoken. What happens, and where are the token and the domain? (answer: requests.exceptions.JSONDecodeError on the 204 empty body; X-auth-access-token / X-auth-refresh-token headers; DOMAIN_UUID header)
  2. (3.1 FMC, 1.5) Name the three causes of a 429 on FMC 10.0 and the script change for each. (answer: >300 GET/min per IP -> bigger pages + back-off; parallel writes -> serialize or bulk; >10 concurrent connections per IP -> cap the pool; 120/min is pre-7.6)
  3. (3.1 FMC, 1.5) A token has been refreshed three times and the next call gets 401. What does the script send next, and what did each refresh need? (answer: new POST generatetoken with Basic auth; each refresh POST refreshtoken with both X-auth headers, old access token invalidated)
  4. (3.1 FMC, 1.5 authN/authZ) A job fails with 401 at random times, but only on days someone works in the FMC GUI. Cause and fix? (answer: shared account; UI and API logins log each other out without warning; dedicated API user)
  5. (Spaced, WB Task 1.2 · 2.3.a; revisits 12-04 Q10) A teammate swaps json=payload for data=payload in fmc_client.post. What body and Content-Type go out? And with data=json.dumps(payload)? (answer: application/x-www-form-urlencoded name=WEB-DMZ-01&value=192.0.2.1; json.dumps -> JSON text with no Content-Type; FMC status untested)
  6. (Spaced, WB Task 1.3 · 2.2; revisits 12-04 Q7) Click --host envvar FMC_HOST required show_envvar, --page IntRange(1, 1000): output and exit code with FMC_HOST unset and no flag, and with --page 5000? (answer: exit 2 "Error: Missing option '--host' (env var: 'FMC_HOST')."; exit 2 "Error: Invalid value for '--page': 5000 is not in the range 1<=x<=1000.")
  - Spaced-question note: no history entry was 7–21 days old, so both revisit the oldest entry (2026-12-04, 6 days) with new scenarios.
- SDK/package pin status: v1.2 package list still NOT checked successfully. Search for "CCIE Automation (v1.2) Equipment and Software List" returned no CLN page this run; fetching the two library candidates was refused (permission not answered in this unattended run). MCP SDK stays unpinned (current stable per 2026-12-08 run: mcp 2.3.0). FMC pin used: 10.0 (guide dated 2025-12-03; a 10.1 guide exists, unread).
- Unverified claims flagged on page: FMC 10.0 spec flavour (OpenAPI 3 vs Swagger 2.0); expanded=True acceptance; paging fields, list reference shape and empty-page items key; refresh response format and refresh after expiry; Retry-After on 429; bulk host response body and duplicate handling; FMC status for form-encoded bodies; deployment endpoints (stretch); [mock] error wordings.
- Length: ~2,240 prose words excluding code (~1,670 outside collapsed hints/solutions/answers); 2 inline SVGs + 1 comparison table.
- Link audit: 11 ✅ · 0 🔎 · 0 removed
- Next: Fri 2026-12-11 recall quiz. Tue 2026-12-15 gap lab = 2.4.a MCP authentication and authorization (first remaining unit; still not eligible unless WB Ch 2 is done, in which case no primer is needed).
