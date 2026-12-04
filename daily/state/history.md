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
