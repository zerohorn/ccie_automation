# Link library addendum — 2026-11-20 (weekly review 8)
(Merge into daily-notes/link-library.md; saved separately.)

## Verified 2026-11-20
Fetched via curl -L this run (final URL from url_effective, title from <title>/H1, claims grepped) unless noted. Provenance: library re-verification.

- https://nso-docs.cisco.com/llms.txt | NSO docs index | 2.9,3.1 | 6.6/6.5/6.4 | ✅ (hub) | 2026-11-20 | seed. 6.5 section includes nso-virtual-machines/nso-python-vm.md (for 2.9.d).
- https://nso-docs.cisco.com/guides/nso-6.5/development/core-concepts/templates.md | "Templates" | 2.9.a | NSO 6.5 | ✅ | 2026-11-20 | tag inheritance (merge/nocreate inherited; create/replace not, children merge), empty node-set ignored, commit dry-run | debug template, config-template ns http://tail-f.com/ns/config/1.0.
- https://nso-docs.cisco.com/guides/nso-6.5/development/core-concepts/yang.md | "YANG" | 2.9.b | NSO 6.5 | ✅ | 2026-11-20 | when: parent cannot be configured if false, auto-deleted if becomes false; must/error-message; deref; --strict-yang.
- https://nso-docs.cisco.com/guides/nso-6.5/development/introduction-to-automation/develop-a-simple-service.md | "Develop a Simple Service" | 2.9.a,2.9.b | NSO 6.5 | ✅ | 2026-11-20 | uses ncs:service-data; ncs:servicepoint; leaf-list device leafref /ncs:devices/ncs:device/ncs:name; display xml-template; template.apply('dns-config-tpl', vars).
- https://nso-docs.cisco.com/guides/nso-6.5/administration/management/package-mgmt.md | "Package Management" | 2.9 | NSO 6.5 | ✅ | 2026-11-20 | file-load-error, "Unknown servicepoint", packages reload.
- https://nso-docs.cisco.com/guides/nso-6.5/development/core-concepts/implementing-services.md | "Implementing Services" | 2.9 | NSO 6.5 | ✅ fetched, not linked | 2026-11-20 |
- https://nso-docs.cisco.com/guides/nso-6.5/resources/man/ncsc.1.md | "ncsc" | 2.9.b | NSO 6.5 | ✅ | 2026-11-20 | anydata / union / leaf-list exceptions present.
- https://www.cisco.com/c/en/us/td/docs/dcn/aci/apic/all/apic-rest-api-configuration-guide/cisco-apic-rest-api-configuration-guide/m_using_the_rest_api.html | "Cisco APIC REST API Configuration Guide - Using the REST API" | 2.3,3.1 | all releases (updated 2021-09-29) | ✅ | 2026-11-20 | curl 403 (Akamai bot block); verified via WebFetch subagent (200, no redirect). Verbatim: POST/GET/DELETE; "You cannot rename an existing object"; query-target self|children|subtree; target-subtree-class; rsp-subtree no|children|full; page-size; aaaLogin/aaaRefresh/aaaLogout. Summary-only (not verbatim): status deleted, page from 0, refresh new token, 600 s.
- https://www.cisco.com/c/en/us/td/docs/switches/datacenter/aci/apic/sw/4-x/rest-api-config/Cisco-APIC-REST-API-Configuration-Guide-401/Cisco-APIC-REST-API-Configuration-Guide-401_chapter_01010.html | "Cisco APIC REST API Configuration Guide, Release 4.0(x) - Configuring Tenant Policies" | 3.1,2.7,2.8 | 4.0(x) (updated 2024-01-19) | ✅ | 2026-11-20 | via WebFetch subagent. fvTenant/fvCtx/fvBD+fvRsCtx/fvAp/fvAEPg+fvRsBd/vzBrCP/vzSubj/fvRsProv/fvRsCons; XML only.
- https://aci-prog-lab.ciscolive.com/lab/pod1/requests/api_auth | <title> "LTRDCN-3225", H2 "Building the Authentication Request script" | 3.1 | undated | ✅ | 2026-11-20 | aaaLogin.json, verify=False, APIC-Cookie.
- https://developer.cisco.com/meraki/api-v1/authorization/ | "Authentication - Meraki Dashboard API v1 - Cisco Meraki Developer Hub" (H1 Authorization) | 5.5,5.3,3.1 | v1 | ✅ fetched, not linked | 2026-11-20 | Bearer, X-Cisco-Meraki-API-Key.
- https://developer.webex.com/admin/docs/receive-and-verify-webhooks | "Webex Admin | Webex for Developers" (H1 "Receive and verify events") | 5.5,3.1 | undated | ✅ | 2026-11-20 | FINAL URL — /docs/receive-and-verify-webhooks now redirects here. X-Spark-Signature HMAC-SHA1.
- https://www.rfc-editor.org/info/rfc6750/ | "RFC 6750: The OAuth 2.0 Authorization Framework: Bearer Token Usage | RFC Editor" | 5.3,5.5 | RFC | ✅ | 2026-11-20 | FINAL URL — /rfc/rfc6750 redirects here. insufficient_scope -> 403 text present.
- https://www.rfc-editor.org/rfc/rfc8725.html | "RFC 8725: JSON Web Token Best Current Practices" | 5.5 | RFC | ✅ | 2026-11-20 |
- https://fastapi.tiangolo.com/reference/security/ | "Security Tools - FastAPI" | 5.5,2.1 | current | ✅ | 2026-11-20 | "Not authenticated", HTTP_401_UNAUTHORIZED, auto_error. 0.122.0 not on this page.
- https://fastapi.tiangolo.com/how-to/authentication-error-status-code/ | "Use Old 403 Authentication Error Status Codes - FastAPI" | 5.5 | 0.122.0 | ✅ | 2026-11-20 | 0.122.0, make_not_authenticated_error.
- https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html | "REST Security - OWASP Cheat Sheet Series" | 5.5,5.1 | current | ✅ | 2026-11-20 |
- https://docs.python-requests.org/en/latest/user/advanced/ | "Advanced Usage — Requests 2.34.2 documentation" | 3.1,2.2 | 2.34.2 | ✅ | 2026-11-20 | Session cookies, timeout.
- https://pyjwt.readthedocs.io/en/latest/usage.html | "Usage Examples — PyJWT 2.15.1 documentation" | 5.5 | 2.15.1 | ✅ fetched, not linked | 2026-11-20 | audience present; "algorithms=" not matched by grep (markup split?) — re-check.
- https://docs.python.org/3/library/hmac.html | "hmac — ... Python 3.15.2 documentation" | 5.5 | 3.15 (pin 3.13) | ✅ fetched, not linked | 2026-11-20 | compare_digest.

## Deaths
- None this run.

## Tooling note
- cisco.com blocks curl (403 Access Denied, even with browser UA); use WebFetch for cisco.com pages.
- Tracker fetched 2026-11-20: no [x] items.
