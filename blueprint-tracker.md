# CCIE Automation (v1.2) Blueprint Tracker

Source: [CCIE Automation Practical v1.2 Exam Topics](https://learningnetwork.cisco.com/s/ccie-automation-v1-2-exam-topics) ([PDF in repo](reference/CCIE_Automation_v1.2_Exam_Topics.pdf)).
Valid for exams scheduled on or after **March 23, 2027**. The v1.1 tracker is archived at `archive/v1.1/blueprint-tracker-v1.1.md`.

This is the **coverage and proficiency view**. Day-to-day progress lives in `workbook-tracker.md`.

- Mark an item `[x]` only at working proficiency: you can do it live, at exam speed, without the solution. Finishing the workbook task isn't enough.
- **WB** = CCIE workbook chapter (ccie-automation.com). **AC** = the AUTOCOR course on the same portal.
- **GAP** = not in the workbook outline as of 2026-12-03. See the gap tables at the end of `workbook-tracker.md`.
- `[Verb]` tags are the task mode. They set the workbook format in `workbooks/README.md`.

---

## 1.0 Software Design, Development, and Deployment (20%)

- [ ] 1.1 [Design] Compare, evaluate and recommend a network automation solution based on business and technical factors
  - [ ] 1.1.a Cisco solutions: Crosswork, Network as Code, RADKit, pyATS (WB 10, 12, 22). **GAP:** Crosswork
  - [ ] 1.1.b IaC tools: Ansible Automation Platform, Terraform, OpenTofu (WB 11, 12; AC Ch 2 AWX). **GAP:** OpenTofu vs. Terraform
  - [ ] 1.1.c Python frameworks: Nornir, Netmiko, Scrapli (WB 7)
- [ ] 1.2 [Modify] Modify an existing automation solution (gap analysis, source of truth) (WB 7c, 8; AC Ch 16 NetBox)
- [ ] 1.3 [Build] Use Git in a CI/CD development workflow (WB 15a)
- [ ] 1.4 [Troubleshoot] Troubleshoot CI/CD pipeline issues: code failures, pipeline issues, tool incompatibility (WB 15b)
- [ ] 1.5 [Diagnose] Diagnose automation issues: long-running tasks, authN/authZ, connection limits, control-plane and data-plane impact (AC Ch 9, partial). **GAP**
- [ ] 1.6 [Design] Design an automation solution that uses AI for agentic capabilities, conversational interfaces and/or data processing (AC Ch 20-21, partial). **GAP**

## 2.0 Infrastructure as Code (30%)

- [ ] 2.1 [Build] Build/manage/operate a Python REST API with a web framework: endpoints, HTTP, OpenAPI (WB 2)
- [ ] 2.2 [Build] Build/manage/operate a Python CLI app that uses a REST API (WB 1)
- [ ] 2.3 [Consume] Consume and use a new API, given the documentation
  - [ ] 2.3.a REST (WB 1.2; mock E4)
  - [ ] 2.3.b GraphQL (WB 1b; mock E3, F4)
- [ ] 2.4 [Build] Create Python MCP servers so LLMs can integrate with automation systems (AC Ch 21, basic server only). **GAP** on a–e
  - [ ] 2.4.a Authentication and authorization
  - [ ] 2.4.b Elicitations
  - [ ] 2.4.c Logging/auditing of activity
  - [ ] 2.4.d Custom metadata between client and server (`_meta`)
  - [ ] 2.4.e Structured data inputs/outputs
- [ ] 2.5 [Build] Create a NETCONF filter using XPath (WB 4, 9.1; mock D7)
- [ ] 2.6 [Build] Configure devices via NETCONF/RESTCONF with YANG analysis tools, driven by a source of truth (WB 3, 4, 6)
- [ ] 2.7 [Build] Create and use an Ansible role/playbook, given support documentation (WB 11)
  - [ ] 2.7.a Loop control
  - [ ] 2.7.b Conditionals
  - [ ] 2.7.c Variables and templating (also WB 8)
  - [ ] 2.7.d Connection plugins: network_cli, HTTPAPI, NETCONF (WB 11.4)
- [ ] 2.8 [Build] Use Terraform to manage infrastructure, given support documentation (WB 12)
  - [ ] 2.8.a Loop control
  - [ ] 2.8.b Resource graphs
  - [ ] 2.8.c Variables
  - [ ] 2.8.d Resource retrieval
  - [ ] 2.8.e Resource provision
  - [ ] 2.8.f State management of provisioned resources
- [ ] 2.9 [Build/Modify/Troubleshoot] Network as Code for ACI and SD-WAN, given support documentation (WB 12d-12e, 12.6 for ACI). **GAP:** SD-WAN
  - [ ] 2.9.a Data model instances and default files
  - [ ] 2.9.b Syntactic and semantic validation rules using nac-validate

## 3.0 Network Programmability and Automation (25%)

- [ ] 3.1 [Modify/Troubleshoot] Modify and troubleshoot Python scripts that use SDKs and libraries against Cisco APIs
  - [ ] ACI (WB 18)
  - [ ] Catalyst Center (AC Ch 7-9, auth/pagination/rate limits). **GAP:** beyond auth
  - [ ] Secure Firewall Management Center. **GAP**
  - [ ] Splunk. **GAP**
  - [ ] Catalyst SD-WAN (AC Ch 7-8, auth/pagination). **GAP:** beyond auth
- [ ] 3.2 [Build] Automate IOS XE configuration from a provided architecture (WB 4, 6, 7, 8)
  - [ ] 3.2.a Interfaces
  - [ ] 3.2.b Static routes
  - [ ] 3.2.c VLANs
  - [ ] 3.2.d Access control lists
  - [ ] 3.2.e BGP peering
  - [ ] 3.2.f BGP and OSPF routing tables
  - [ ] 3.2.g BGP and OSPF neighbors
- [ ] 3.3 [Modify/Troubleshoot] Modify and troubleshoot an automated test using pyATS (WB 10)
  - [ ] 3.3.a Testbed file for IOS, IOS XE or NX-OS
  - [ ] 3.3.b Gather config and operational state with Genie parsers and models
  - [ ] 3.3.c Develop and run test jobs and scripts with AEtest
- [ ] 3.4 [Design] Design a model-driven telemetry solution: gNMI dial-in, gRPC dial-out, NETCONF dial-in (WB 9)
- [ ] 3.5 [Build] Create YANG model-driven telemetry subscriptions for a provided visualization tool, e.g. Telegraf + Grafana (WB 9)
  - [ ] 3.5.a Model elements and cadence
  - [ ] 3.5.b On-change or event-driven
  - [ ] 3.5.c Optimize frequency
  - [ ] 3.5.d Dial-out subscription
  - [ ] 3.5.e Secure telemetry streams

## 4.0 Containers (10%)

- [ ] 4.1 [Build] Create a Docker image, including multi-stage Dockerfiles (WB 16a, 16c)
  - [ ] 4.1.a Run commands during image builds
  - [ ] 4.1.b Entry point and initial commands
  - [ ] 4.1.c Working directories
  - [ ] 4.1.d Environment variables to control an application
  - [ ] 4.1.e .dockerignore
  - [ ] 4.1.f Volumes
- [ ] 4.2 [Build] Package and deploy with Docker Compose (WB 16b)
  - [ ] 4.2.a Deploy and manage containers
  - [ ] 4.2.b Define services, networks, volumes, links
- [ ] 4.3 [Build/Troubleshoot] Docker host and bridge networks, connected to external networks (WB 16.2)

## 5.0 Security (15%)

- [ ] 5.1 [Build] Apply OWASP secure coding practices in every solution (WB 21; AC Ch 14)
  - [ ] 5.1.a Input validation
  - [ ] 5.1.b Authentication and password management
  - [ ] 5.1.c Access control
  - [ ] 5.1.d Cryptographic practices (also WB 13)
  - [ ] 5.1.e Error handling and logging
  - [ ] 5.1.f Communication security
- [ ] 5.2 [Build] Create a CSR with OpenSSL, send it to a provided CA, and secure a web app with the certificate (WB 13)
- [ ] 5.3 [Build] Use OAuth2+ to obtain an authentication token (AC Ch 7.8-7.9)
- [ ] 5.4 [Build] Use a secret management system to secure an application (WB 14)
- [ ] 5.5 [Build] Use tokens, headers and secrets to secure a REST API (WB 2, 14)

---

## Dropped from v1.1 (don't study)

NSO service packages (old 2.9), Kubernetes (old 4.3), AppDynamics/ThousandEyes diagnosis (old 1.5), and the 3.1 APIs for AppD, FDM, Intersight, IOS XE, Meraki, NSO and Webex. In the workbook, that means chapters 5, 17, 19, 20 and mock challenges A3, B2, D2.
