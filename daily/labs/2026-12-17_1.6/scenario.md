# Scenario: Northgate Stores (fictional)

Sample company, people, addresses and log lines. Nothing here comes from a real network.

## What's already running

| Piece | Detail |
| --- | --- |
| Branches | 180 stores, one router and one or two access switches each (480 devices) |
| WAN | MPLS. Every branch router peers with `hub1` (primary) and `hub2` over BGP |
| Controllers | Catalyst Center (all 480 branch devices), FMC, APIC |
| Logs | Splunk Enterprise. Alerts go from Splunk straight to the pager |
| Source of truth | Network as Code data model in GitLab. A pipeline validates, plans, applies and tests |
| Secrets | Vault. Only the pipeline can read write credentials |
| People | 6 NOC engineers (2 on call), 14 service-desk staff, 5 network engineers |

## Six requests

| # | From | Request |
| --- | --- | --- |
| R1 | NOC lead | "Last week one flap gave us 1,591 syslog lines. Give on-call one paragraph and a likely cause." |
| R2 | Service desk | "Let our staff ask in chat whether a store is down, and since when." |
| R3 | Network lead | "Change the NTP server on all 180 branch routers by Friday." |
| R4 | Campus lead | "When monitoring finds a VLAN missing from a trunk, get it fixed. Don't wake me to work out which VLAN." |
| R5 | Audit | "Prove every night that all 480 devices meet the hardening standard." |
| R6 | Planning | "Carriers email us about 300 maintenance notices a month, all worded differently. Put them in the change calendar." |

## Constraints

| # | Rule |
| --- | --- |
| C1 | Nothing that reads text written outside the team may hold write credentials. |
| C2 | Device configs and logs stay on Northgate servers. That includes any model that reads them. |
| C3 | Network changes go through the GitLab pipeline. No exceptions. |
| C4 | Auditors can rerun any check and must get the same result. |
| C5 | Paging has to work when the AI parts don't. |
| C6 | Keep one year of records: who asked, what ran, what came back. |
