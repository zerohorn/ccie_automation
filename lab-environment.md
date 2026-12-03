# Lab Environment (HORNLAB01) — v1.2

Lab build, platform gotchas and device mapping, carried forward from the v1.1 tracker (archived at `archive/v1.1/blueprint-tracker-v1.1.md`) and updated for the [v1.2 Equipment and Software List](https://learningnetwork.cisco.com/s/article/CCIE-Automation-v1-2-Equipment-and-Software-List).

## Exam platforms vs. this lab

| Platform | v1.2 exam version | HORNLAB01 | Status / next step |
| --- | --- | --- | --- |
| Candidate Workstation | Ubuntu 24.04 (same toolchain as v1.1) | v1.1 CWS image on ESXi | Keep using it. No v1.2 image or package list published yet |
| IOSv / IOSvL2 | 15.9 / 15.2 | 15.9(3)M10 / 15.2 | Exact match |
| Catalyst 8000V | 17.18 | 17.16.01a (refplat) | Minor drift (now on the older side). Upgrade if a 17.18 image is available |
| Nexus 9300v | 10.6 | Custom 9.3(8) image | 9.3(8) was the v1.1 target. Switch to refplat 10.5.3.F or source 10.6 |
| IOL-XE / IOLL2-XE | 17.18 | Available in CML 2.9 | CLI targets only: [CML says IOL has no NETCONF/RESTCONF](https://developer.cisco.com/docs/modeling-labs/iol/). Use for Netmiko/Scrapli/Nornir/pyATS |
| APIC 6.1 + ACI Simulator | 6.1 | Cisco dCloud | Use dCloud. DevNet sandbox and the course's rack rental are fallbacks. Now also needed for NaC ACI (2.9) |
| Catalyst SD-WAN | 20.18 | Cisco dCloud | Needed for NaC SD-WAN (2.9) and 3.1. Use a dCloud SD-WAN demo/lab |
| Secure FMC / FTD | 10.0 | Cisco dCloud | Needed for 3.1. Use dCloud. CML refplat FMCv/FTDv 7.x is the fallback; API patterns carry over |
| Splunk Enterprise | 10.2 | Not built | Needed for 3.1. Splunk Docker image on the lab Docker host, the CML 2.9 supplemental refplat, or dCloud |
| NetBox | 4.5.8 | Not built | Add a Compose stack under `lab_infra/netbox/` |
| NaC ACI / NaC SD-WAN | 1.2.0 / 1.4.0 | — | Terraform modules + `pip install nac-validate` |
| GitLab, Vault, Telegraf/InfluxDB/Grafana | 18.4, 1.20, 1.36/3.4/12.2 | Running (`lab_infra/`) | No change |
| NSO, Kubernetes | Removed in v1.2 | Never built | Don't build them |

Heavy platforms (ACI, SD-WAN, FMC) run in **Cisco dCloud**, so HORNLAB01 only has to host CML, the workstation and the Docker stacks.

## Course rack rental

The ccie-automation.com course includes 200 hours of cloud rack rental: a CWS VDI over RDP with 2 × Cat8000V, N9Kv, an ACI Simulator, Grafana, Vault, YANG Suite and GitLab. Details are on the course's Lab environment page. It's a fallback for APIC if dCloud isn't available.

## Device-to-domain mapping (v1.2 numbering)

| Device | Domains | Notes |
| --- | --- | --- |
| Catalyst 8000V | 2.5, 2.6, 2.7.d (HTTPAPI/NETCONF), 3.2, 3.4, 3.5 | Only RESTCONF/NETCONF/YANG/gNMI-capable device in the lab (confirmed via curl) |
| IOSv / IOSvL2 / IOL-XE | 2.7.d (network_cli), 3.2, 1.1.c | CLI automation only. RESTCONF confirmed non-functional on IOSvL2 even though the command is accepted |
| N9Kv | 3.1 NX-API practice (WB 18), 3.3 pyATS | |
| APIC + ACI Simulator (dCloud) | 2.7, 2.8, 2.9 (NaC ACI), 3.1 (ACI) | The workstation only has `cisco.aci` and `ciscodevnet/aci`, so Ansible and Terraform drills target ACI |
| SD-WAN Manager (dCloud) | 2.9 (NaC SD-WAN), 3.1 | |
| FMC (dCloud), Splunk (Docker) | 3.1 | Splunk to build |
| NetBox | 1.2, 2.6 (source of truth) | To build |

## Workstation toolchain facts (unchanged in v1.2)

- **Ansible:** only `ansible.netcommon 8.4.0`, `ansible.utils 6.0.1` and `cisco.aci 2.12.0` are installed. There's no `cisco.ios`. Confirmed with `ansible-galaxy collection list` on the CWS (2026-09-24).
- **Terraform:** only `ciscodevnet/aci v2.17.0` is listed. There's no IOS XE provider, and the v1.2 list doesn't name an SD-WAN provider or OpenTofu either (open question).

## Gotchas (still valid)

**SSH key exchange against IOSv/IOSvL2.** IOS 15.x only offers SHA1-era KEX. Modern OpenSSH (macOS, Ubuntu 24.04 CWS) rejects it. Add to `~/.ssh/config`:

```
Host 10.0.0.*
    KexAlgorithms +diffie-hellman-group14-sha1
    HostKeyAlgorithms +ssh-rsa
    Ciphers +aes128-cbc
```

Paramiko (Ansible, Netmiko) doesn't read `~/.ssh/config`. Use `ansible_paramiko_disabled_algorithms` for Ansible and a Paramiko transport override for Netmiko.

**IOSvL2 management.** It needs `no switchport` before you can assign an IP, and there's no `Mgmt-vrf` (that's an IOS XE construct).

**router1 (Cat8000V 10.0.0.251).** The day-0 config has `restconf` and `ip http secure-server` but no `netconf-yang`. Add it before WB Ch 4.

## Lab infrastructure stacks (`lab_infra/`)

| Stack | Path | Domains | Status |
| --- | --- | --- | --- |
| HashiCorp Vault 1.20 | `lab_infra/vault/` | 5.4 | Running |
| Telegraf + InfluxDB + Grafana | `lab_infra/telemetry_tig/` | 3.4, 3.5 | Running. Cat8000V dial-out not wired yet (WB Ch 9) |
| GitLab CE + runner | `lab_infra/gitlab/` | 1.3, 1.4 | Running. No real pipeline run yet (WB Ch 15) |
| NetBox 4.5.8 | `lab_infra/netbox/` | 1.2, 2.6 | To build |

Security note: the upstream DevNet-VAULT reference repo has a real private key and root token committed publicly. Never reuse credential-shaped files from public repos. `lab_infra/vault/generate-certs.sh` generates them locally.
