# Topic Queue — CCIE Automation v1.1 Daily Tutor

Built: 2026-09-28, from blueprint-tracker.md fetched live from
github.com/zerohorn/ccie_automation (main branch) on this date. No units
were marked [x] in the tracker at build time (re-checked on every run through 2026-12-03: still none, except weekly reviews 2026-10-09, 2026-10-16, 2026-10-23, 2026-10-30 which did not re-fetch the tracker; 2026-11-06, 2026-11-09, 2026-11-10, 2026-11-11, 2026-11-12, 2026-11-13, 2026-11-16, 2026-11-17, 2026-11-18, 2026-11-19, 2026-11-20, 2026-11-23, 2026-11-24, 2026-11-25, 2026-11-26, 2026-11-27, 2026-11-30, 2026-12-01, 2026-12-02 and 2026-12-03 did and found none), so this is a full first pass.
Tier weights interleaved ~3:2:1 (Tier1:Tier2:Tier3); prereq chains enforced:
2.4→2.5→2.6, 3.4(dial-in)→3.4(dial-out)→3.5, 2.9.b→2.9.a.

Matt: edit this file to reorder. Prefix an item with `!` to bump it to the
front. Add `weak:` to a completed item's line to flag it for the Tier-1
rebuild once the first pass is exhausted.

Legend: [x] done · [ ] pending · T1 = gap tier, T2, T3 = proficiency-check tier

Weekly reviews done: wk1 2026-10-02 (units 1-4), wk2 2026-10-09 (units 5-8), wk3 2026-10-16 (units 9-12), wk4 2026-10-23 (units 13-16), wk5 2026-10-30 (units 17-20), wk6 2026-11-06 (units 21-24: 2.8.a-c, 3.3.a, 5.3, 2.2), wk7 2026-11-13 (units 25-28: 3.3.b, 5.4, 2.8.d-f, 3.3.c), wk8 2026-11-20 (units 29-32: 5.5, 2.9.b, 2.9.a, 3.1.aci), wk9 2026-11-27 (units 33-36: 1.1, 2.9.c-d, 3.1.iosxe, 1.2). Next weekly review: wk10 Friday 2026-12-04 (units 37-40: 3.1.cc-intersight, 3.1.meraki-fdm, 4.1.a-e, 3.1.ad-webex-nso). Next daily unit: Monday 2026-12-07, unit 41 (4.1.f-i); then Tuesday 2026-12-08, unit 42 (3.2.a-c); Wednesday 2026-12-09, unit 43 (3.2.d); Thursday 2026-12-10, unit 44 (4.2).
State note: history/link-library additions for 2026-10-23, 2026-10-26, 2026-10-27, 2026-10-28, 2026-10-29, 2026-10-30, 2026-11-02, 2026-11-03, 2026-11-04, 2026-11-05, 2026-11-06, 2026-11-09, 2026-11-10, 2026-11-11, 2026-11-12, 2026-11-13, 2026-11-16, 2026-11-17, 2026-11-18, 2026-11-19, 2026-11-20, 2026-11-23, 2026-11-24, 2026-11-25, 2026-11-26, 2026-11-27, 2026-11-30, 2026-12-01, 2026-12-02 and 2026-12-03 are saved as separate docs daily-notes/history-<date>.md and daily-notes/link-library-<date>.md (not merged into the main files); merge when convenient. Dates: 2026-10-23, 10-26, 10-27, 10-28, 10-29, 10-30, 11-02, 11-03, 11-04, 11-05, 11-06, 11-09, 11-10, 11-11, 11-12, 11-13, 11-16, 11-17, 11-18, 11-19, 11-20, 11-23, 11-24, 11-25, 11-26, 11-27, 11-30, 12-01, 12-02, 12-03.
Repo note (2026-12-03): docs/ already complete through 2026-12-02 (STEP 0 found nothing missing: 48 history entries, 48 docs files); today's page committed as 9093bd4 (pushed). The clone started on a detached HEAD at origin/main with local main behind; local main was fast-forwarded before committing. Every page from 2026-09-28 to 2026-12-03 is in docs/.
Lab note (tracker 2026-11-27): NSO (2.9) is still "fully unbuilt". Units 30, 31 and 34 are NSO; pages are reading-only until an NSO instance exists. Unit 40 NSO snippets (RESTCONF + MAAPI) are compiled only for the same reason; the equipment list puts NSO 6.5 local install + IOS CLI NED 6.109.4 + NX-OS CLI NED 5.27.3 on the CWS. APIC sim still deferred pending RAM upgrade; units 32 and 36 drills target the DevNet "ACI Simulator Always On" sandbox. router1 (Cat8000V 10.0.0.251) day-0 config has restconf + ip http secure-server but no netconf-yang. Weekly review 9 Part A drill (RESTCONF loopback reconcile script) is runnable on router1. Unit 39 drill (rcpoll:1.0 image) runs on the HORNLAB01 Docker host and reads router1's hostname over RESTCONF. Unit 40 drill (appd_alert.py) runs on the workstation against the page's stdlib mock (mock_appd_webex.py) — no AppD tenant or Webex org in the lab.
Scope note (2026-11-30, re-checked 2026-12-01 and 2026-12-03): the v1.1 Equipment and Software List has no Catalyst Center, Intersight, Meraki, FDM or Webex instance; "Cloud" lists only AppDynamics and ThousandEyes. It says documentation for the Python non-development dependencies in pyproject.toml will be provided. 3.1 drills for those platforms use local mock servers (unit 37 page ships cc_mock.py; unit 38 page ships fdm_mock.py; unit 40 page ships mock_appd_webex.py). The CWS Python package list (pyproject.toml + uv.lock from the equipment-list article) is not in the repo — Matt: copying it into the repo would let pages confirm which SDKs (catalystcentersdk/dnacentersdk, intersight, meraki, webexpythonsdk/webexteamssdk, ...) and which versions exist on the workstation (meraki 2.0.3 vs 4.x behave differently on 429 exhaustion — see 2026-12-01 history). Equipment list pins Docker 28.4.0 + compose plugin 2.39.4 but not the buildx plugin version (matters for `docker build --check`). AppD doc drift (2026-12-03): AppD 25.12+ docs make metric-data-v2 the main metric method; 25.7.0 docs keep the classic metric-data — which one the exam tenant/docs use is unknown.
Tooling note (2026-11-20): cisco.com blocks curl (403); verify cisco.com pages via WebFetch. (2026-11-27: WebFetch on cisco.com returns PROVENANCE_REQUIRED unless the exact URL appeared in this run's WebSearch results — search first, then fetch.) (2026-11-30: developer.cisco.com/docs/* now 302-redirects curl to the DevNet home page — use WebFetch with search-returned URLs; some Catalyst Center hub pages serve the home page even to WebFetch. github.com 403 to curl; WebFetch OK. pip install works for offline SDK source checks.) (2026-12-01: curl -L worked again for www.cisco.com FTD REST API guide chapters (HTTP 200, real content) and for developer.cisco.com/docs/firepower/* and /docs/ftd-api-reference/* (200, no redirect); developer.cisco.com/meraki/* pages are gzip — use curl --compressed; operation pages embed the OpenAPI operation JSON (spec 1.76.0) in the page text. raw.githubusercontent.com and pypi.org/pypi/<pkg>/json work; pypi.org HTML gives a client challenge. /etc/hosts is writable: a mock host named *.meraki.com is needed for the meraki SDK to follow absolute Link URLs.) (2026-12-02: the cloud container ships Docker Engine 29.9.3 + buildx 0.39.0 + compose v5.7.1; `dockerd` can be started (nohup dockerd &) and Docker Hub pulls work through the agent proxy. RUN steps that need PyPI need --network host + --build-arg HTTPS_PROXY=$HTTPS_PROXY + the proxy CA inside the image (a local CA-trusting copy of the base was used). Docker 28.4.0 static tgz downloads from download.docker.com, but starting it — as a replacement or as a second daemon on its own socket — was refused by the session permission classifier, so Docker tests run on 29.9.3; do not retry that. docs.docker.com: curl OK; appending .md to a search-returned page URL is a PROVENANCE DEVIATION unless the .md URL itself came from search — search usually returns the .md twin too.) (2026-12-03: curl -sSL --compressed OK for help.splunk.com (AppD docs), developer.webex.com (reference pages embed OpenAPI JSON; /docs/api/v1/* and /docs/bots redirect to /messaging/docs/*; /docs/basics redirects to the Meetings basics page — use /docs/rest-api-basics), webexcommunity.github.io (SDK docs + _modules source), www.cisco.com support docs (TAC 223150), nso-docs.cisco.com. `uv venv` + `uv pip install webexpythonsdk` was refused twice by the session permission classifier ("Undermining Oversight") — do not retry SDK installs; system Python 3.13.18 has requests 2.34.2 for mock tests; Playwright SVG bbox check works.) (2026-11-23/24/25: curl works for developer.cisco.com/meraki, nso-docs.cisco.com, kubernetes.io, docs.docker.com, grafana.com, rfc-editor.org, docs.python.org, ncclient.readthedocs.io, requests.readthedocs.io. 2026-11-26: curl also works for docs.ansible.com (200, no 429), developer.hashicorp.com (v1.13.x pages render server-side; block-reference pages are JS shells), learningcontent.cisco.com and ciscolive.com PDFs, pubhub.devnetcloud.com. releases.hashicorp.com, registry.terraform.io and galaxy.ansible.com are reachable, so Terraform 1.13.3 + ciscodevnet/aci 2.17.0 and ansible-core 2.19.3 + ansible.utils 6.0.1 / ansible.netcommon 8.4.0 / cisco.aci 2.12.0 can be installed for offline validate/schema/ansible-doc checks.)
Page note (2026-11-27): series CSS rule `svg .s{...;fill:none}` overrode SVG box fill attributes (boxes rendered unfilled on earlier pages); fixed on weekly review 9 by dropping fill:none from .s — reuse the fixed rule. (2026-12-02: never put trailing `# comments` on Dockerfile instruction lines in page snippets — they are parsed as arguments.) (2026-12-03: page code blocks are filled from the tested files by a build script (html-escaped) so shipped code = tested code.)

## First pass

1. [x] T1 | 2.4 | Create a RESTCONF or NETCONF payload from a YANG module; interpret the response — done 2026-09-28
2. [x] T2 | 1.3 | Use Git in a CI/CD development workflow — done 2026-09-29
3. [x] T3 | 2.7.a-b | Ansible role: loop control + conditionals — done 2026-09-30
4. [x] T1 | 3.4.dial-in | Model-driven telemetry design: dial-in (gNMI, NETCONF) — done 2026-10-01
5. [x] T2 | 2.3 | Consume and use a new API given documentation: REST & GraphQL — done 2026-10-05
6. [x] T1 | 3.4.dial-out | Model-driven telemetry design: dial-out (gRPC) — done 2026-10-06
7. [x] T1 | 2.5 | Create a NETCONF filter using XPath — done 2026-10-07
8. [x] T2 | 1.4 | Troubleshoot CI/CD pipeline issues — done 2026-10-08
9. [x] T3 | 2.7.c | Ansible role: variables and templating — done 2026-10-12
10. [x] T1 | 3.5.a-b | YANG telemetry subscriptions: identify model elements/cadence + on-change vs event-driven — done 2026-10-13
11. [x] T2 | 1.5 | Diagnose application performance issues (AppDynamics/ThousandEyes) — done 2026-10-14
12. [x] T1 | 2.6 | Configure devices via NETCONF/RESTCONF using YANG analysis tools, driven by a source of truth — done 2026-10-15
13. [x] T1 | 3.5.c-d | YANG telemetry subscriptions: optimize frequency + dial-out subscription config — done 2026-10-19
14. [x] T2 | 4.3.a | Kubernetes: deployments, secrets, services, ingress, volumes, namespaces, replicas — done 2026-10-20
15. [x] T3 | 2.7.d | Ansible role: connection plugins (network_cli, HTTPAPI, NETCONF) — done 2026-10-21
16. [x] T1 | 3.5.e | Secure telemetry streams (TLS/mTLS) — done 2026-10-22
17. [x] T2 | 4.3.b-d | Kubernetes: pod lifecycle, health checks, kubectl — done 2026-10-26
18. [x] T1 | 2.1 | Build/manage/operate a Python-based REST API with a web framework — done 2026-10-27
19. [x] T1 | 3.5.f-g | Confirm data transmission + identify network issues and make changes — done 2026-10-28
20. [x] T2 | 5.2 | Create a CSR via OpenSSL; send to a CA; secure a web app with the cert — done 2026-10-29
21. [x] T3 | 2.8.a-c | Terraform: loop control + variables + resource graphs — done 2026-11-02
22. [x] T1 | 3.3.a | pyATS: testbed file for IOS/IOS XE/NX-OS devices — done 2026-11-03
23. [x] T2 | 5.3 | Use OAuth2+ to obtain an auth token — done 2026-11-04
24. [x] T1 | 2.2 | Build/manage/operate a Python-based CLI app that uses a REST API — done 2026-11-05
25. [x] T1 | 3.3.b | pyATS/Genie: gather config/operational state via parsers/models — done 2026-11-09 (reviewed wk7 2026-11-13)
26. [x] T2 | 5.4 | Use a secret management system to secure an application — done 2026-11-10 (reviewed wk7 2026-11-13)
27. [x] T3 | 2.8.d-f | Terraform: resource retrieval/provision + state management — done 2026-11-11 (reviewed wk7 2026-11-13)
28. [x] T1 | 3.3.c | pyATS: develop/execute test jobs and scripts using AEtest — done 2026-11-12 (reviewed wk7 2026-11-13)
29. [x] T2 | 5.5 | Use tokens, headers, and secrets to secure a REST API — done 2026-11-16 (reviewed wk8 2026-11-20)
30. [x] T1 | 2.9.b | NSO: basic YANG module (lists, leaf-lists, types, leafrefs, when/must) — done 2026-11-17 (reviewed wk8 2026-11-20)
31. [x] T1 | 2.9.a | NSO: service template from a provided device config — done 2026-11-18 (reviewed wk8 2026-11-20)
32. [x] T2 | 3.1.aci | Python scripts against APIs: ACI — done 2026-11-19 (reviewed wk8 2026-11-20)
33. [x] T3 | 1.1 | Design a solution: deployment/reliability/performance/observability — done 2026-11-23 (reviewed wk9 2026-11-27)
34. [x] T1 | 2.9.c-d | NSO: actions to verify operational status + monitor via NCS Python VM log — done 2026-11-24 (reviewed wk9 2026-11-27)
35. [x] T2 | 3.1.iosxe | Python scripts against APIs: IOS XE — done 2026-11-25 (reviewed wk9 2026-11-27)
36. [x] T3 | 1.2 | Modify an existing automation solution (gap analysis, source of truth) — done 2026-11-26 (reviewed wk9 2026-11-27)
37. [x] T2 | 3.1.cc-intersight | Python scripts against APIs: Catalyst Center + Intersight — done 2026-11-30
38. [x] T2 | 3.1.meraki-fdm | Python scripts against APIs: Meraki + FDM — done 2026-12-01
39. [x] T3 | 4.1.a-e | Dockerfile build basics: FROM, ports, copy, RUN, entrypoint — done 2026-12-02
40. [x] T2 | 3.1.ad-webex-nso | Python scripts against APIs: AppDynamics + Webex + NSO — done 2026-12-03
41. [ ] T3 | 4.1.f-i | Dockerfile runtime: workdir, env vars, .dockerignore, volumes
42. [ ] T2 | 3.2.a-c | Automate IOS XE: interfaces, static routes, VLANs
43. [ ] T2 | 3.2.d | Automate IOS XE: access control lists
44. [ ] T3 | 4.2 | Package/deploy via Docker Compose
45. [ ] T2 | 3.2.e-g | Automate IOS XE: BGP peering + BGP/OSPF routing tables + neighbors
46. [ ] T3 | 4.4 | Docker host + bridge networks, integrate with external networks
47. [ ] T3 | 5.1.a-c | OWASP: input validation + access control
48. [ ] T3 | 5.1.b-d | OWASP: authentication/password mgmt + cryptographic practices
49. [ ] T3 | 5.1.e-f | OWASP: error handling/logging + communication security

## Second pass

(empty — first pass not yet exhausted)
