# CCIE Workbook Tracker (ccie-automation.com)

Primary progress tracker. One row per workbook item, in course order.
Course: [learn.ccie-automation.com/ccie](https://learn.ccie-automation.com/ccie/). Outline captured 2026-12-03.
Target exam: CCIE Automation **v1.2** (see `study-plan.md`). Blueprint coverage view: `blueprint-tracker.md`.

**Status values:** `done` · `wip` · `todo` · `skip` (v1.1-only, not on the v1.2 blueprint).
`done` means you finished the task yourself, then checked against the solution. Use **Pass 2** for the timed redo before mock labs.

---

## Summary

| Ch | Chapter | v1.2 topics | Done / items | Status |
| --- | --- | --- | --- | --- |
| 1 | [CLI applications](#ch-1) | 2.2, 2.3.a, 2.3.b | 10 / 10 | done |
| 2 | [REST API servers](#ch-2) | 2.1, 5.5 | 4 / 7 | wip |
| 3 | [YANG](#ch-3) | 2.6 (YANG analysis), 2.5 groundwork | 0 / 6 | todo |
| 4 | [NETCONF](#ch-4) | 2.5, 2.6, 3.2 | 0 / 5 | todo |
| 5 | [Cisco NSO](#ch-5) | none (v1.1 2.9 only) | — | skip |
| 6 | [RESTCONF](#ch-6) | 2.6, 3.2 | 0 / 6 | todo |
| 7 | [CLI scraping: Netmiko, Scrapli, Nornir](#ch-7) | 1.1.c, 1.2 (NetBox SoT), 3.2 | 0 / 10 | todo |
| 8 | [Jinja2 and YAML](#ch-8) | 3.2, 2.7.c, 1.2 | 0 / 8 | todo |
| 9 | [Model-driven telemetry](#ch-9) | 3.4, 3.5.a-e, 2.5 (XPath) | 0 / 8 | todo |
| 10 | [pyATS](#ch-10) | 3.3.a-c | 0 / 8 | todo |
| 11 | [Ansible](#ch-11) | 2.7.a-d | 0 / 9 | todo |
| 12 | [Terraform and Network as Code](#ch-12) | 2.8.a-f, 2.9 (ACI), 1.1.a-b | 0 / 12 | todo |
| 13 | [Certificates](#ch-13) | 5.2, 5.1.d | 0 / 6 | todo |
| 14 | [Secrets management](#ch-14) | 5.4 | 0 / 6 | todo |
| 15 | [Git and CI/CD](#ch-15) | 1.3, 1.4 | 0 / 11 | todo |
| 16 | [Docker](#ch-16) | 4.1 (incl. multi-stage), 4.2, 4.3 | 0 / 7 | todo |
| 17 | [Kubernetes](#ch-17) | none (v1.1 4.3 only) | — | skip |
| 18 | [Data Center APIs (APIC, NX-API)](#ch-18) | 3.1 (ACI) | 0 / 5 | todo |
| 19 | [AppDynamics](#ch-19) | none (v1.1 1.5 only) | — | skip |
| 20 | [ThousandEyes](#ch-20) | none (v1.1 1.5 only) | — | skip |
| 21 | [Secure coding](#ch-21) | 5.1.a-f | 0 / 1 | todo |
| 22 | [RADKit](#ch-22) | 1.1.a | 0 / 4 | todo |
| — | [Mock labs A–F](#mock-labs) | mixed | 0 / 32 challenges | todo |

**Chapters (v1.2 scope): 14 / 129 items done** (chapters 5, 17, 19 and 20 skipped).

---

<a id="ch-1"></a>

## Chapter 1, CLI applications

v1.2 topics: 2.2, 2.3.a, 2.3.b

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 1a | Python CLI application with Click | done | | | |
| Task 1.1 | Click command | done | | | |
| Task 1.2 | Use a RESTful JSON API | done | | | |
| Task 1.3 | Click option features | done | | | |
| Task 1.4 | Click context | done | | | |
| Task 1.5 | Typer | done | | | |
| Video 1b | GraphQL | done | | | |
| Task 1.6 | GraphQL with Bruno | done | | | |
| Task 1.7 | GraphQL with Click | done | | | |
| Quiz 1 | Python Click | done | | | |

<a id="ch-2"></a>

## Chapter 2, REST API servers

v1.2 topics: 2.1, 5.5

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 2a | Python REST API server with Flask-RESTX | done | | | |
| Task 2.1 | API routes | done | | | |
| Task 2.2 | Request methods | done | | | |
| Task 2.3 | Flask-RESTX features | done | | | |
| Video 2b | OpenAPI Specifications | todo | | | |
| Task 2.4 | OpenAPI Specifications | todo | | | |
| Quiz 2 | Flask-RESTX | todo | | | |

<a id="ch-3"></a>

## Chapter 3, YANG

v1.2 topics: 2.6 (YANG analysis), 2.5 groundwork

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 3 | YANG and XML | todo | | | |
| Task 3.1 | Candidate module | todo | | | |
| Task 3.2 | Topology module | todo | | | |
| Task 3.3 | Device module | todo | | | |
| Task 3.4 | Score report module | todo | | | |
| Quiz 3 | YANG | todo | | | |

<a id="ch-4"></a>

## Chapter 4, NETCONF

v1.2 topics: 2.5, 2.6, 3.2

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 4 | NETCONF, YANG Suite and ncclient | todo | | | |
| Task 4.1 | NETCONF create | todo | | | |
| Task 4.2 | NETCONF atomic changes | todo | | | |
| Task 4.3 | NETCONF hierarchical XML | todo | | | |
| Quiz 4 | NETCONF | todo | | | |

<a id="ch-5"></a>

## Chapter 5, Cisco NSO

v1.2 topics: none (v1.1 2.9 only)  
**Skip:** v1.1-only content. Not on the v1.2 blueprint.

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Intro | Initialize NSO | skip | | | |
| Video 5 | Cisco NSO | skip | | | |
| Task 5.1 | Device configuration | skip | | | |
| Task 5.2 | Device template | skip | | | |
| Task 5.3 | Service package | skip | | | |
| Task 5.4 | Template loops | skip | | | |
| Quiz 5 | NSO | skip | | | |

<a id="ch-6"></a>

## Chapter 6, RESTCONF

v1.2 topics: 2.6, 3.2

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 6 | RESTCONF, YANG Suite, Postman, cURL and jq | todo | | | |
| Task 6.1 | POST | todo | | | |
| Task 6.2 | PATCH | todo | | | |
| Task 6.3 | PUT | todo | | | |
| Task 6.4 | DELETE | todo | | | |
| Quiz 6 | RESTCONF | todo | | | |

<a id="ch-7"></a>

## Chapter 7, CLI scraping: Netmiko, Scrapli, Nornir

v1.2 topics: 1.1.c, 1.2 (NetBox SoT), 3.2

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 7a | CLI scraping, Netmiko, Scrapli and NTC templates | todo | | | |
| Task 7.1 | Netmiko show commands | todo | | | |
| Task 7.2 | Netmiko configuration commands | todo | | | |
| Task 7.3 | Scrapli | todo | | | |
| Video 7b | Nornir tasks | todo | | | |
| Task 7.4 | Nornir inventory | todo | | | |
| Task 7.5 | Nornir filtering | todo | | | |
| Task 7.6 | Nornir with Netmiko | todo | | | |
| Video 7c | Nornir with NetBox | todo | | | |
| Quiz 7 | CLI Scraping | todo | | | |

<a id="ch-8"></a>

## Chapter 8, Jinja2 and YAML

v1.2 topics: 3.2, 2.7.c, 1.2

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 8 | Jinja2 and YAML | todo | | | |
| Task 8.1 | Static route | todo | | | |
| Task 8.2 | OSPF | todo | | | |
| Task 8.3 | Multiple static routes | todo | | | |
| Task 8.4 | Nested looping | todo | | | |
| Task 8.5 | Handle newlines | todo | | | |
| Task 8.6 | Optional extra task | todo | | | |
| Quiz 8 | Jinja2 and YAML | todo | | | |

<a id="ch-9"></a>

## Chapter 9, Model-driven telemetry

v1.2 topics: 3.4, 3.5.a-e, 2.5 (XPath)

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 9 | Model-Driven Telemetry | todo | | | |
| Task 9.1 | XPath validation | todo | | | |
| Task 9.2 | Periodic KV-GPB | todo | | | |
| Task 9.3 | On-change KV-GPB | todo | | | |
| Task 9.4 | TLS encryption | todo | | | |
| Task 9.5 | NX-OS with TLS | todo | | | |
| Task 9.6 | Encoding capture | todo | | | |
| Quiz 9 | Model-Driven Telemetry | todo | | | |

<a id="ch-10"></a>

## Chapter 10, pyATS

v1.2 topics: 3.3.a-c

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 10a | pyATS basics | todo | | | |
| Task 10.1 | Testbed | todo | | | |
| Task 10.2 | Genie parsers | todo | | | |
| Task 10.3 | AEtest | todo | | | |
| Video 10b | pyATS looping | todo | | | |
| Task 10.4 | Testcase loop | todo | | | |
| Task 10.5 | Test loops and steps | todo | | | |
| Quiz 10 | pyATS | todo | | | |

<a id="ch-11"></a>

## Chapter 11, Ansible

v1.2 topics: 2.7.a-d

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Intro | Collections | todo | | | |
| Video 11 | Ansible for network automation | todo | | | |
| Task 11.1 | Playbook and inventory | todo | | | |
| Task 11.2 | Variables | todo | | | |
| Task 11.3 | Role | todo | | | |
| Task 11.4 | Connection plugins | todo | | | |
| Task 11.5 | Dynamic loading | todo | | | |
| Task 11.6 | Variables | todo | | | |
| Quiz 11 | Ansible roles | todo | | | |

<a id="ch-12"></a>

## Chapter 12, Terraform and Network as Code

v1.2 topics: 2.8.a-f, 2.9 (ACI), 1.1.a-b

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 12a | ACI introduction | todo | | | |
| Video 12b | Terraform basics | todo | | | |
| Task 12.1 | Init and apply | todo | | | |
| Task 12.2 | Dependencies | todo | | | |
| Task 12.3 | Resource types | todo | | | |
| Video 12c | Terraform looping | todo | | | |
| Task 12.4 | Variables and loops | todo | | | |
| Task 12.5 | Complex loops | todo | | | |
| Video 12d | Network as Code part 1 | todo | | | |
| Task 12.6 | Network as Code with ACI | todo | | | |
| Video 12e | Network as Code part 2 | todo | | | |
| Quiz 12 | Terraform | todo | | | |

<a id="ch-13"></a>

## Chapter 13, Certificates

v1.2 topics: 5.2, 5.1.d

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 13 | Certificates, encryption and OpenSSL | todo | | | |
| Task 13.1 | RSA | todo | | | |
| Task 13.2 | Self-Signed Certificate | todo | | | |
| Task 13.3 | ECC | todo | | | |
| Task 13.4 | Crypto Performance | todo | | | |
| Quiz 13 | OpenSSL | todo | | | |

<a id="ch-14"></a>

## Chapter 14, Secrets management

v1.2 topics: 5.4

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 14 | HashiCorp Vault | todo | | | |
| Task 14.1 | HashiCorp Vault CLI | todo | | | |
| Task 14.2 | HashiCorp Vault API | todo | | | |
| Task 14.3 | Vault API with TLS | todo | | | |
| Task 14.4 | Mount points and paths | todo | | | |
| Quiz 14 | HashiCorp Vault | todo | | | |

<a id="ch-15"></a>

## Chapter 15, Git and CI/CD

v1.2 topics: 1.3, 1.4

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 15a | Git operations | todo | | | |
| Task 15.0 | Git commits | todo | | | |
| Task 15.1 | Git Merge | todo | | | |
| Task 15.2 | Git Rebase | todo | | | |
| Task 15.3 | Git Patch and Cherry-Pick | todo | | | |
| Task 15.4 | Git Bisect | todo | | | |
| Quiz 15a | Git operations | todo | | | |
| Video 15b | GitLab CI/CD | todo | | | |
| Task 15.5 | CI/CD stages | todo | | | |
| Task 15.6 | Artifacts and Conditions | todo | | | |
| Quiz 15b | GitLab CI/CD | todo | | | |

<a id="ch-16"></a>

## Chapter 16, Docker

v1.2 topics: 4.1 (incl. multi-stage), 4.2, 4.3

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 16a | Container basics | todo | | | |
| Task 16.1 | Containers | todo | | | |
| Task 16.2 | IP masquerading | todo | | | |
| Video 16b | Docker Compose | todo | | | |
| Task 16.3 | Compose | todo | | | |
| Video 16c | Multi-Stage Docker Build | todo | | | |
| Quiz 16 | Docker and Compose | todo | | | |

<a id="ch-17"></a>

## Chapter 17, Kubernetes

v1.2 topics: none (v1.1 4.3 only)  
**Skip:** v1.1-only content. Not on the v1.2 blueprint.

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 17 | Kubernetes | skip | | | |
| Task 17.1 | Deployment and Service | skip | | | |
| Task 17.2 | Pod scaling | skip | | | |
| Task 17.3 | Update strategy | skip | | | |
| Task 17.4 | Secret management | skip | | | |
| Quiz 17 | Kubernetes | skip | | | |

<a id="ch-18"></a>

## Chapter 18, Data Center APIs (APIC, NX-API)

v1.2 topics: 3.1 (ACI)

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 18 | APIC API and NX-API | todo | | | |
| Task 18.1 | Authentication and object access | todo | | | |
| Task 18.2 | Classes and filtering | todo | | | |
| Task 18.3 | Subtree queries | todo | | | |
| Quiz 18 | NX-API and ACI API | todo | | | |

<a id="ch-19"></a>

## Chapter 19, AppDynamics

v1.2 topics: none (v1.1 1.5 only)  
**Skip:** v1.1-only content. Not on the v1.2 blueprint.

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 19 | Cisco AppDynamics | skip | | | |
| Task 19.1 | Machine Agent | skip | | | |
| Task 19.2 | Python APM Agent | skip | | | |

<a id="ch-20"></a>

## Chapter 20, ThousandEyes

v1.2 topics: none (v1.1 1.5 only)  
**Skip:** v1.1-only content. Not on the v1.2 blueprint.

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 20 | Cisco ThousandEyes | skip | | | |
| Task 20.1 | Agent and Page Load | skip | | | |
| Task 20.2 | Network tests | skip | | | |
| Task 20.3 | Dashboard | skip | | | |

<a id="ch-21"></a>

## Chapter 21, Secure coding

v1.2 topics: 5.1.a-f

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Reading | Secure coding resources, recommended reading | todo | | | |

<a id="ch-22"></a>

## Chapter 22, RADKit

v1.2 topics: 1.1.a

| Item | Title | Status | Done | Pass 2 | Notes |
| --- | --- | --- | --- | --- | --- |
| Video 22a | RADKit service and client | todo | | | |
| Task 22.1 | Direct RPC | todo | | | |
| Video 22b | RADKit with Genie parser | todo | | | |
| Task 22.2 | Filtering and Genie | todo | | | |

<a id="mock-labs"></a>

## Mock labs

Do these timed, after the first pass. Record time used vs. time allowed in Notes. NSO and Kubernetes challenges are skipped (v1.1-only).

### Mock Lab A (Infrastructure as Code)

| Challenge | Topic | Status | Done | Time | Notes |
| --- | --- | --- | --- | --- | --- |
| A1 | YANG | todo | | | |
| A2 | NETCONF | todo | | | |
| A3 | NSO | skip | | | |
| A4 | Terraform | todo | | | |
| A5 | Ansible | todo | | | |
| A6 | RESTCONF | todo | | | |

### Mock Lab B (Infrastructure as Code)

| Challenge | Topic | Status | Done | Time | Notes |
| --- | --- | --- | --- | --- | --- |
| B1 | NETCONF | todo | | | |
| B2 | NSO | skip | | | |
| B3 | ACI API | todo | | | |
| B4 | RESTCONF | todo | | | |
| B5 | Terraform | todo | | | |
| B6 | Ansible | todo | | | |

### Mock Lab C (Automation, Security, Containers)

| Challenge | Topic | Status | Done | Time | Notes |
| --- | --- | --- | --- | --- | --- |
| C1 | Netmiko | todo | | | |
| C2 | Jinja2 | todo | | | |
| C3 | MDT | todo | | | |
| C4 | pyATS | todo | | | |
| C5 | OpenSSL | todo | | | |
| C6 | HashiCorp Vault | todo | | | |
| C7 | Docker | todo | | | |

### Mock Lab D (Automation, Security, Containers)

| Challenge | Topic | Status | Done | Time | Notes |
| --- | --- | --- | --- | --- | --- |
| D1 | Jinja2: interface, IP, description | todo | | | |
| D2 | Kubernetes 5-tier application | skip | | | |
| D3 | NX-OS uptime with Netmiko | todo | | | |
| D4 | CPU utilization telemetry, IOS XE | todo | | | |
| D5 | pyATS with Vault and AEtest steps | todo | | | |
| D6 | Trustpoint management with Netmiko | todo | | | |
| D7 | Advanced XPath | todo | | | |

### Mock Lab E (Software design, development, deployment)

| Challenge | Topic | Status | Done | Time | Notes |
| --- | --- | --- | --- | --- | --- |
| E1 | Python Click | todo | | | |
| E2 | Flask-RESTX | todo | | | |
| E3 | NetBox GraphQL | todo | | | |
| E4 | Webex OpenAPI | todo | | | |
| E5 | GitLab CI/CD | todo | | | |

### Mock Lab F (Software design, development, deployment)

| Challenge | Topic | Status | Done | Time | Notes |
| --- | --- | --- | --- | --- | --- |
| F1 | Flask-RESTX with GitLab | todo | | | |
| F2 | REST API testing | todo | | | |
| F3 | Flask-RESTX data models | todo | | | |
| F4 | GraphQL with GitLab | todo | | | |

## v1.2 gaps: supplements and self-study

These v1.2 topics are not in the CCIE workbook outline as of 2026-12-03. The course says it targets v1.2, so check for new chapters before building your own material.

### Partly covered by the included AUTOCOR course

| Source | Content | v1.2 topics | Status | Done | Notes |
| --- | --- | --- | --- | --- | --- |
| AUTOCOR Ch 21 | MCP: local LLM, Python chat, MCP server, AI agent, LangChain SDK | 2.4 (basic server only), 1.6 | todo | | |
| AUTOCOR Ch 20 | AI pair coding | 1.6 (light) | todo | | |
| AUTOCOR Ch 7 | API auth: Catalyst Center, APIC, Catalyst SD-WAN (vManage), Webex OAuth, refresh tokens | 3.1 (Catalyst Center, SD-WAN), 5.3 | todo | | |
| AUTOCOR Ch 8 | API pagination: Catalyst Center, vManage offset and scroll, RFC 5988 links | 3.1 (Catalyst Center, SD-WAN) | todo | | |
| AUTOCOR Ch 9 | Rate limiting: HTTP 429, Retry-After, exponential backoff | 1.5 (connection limits, long-running tasks) | todo | | |
| AUTOCOR Ch 16 | NetBox as source of truth, Ansible inventory, desired state | 1.2, 2.6 | todo | | |

### Not covered yet (self-study)

| v1.2 topic | What to cover | Status | Done | Notes |
| --- | --- | --- | --- | --- |
| 2.4 MCP servers | Python MCP server with authN/authZ, elicitations, logging/auditing, custom metadata (`_meta`), structured inputs/outputs. Pin the SDK version once the v1.2 pyproject.toml is published | todo | | |
| 1.6 AI solution design | Design-module judgment: agentic vs. conversational vs. data processing, guardrails, human-in-the-loop, where an LLM fits | todo | | |
| 2.9 NaC SD-WAN | NaC Catalyst SD-WAN 1.4.0 data model, defaults, nac-validate schema and rules (Ch 12 covers ACI; check whether video 12e covers SD-WAN) | todo | | |
| 3.1 Secure Firewall Management Center | FMC 10.0 REST API: auth token, domain UUID, objects, policies; modify/troubleshoot scripts | todo | | |
| 3.1 Splunk | Splunk Enterprise 10.2 REST API and HEC; search jobs; modify/troubleshoot scripts | todo | | |
| 3.1 Catalyst SD-WAN | SD-WAN 20.18 Manager API beyond auth/pagination; modify/troubleshoot scripts | todo | | |
| 3.1 Catalyst Center | Beyond auth/pagination (AUTOCOR Ch 7-8): task polling, SDK usage; modify/troubleshoot scripts | todo | | |
| 1.5 Diagnose automation issues | Long-running tasks, authN/authZ failures, connection limits, control-plane and data-plane impact | todo | | |
| 1.1 Tool comparison | Crosswork, Ansible Automation Platform, OpenTofu vs. Terraform (Nornir/Netmiko/Scrapli in Ch 7, RADKit in Ch 22, NaC in Ch 12) | todo | | |

