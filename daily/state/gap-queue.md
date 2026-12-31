# Gap queue — v1.2 topics not in the CCIE workbook outline (as of 2026-12-03)

Edit freely: reorder lines, prefix `!` to run next, add `weak:` to a done unit to repeat it, mark `covered by workbook` to skip.
Format: `- [ ] <unit> | <topic> | <task mode> | prereq: <workbook chapters>`

Pins (2026-12-18, v1.2 package list published; re-issued 2026-12-23 as requirements.txt only, pins unchanged): MCP units build on fastmcp 3.2.4 / mcp 1.27.1, protocol 2025-11-25. 2.4-core and 2.4.a were built on mcp 2.3.0 / spec 2026-07-28; add `weak:` to either to get a FastMCP 3 re-run.

## Queue

- [x] 2.4-core | MCP server fundamentals: tools, resources, structured inputs/outputs (2.4.e) | Build | prereq: WB Ch 2 | done 2026-12-08 (ran with Ch 2 at 4/7 + JSON Schema primer)
- [x] 3.1-fmc | Secure Firewall Management Center API scripts | Modify/Troubleshoot | prereq: WB Ch 1-2 | done 2026-12-10 (ran with Ch 2 at 4/7 + OpenAPI primer)
- [x] 2.4.a | MCP authentication and authorization | Build | prereq: 2.4-core | done 2026-12-15
- [x] 3.1-splunk | Splunk Enterprise REST API and HEC scripts | Modify/Troubleshoot | prereq: WB Ch 1-2 | done 2026-12-24 (ran with Ch 2 at 4/7 + Ch 2 bridge; live Splunk 10.2.11 container)
- [x] 2.4.b | MCP elicitations | Build | prereq: 2.4-core | done 2026-12-22 (first MCP lab on fastmcp 3.2.4 / mcp 1.27.1)
- [x] 1.5 | Diagnose automation issues: long-running tasks, authN/authZ, connection limits, control/data-plane impact | Troubleshoot/Diagnose | prereq: WB Ch 7 | done 2026-12-31 (ran with WB Ch 7 at 0/10 + Netmiko bridge; Netmiko 4.6.0 / requests 2.33.1 against local SSH and RESTCONF mocks)
- [x] 2.4.c | MCP logging and auditing of activity | Build/Modify | prereq: 2.4-core | done 2026-12-29 (fastmcp 3.2.4 / mcp 1.27.1; + one Troubleshoot task)
- [ ] 3.1-sdwan | Catalyst SD-WAN Manager API scripts | Modify/Troubleshoot | prereq: WB Ch 1-2
- [ ] 2.4.d | MCP custom metadata (`_meta`) between client and server | Build | prereq: 2.4-core
- [ ] 3.1-catc | Catalyst Center API scripts (beyond auth/pagination) | Modify/Troubleshoot | prereq: WB Ch 1-2
- [x] 1.6 | Design an AI-enabled automation solution: agentic, conversational, data processing | Design | prereq: 2.4-core | done 2026-12-17 (first eligible unit: 3.1-splunk waits on WB Ch 2, MCP units can't run back to back)
- [ ] 2.9-sdwan | Network as Code for Catalyst SD-WAN: data model instances and defaults (2.9.a) | Build/Modify | prereq: WB Ch 12
- [ ] 2.9.b | nac-validate syntactic and semantic rules (ACI and SD-WAN) | Build/Troubleshoot | prereq: WB Ch 12
- [ ] 1.1-compare | Compare and recommend: Crosswork, NaC, RADKit, pyATS; AAP vs Terraform vs OpenTofu; Nornir/Netmiko/Scrapli | Design | prereq: WB Ch 7, 12, 22

## Second pass

(empty until the first pass is done)
