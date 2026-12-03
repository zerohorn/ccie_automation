# History — CCIE Automation Daily Tutor

date | unit ID | title | filename | recall questions | link audit

## 2026-09-28

- Unit: 2.4
- Title: Create a RESTCONF or NETCONF payload from a YANG module; interpret the response
- File: pages/2026-09-28_2.4_restconf-netconf-yang-payloads.html
- Artifact: https://claude.ai/artifact/LAttPmD89ZGcqjm7PDxYD3
- Recall questions (full text):
  1. In a RESTCONF URI, where does the module-qualified name (e.g. Cisco-IOS-XE-native:) appear, and why is repeating it on nested containers wrong?
  2. What's the functional difference between issuing a RESTCONF PATCH versus a NETCONF edit-config against the candidate datastore, in terms of when the change takes effect?
  3. Why does IOSvL2 accepting `restconf` into its configuration not mean RESTCONF actually works there?
  4. A YANG list node appears in a RESTCONF JSON body and in a NETCONF XML body. How does its shape differ between the two encodings?
- Link audit: 5 verified, 0 indexed, 1 removed

## 2026-09-29

- Unit: 1.3
- Title: Use Git in a CI/CD development workflow
- File: pages/2026-09-29_1.3_git-in-cicd-workflow.html
- Artifact: https://claude.ai/artifact/WrF2zhgxzGuqTfywQwcsQy
- Recall questions (full text):
  1. A push to a branch with an open MR creates two pipelines. Give the fix and say what each line does.
  2. Why does a job that prints $CI_COMMIT_BRANCH show an empty value after you add MR rules?
  3. Which GitLab merge method requires a rebase when the source branch is behind, and what does it guarantee?
  4. A merged results pipeline is expected but a plain MR pipeline runs. Name two possible reasons.
  5. (from 2026-09-28) In a RESTCONF URI, where does the module-qualified name appear, and why is repeating it on nested containers wrong?
  6. (from 2026-09-28) Why does IOSvL2 accepting `restconf` into its configuration not mean RESTCONF actually works there?
- Note: no history entries were 3-10 days old, so questions 5-6 were an early review of yesterday's page.
- Version flag: fetched GitLab docs are 19.x; pin is 18.4. Features newer than 18.4 were flagged on the page.
- Link audit: 13 verified, 0 indexed, 0 removed

## 2026-09-30

- Unit: 2.7.a-b
- Title: Ansible loop control and conditionals
- File: pages/2026-09-30_2.7.a-b_ansible-loops-conditionals.html
- Artifact: https://claude.ai/artifact/GpTHVq7bst98nwr2yv9YvF
- Recall questions (full text):
  1. A looped task is registered as `r`. The next task uses `when: r.stdout is search('x')` and fails with an undefined attribute. Why, and what structure fixes it?
  2. In 2.19, what happens to `when: 'inventory_hostname | length > 0'`, and how do you fix it?
  3. The first task in an imported file sets `x`; the import carries `when: x is not defined`. What happens to the remaining tasks, and what changes with `include_tasks`?
  4. Which three `loop_control` settings hide everything but a name from the console, avoid collision in a nested include, and stop the loop on a condition?
  5. (from 2026-09-28) What's the functional difference between a RESTCONF PATCH and a NETCONF edit-config against the candidate datastore, in terms of when the change takes effect?
  6. (from 2026-09-28) A YANG list node appears in a RESTCONF JSON body and in a NETCONF XML body. How does its shape differ?
- Note: no history entries were 3-10 days old, so questions 5-6 were an early review of 2026-09-28 (the two not used on 2026-09-29).
- Version flag: docs "latest" is newer than Core 2.19 (register projections new in 2.21 ignored; cisco.aci docs 2.13.0 vs lab 2.12.0; netcommon docs 8.6.2 vs lab 8.4.0). 2.19 strict-boolean conditionals covered from the porting guide.
- Unverified claims flagged on page: item.item nesting; restconf_get path prefix on Cat8000V; `ansible-doc -t keyword loop_control`; loop on import_role; subelements skip_missing; empty `current` for missing tenant.
- Link audit: 11 verified, 0 indexed, 2 removed (developer.cisco.com nexus-as-code ACI-with-Ansible page redirected/mismatched; Ansible ACI scenario guide final URL unconfirmed)

## 2026-10-01

- Unit: 3.4.dial-in
- Title: Model-driven telemetry, dial-in: gNMI and NETCONF
- File: pages/2026-10-01_3.4.dial-in_gnmi-netconf-dial-in-telemetry.html
- Artifact: https://claude.ai/artifact/V3Eb9dU2a6rn2jWnZ7whwk
- Recall questions (full text):
  1. Why does a NETCONF dial-in subscription disappear after a switchover, and where would you see (or not see) it in the router config?
  2. You send an on-change subscription with dampening-period 60 and an XPath at a container holding many rows. Name two reasons it fails or misbehaves on IOS XE 17.5.
  3. In gNMI, which stream sub-mode rejects a sample interval, and what does it do per leaf?
  4. Give the default insecure and secure gnxi ports and the command that shows server state.
  5. (from 2026-09-28) In a RESTCONF URI, where does the module-qualified name appear, and why is repeating it on nested containers wrong?
  6. (from 2026-09-28) A YANG list node appears in a RESTCONF JSON body and in a NETCONF XML body. How does its shape differ between the two encodings?
- Note: only the 2026-09-28 entry was 3-10 days old; questions 5-6 re-ask its Q1 and Q4.
- Version flag: Cisco guides are 17.5 (exam); lab runs 17.16, so gnxi ports/defaults and CDP on-change on Cat8000V are unverified. Cisco doc 217427 was tested on 17.3.3.
- Unverified claims flagged on page: gnmic/ncclient/pyang model files on workstation; platform-software YANG status command; 17.16 behavior; drill namespace prefixes.
- Link audit: 8 verified, 0 indexed, 0 removed

## 2026-10-02 (Friday weekly review 1)

- Unit: weekly-review-1 (units 1-4: 2.4, 1.3, 2.7.a-b, 3.4.dial-in)
- Title: Weekly review 1
- File: pages/2026-10-02_weekly-review-1_weekly-review-wk1.html
- Artifact: https://claude.ai/artifact/NtbkGXB2zVp68hsEqtS872
- Recall questions (full text, 12 total, 3 per topic):
  1. (2.4) In a RESTCONF URI, where does the module-qualified name appear, and why is repeating it on nested containers wrong?
  2. (2.4) RESTCONF PATCH vs NETCONF edit-config against the candidate: when does the change take effect?
  3. (2.4) A YANG list in RESTCONF JSON vs NETCONF XML: how does its shape differ?
  4. (1.3) A push to a branch with an open MR creates two pipelines. What is the fix?
  5. (1.3) After adding MR rules, a job printing $CI_COMMIT_BRANCH shows blank. Why?
  6. (1.3) Which merge method forces a rebase when the source is behind, and what does it guarantee?
  7. (2.7) A looped task is registered as r. A later `when: r.stdout is search('x')` fails. Why?
  8. (2.7) Import with when vs include with when: what changes?
  9. (2.7) Which three loop_control settings hide all but a name, avoid collision in a nested include, stop on a condition?
  10. (3.4) Why does a NETCONF dial-in subscription disappear after a switchover, and where would you see it?
  11. (3.4) Default insecure and secure gNMI ports on the 17.5 guide, and the state command?
  12. (3.4) Periodic vs on-change in one line each?
- Integration drill: Ansible loop of RESTCONF PATCH on Cat8000V + read-back assert + CI MR-only --check job + NETCONF subscription.
- Version flag: Cisco pages 17.5 (lab 17.16); Ansible/GitLab docs newer than pins.
- Unverified claims flagged on page: restconf_config/get param names; PATCH list response; break_when referencing own register; --check support in restconf_config; NETCONF client availability; workflow:rules text (verified 9/29 only); 17.16 on-change and gNMI port defaults.
- Link audit: 9 verified, 0 indexed, 0 removed

## 2026-10-05

- Unit: 2.3
- Title: Consume and use a new API given documentation: REST and GraphQL
- File: pages/2026-10-05_2.3_rest-graphql-consumption.html
- Artifact: https://claude.ai/artifact/GF525LTdU2Qt3bduhwuwRD
- Recall questions (full text):
  1. Name the three things a Catalyst Center client must do between getting credentials and confirming a configuration change.
  2. An APIC class query returns 5 objects but you expect more. Which two things do you check?
  3. A GraphQL call returns HTTP 200 and data.field is null. Where do you look and why can the status be 200?
  4. What are the three keys in a GraphQL POST body, and which one is required?
  5. (from 2026-09-30) A looped task is registered as r. The next task uses `when: r.stdout is search('x')` and fails with an undefined attribute. Why, and what structure fixes it?
  6. (from 2026-10-01) In gNMI, which stream sub-mode rejects a sample interval, and what does it do per leaf?
- Note: history 3-10 days old = 09-28 to 10-02; Qs 5-6 drawn from 09-30 and 10-01 entries.
- Version flag: APIC guide is 4.2(x)+ (lab release unknown); Catalyst Center docs 3.1.6; GraphQL docs current; aci_rest docs show no collection version (lab 2.12.0).
- Unverified claims flagged on page: Catalyst Center token JSON key "Token"; APIC page index base and totalCount under paging; requests cookie handling; Meraki response is a plain array; RFC 9110 method-idempotency detail beyond 9.2/15; APIC limits vs lab release; GraphQL service in lab; requests/jq on workstation; gNMI ON_CHANGE recall answer.
- Link audit: 10 verified, 0 indexed, 0 removed

## 2026-10-06

- Unit: 3.4.dial-out
- Title: Model-driven telemetry, dial-out: gRPC
- File: pages/2026-10-06_3.4.dial-out_grpc-dial-out-telemetry.html
- Artifact: https://claude.ai/artifact/UAjDjdFpT3xMMSYmtCbXso
- Recall questions (full text):
  1. You change the receiver port on a live IOS XE subscription and the collector never sees the new port. Why, and what is the minimum correct sequence?
  2. A colleague writes `update-policy periodic 30` meaning thirty seconds. What actually happens?
  3. State two reasons dial-out suits a collector behind a firewall better than dial-in, and one thing the device needs in order to reach it.
  4. Subscription shows Valid. List the next three checks before you call it working.
  5. (from 2026-10-01) Why does a NETCONF dial-in subscription disappear after a switchover, and where would you see (or not see) it in the router config?
  6. (from 2026-09-28) Why does IOSvL2 accepting `restconf` into its configuration not mean RESTCONF actually works there?
- Note: history 3-10 days old = 09-26 to 10-03; Qs 5-6 drawn from 10-01 and 09-28 entries.
- Version flag: IOS XE guides are 17.5 (lab 17.16); Cisco doc 217427 tested on 17.3.3; Nexus doc 226393 covers NX-OS 10.6(4) vs pin 9.3(8); NX-OS 9.3(x) chapter title taken from the guide TOC.
- Unverified claims flagged on page: Cisco dial-out proto names; grpc-tls vs grpc_tls spelling and mTLS requirement; receiver-view command and state wording on 17.16; NX-OS sample-interval units and 0=event on 9.3(8); bare TCP listener behavior; mdt-cfg YANG file location; collector/DB/dashboard names in figure are lab convention.
- Link audit: 7 verified, 0 indexed, 0 removed

## 2026-10-07

- Unit: 2.5
- Title: NETCONF XPath filters
- File: pages/2026-10-07_2.5_netconf-xpath-filters.html
- Artifact: https://claude.ai/artifact/XiwPSsdsJb9N1VSsX4JsoK
- Recall questions (full text):
  1. An XPath filter returns success and empty data. List the two most likely causes and how you tell them apart.
  2. Name two places in the guides where XPath is stated unsupported or restricted, and the restriction.
  3. Which filter node role in a subtree filter corresponds to an XPath key predicate?
  4. Where does the xpath capability show up and what do you do if it is absent?
  5. (from 2026-09-28) Why does IOSvL2 accepting `restconf` into its configuration not mean RESTCONF works there?
  6. (from 2026-09-30) The first task in an imported file sets `x`; the import carries `when: x is not defined`. What happens to the remaining tasks, and what changes with `include_tasks`?
- Note: history 3-10 days old = 09-27 to 10-04; Qs 5-6 drawn from 09-28 and 09-30 entries.
- Version flag: IOS XE guides 17.5 (lab 17.16); NX-OS guide 9.3(x); Cisco article 217427 tested on 17.3.3; netcommon docs 8.6.2 vs lab 8.4.0.
- Unverified claims flagged on page: Cat8000V xpath:1.0 capability on 17.16; prefix declaration on filter element for plain get (RFC 6241 s8.9.1 unreadable via fetch tool, page text truncated before s8.9); Cisco-IOS-XE-native namespace/path/key; wildcards/unions/comparisons in plain get on IOS XE; ssh -s netconf hello; pyang/YANG files on workstation; show telemetry ietf subscription all wording on 17.16; netconf_get namespace passing.
- Link audit: 7 verified, 0 indexed, 0 removed

## 2026-10-08

- Unit: 1.4
- Title: Troubleshoot CI/CD pipeline issues
- File: pages/2026-10-08_1.4_troubleshoot-cicd-pipelines.html
- Artifact: https://claude.ai/artifact/QFPhE2mAf9bUocs2vKw9fV
- Recall questions (full text):
  1. A push to an MR branch creates two pipelines. Name the cause in one line and two ways to fix it.
  2. You fixed the YAML but rerunning the failed job still fails the old way. Why?
  3. A job needs docker builds. The log says it cannot connect to tcp://docker:2375. What changed in Docker-in-Docker, and what second error appears if the dind image is too old for the host?
  4. A script line `- echo "Status: ok"` breaks the whole file, and a different line using `&&` lets a failing job continue. Explain each and the fix.
  5. (from 2026-10-01) Why does a NETCONF dial-in subscription disappear after a switchover, and where would you see (or not see) it in the router config?
  6. (from 2026-10-05) A GraphQL call returns HTTP 200 and data.field is null. Where do you look and why can the status be 200?
- Note: history 3-10 days old = 09-28 to 10-05; Qs 5-6 drawn from 10-01 and 10-05 entries.
- Version flag: GitLab and Runner docs fetched are 19.x (pin 18.4); ansible-core matrix from latest docs (pin 2.19). No Cisco-owned links (topic is GitLab-centric).
- Unverified claims flagged on page: workflow:rules duplicate-guard snippet (not re-fetched today); Docker/container runtime and ansible-doc/--syntax-check on Candidate Workstation; message text on 18.4; recall answers 5-6 restated from earlier pages; --check with restconf modules; Domain 1 exam weight.
- Link audit: 13 verified, 0 indexed, 0 removed

## 2026-10-09 (Friday weekly review 2)

- Unit: weekly-review-2 (units 5-8: 2.3, 3.4.dial-out, 2.5, 1.4)
- Title: Weekly Review 2
- File: pages/2026-10-09_weekly-review-2_weekly-review-wk2.html
- Artifact: https://claude.ai/artifact/KZZcF9BHPLGv7x1N6A3ZLy
- Recall questions (full text, 12 total, 3 per topic):
  1. (2.3) Catalyst Center: what happens between getting a token and confirming a config change?
  2. (2.3) An APIC class query returns fewer objects than expected. What two parameters do you check?
  3. (2.3) GraphQL returns HTTP 200 and data.field is null. Where do you look?
  4. (3.4) You change the receiver port on a live subscription and the collector never sees it. Why, and what is the fix?
  5. (3.4) What does `update-policy periodic 30` do?
  6. (3.4) The subscription says Valid. Name the next three checks.
  7. (2.5) An XPath filter returns success and empty data. Two likely causes?
  8. (2.5) Where is XPath restricted in the guides?
  9. (2.5) Which Ansible module takes an XPath filter, and what must the device support?
  10. (1.4) A push to an MR branch creates two pipelines. Cause and fix?
  11. (1.4) Job can't reach tcp://docker:2375. What changed and what's the second error?
  12. (1.4) You fixed the YAML but retrying the failed job fails the same way. Why?
- Integration drill: Cat8000V dial-out subscription + netconf_get XPath read-back assert on receiver state + workflow:rules so one pipeline per push.
- Note: Friday variant has no cross-week history questions; 3 per Mon-Thu topic.
- Version flag: Cisco pages 17.5 (lab 17.16); GitLab docs 19.x (pin 18.4); netcommon docs 8.6.2 vs lab 8.4.0.
- Unverified claims flagged on page: default APIC page size outside log classes; 17.16 behavior for period 30 and receiver state strings; $CI_OPEN_MERGE_REQUESTS rule (not on fetched MR page); retry-uses-old-config behavior (Q12); NX-OS XPath statement (from 10-07); netconf_get namespace handling; pyang/model files on workstation; mdt-oper XPath for drill.
- Link audit: 10 verified, 0 indexed, 0 removed

## 2026-10-12

- Unit: 2.7.c
- Title: Ansible role: variables and templating
- File: pages/2026-10-12_2.7.c_ansible-variables-templating.html
- Artifact: https://claude.ai/artifact/DvuQGycmpX7vaZfkU8eqor
- Recall questions (full text):
  1. A role has `port: 80` in defaults/, `port: 8080` in vars/, and group_vars sets 9090. Which value does the task see, and what happens with `-e port=443`, including the type?
  2. A task ran `set_fact: mode=a`, then a later include_role passes `mode: b` as a param. Which wins, and why?
  3. A template task output has a blank line after every for-body and a leading space before interface lines. Name the module defaults involved and two fixes.
  4. On core 2.19, `when: interfaces` (a list) fails. Give the message and two fixes.
  5. (from 2026-10-06) You change the receiver port on a live IOS XE subscription and the collector never sees the new port. Why, and what is the minimum correct sequence?
  6. (from 2026-10-07) An XPath filter returns success and empty data. List the two most likely causes and how you tell them apart.
- Note: history 3-10 days old = 10-02 to 10-09; Qs 5-6 drawn from 10-06 and 10-07 entries. Answers 5-6 restated from earlier pages.
- Version flag: docs are "latest" (newer than core 2.19); netcommon pages 8.7.1 vs lab 8.4.0; cisco.aci pages 2.13.0 vs lab 2.12.0; register projections (2.21) and play-level validate_argspec (2.20) newer than pin and not used as exam content. No Cisco-owned topic; Cisco-collection link = cisco.aci.aci_tenant. Words ~2860 incl. tables/recall (over the 2600 target).
- Unverified claims flagged on page: Domain 2 weight; argument_specs entry-point key `main`; ansible-doc -t role/keyword/filter output; cli_config without cisco.ios (needs platform cliconf); template-unsuitable-for-network-devices inference; Jinja whitespace control syntax; ACI_HOST env fallback + sandbox APIC release + drill output; debug-task variants; recall answers 5-6.
- Link audit: 14 verified, 0 indexed, 0 removed

## 2026-10-13

- Unit: 3.5.a-b
- Title: YANG telemetry subscriptions: cadence vs on-change (identify model elements/cadence; on-change vs event-driven)
- File: pages/2026-10-13_3.5.a-b_yang-push-cadence-onchange.html
- Artifact: https://claude.ai/artifact/4APZa28W1BVybc3xC9WeKE
- Recall questions (full text):
  1. A subscription uses `update-policy periodic 30`. What interval do you get, and what is the minimum allowed on IOS XE 17.5?
  2. Name three limits of IOS XE on-change subscriptions.
  3. How do you learn which IOS XE models support on-change, and why can't you read it from the YANG?
  4. In gNMI, what do TARGET_DEFINED, SAMPLE with suppress_redundant, and heartbeat_interval each do?
  5. (from 2026-10-06) A subscription shows Valid. List the next three checks before calling it working.
  6. (from 2026-10-08) A job can't reach tcp://docker:2375. What changed and what's the second error with an old dind image?
- Note: history 3-10 days old = 10-03 to 10-10; Qs 5-6 drawn from 10-06 and 10-08 entries. Answers 5-6 restated from earlier pages (10-06 answer not stored verbatim, reconstructed).
- Version flag: IOS XE guides 17.5 (lab 17.16); Cisco article 217427 tested on 17.3.3; NX-OS guide 9.3(x) (pin 9.3(8)). Words ~1870 (under target).
- Unverified claims flagged on page: on-change CLI keyword form/behavior on Cat8000V 17.16; no-sync-on-start leaf direction in mdt-cfg; interfaces-oper module/prefix/path in drill; receiver show wording on 17.16; IOS XE gNMI ON_CHANGE support on 17.5 (guide silent); pyang/model files on workstation; NX-OS 5 s minimum and ms unit on 9.3(8); recall answers 5-6. Last ~8-20K chars of RFC 8639/8641, gNMI spec, NX-OS chapter not read.
- Link audit: 7 verified, 0 indexed, 0 removed

## 2026-10-14

- Unit: 1.5
- Title: Diagnose application performance issues (AppDynamics / ThousandEyes)
- File: pages/2026-10-14_1.5_diagnose-app-performance-appd-te.html
- Artifact: https://claude.ai/artifact/25F8rU7VsbY1k4SNwRvxXR
- Recall questions (full text):
  1. A BT is slow but Step 1 finds no slow snapshots. Where next?
  2. In an HTTP server test, which metric is time to first byte, what is wait time, and what does availability 0% mean?
  3. Path Viz shows a red ring mid-path versus on the destination node. What does each mean?
  4. A new deployment's flow map is green but users complain. Give two reasons.
  5. (from 2026-10-06) Give two reasons dial-out telemetry suits a collector behind a firewall, and one thing the device needs.
  6. (from 2026-10-07) Where does the xpath capability show up and what do you do if it is absent?
- Note: history 3-10 days old = 10-04 to 10-11; Qs 5-6 drawn from 10-06 and 10-07 entries. Answers 5-6 reconstructed from earlier pages. Words ~2290 prose.
- Version flag: AppDynamics SaaS docs 25.6.0 to 26.8.0 (no exam pin); ThousandEyes docs undated. Cisco-owned products but no cisco.com links (AppD docs on help.splunk.com, TE on docs.thousandeyes.com). Neither product in the CML lab.
- Unverified claims flagged on page: Domain 1 weight; whether exam gives live AppD/TE or only screenshots; slow/very slow/stall definitions and defaults (thresholds page intro only); slow-response steps 2-5 (fetch failed twice, titles only); BT definition wording; Path Viz and Metrics page final URLs as reported by fetch tool; drill numbers invented; config blocks illustrative; ThousandEyes API not checked.
- Link audit: 13 verified, 0 indexed, 0 removed

## 2026-10-15

- Unit: 2.6
- Title: Configure devices via NETCONF/RESTCONF using YANG analysis tools, driven by a source of truth
- File: pages/2026-10-15_2.6_config-from-source-of-truth.html
- Artifact: https://claude.ai/artifact/QabmGy9kMyvMDk63qLzynE
- Recall questions (full text):
  1. Your payload passes pyang but the device returns 400. Name two mismatches between the URI and the body of a RESTCONF PUT on a list entry.
  2. Why does `restconf_config` with its defaults fail on the second run of a create, and what two settings make the run repeatable?
  3. On a device with candidate enabled, `netconf_config` returns ok but `show run` is unchanged. List two causes.
  4. Give the confirmed-commit default timer on IOS XE 17.5 and say whether RESTCONF supports it.
  5. (from 2026-10-07) An XPath filter returns success and empty data. List the two most likely causes and how you tell them apart.
  6. (from 2026-10-12) On ansible-core 2.19, `when: interfaces` with a list fails. What is the fix?
- Note: history 3-10 days old = 10-05 to 10-12; Qs 5-6 drawn from 10-07 and 10-12 entries. Answers 5-6 reconstructed from earlier pages. Words ~2390 prose.
- Version flag: IOS XE guides 17.5 (lab 17.16); netcommon docs 8.7.1 (httpapi plugin page 8.6.2) vs lab 8.4.0; YANG Suite docs page is older (Python 3.6-3.8) vs GitHub README 3.9+; restconf_config example tested on IOS XE 16.12.
- Unverified claims flagged on page: Domain 2 weight; pyang flags/presence on workstation; httpapi path prefix (/data vs /restconf/data); ansible_httpapi_use_ssl/validate_certs names; check-mode of netconf_config/restconf_config; ietf-interfaces/ietf-ip/softwareLoopback on Cat8000V 17.16; restconf_get response key; get-schema client; YANG Patch on lab device (RESTCONF guide lists it both as restriction and as 17.1.1 feature); ansible-doc -t httpapi output; recall answers 5-6; RFC 6241 edit-config details not fetched. RFC 8040 and 7950 fetched but tail ~5K chars unread; not linked.
- Link audit: 8 verified, 0 indexed, 0 removed

## 2026-10-16 (Friday weekly review 3)

- Unit: weekly-review-3 (units 9-12: 2.7.c, 3.5.a-b, 1.5, 2.6)
- Title: Weekly Review 3
- File: pages/2026-10-16_weekly-review-3_weekly-review-wk3.html
- Artifact: https://claude.ai/artifact/LKfa1D65DG8ar1zrGxQW2d
- Recall questions (full text, 12 total, 3 per topic):
  1. (2.7.c) Role has port 80 in defaults/, 8080 in vars/, group_vars 9090. What does the task see, and what does -e port=443 do?
  2. (2.7.c) set_fact mode=a ran earlier; a later include_role passes mode: b. Which wins?
  3. (2.7.c) Template renders a blank line after each for-body and a leading space. Which module defaults, two fixes?
  4. (3.5.a-b) update-policy periodic 30: what interval, and what is the 17.5 minimum?
  5. (3.5.a-b) Name three limits of IOS XE on-change subscriptions.
  6. (3.5.a-b) In gNMI, what do TARGET_DEFINED, SAMPLE+suppress_redundant, heartbeat_interval each do?
  7. (1.5) A BT is slow but step 1 finds no slow snapshots. Where next?
  8. (1.5) ThousandEyes HTTP server test: what does wait time measure, what does 0% availability mean?
  9. (1.5) Path Viz red ring mid-path vs on the destination?
  10. (2.6) Payload passes pyang but device returns 400. Two URI vs body mismatches on a RESTCONF PUT to a list entry?
  11. (2.6) Why does restconf_config with defaults fail on the second run of a create; what makes it repeatable?
  12. (2.6) netconf_config returns ok but show run unchanged: two causes; confirmed-commit default and RESTCONF support?
- Integration drill: Ansible role mdt_sub (defaults/group_vars override, template, 2.19-safe when guard) pushing a configured periodic telemetry subscription via netconf_config on Cat8000V, verify Valid, rerun changed=0, receiver port change = delete and recreate.
- Note: Friday variant, no cross-week questions. Page words ~1980 incl. tables/recall.
- Version flag: Cisco pages 17.5 (lab 17.16); Ansible docs "latest" (newer than core 2.19; netcommon lab 8.4.0).
- Unverified claims flagged on page: -e key=value type; Jinja whitespace-control syntax; period 30 reject vs clamp on 17.16; IOS XE gNMI ON_CHANGE on 17.5; AppD slow-response step order (step 1 fetch failed today); Path Viz ring meanings (from 10-14, not re-fetched); TTFB mapping; RFC 8040 PUT rule (not read); restconf_config repeat error code; drill mdt-cfg element names/namespace, changed=0, receiver delete/recreate order. Unread: last ~8K of MDT chapter, last ~9.6K of RFC 8641.
- Link audit: 8 verified, 0 indexed, 1 removed (AppDynamics step 1, fetch error)

## 2026-10-19

- Unit: 3.5.c-d
- Title: Optimize telemetry frequency and build the dial-out subscription (3.5.c Optimize frequency, 3.5.d Dial-out subscription)
- File: pages/2026-10-19_3.5.c-d_optimize-frequency-dial-out-config.html
- Artifact: https://claude.ai/artifact/Xrqkqr8ge5MgnZ1rDHqRPk
- Recall questions (full text):
  1. The guide's example says `update-policy periodic 6000`. What is the interval, and what is the smallest legal value?
  2. Two receivers are configured on one subscription. The first is unreachable. What does the second one receive?
  3. Name three ways to lower telemetry load while keeping the signal, with one IOS XE restriction attached to each.
  4. An N9Kv has `sample-interval 10000`. How often does it send, and what does `0` mean?
  5. (from 2026-10-12) On ansible-core 2.19, `when: interfaces` with a list fails. What is the fix?
  6. (from 2026-10-15) Give the confirmed-commit default timer on IOS XE 17.5 and say whether RESTCONF supports it.
- Note: history 3-10 days old = 10-09 to 10-16; Qs 5-6 drawn from 10-12 and 10-15 entries. Answers 5-6 restated from earlier pages. Prose ~2290 words (excl. code/SVG).
- Version flag: IOS XE guide 17.5 (lab 17.16); Cisco article 217427 tested on 17.3.3 and states it does not cover CLI dial-out; NX-OS 9.3(x); netcommon docs 8.7.1 vs lab 8.4.0. Fetch-tool summary mislabeled period 6000 as ms in one pass; guide text confirms centiseconds (6000 = 60 s).
- Unverified claims flagged on page: Domain 3 weight; Cat8000V 17.16 period handling below 100, on-change support, receiver and connection output strings, `show telemetry internal connection` availability; mdt-cfg NETCONF/RESTCONF nesting and namespace; no-synch-on-start vs no-sync-on-start spelling; grpc_tls vs hyphen spelling; NETCONF delete example vs "cannot delete by RPC"; editing period on live subscription; "no receiver" CLI form; IOS XE anchor-time; Telegraf plugin name/port; pyang/YANG files on workstation; recall answers 5-6. Unread tails: RFC 8641 ~9.6K, RFC 8639 ~15K, gNMI spec ~10K, NX-OS chapter ~19.5K.
- Link audit: 7 verified, 0 indexed, 0 removed

## 2026-10-20

- Unit: 4.3.a
- Title: Kubernetes core objects: Deployments, Services, Ingress, Secrets, Volumes, Namespaces (page <title> "Kubernetes Core Objects")
- File: pages/2026-10-20_4.3.a_kubernetes-core-objects.html
- Artifact: https://claude.ai/artifact/7QNQcz2LCNxWZntfNKBV4f
- Recall questions (full text):
  1. You edit a Deployment's selector to add a label and apply it. What happens, and what are two ways forward?
  2. A Service's targetPort is a number that does not match the container's listening port. What do you see, and how do you confirm the Service still has endpoints?
  3. Name three differences between mounting a Secret as env vars versus as a volume.
  4. PVC is Pending and the Pod will not start. Give two causes and the reclaim-policy default for dynamic volumes.
  5. (from 2026-10-13) `update-policy periodic 30`: what interval do you get, and what is the minimum on IOS XE 17.5? (answer: centiseconds, 0.3 s, below the 100 minimum)
  6. (from 2026-10-12) On ansible-core 2.19, `when: interfaces` with a list fails. What is the fix? (answer: explicit boolean, e.g. `interfaces | length > 0`)
- Note: history 3-10 days old = 10-10 to 10-17; Qs 5-6 drawn from 10-13 and 10-12 entries. Answers 5-6 reconstructed from earlier pages. Prose ~2700 words incl. tables/drill/recall (over target).
- Version flag: pins Kubernetes/kubectl 1.33; kubernetes.io rendered pages returned only sidebar text via WebFetch (text window filled by nav), so bodies were read from kubernetes/website GitHub main-branch markdown (newer than 1.33; site selector lists v1.33-v1.37). Titles/descriptions/last-modified from the rendered pages. No Cisco-owned links (upstream Kubernetes topic).
- Unverified claims flagged on page: Domain 4 weight; kubectl and cluster on Candidate Workstation (tracker says Kubernetes not built); env-var Secrets not refreshing; Ingress TLS Secret same-namespace; kubectl get ingressclass / endpointslices flags / --show-labels / describe event wording; create deployment --replicas --dry-run combination; create secret tls; explain dotted paths and --recursive; client dry-run without API server; LoadBalancer on bare VM; rolling-update intermediate counts; recall answers 5-6.
- Link audit: 9 verified, 0 indexed, 0 removed

## 2026-10-21

- Unit: 2.7.d
- Title: Ansible connection plugins: network_cli, httpapi, netconf (page <title> "Ansible Connection Plugins")
- File: pages/2026-10-21_2.7.d_ansible-connection-plugins.html
- Artifact: https://claude.ai/artifact/Eadzk2fjkXprwecT3xbTsr
- Recall questions (full text):
  1. A httpapi task against Cat8000V fails with a connection or certificate error. Name the two connection vars you check first and their defaults.
  2. Which three settings does a network_cli task need to run a config command on an IOS device whose login lands in user mode, and what is the plugin's default become_method?
  3. Name the default port and the controller-side library for the netconf connection, and what happens if network_os is unset.
  4. A command works from the CLI in 45 s but the task fails at 30 s. Give the message and two places to raise the limit.
  5. (from 2026-10-13) `update-policy periodic 30`: what interval do you get, and what is the minimum on IOS XE 17.5? (answer: centiseconds, 0.3 s; minimum 100)
  6. (from 2026-10-15) Why does `restconf_config` with defaults fail on the second run of a create, and what makes it repeatable? (answer: method default post; use put/patch)
- Note: history 3-10 days old = 10-11 to 10-18; Qs 5-6 drawn from 10-13 and 10-15 entries. Answers 5-6 restated from earlier pages. Page ~1650 words incl. nav/tables/recall (under the 1800 target).
- Version flag: netcommon connection pages 8.7.1, restconf httpapi and netconf_get 8.6.2 vs lab 8.4.0; cisco.aci httpapi page 2.13.0 vs lab 2.12.0; Cisco guides 17.5 (lab 17.16). Ansible docs "latest".
- Unverified claims flagged on page: Domain 2 weight; network_os value for restconf (ansible.netcommon.restconf); cisco.aci.aci as network_os for APIC; any IOS cliconf without cisco.ios; netconf network_os need on Cat8000V; IOSv legacy KEX under Ansible; ansible-config dump --only-changed; ansible-doc output format; drill modules on 17.16; second repeatability setting in recall 6.
- Tracker note: Cat8000V mapped to 2.7.d in tracker but only cisco.aci installed (known gap, tracker 2026-09-24). Tracker still shows no [x] items.
- Link audit: 8 verified, 0 indexed, 0 removed

## 2026-10-22

- Unit: 3.5.e
- Title: Secure telemetry streams (TLS / mTLS) (page <title> "Secure Telemetry Streams")
- File: pages/2026-10-22_3.5.e_secure-telemetry-tls-mtls.html
- Artifact: https://claude.ai/artifact/VD52fjdvpRkBZez7HaoGcR
- Recall questions (full text):
  1. Dial-in vs dial-out: which end is the TLS server in each, and where does the certificate that proves the server's identity live?
  2. What does `gnxi secure-client-auth` add, and what are the secure and insecure default ports?
  3. Your openssl-signed device key won't import into IOS XE. What is the likely cause and fix?
  4. A collector is reached by IP 10.1.1.3 but its cert only has a DNS name. What fails, and which openssl option reproduces the check?
  5. (from 2026-10-19) Two receivers are configured on one subscription and the first is unreachable. What does the second receive? (answer: per 17.5 guide only the first valid receiver is used, so the second can receive data; reconstructed)
  6. (from 2026-10-13) How do you learn which IOS XE models support on-change, and why can't you read it from the YANG? (answer: show platform software ndbman ... models; platform property; reconstructed)
- Note: history 3-10 days old = 10-12 to 10-19; Qs 5-6 drawn from 10-19 and 10-13 entries. Page ~2470 words incl. code/nav/tables.
- Version flag: IOS XE guides 17.5 (lab 17.16); NX-OS 9.3(x); YANG Suite secure-channel page states no IOS XE version and covers server-auth TLS only; OpenSSL docs 3.0/3.1; gNMI spec current. Cisco 17.5 MDT chapter lists TLS auth both as a gRPC restriction and as a 17.1.1 feature.
- Unverified claims flagged on page: IOS XE dial-out profile-to-trustpoint mapping; dial-out client-cert (mTLS) support; grpc-tls vs grpc_tls spelling on 17.16; Cat8000V 17.16 gnxi behavior and error text; show telemetry ietf subscription <id> receiver TLS fields; NX-OS gNMI TLS; gnmic TLS flags; SAN grep command; recall answers 5-6. Unread tails: MDT chapter last 8K read as feature table only; gNMI spec ~10K; RFC 8446 ~13K.
- Tracker note: no [x] items; 3.5.e has no notes; TIG dial-out on Cat8000V not yet done.
- Link audit: 10 verified, 0 indexed, 0 removed
