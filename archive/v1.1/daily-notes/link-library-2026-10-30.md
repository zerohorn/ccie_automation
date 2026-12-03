# Link library addendum — Verified 2026-10-30 (weekly review 5)
(Merge into daily-notes/link-library.md; saved separately.)

All library candidates re-verified by WebFetch this run; no cross-host redirects reported.

- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_ietf_telemetry.html | "Model-Driven Telemetry" in "Programmability Configuration Guide, Cisco IOS XE Bengaluru 17.5.x" | 3.4,3.5 | IOS XE 17.5 | ✅ | 2026-10-30 | library. show telemetry ietf subscription all/<id> detail/dynamic brief; rcvr-state-connecting/connected; first valid receiver only. Last 8K unread.
- https://www.cisco.com/c/en/us/support/docs/ios-nx-os-software/ios-xe-17/217427-configure-model-driven-telemetry-on-cisc.html | "Configure Model-driven Telemetry on Cisco IOS-XE Devices with YANG Suite" | 3.4,3.5 | IOS XE 17.3.3 | ✅ | 2026-10-30 | library. internal connection columns, Active vs Connecting troubleshooting, Invalid XPath example.
- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/epc/configuration/xe-17/epc-xe-17-book/nm-packet-capture-xe.html | "Embedded Packet Capture Configuration Guide, Cisco IOS XE 17 - Embedded Packet Capture Overview" | 3.5.f-g | IOS XE 17 | ✅ | 2026-10-30 | library. monitor capture sequence; buffer unit bytes vs 1-100 MB inconsistency.
- https://www.rfc-editor.org/rfc/rfc8639 | RFC 8639 | 3.4,3.5 | RFC | ✅ | 2026-10-30 | library. Four receiver states, timeout is connecting->disconnected transition. Last ~24K unread.
- https://www.rfc-editor.org/rfc/rfc9525 | RFC 9525 | 5.2,3.5.e | RFC | ✅ | 2026-10-30 | library. CN MUST NOT identify a service (s2); IP-ID matches iPAddress SAN (s6.2, s6.4).
- https://docs.openssl.org/3.2/man1/openssl-x509/ | "openssl-x509 - OpenSSL Documentation" | 5.2 | OpenSSL 3.2 | ✅ | 2026-10-30 | library. -req ignores request extensions by default; -copy_extensions none/copy/copyall; -CAcreateserial.
- https://docs.openssl.org/master/man1/openssl-verification-options/ | "openssl-verification-options - OpenSSL Documentation" | 5.2,3.5.e | master | ✅ | 2026-10-30 | library. -verify_ip SAN IP only; -verify_hostname DNS SAN with CN fallback.
- https://fastapi.tiangolo.com/tutorial/handling-errors/ | "Handling Errors - FastAPI" | 2.1 | current | ✅ | 2026-10-30 | library. HTTPException 404, {"detail": ...}, detail any JSON value.
- https://fastapi.tiangolo.com/tutorial/first-steps/ | "First Steps - FastAPI" | 2.1 | current | ✅ | 2026-10-30 | library. /docs Swagger UI, /redoc ReDoc, /openapi.json; fastapi dev.
- https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/ | "Pod Lifecycle | Kubernetes" | 4.3.b | docs main | ✅ (metadata only; body beyond 100K chars/nav unreadable) | 2026-10-30 | library. modified 2026-07-27.
- https://kubernetes.io/docs/concepts/workloads/pods/probes/ | "Liveness, Readiness, and Startup Probes | Kubernetes" | 4.3.c | docs main | ✅ (metadata/summary only) | 2026-10-30 | library. modified 2026-06-30; summary: restart unhealthy containers or stop sending traffic to not-ready ones.
- Tracker https://raw.githubusercontent.com/zerohorn/ccie_automation/main/blueprint-tracker.md fetched 2026-10-30: no [x] items; Kubernetes not built; Cat8000V dial-out to TIG not yet done; APIC deferred (128GB RAM), DevNet sandbox interim; 2.7/2.8 pivoted to APIC/ACI.
