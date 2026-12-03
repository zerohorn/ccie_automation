# Overview
This is my working repository for all CCIE Automation preparation.

## CCIE Automation (v1.2) Practical Exam
350-901L CCIEAUTO · 8 hours (Design 3 h + Deploy, Operate and Optimize 5 h)

**Target:** v1.2, late May to June 2027 (v1.2 starts March 23, 2027). Plan and checkpoints: [`study-plan.md`](study-plan.md).

### [Practical Exam Topics v1.2](https://learningnetwork.cisco.com/s/ccie-automation-v1-2-exam-topics) ([PDF](reference/CCIE_Automation_v1.2_Exam_Topics.pdf))

### [Release Notes for v1.2](https://learningnetwork.cisco.com/s/article/CCIE-Automation-Practical-Exam-Revision-1-2)

### [Equipment and Software List v1.2](https://learningnetwork.cisco.com/s/article/CCIE-Automation-v1-2-Equipment-and-Software-List)
The v1.2 workstation image and Python package list aren't published yet. Until they are, keep using the v1.1 CWS (same toolchain versions).
* CWA Username: expert
* CWA Password: 1234QWer!

### [CCIE Automation Training Course](https://learn.ccie-automation.com/ccie) (primary study resource)

### [Devnet Sandboxes](https://developer.cisco.com/site/sandbox/)

## Where things are

| File / folder | What it's for |
| --- | --- |
| [`workbook-tracker.md`](workbook-tracker.md) | **Main progress tracker**, one row per ccie-automation.com workbook item, plus mock labs and v1.2 gaps |
| [`blueprint-tracker.md`](blueprint-tracker.md) | v1.2 blueprint coverage and proficiency view, mapped to workbook chapters |
| [`study-plan.md`](study-plan.md) | Target window, weekly pace, checkpoints, booking, watch list |
| [`lab-environment.md`](lab-environment.md) | HORNLAB01 build vs. v1.2 equipment list, gotchas, device mapping |
| `study_notes/` | Chapter-ordered workbook notes |
| `output/` | Code written while working the workbook |
| `lab_infra/` | Docker Compose stacks: Vault, TIG telemetry, GitLab |
| `cml_labs/`, `lab_scripts/`, `bruno/` | CML topologies, lab control scripts, Bruno collections |
| `workbooks/` | Self-made HTML workbooks (2.7 Ansible, 2.8 Terraform). The numbering is the same in v1.2 |
| `daily/` | v1.2 scheduled task output: Tue/Thu gap labs, Fri recall quizzes, an editable gap queue (see `daily/README.md`) |
| `reference/` | v1.2 official documents |
| `archive/v1.1/` | v1.1 blueprint tracker, exam topics, equipment list, release notes, the v1.1 daily pages (`docs/`) and the v1.1 tutor's state (`daily-notes/`) |

###  Blogs/Websites/Misc Resources
* https://mateuszfrak.com/tags/devnetexpert/
* https://docs.devnetexperttraining.com/index.html
* https://doc-search.devnetexperttraining.com
* https://gitlab.com/lintvedt/ccie-automation
* https://devnet-academy.com/blog/devnet-expert-blueprint/
* https://devnet-academy.com/blog/
* https://devnet-academy.com/blog/build-a-free-lab-for-the-devnet-expert-exam/
* https://github.com/lucagubler/DevNet-VAULT
* https://github.com/lucagubler/DevNet-TIG
* https://netascode.cisco.com (Network as Code, v1.2 topic 2.9)
* https://modelcontextprotocol.io (MCP, v1.2 topic 2.4)
