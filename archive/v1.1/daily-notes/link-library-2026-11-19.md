# Link library addendum — 2026-11-19 (unit 32, 3.1.aci Python against APIC)
(Merge into daily-notes/link-library.md; saved separately.)

## Verified 2026-11-19
All fetched via WebFetch this run; no cross-host redirects reported. Provenance: search = verbatim in this run's search results.

- https://www.cisco.com/c/en/us/td/docs/dcn/aci/apic/all/apic-rest-api-configuration-guide/cisco-apic-rest-api-configuration-guide/m_using_the_rest_api.html | "Cisco APIC REST API Configuration Guide - Using the REST API" | 2.3,3.1 | all releases (updated 2021-09-29; refs to 6.0(3)) | ✅ | 2026-11-19 | search. Fully read (2 passes). /api/mo|class (+/api/node/*), suffix sets format, headers ignored, HTTPS default, 1 MB body, GET/POST/DELETE only (no PUT), status deleted; DN = RNs, cannot rename; tn- prefix; attributes before children, case-sensitive; query-target self/children/subtree; target-subtree-class; filter ops list, max 20; rsp-subtree no/children/full; rsp-subtree-include cats + count/no-scoped/required; rsp-prop-include all/naming-only/config-only; order-by, page-size, page from 0, page=0 totalCount; 503 too big/destination not available, 90 s query limit, retry 3-5; websocket /socket<token>, subscription=yes, subscriptionRefresh every 60 s; aaaLogin/aaaRefresh (token changes)/aaaLogout/aaaListDomains; default timeout 600 s, refreshTimeoutSeconds; apic:<domain>\user; gui-token-request=yes urlToken, challenge param / APIC-challenge header; API Inspector. Error body format NOT on page. Anchors seen in TOC list (not used).
- https://www.cisco.com/c/en/us/td/docs/switches/datacenter/aci/apic/sw/4-x/rest-api-config/Cisco-APIC-REST-API-Configuration-Guide-401/Cisco-APIC-REST-API-Configuration-Guide-401_chapter_01010.html | "Cisco APIC REST API Configuration Guide, Release 4.0(x) - Configuring Tenant Policies" | 3.1,2.7,2.8 | APIC 4.0(x) (updated 2024-01-19) | ✅ | 2026-11-19 | search. XML payloads: fvTenant, fvCtx, fvBD+fvRsCtx tnFvCtxName+fvSubnet ip, fvAp, fvAEPg+fvRsBd tnFvBDName, vzFilter/vzEntry, vzBrCP/vzSubj/vzRsSubjFiltAtt tnVzFilterName, fvRsProv/fvRsCons tnVzBrCPName. First 100K read.
- https://aci-prog-lab.ciscolive.com/lab/pod1/requests/api_auth | "Requests Library Authentication" (LTRDCN-3225) | 3.1 | undated | ✅ | 2026-11-19 | search. env vars, aaaLogin.json JSON body, verify=False + disable_warnings, token from imdata[0].aaaLogin.attributes.token, cookie dict key 'APIC-Cookie'.
- https://aci-prog-lab.ciscolive.com/lab/pod1/requests/api_read | "Requests Library ACI Endpoints" | 3.1 | undated | ✅ | 2026-11-19 | search. /api/node/class/<cls>.json, cookies=, imdata[i]['fvCEp']['attributes'].
- https://aci-prog-lab.ciscolive.com/lab/pod1/api/class_dn | "Classes and DNs" | 3.1,2.3 | undated | ✅ | 2026-11-19 | search. class vs DN URLs; filter; rsp-subtree=children; rsp-subtree=modified (lab-only claim).
- https://docs.python-requests.org/en/latest/user/advanced/ | "Advanced Usage — Requests 2.34.2 documentation" | 3.1,2.1,2.2 | Requests 2.34.2 | ✅ | 2026-11-19 | search. Session persists cookies/pooling; method-level params not persisted; verify default True, path, False risk; no default timeout, tuple connect/read. No raise_for_status on page.
- https://developer.cisco.com/sandbox/detail/aci-simulator-always-on | "ACI Simulator Always On — DevNet Sandbox" | 3.1,2.7,2.8 | n/a | 🔎 | 2026-11-19 | search title; fetch returned JS shell (title only).

## Fetched, not linked
- https://www.cisco.com/c/en/us/td/docs/dcn/aci/apic/6x/basic-configuration/cisco-apic-basic-configuration-guide-60x/basic-user-tenant-configuration-60x.html | "Cisco APIC Basic Configuration Guide, Release 6.0(x) - Basic User Tenant Configuration" | ✅ fetched 2026-11-19 | GUI/NX-OS-style CLI only; REST only for BGP RR. Last ~17K unread.

## Seen in search results, not fetched (candidates)
- https://www.cisco.com/c/en/us/td/docs/dcn/aci/apic/all/apic-rest-api-configuration-guide/cisco-apic-rest-api-configuration-guide.pdf
- https://www.cisco.com/c/en/us/td/docs/dcn/aci/apic/6x/l3-configuration/cisco-apic-layer-3-networking-configuration-guide-60x/performing-tasks-using-rest-api-layer3-config-60x.html
- https://www.cisco.com/c/en/us/td/docs/switches/datacenter/aci/apic/sw/4-x/rest-api-config/Cisco-APIC-REST-API-Configuration-Guide-401/Cisco-APIC-REST-API-Configuration-Guide-401_chapter_0100.html (Managing Layer 2 Networking)
- https://developer.cisco.com/docs/aci/cobra-sdk-downloads/ ; https://developer.cisco.com/docs/aci/aci-example-scripts/ ; https://developer.cisco.com/site/aci/docs/guides/getting-started/
- https://cobra.readthedocs.io/en/stable/ (not allowlisted; Cobra SDK)
- https://aci-prog-lab.ciscolive.com/lab/pod4/references/api_tree
- Tracker fetched 2026-11-19: no [x] items; APIC sim deferred pending RAM upgrade.
