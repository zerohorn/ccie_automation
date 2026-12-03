# Link Library — discovery registry (candidates only; re-verify every run)

URL | title (as fetched) | blueprint IDs | doc version | tier | last verified | provenance

## Verified 2026-10-22 (unit 16, 3.5.e secure telemetry)

All fetched via WebFetch this run; no cross-host redirects reported. URLs 1,2,3,5 re-verified library candidates; 4,6,7,8 from search results.

- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_gnmi.html | "gNMI Protocol" (17.5) | 3.4,3.5.e | IOS XE 17.5 | ✅ | 2026-10-22 | library re-verified. Secure mode cmds: gnxi, secure-trustpoint, secure-server, secure-client-auth, secure-port (default 9339; insecure 50052); OpenSSL CA/device/client recipe; device key must be des3-encrypted; crypto pki import ... pem terminal password; revocation-check none; show gnxi state.
- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_gnoi_protocol.html | "gRPC Network Operations Interface" (17.5) | 3.5.e | IOS XE 17.5 | ✅ | 2026-10-22 | library re-verified. cert.Install/Rotate, GetCertificates, RevokeCertificates, CanGenerateCSR; gnxi secure-init; gnmi-yang secure-peer-verify-trustpoint; cert ID = trustpoint name.
- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_ietf_telemetry.html | "Model-Driven Telemetry" (17.5) | 3.4,3.5 | IOS XE 17.5 | ✅ | 2026-10-22 | library re-verified. First 100K: TLS auth "not supported" in gRPC restrictions yet "supported in 17.1.1 and later"; example receiver ... protocol grpc_tls profile secure_profile; feature row "TLS for gRPC Dial-Out" 17.1.1. Profile/trustpoint config not defined on page.
- https://developer.cisco.com/docs/yangsuite/telemetry-over-grpc-secure-channel | "Telemetry over gRPC Secure Channel" | 3.5.e | IOS XE version not stated | ✅ | 2026-10-22 | search. Server-auth only (no mTLS); trustpoint grpc-receiver with enrollment terminal, chain-validation stop, revocation-check none; receiver ... protocol grpc-tls profile myca; SAN IP mismatch note; no verification cmds.
- https://www.cisco.com/c/en/us/td/docs/switches/datacenter/nexus9000/sw/93x/progammability/guide/b-cisco-nexus-9000-series-nx-os-programmability-guide-93x/b-cisco-nexus-9000-series-nx-os-programmability-guide-93x_chapter_0101001.html | "Model Driven Telemetry" (NX-OS 9.3(x)) | 3.4,3.5 | NX-OS 9.3(x) | ✅ | 2026-10-22 | library re-verified. certificate <path> <hostname>; wrong cert counts toward 20-error disable; HTTPS needs certificate; DTLS since 7.0(3)I7(1). Last ~8.5K chars unread.
- https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md | gNMI specification (page title "reference/rpc/gnmi/gnmi-specification.md at master · openconfig/reference · GitHub") | 3.4,3.5 | spec | ✅ | 2026-10-22 | library re-verified. s3.1: TLS required, TLS 1.2+ should, mutual auth of certs, username/password in metadata, AAA metadata; s3.4.7 Unauthenticated (16). Last ~10K unread.
- https://www.rfc-editor.org/rfc/rfc8446 | "RFC 8446: The Transport Layer Security (TLS) Protocol Version 1.3" | 3.5.e,5.2 | RFC | ✅ | 2026-10-22 | constructed RFC. s2 overview, s4.3.2 CertificateRequest, s4.4.2 Certificate, s4.4.3 CertificateVerify, s9.1 mandatory ciphers. Last ~13K unread.
- https://grpc.io/docs/guides/auth/ | "Authentication | gRPC" | 3.5.e,5.5 | current | ✅ | 2026-10-22 | search. SSL/TLS, ALTS, token; channel vs call credentials; mutual auth only mentioned.
- https://docs.openssl.org/3.0/man1/openssl-s_client/ | "openssl-s_client" (OpenSSL Documentation) | 3.5.e,5.2 | OpenSSL 3.0 | ✅ | 2026-10-22 | search (3.0 URL constructed from search-listed pattern; PROVENANCE DEVIATION, fetched OK). -connect, -cert/-key client cert, -showcerts, -verify_hostname/-verify_ip (described in verification-options).
- https://docs.openssl.org/3.1/man1/openssl-verification-options/ | "openssl-verification-options" | 3.5.e,5.2 | OpenSSL 3.1 | ✅ | 2026-10-22 | search. -verify_hostname matches SAN DNS or CN; -verify_ip matches SAN IP only; -purpose.
- Fetched, not linked (not allowlisted): https://community.cisco.com/t5/controllers/model-driven-telemetry-quot-grpc-tls-quot-profile-example/m-p/4187806/highlight/true (unresolved grpc-tls thread, no verification) ; https://github.com/jeremycohoe/cisco-ios-xe-programmability-lab-module-6-mdt/blob/master/README-17.5.md (gNOI cert provisioning, grpc-tls profile = cert_id/trustpoint name, show telemetry ietf subscription <id> receiver, TIG mdt_grpc_tls — treated as unverified).
- Search-result URLs seen, NOT fetched/cited: https://docs.openssl.org/4.0/man1/openssl-s_client/ ; https://docs.openssl.org/1.1.1/man1/s_client/ ; https://docs.openssl.org/3.0/man1/openssl-ca/ ; https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/104x/programmability/cisco-nexus-9000-series-nx-os-programmability-guide-104x/m-n9k-model-driven-telemetry-101x.html ; https://developer.cisco.com/docs/nx-os/telemetry/ ; https://grpc.io/docs/languages/python/alts/
- Tracker fetched 2026-10-22: no [x] items; 3.5.e no notes; TIG stack up; Cat8000V dial-out not yet done; 5.2 no notes.

## Verified 2026-10-21 (unit 15, 2.7.d connection plugins)

All fetched via WebFetch this run; no cross-host redirects reported. URLs 1-3, 5-6 came verbatim from search results; others as noted.

- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/network_cli_connection.html | "ansible.netcommon.network_cli connection – Use network_cli to run command on network appliances" | 2.7.d | netcommon 8.7.1 | ✅ | 2026-10-21 | search. Options: become false, become_method default sudo, ssh_type auto (libssh if ansible-pylibssh else paramiko; paramiko deprecated, removal after 2028-02-01), host_key_checking true, host_key_auto_add true, port 22, command_timeout 30, connect_timeout 30, network_cli_retries 3, terminal_stderr_re.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/httpapi_connection.html | "ansible.netcommon.httpapi connection – Use httpapi to run command on network appliances" | 2.7.d | netcommon 8.7.1 | ✅ | 2026-10-21 | search. use_ssl false, validate_certs true, port 80/443, session_key, client_cert/key, ca_path; no root_path.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/netconf_connection.html | "ansible.netcommon.netconf connection – Provides a persistent connection using the netconf protocol" | 2.7.d | netcommon 8.7.1 | ✅ | 2026-10-21 | search. ncclient, port 830, network_os auto-detect (falls back to default), use_libssh false, netconf_ssh_config, no host_key_auto_add.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/restconf_httpapi.html | "ansible.netcommon.restconf httpapi – HttpApi Plugin for devices supporting Restconf API" | 2.6,2.7.d | netcommon 8.6.2 | ✅ | 2026-10-21 | library re-verified. root_path default /restconf, var ansible_httpapi_restconf_root. Does not state network_os value. Not linked on page.
- https://docs.ansible.com/ansible/latest/collections/cisco/aci/aci_httpapi.html | "cisco.aci.aci httpapi" ("Ansible ACI HTTPAPI Plugin") | 2.7.d,3.1 | cisco.aci 2.13.0 (lab 2.12.0) | ✅ | 2026-10-21 | search. No options listed; does not mention ansible_connection/network_os.
- https://docs.ansible.com/projects/ansible/latest/network/user_guide/network_debug_troubleshooting.html | "Network Debug and Troubleshooting Guide — Ansible Community Documentation" | 2.7.d | latest | ✅ | 2026-10-21 | search. Error strings: Authentication failed (look_for_keys), Bad address (host key), command timeout 30 secs, idle timeout, socket path, ~/.ansible/pc, persistent_log_messages, unable to enter configuration mode.
- https://docs.ansible.com/ansible/latest/network/user_guide/platform_ios.html | "IOS Platform Options — Ansible Community Documentation" | 2.7.d | latest | ✅ | 2026-10-21 | search. group_vars with network_cli, cisco.ios.ios, become enable. ansible_paramiko_proxy_command deprecated.
- https://docs.ansible.com/ansible/latest/network/user_guide/platform_netconf_enabled.html | "Netconf enabled Platform Options — Ansible Community Documentation" | 2.7.d | latest | ✅ | 2026-10-21 | search. Junos-only examples; auto/default network_os note. Not linked.
- https://docs.ansible.com/ansible/latest/network/getting_started/network_differences.html | "How Network Automation is Different — Ansible Community Documentation" | 2.7.d | latest (updated Oct 19, 2026) | ✅ | 2026-10-21 | search. Connection table; ansible_connection: local deprecated. Not linked.
- https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_privilege_escalation.html | "Understanding privilege escalation: become — Ansible Community Documentation" | 2.7.d | latest | ✅ | 2026-10-21 | search. Network become enable with network_cli/httpapi; "Invalid input (privileged mode required)". Not linked.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/cli_command_module.html | "ansible.netcommon.cli_command module – Run a cli command on cli-based network devices" | 2.7.d | netcommon 8.7.1 | ✅ | 2026-10-21 | constructed from verified pattern (PROVENANCE DEVIATION, fetched OK). Not linked.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/netconf_get_module.html | netconf_get module | 2.4,2.5,2.6,2.7.d | netcommon 8.6.2 | ✅ | 2026-10-21 | library re-verified. ncclient >=0.5.2, lock never/always/if-supported. Not linked.
- https://docs.ansible.com/projects/ansible/latest/cli/ansible-doc.html | "ansible-doc — Ansible Community Documentation" | all | latest | ✅ | 2026-10-21 | library re-verified. -t types include connection, httpapi, cliconf, netconf; terminal NOT listed. Not linked.
- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_yang_netconf.html | "Programmability Configuration Guide, Cisco IOS XE Bengaluru 17.5.x - NETCONF Protocol [Cisco IOS XE 17] - Cisco" | 2.4,2.5,2.6,2.7.d | IOS XE 17.5 | ✅ | 2026-10-21 | library re-verified. netconf-yang, 90 s activation, priv 15, AAA default methods, port 830, candidate datastore, show netconf-yang sessions/datastores, clear netconf-yang session.
- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_restconf.html | "Programmability Configuration Guide, Cisco IOS XE Bengaluru 17.5.x - RESTCONF Protocol [Cisco IOS XE Bengaluru 17.5.1]" | 2.4,2.6,2.7.d | IOS XE 17.5 | ✅ | 2026-10-21 | library re-verified. restconf + ip http secure-server, root /restconf, port 443 in examples, host-meta, OPTIONS Allow header.
- Tracker https://raw.githubusercontent.com/zerohorn/ccie_automation/main/blueprint-tracker.md fetched 2026-10-21: no [x] items; 2.7.d gap = cisco.aci only provides HTTPAPI to APIC; Cat8000V mapped to 2.7.d (HTTPAPI/NETCONF), IOSv/IOSvL2 to network_cli; no cisco.ios installed; Paramiko ignores ~/.ssh/config (ansible_paramiko_disabled_algorithms).
- Search-result URLs seen, NOT fetched/cited: https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/index.html ; https://docs.ansible.com/ansible/latest/collections/index_connection.html ; https://docs.ansible.com/ansible/latest/collections/index_httpapi.html ; https://docs.ansible.com/projects/ansible/latest/reference_appendices/config.html ; https://docs.ansible.com/projects/ansible/latest/network/user_guide/platform_nxos.html ; https://docs.ansible.com/projects/ansible/latest/network/user_guide/platform_junos.html ; https://docs.ansible.com/projects/ansible/latest/collections/cisco/aci/aci_inventory_system_inventory.html ; https://docs.ansible.com/projects/ansible/latest/collections/cisco/aci/aci_ap_module.html

## Verified 2026-10-20 (unit 14, 4.3.a Kubernetes)

NOTE: kubernetes.io rendered pages fetch OK (title/H1/og:url/description/modified date visible) but the fetch tool's text window (100K chars) is filled by the sidebar, so article bodies are NOT readable from them. Bodies were read from raw GitHub markdown (https://raw.githubusercontent.com/kubernetes/website/main/content/en/docs/... .md, not linked; main branch is newer than 1.33; site version selector lists v1.33-v1.37). v1-33.docs.kubernetes.io mirror has the same problem. All URLs below fetched this run; final URL = og:url (no redirect reported).

- https://kubernetes.io/docs/concepts/workloads/controllers/deployment/ | "Deployments | Kubernetes" | 4.3.a | docs main (v1.37 top) | ✅ | 2026-10-20 | search. RollingUpdate 25%/25%, selector immutable, revisionHistoryLimit 10, progressDeadlineSeconds 600, pod-template-hash, rollout cmds (from markdown source).
- https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/ | "ReplicaSet | Kubernetes" | 4.3.a | main | ✅ | 2026-10-20 | modified 2026-05-13. Scale-down order, adoption of bare Pods.
- https://kubernetes.io/docs/concepts/services-networking/service/ | "Service | Kubernetes" | 4.3.a | main | ✅ | 2026-10-20 | modified 2026-07-07. Types, port/targetPort/nodePort, 30000-32767, headless, DNS names.
- https://kubernetes.io/docs/concepts/services-networking/ingress/ | "Ingress | Kubernetes" | 4.3.a | main | ✅ | 2026-10-20 | modified 2025-11-24. Controller required, pathType, ingressClassName, TLS, API frozen/Gateway API recommended.
- https://kubernetes.io/docs/concepts/configuration/secret/ | "Secrets | Kubernetes" | 4.3.a,5.4 | main | ✅ | 2026-10-20 | modified 2026-07-23. Types, data vs stringData, 1 MiB, immutable, env vs volume.
- https://kubernetes.io/docs/concepts/storage/volumes/ | "Volumes | Kubernetes" | 4.3.a | main | ✅ | 2026-10-20 | modified 2026-09-24. emptyDir, hostPath, configMap/secret, subPath, volumeMounts.
- https://kubernetes.io/docs/concepts/storage/persistent-volumes/ | "Persistent Volumes | Kubernetes" | 4.3.a | main | ✅ | 2026-10-20 | modified 2026-06-17. PV/PVC, access modes, reclaim policy, phases.
- https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/ | "Namespaces | Kubernetes" | 4.3.a | main | ✅ | 2026-10-20 | modified 2025-12-19.
- https://kubernetes.io/docs/reference/kubectl/quick-reference/ | "kubectl Quick Reference | Kubernetes" | 4.3.a,4.3.b-d | main | ✅ | 2026-10-20 | modified 2026-06-30. Commands read from markdown source (apply, create deployment, expose, explain, dry-run=client -o yaml, set-context --namespace, rollout, scale, api-resources, diff). Does NOT list create secret / create configmap.
- Search-result URLs, fetched, NOT linked: https://kubernetes.io/docs/reference/kubernetes-api/workload-resources/deployment-v1/ (title "Deployment | Kubernetes"; search returned .../apps/deployment-v1/ instead) ; https://kubernetes.io/docs/tutorials/kubernetes-basics/deploy-app/deploy-intro/ ("Using kubectl to Create a Deployment") ; search-only: https://kubernetes.io/docs/concepts/workloads/ ; .../controllers/ ; .../concepts/architecture/controller/ ; .../reference/kubernetes-api/apps/deployment-v1/ ; .../concepts/workloads/controllers/statefulset/.
- Tracker https://raw.githubusercontent.com/zerohorn/ccie_automation/main/blueprint-tracker.md fetched 2026-10-20: no [x] items; Kubernetes (4.3) not built in lab; Vault, TIG, GitLab runner up.
- Unfetched candidates for 4.3.b-d: https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/ ; .../tasks/configure-pod-container/configure-liveness-readiness-startup-probes/ ; .../reference/kubectl/ (unverified).

## Verified 2026-10-19 (unit 13, 3.5.c-d)

All fetched via WebFetch this run; no cross-host redirects reported. All library candidates re-verified.

- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_ietf_telemetry.html | "Programmability Configuration Guide, Cisco IOS XE Bengaluru 17.5.x - Model-Driven Telemetry" (updated May 1 2021) | 3.4,3.5 | IOS XE 17.5 | ✅ | 2026-10-19 | library re-verified; fully read (tail is feature table only). Period centiseconds, min 100, no default; first update immediate; on-change dampening 0; receivers cannot be modified, only first valid used; 100 subscriptions; restrictions (no subtree filter, union NETCONF-only, no QoS); mdt-cfg NETCONF/RESTCONF examples (URI /restconf/data/Cisco-IOS-XE-mdt-cfg:mdt-config-data); Cat9800 scale intervals. Doc inconsistencies: grpc_tls vs grpc-tls, no-synch-on-start, NETCONF delete example vs "cannot delete via RPC", source-vrf/source-address steps swapped.
- https://www.cisco.com/c/en/us/support/docs/ios-nx-os-software/ios-xe-17/217427-configure-model-driven-telemetry-on-cisc.html | "Configure Model-driven Telemetry on Cisco IOS-XE Devices with YANG Suite" | 3.4,3.5 | IOS XE 17.3.3 | ✅ | 2026-10-19 | library re-verified. Says it does NOT cover CLI dial-out; YANG Suite/NETCONF mdt-cfg steps; gRPC dial-out only yang-push + kvGPB; show telemetry internal connection. (2026-10-22: page has no TLS content; only grpc-tcp.)
- https://www.cisco.com/c/en/us/td/docs/switches/datacenter/nexus9000/sw/93x/progammability/guide/b-cisco-nexus-9000-series-nx-os-programmability-guide-93x/b-cisco-nexus-9000-series-nx-os-programmability-guide-93x_chapter_0101001.html | "Model Driven Telemetry" (NX-OS 9.3(x)) | 3.4,3.5 | NX-OS 9.3(x) | ✅ | 2026-10-19 | library re-verified. destination-group/sensor-group/subscription; sample-interval ms, 0 event; 5 s min depth 0; 5 receivers; 20% CPU; 20 gRPC errors disables connection. Last ~19.5K chars unread.
- https://www.rfc-editor.org/rfc/rfc8641 | RFC 8641 | 3.4,3.5 | RFC | ✅ | 2026-10-19 | anchor-time s3.1/4.2, dampening s3.3, sync-on-start, update-too-big/sync-too-big s5, suspension s3.11.1. Last ~9.6K unread.
- https://www.rfc-editor.org/rfc/rfc8639 | RFC 8639 | 3.4,3.5 | RFC | ✅ | 2026-10-19 | configured subscriptions s2.5, receiver states Fig 9 (s2.5.1), notifications s2.7. Last ~15K unread. Module is ietf-subscribed-notifications.
- https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md | gNMI specification (page title "reference/rpc/gnmi/gnmi-specification.md at master · openconfig/reference · GitHub") | 3.4,3.5 | spec | ✅ | 2026-10-19 | s3.5.1.5.2 SAMPLE/ON_CHANGE/TARGET_DEFINED, suppress_redundant, heartbeat_interval. Last ~10K unread.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/netconf_config_module.html | "ansible.netcommon.netconf_config module – netconf device configuration" | 2.4,2.6,3.5 | netcommon 8.7.1 (lab 8.4.0) | ✅ | 2026-10-19 | target auto/candidate/running, commit true, confirm 0, lock always, validate false.
- Tracker https://raw.githubusercontent.com/zerohorn/ccie_automation/main/blueprint-tracker.md fetched: no [x] items; 3.4/3.5 map to Cat8000V; TIG stack (lab_infra/telemetry_tig/) up on HORNLAB01; dial-out to TIG not yet done.

## Verified 2026-10-16 (weekly review 3)

All fetched via WebFetch this run; no cross-host redirects reported. All were library candidates re-verified.

- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_yang_netconf.html | "Programmability Configuration Guide, Cisco IOS XE Bengaluru 17.5.x - NETCONF Protocol [Cisco IOS XE 17] - Cisco" | 2.4,2.5,2.6 | IOS XE 17.5 | ✅ | 2026-10-16 | library re-verified. netconf-yang, port 830, feature candidate-datastore, confirmed commit 600 s, show netconf-yang datastores (global lock + holder).
- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_restconf.html | "Programmability Configuration Guide, Cisco IOS XE Bengaluru 17.5.x - RESTCONF Protocol [Cisco IOS XE 17] - Cisco" (heading "RESTCONF Protocol") | 2.4,2.6 | IOS XE 17.5 | ✅ | 2026-10-16 | library re-verified. restconf + ip http secure-server; GET/PATCH(update)/PUT(create or replace)/POST/DELETE/HEAD; host-meta. Page does not describe PATCH merge behavior explicitly.
- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_ietf_telemetry.html | "Programmability Configuration Guide, Cisco IOS XE Bengaluru 17.5.x - Model-Driven Telemetry [Cisco IOS XE 17] - Cisco" | 3.4,3.5 | IOS XE 17.5 | ✅ | 2026-10-16 | library re-verified. (Tail now read 2026-10-19: feature table only.)
- https://www.rfc-editor.org/rfc/rfc8641 | "Subscription to YANG Notifications for Datastore Updates" (RFC 8641) | 3.4,3.5 | RFC | ✅ | 2026-10-16 | period and dampening-period are centiseconds; s3.3 on-change considerations; s4.2 on-change parameters.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/netconf_config_module.html | netconf_config | 2.4,2.6,2.7.d | netcommon latest (lab 8.4.0) | ✅ | 2026-10-16 | default_operation merge/replace/none (no default listed).
- https://docs.ansible.com/projects/ansible/latest/porting_guides/porting_guide_core_2.19.html | "Ansible-core 2.19 Porting Guide — Ansible Community Documentation" | 2.7.b,2.7.c | core 2.19 | ✅ | 2026-10-16 | Broken conditionals error by default ("Conditionals must have a boolean result"); ALLOW_BROKEN_CONDITIONALS -> warning.
- https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_variables.html | "Using variables — Ansible Community Documentation" | 2.7.c | latest | ✅ | 2026-10-16 | precedence list: role defaults lowest (#2); registered/set_fact #19; role params #20; include params #21; -e highest (#22).
- https://docs.thousandeyes.com/product-documentation/tests/http-server-tests | "HTTP Server Tests" | 1.5 | undated | ✅ | 2026-10-16 | Phases DNS, Connect, SSL, Send, Receive, HTTP Validation, Content Verification; Wait Time is a metric; availability = % successful requests.
- FETCH FAILED (CLIENT_ERROR, not proven dead): https://help.splunk.com/en/appdynamics-saas/application-performance-monitoring/25.6.0/troubleshooting-applications/slow-response-times/step-1-check-for-slow-or-stalled-business-transactions (worked 2026-10-14; failed 2026-10-16; not linked).
- Fetched, tracker: https://raw.githubusercontent.com/zerohorn/ccie_automation/main/blueprint-tracker.md (no [x] items as of 2026-10-16; notes: 1.3/1.4 runner stack up but pipeline not yet run; 2.7.d gap = installed cisco.aci only provides HTTPAPI).

## Verified 2026-10-15

All fetched via WebFetch. Final URL = URL listed.

- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_restconf.html | RESTCONF Protocol (17.5) | 2.4,2.6 | IOS XE 17.5 | ✅ | 2026-10-15 | `restconf` + `ip http secure-server`, AAA priv 15, methods table, YANG Patch listed both as restriction and as 17.1.1 feature, no candidate datastore, models at YangModels vendor/cisco.
- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_yang_netconf.html | NETCONF Protocol (17.5) | 2.4,2.5,2.6 | IOS XE 17.5 | ✅ | 2026-10-15 | candidate datastore feature, shared candidate lock, confirmed commit 600 s (RESTCONF no), get-schema.
- https://developer.cisco.com/docs/yangsuite/ | "Welcome to Cisco YANG Suite!" | 2.6,2.4,3.4 | older docs (Python 3.6-3.8) | ✅ | 2026-10-15 | search. Plugins filemanager/devices/yangtree/netconf/restconf; Docker or pip install yangsuite[core] port 8480. No gNMI/Ansible/codegen mention.
- https://github.com/CiscoDevNet/yangsuite | "GitHub - CiscoDevNet/yangsuite" | 2.6,3.4 | README Python 3.9+ | ✅ | 2026-10-15 | plugins incl. yangsuite-gnmi, yangsuite-grpc-telemetry. Harvested candidates (unfetched): https://developer.cisco.com/yangsuite ; https://developer.cisco.com/learning/labs/intro-yangsuite/introduction-launching-yang-suite/ ; https://pubhub.devnetcloud.com/media/yang-suite/docs/YANGSuite%20TDM%20-%20Communities.pdf
- https://www.rfc-editor.org/rfc/rfc8340 | "YANG Tree Diagrams" (RFC 8340) | 2.4,2.6,2.9.b | RFC | ✅ | 2026-10-15 | constructed RFC. Symbols rw/ro/-w/-x/-n/?/*/[keys]/!.
- https://www.rfc-editor.org/rfc/rfc8072 | "YANG Patch Media Type" (RFC 8072) | 2.6,2.4 | RFC | ✅ | 2026-10-15 | constructed RFC. Seven edit ops, edit-id, atomic.
- https://www.rfc-editor.org/rfc/rfc8040 | "RESTCONF Protocol" (RFC 8040) | 2.4,2.6 | RFC | ✅ | 2026-10-15 | fetch text ended in s4.3; s4.4-4.8 unreadable (PUT rule s4.5 unread). s3.5.3 read.
- https://www.rfc-editor.org/rfc/rfc7950 | "RFC 7950: The YANG 1.1 Data Modeling Language" | 2.4,2.6,2.9.b | RFC | ✅ | 2026-10-15 | when 7.21.5, must 7.5.3, leafref 9.9, key 7.8.2, unique 7.8.3, config 7.21.1. Last ~5K chars unread.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/netconf_config_module.html | netconf_config module | 2.4,2.6,2.7.d | netcommon 8.7.1 (lab 8.4.0) | ✅ | 2026-10-15 | search.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/restconf_config_module.html | restconf_config module | 2.4,2.6,2.7.c,2.7.d | netcommon 8.7.1 | ✅ | 2026-10-15 | path required, method default post, format default json; httpapi + network_os restconf; example tested on IOS XE 16.12.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/restconf_httpapi.html | restconf httpapi plugin | 2.6,2.7.d | netcommon 8.6.2 | ✅ | 2026-10-15 | constructed (PROVENANCE DEVIATION; fetched OK, not linked). Option root_path (default /restconf). Candidates: .../netcommon/default_netconf.html ; .../network/getting_started/index.html ; .../network/user_guide/index.html (unverified).
- https://docs.ansible.com/projects/ansible/latest/inventory_guide/intro_inventory.html | "How to build your inventory" | 2.6,2.7.c,1.2 | latest | ✅ | 2026-10-15 | constructed (PROVENANCE DEVIATION). Candidates: .../inventory_guide/intro_dynamic_inventory.html ; .../inventory_guide/connection_details.html ; .../collections/ansible/builtin/host_group_vars_vars.html
- Search-only, NOT cited (not allowlisted): gblogs.cisco.com/pt/?p=2644; community.cisco.com YANG Suite threads; oneuptime.com; mkdocs-ansible-collection.readthedocs.io; network.developer.nokia.com pyang; github-wiki-see pyang; pypi pyang plugin. No allowlisted pyang docs found.

## Verified 2026-10-14

- https://help.splunk.com/en/appdynamics-saas/application-performance-monitoring/26.8.0/troubleshooting-applications | "Troubleshooting Applications | AppDynamics SaaS" | 1.5 | 26.8.0 | ✅ | 2026-10-14 | search. Hub.
- https://help.splunk.com/en/appdynamics-saas/application-performance-monitoring/25.6.0/troubleshooting-applications/slow-response-times | "Slow Response Times | AppDynamics SaaS" | 1.5 | 25.6.0 | ✅ | 2026-10-14 | six steps, titles only.
- https://help.splunk.com/en/appdynamics-saas/application-performance-monitoring/25.6.0/troubleshooting-applications/slow-response-times/step-1-check-for-slow-or-stalled-business-transactions | "Step 1: Check for slow or stalled business transactions." | 1.5 | 25.6.0 | ✅ (2026-10-14; failed fetch 2026-10-16) | link the no-trailing-period form.
- https://help.splunk.com/en/appdynamics-saas/application-performance-monitoring/25.6.0/troubleshooting-applications/slow-response-times/step-6-check-to-see-whether-the-problem-affects-most-business-transactions | "Step 6: Check to see whether the problem affects most business transactions" | 1.5 | 25.6.0 | ✅ | 2026-10-14 | only "No" branch described.
- FETCH FAILED twice 2026-10-14 (not proven dead): .../slow-response-times/step-2-drill-into-slow-or-stalled-transactions-to-determine-the-root-cause ; step-3-check-for-slow-database-or-remote-service-calls-on-the-backend ; step-5-does-the-problem-affect-all-nodes-in-the-slow-tier. Step 4 unfetched: .../step-4-drill-into-sql-or-remote-service-calls-to-determine-the-root-cause.
- https://help.splunk.com/en/appdynamics-saas/application-performance-monitoring/26.8.0/business-transactions/monitor-the-business-transaction-performance/transaction-thresholds | "Transaction Thresholds" | 1.5 | 26.8.0 | ✅ | 2026-10-14 | intro only.
- https://help.splunk.com/en/appdynamics-saas/application-performance-monitoring/26.1.0/business-transactions/monitor-the-business-transaction-performance/dynamic-baselines | "Dynamic Baselines | AppDynamics SaaS" | 1.5 | 26.1.0 | ✅ | 2026-10-14 | hourly data, seasonality, SD deviation, <20 calls/min no baseline.
- https://help.splunk.com/en/appdynamics-saas/application-performance-monitoring/26.1.0/business-applications/flow-maps/flow-map-overview | "Flow Map Overview" | 1.5 | 26.1.0 | ✅ | 2026-10-14 | search.
- https://help.splunk.com/en/appdynamics-saas/end-user-monitoring/25.11.0/end-user-monitoring/thousandeyes-integration-with-browser-real-user-monitoring/thousandeyes-network-metrics-in-browser-rum | "ThousandEyes Network Metrics in Browser RUM" | 1.5 | 25.11.0 | ✅ | 2026-10-14 | search.
- https://help.splunk.com/en/appdynamics-saas/end-user-monitoring/26.3.0/end-user-monitoring/thousandeyes-integration-with-browser-real-user-monitoring/use-cases | "Use Cases | AppDynamics SaaS" | 1.5 | 26.3.0 | ✅ | 2026-10-14 | search.
- Unfetched candidates: .../end-user-monitoring/25.6.0/end-user-monitoring/thousandeyes-integration-with-browser-real-user-monitoring ; .../thousandeyes-integration-with-browser-real-user-monitoring/license-requirements ; .../end-user-monitoring/25.11.0/end-user-monitoring/thousandeyes-integration-with-mobile-real-user-monitoring ; .../26.1.0/business-applications/flow-maps/types-of-flow-maps ; .../26.8.0/remote-services/monitor-databases (all under https://help.splunk.com/en/appdynamics-saas/, unverified).
- https://docs.thousandeyes.com/product-documentation/tests | "Tests" | 1.5 | undated | ✅ | 2026-10-14 | harvested.
- https://docs.thousandeyes.com/product-documentation/tests/http-server-tests | "HTTP Server Tests" | 1.5 | undated | ✅ | 2026-10-14 (and 2026-10-16) | interval 1-60 min, timeout 5 s default/60 max.
- https://docs.thousandeyes.com/product-documentation/internet-and-wan-monitoring/path-visualization | "Path Visualization" | 1.5 | undated | ✅ | 2026-10-14 | ring mid-path vs destination.
- https://docs.thousandeyes.com/product-documentation/tests/thousandeyes-metrics-what-do-your-results-mean | "ThousandEyes Metrics: What Do Your Results Mean?" | 1.5 | undated | ✅ | 2026-10-14 | metric definitions.
- https://docs.thousandeyes.com/product-documentation/integration-guides/custom-built-integrations/appdynamics-for-test-recs | "AppDynamics for Test Recommendations" | 1.5 | undated | ✅ | 2026-10-14 | search.
- ❌ https://docs.thousandeyes.com/product-documentation/integration-guides/appdynamics | 404 | ❌ do not cite | 2026-10-14.
- 🔎-grade, NOT cited: https://docs.thousandeyes.com/product-documentation/getting-started/getting-started-with-cloud-and-enterprise-agent-tests | 2026-10-14.
- Unfetched ThousandEyes candidates: .../tests/network-tests ; .../tests/network-tests/network-tests-explained ; .../tests/bgp-tests ; .../tests/dns-tests ; .../tests/web-layer-tests ; https://docs.thousandeyes.com/llms.txt ; .../integration-guides/custom-built-integrations/appdynamics-for-alert-notifs ; .../internet-and-wan-monitoring/path-visualization/path-trace.
- Search-only, NOT cited (not allowlisted): gestaltit.com, networkworld.com, cxtoday.com, hkcs.org.hk PDF, thousandeyes.com/blog, splunk.com blog.

## Verified 2026-10-13

- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_ietf_telemetry.html | "Model-Driven Telemetry" (17.5) | 3.4,3.5 | IOS XE 17.5 | ✅ | 2026-10-13 | feature table tail: NETCONF dial-in 16.6.1, gNMI dial-in 16.12.1, gRPC dial-out 16.10.1, kill-subscription 16.11.1, TLS dial-out 17.1.1; `show platform software ndbman switch {switch-number|active|standby} models`.
- https://www.cisco.com/c/en/us/support/docs/ios-nx-os-software/ios-xe-17/217427-configure-model-driven-telemetry-on-cisc.html | "Configure Model-driven Telemetry on Cisco IOS-XE Devices with YANG Suite" | 3.4,3.5,2.5 | IOS XE 17.3.3 | ✅ | 2026-10-13 | dynamic on-change = dampening 0; kvGPB + yang-push for gRPC configured; show telemetry ietf <id> detail. Use en-us html, not PDF/locale variants.
- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_gnmi.html | "gNMI Protocol" (17.5) | 3.4,3.5 | IOS XE 17.5 | ✅ | 2026-10-13 | ports 50052/9339, show gnxi state, gNMI 0.4.0; no subscribe-mode content.
- https://www.cisco.com/c/en/us/td/docs/switches/datacenter/nexus9000/sw/93x/progammability/guide/b-cisco-nexus-9000-series-nx-os-programmability-guide-93x/b-cisco-nexus-9000-series-nx-os-programmability-guide-93x_chapter_0101001.html | "Model Driven Telemetry" (NX-OS 9.3(x)) | 3.4,3.5 | NX-OS 9.3(x) | ✅ | 2026-10-13 | sample-interval ms, 0 = event-based, 5 s min depth 0. Last ~19K chars unread.
- https://www.rfc-editor.org/rfc/rfc8641 | RFC 8641 | 3.4,3.5 | RFC | ✅ | 2026-10-13 | s3.3, s3.10, s3.11.1.
- https://www.rfc-editor.org/rfc/rfc8639 | RFC 8639 "Subscription to YANG Notifications" | 3.4,3.5 | RFC | ✅ | 2026-10-13 | s2.4, s2.5, s2.5.1, s2.7. Last ~15K chars unread.
- https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md | gNMI specification | 3.4,3.5 | spec | ✅ | 2026-10-13 | s3.5.1.2, s3.5.1.5.2 ON_CHANGE/SAMPLE/TARGET_DEFINED, sample_interval ns, suppress_redundant, heartbeat_interval. Last ~10K chars unread.
- Search-only, NOT cited: community.cisco.com thread "Which YANG models support on-change telemetry?".

## Verified 2026-10-12

- https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_variables.html | "Using variables" | 2.7.c | latest | ✅ | 2026-10-12 (and 2026-10-16).
- https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_reuse_roles.html | "Roles" | 2.7.c,2.7 | latest | ✅ | 2026-10-12 | role dirs, argument_specs.yml, public option, dependencies.
- https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_templating.html | "Templating (Jinja2)" | 2.7.c | latest | ✅ | 2026-10-12 | controller-side rendering only; no whitespace/unsafe/2.19.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/template_module.html | "ansible.builtin.template module" | 2.7.c | latest | ✅ | 2026-10-12 | trim_blocks default true, lstrip_blocks false.
- https://docs.ansible.com/projects/ansible/latest/porting_guides/porting_guide_core_2.19.html | 2.19 Porting Guide | 2.7.b,2.7.c | core 2.19 | ✅ | 2026-10-12 (and 2026-10-16).
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/cli_config_module.html | "cli_config module" | 2.7.c,2.7.d | netcommon 8.7.1 | ✅ | 2026-10-12 | network_cli only.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/restconf_config_module.html | restconf_config | 2.4,2.6,2.7.c,2.7.d | netcommon 8.7.1 | ✅ | 2026-10-12.
- https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_variables_validation.html | "Play Argument Validation" | 2.7.c | tech preview 2.20 (outside pin) | ✅ | 2026-10-12.
- https://docs.ansible.com/projects/ansible/latest/cli/ansible-inventory.html | "ansible-inventory" | 2.7.c | latest | ✅ | 2026-10-12.
- https://docs.ansible.com/projects/ansible/latest/cli/ansible-doc.html | "ansible-doc" | all | latest | ✅ | 2026-10-12 | -t, -l, -s, -F, -j; -t role/keyword valid.
- https://docs.ansible.com/projects/ansible/latest/cli/ansible-playbook.html | "ansible-playbook" | all | latest | ✅ | 2026-10-12 | --syntax-check, --check, --diff, --list-tasks. Doc wording for --skip-tags looks wrong.
- https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_filters.html | "Using filters to manipulate data" | 2.7.c,2.8 | latest | ✅ | 2026-10-12.
- https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_vars_facts.html | "Discovering variables: facts and magic variables" | 2.7.c | latest | ✅ | 2026-10-12.
- https://docs.ansible.com/projects/ansible/latest/collections/cisco/aci/aci_tenant_module.html | "cisco.aci.aci_tenant module" | 2.7,2.8,2.7.c | cisco.aci 2.13.0 (lab 2.12.0) | ✅ | 2026-10-12.
- https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_advanced_syntax.html | "Advanced playbook syntax" | 2.7.c | latest | ✅ | 2026-10-12 | not cited; !unsafe, anchors.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/include_vars_module.html | "include_vars module" | 2.7.c | latest | ✅ | 2026-10-12 | constructed (PROVENANCE DEVIATION), not cited.
- Harvested, NOT fetched: .../playbook_guide/playbooks_templating_now.html ; .../playbooks_templating_undef.html ; .../reference_appendices/general_precedence.html ; .../reference_appendices/special_variables.html ; .../playbook_guide/playbooks_lookups.html ; .../reference_appendices/YAMLSyntax.html ; .../collections/ansible/builtin/combine_filter.html ; https://jinja.palletsprojects.com/en/latest/templates/ (not allowlisted) (all unverified).

## Re-verified 2026-10-09 (weekly review 2)

- Cisco 17.5 MDT, NETCONF chapters ✅ (see 2026-10-13/10-16 entries); RFC 8641 ✅.
- https://www.cisco.com/c/en/us/td/docs/dcn/aci/apic/all/apic-rest-api-configuration-guide/cisco-apic-rest-api-configuration-guide-42x-and-later/m_using_the_rest_api.html | "Cisco APIC REST API Configuration Guide, Release 4.2(x) and Later - Using the REST API" | 2.3,3.1 | APIC 4.2(x)+ | ✅ | 2026-10-09 | page (from 0), page-size, order-by; log records capped 2000/page; aaaLogin + APIC-cookie. Last ~15K unread.
- https://developer.cisco.com/docs/catalyst-center/api-quick-start/ | "API Quick Start - Cisco Catalyst Center API 3.1.6 - Cisco DevNet" | 2.3,3.1 | 3.1.6 | ✅ | 2026-10-09 | auth/token, X-Auth-Token, taskId, isError.
- https://graphql.org/learn/response/ | "Response | GraphQL" | 2.3.b | current | ✅ | 2026-10-09.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/netconf_get_module.html | "ansible.netcommon.netconf_get module" | 2.4,2.5,2.6 | netcommon 8.6.2 | ✅ | 2026-10-09.
- https://docs.gitlab.com/ci/pipelines/mr_pipeline_troubleshooting/ | "Troubleshooting merge request pipelines | GitLab Docs" | 1.3,1.4 | 19.x | ✅ | 2026-10-09 | no $CI_OPEN_MERGE_REQUESTS, no merged-results-not-running section.
- https://docs.gitlab.com/ci/docker/docker_build_troubleshooting/ | "Troubleshooting Docker Build | GitLab Docs" | 1.4,4.x | 19.x | ✅ | 2026-10-09 | dind TLS 2376, DOCKER_TLS_CERTDIR, dind <20.10 cgroups error.
- https://docs.gitlab.com/ci/debugging/ | "Debugging CI/CD pipelines | GitLab Docs" | 1.4,1.3 | 19.x | ✅ | 2026-10-09 | no job-retry-vs-config section.

## Verified 2026-10-08

- https://docs.gitlab.com/ci/debugging/ | Debugging CI/CD pipelines | 1.4,1.3 | 19.x | ✅ | 2026-10-08 | PROVENANCE EXCEPTION (recalled from memory, then fetched OK).
- https://docs.gitlab.com/ci/jobs/job_troubleshooting/ | "Troubleshooting jobs" | 1.4 | 19.x | ✅ | 2026-10-08
- https://docs.gitlab.com/ci/yaml/script_troubleshooting/ | "Troubleshooting scripts and job logs" | 1.4 | 19.x | ✅ | 2026-10-08
- https://docs.gitlab.com/ci/variables/variables_troubleshooting/ | "Troubleshooting CI/CD variables" | 1.4 | 19.x | ✅ | 2026-10-08
- https://docs.gitlab.com/ci/docker/docker_build_troubleshooting/ | Troubleshooting Docker Build | 1.4,4.x | 19.x | ✅ | 2026-10-08
- https://docs.gitlab.com/ci/jobs/job_artifacts_troubleshooting/ | "Troubleshooting job artifacts" | 1.4 | 19.x | ✅ | 2026-10-08
- https://docs.gitlab.com/runner/faq/ | "Troubleshooting GitLab Runner" | 1.4 | 19.x | ✅ | 2026-10-08
- https://docs.gitlab.com/ci/pipeline_editor/ | "Pipeline editor" | 1.3,1.4 | 19.x | ✅ | 2026-10-08
- https://docs.gitlab.com/ci/yaml/includes/ | "Use CI/CD configuration from other files" | 1.4 | 19.x | ✅ | 2026-10-08
- https://docs.gitlab.com/ci/jobs/job_rules/ | "Specify when jobs run with `rules`" | 1.3,1.4 | 19.x | ✅ | 2026-10-08
- https://docs.gitlab.com/ci/pipelines/mr_pipeline_troubleshooting/ | MR pipeline troubleshooting | 1.3,1.4 | 19.x | ✅ | 2026-10-08
- https://docs.gitlab.com/ci/caching/ | "Caching in GitLab CI/CD" | 1.4 | 19.x | ✅ | 2026-10-08
- https://docs.ansible.com/projects/ansible/latest/reference_appendices/release_and_maintenance.html | "Releases and maintenance" | 1.4,2.7 | latest | ✅ | 2026-10-08 | 2.19: control Py 3.11-3.13, target 3.8-3.13.
- Harvested, NOT fetched: https://docs.gitlab.com/ci/jobs/ci_job_token/ ; .../ci/pipelines/downstream_pipelines_troubleshooting/ ; .../ci/environments/ ; .../ci/pipelines/merge_trains/ ; .../ci/secrets/id_token_authentication/ ; .../ci/yaml/deprecated_keywords/
- Search-only, unfetched: https://docs.gitlab.com/ci/runners/configure_runners/ ; https://docs.gitlab.com/runner/executors/kubernetes/troubleshooting/ ; https://docs.gitlab.com/ci/runners/

## Verified 2026-10-07

- NETCONF chapter 17.5 ✅ (no filter/XPath content; cite for enable/show only); MDT chapter 17.5 ✅ (XPath restrictions: exact keys, union NETCONF-only, subtree invalid); 217427 ✅; RFC 8641 ✅ (s3.6 filters).
- https://www.cisco.com/c/en/us/td/docs/switches/datacenter/nexus9000/sw/93x/progammability/guide/b-cisco-nexus-9000-series-nx-os-programmability-guide-93x/b-cisco-nexus-9000-series-nx-os-programmability-guide-93x_chapter_0100110.html | "NETCONF Agent" (NX-OS 9.3(x)) | 2.4,2.5,2.6 | NX-OS 9.3(x) | ✅ | 2026-10-07 | XPath unsupported, subtree only; feature netconf; port 830.
- https://www.rfc-editor.org/rfc/rfc6241 | RFC 6241 NETCONF | 2.4,2.5,2.6 | RFC | ✅ | 2026-10-07 | fetch text truncated at s7.7; s8.9 unreadable.
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/netconf_get_module.html | netconf_get | 2.4,2.5,2.6 | netcommon 8.6.2 | ✅ | 2026-10-07
- Hubs fetched (not cited): NX-OS 9.3x guide TOC https://www.cisco.com/c/en/us/td/docs/switches/datacenter/nexus9000/sw/93x/progammability/guide/b-cisco-nexus-9000-series-nx-os-programmability-guide-93x.html ✅ ; IOS XE 17.5 programmability TOC https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg.html ✅. Unfetched NX-OS chapters (same base path + _chapter_NNN.html): 011001 OpenConfig YANG ; 011100 RESTConf Agent ; 0100010 XML Management Interface; IOS XE: .../m_175_prog_service-level_acls.html.
- Search-only, not cited: community.cisco.com XPath threads, oneuptime.com, ncdiff.readthedocs.io.

## Verified 2026-10-06

- MDT 17.5 ✅; 217427 ✅; RFC 8639 ✅ (s2.5 receiver state machine); RFC 8641 ✅.
- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg/m_175_prog_gnoi_protocol.html | "gRPC Network Operations Interface" (17.5) | 3.4,3.5.e | IOS XE 17.5 | ✅ | 2026-10-06 | cert Install/Rotate RPCs.
- https://www.cisco.com/c/en/us/support/docs/switches/nexus-9000-series-switches/226393-configure-and-verify-telemetry-on-nexus.html | "Configure and Verify Telemetry on Nexus Platform" | 3.4,3.5 | NX-OS 10.6(4) (newer than pin) | ✅ | 2026-10-06 | search.
- Unfetched NX-OS 9.3x chapters: gRPC Agent ..._chapter_0101111.html ; gNMI ..._chapter_0110001.html.
- Fetched, not cited: https://github.com/jeremycohoe/cisco-ios-xe-programmability-lab-module-6-mdt/blob/master/README-17.5.md (not allowlisted).
- Search-only, not cited: https://developer.cisco.com/docs/nx-os-n3k-n9k-api-ref-7-x/configuring-telemetry ; https://www.cisco.com/c/en/us/support/docs/switches/nexus-9000-series-switches/220640-configure-and-verify-grpc-gnmi-on-nexus.html (🔎-grade, unfetched).

## Verified 2026-10-05

- https://www.cisco.com/c/en/us/td/docs/dcn/aci/apic/all/apic-rest-api-configuration-guide/cisco-apic-rest-api-configuration-guide-42x-and-later/m_using_the_rest_api.html | APIC Using the REST API | 2.3,3.1 | 4.2(x)+ | ✅ | 2026-10-05
- https://developer.cisco.com/docs/catalyst-center/api-quick-start/ | Catalyst Center API Quick Start 3.1.6 | 2.3,3.1 | 3.1.6 | ✅ | 2026-10-05 | dna-center/api-quick-start/ variant redirects here.
- https://developer.cisco.com/meraki/api-v1/pagination/ | "Pagination - Meraki Dashboard API v1" | 2.3,3.1 | v1 | ✅ | 2026-10-05
- https://www.rfc-editor.org/rfc/rfc9110 | RFC 9110 "HTTP Semantics" | 2.3,5.5 | RFC | ✅ | 2026-10-05
- https://graphql.org/learn/queries/ | Queries | 2.3.b | ✅ | 2026-10-05 ; https://graphql.org/learn/serving-over-http/ ✅ ; https://graphql.org/learn/pagination/ ✅ ; https://graphql.org/learn/introspection/ ✅ ; https://graphql.org/learn/response/ ✅
- https://docs.ansible.com/projects/ansible/latest/collections/cisco/aci/aci_rest_module.html | "cisco.aci.aci_rest module" | 2.3,3.1 | no collection version shown | ✅ | 2026-10-05
- Candidates, not fetched: https://graphql.github.io/graphql-over-http/draft/ ; https://spec.graphql.org/draft/ ; https://graphql.org/learn/mutations/ ; https://graphql.org/learn/security/ ; https://graphql.org/learn/authorization/
- Search-only, not cited: https://developer.cisco.com/docs/catalyst-center/2-3-7-6/

## Re-verified 2026-10-02 (weekly review 1)

- RESTCONF 17.5 ✅; NETCONF 17.5 ✅; MDT 17.5 ✅; gNMI 17.5 ✅; RFC 8040 ✅; RFC 8641 ✅ (URLs as above).
- https://docs.gitlab.com/ci/pipelines/merge_request_pipelines/ | "Merge request pipelines" | 1.3,1.4 | ✅ | 2026-10-02 | does NOT discuss duplicate pipelines.
- https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_loops.html | "Loops" | 2.7.a,2.8 | ✅ | 2026-10-02
- https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_conditionals.html | "Conditionals" | 2.7.b | ✅ | 2026-10-02 | import vs include conditions.

## Verified 2026-10-01

- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/175/b_175_programmability_cg.html | IOS XE 17.5 Programmability CG book TOC | ✅ | 2026-10-01 | seed hub.
- 217427 ✅ ; https://www.rfc-editor.org/rfc/rfc8639 ✅ ; https://www.rfc-editor.org/rfc/rfc5277 | "NETCONF Event Notifications" | 3.4 | ✅ | 2026-10-01 ; gNMI spec ✅.
- https://gnmic.openconfig.net/user_guide/subscriptions/ ; https://gnmic.openconfig.net/cmd/subscribe/ | ✅ fetched 2026-10-01, NOT allowlisted (harvesting only).
- Candidates, not fetched: https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-depth.md ; https://github.com/openconfig/gnmi/blob/master/proto/gnmi/gnmi.proto
- Search-only (🔎-grade, not cited): https://developer.cisco.com/codeexchange/github/repo/jeremycohoe/cisco-ios-xe-gnmi/

## Verified 2026-09-30

- https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_reuse_roles.html ✅ ; .../playbook_guide/playbooks_tests.html "Tests" ✅ ; .../porting_guides/porting_guide_core_2.19.html ✅ ; .../network/getting_started/network_differences.html "How Network Automation is Different" ✅ ; .../cli/ansible-doc.html ✅ ; .../collections/ansible/netcommon/restconf_get_module.html ✅ (netcommon 8.6.2) ; .../collections/cisco/aci/aci_tenant_module.html ✅ ; .../collections/cisco/aci/aci_vrf_module.html ✅ (all under https://docs.ansible.com/projects/ansible/latest/)
- https://github.com/datacenter/Ansible-recipes-for-ACI | "Ansible recipes for ACI" | ✅ | 2026-09-30
- Candidates, not fetched: .../collections/cisco/aci/aci_ap_module.html ; aci_bd_module.html ; aci_contract_module.html ; aci_filter_module.html ; .../cisco/aci/index.html
- ❌ https://developer.cisco.com/docs/nexus-as-code/aci-with-ansible/ | content mismatch | do not cite | 2026-09-30
- unverified: https://docs.ansible.com/ansible/latest/scenario_guides/guide_aci.html (final URL not confirmed)
- Note: curl to docs.ansible.com returns HTTP 429 from this container; use WebFetch only.

## Verified 2026-09-29

- https://docs.gitlab.com/ci/yaml/workflow/ "workflow keyword" ✅ ; https://docs.gitlab.com/ci/pipelines/merged_results_pipelines/ "Merged Results Pipelines" (17.9+) ✅ ; https://docs.gitlab.com/ci/pipelines/mr_pipeline_troubleshooting/ ✅ ; https://docs.gitlab.com/ci/variables/predefined_variables/ ✅ ; https://docs.gitlab.com/ci/yaml/ ✅ ; https://docs.gitlab.com/ci/yaml/needs/ ✅ ; https://docs.gitlab.com/user/project/merge_requests/methods/ "Merge methods" ✅ ; https://docs.gitlab.com/user/project/repository/branches/protected/ ✅
- https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows ✅ ; .../Git-Branching-Rebasing ✅ ; .../Git-Branching-Basic-Branching-and-Merging ✅ ; https://git-scm.com/docs/git-rebase ✅ (all 2026-09-29)

## Verified / failed 2026-09-28

- https://www.rfc-editor.org/rfc/rfc6241 ✅ ; https://www.rfc-editor.org/rfc/rfc7950 ✅ (seed)
- ❌ (blocked by robots.txt, not confirmed dead) https://github.com/YangModels/yang/tree/main/vendor/cisco/xe/17.5.1

## Seed hubs registered, not yet re-verified (candidates only)

- https://www.cisco.com/c/en/us/support/ios-nx-os-software/ios-xe-17/products-installation-and-configuration-guides-list.html | IOS XE 17 config guide index | multiple | unverified
- https://nso-docs.cisco.com/llms.txt | NSO docs full index | 2.9 | unverified
- https://pubhub.devnetcloud.com/media/pyats/docs/getting_started/index.html | pyATS docs | 3.3 | unverified
- https://developer.cisco.com/pyats/ | pyATS on DevNet | 3.3 | unverified
- https://pubhub.devnetcloud.com/media/genie-feature-browser/docs/#/parsers | Genie parser browser (JS app) | 3.3 | unverified
- https://github.com/jeremycohoe/cisco-ios-xe-mdt | IOS XE MDT reference lab | 3.4,3.5 | unverified
