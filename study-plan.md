# Study Plan: CCIE Automation v1.2

Decided 2026-12-03: target the **v1.2** lab and sit it in **late May to June 2027**.

| Fact | Value |
| --- | --- |
| First v1.2 test date | March 23, 2027 |
| Target exam window | Late May to June 2027 |
| AUTOCOR passed | 2026-08-07, so all requirements are due by 2029-08-07 (3-year window) |
| Retake wait | 30 calendar days after a fail |
| Next format change | AI module added to the Automation lab, tentatively June 2028 (Cisco says "to be confirmed") |
| Primary resource | ccie-automation.com CCIE workbook (`workbook-tracker.md`), plus its AUTOCOR chapters for v1.2 gaps |

## Pace

The June target needs about **10–12 hours a week, every week, holidays included**. That's roughly twice the old 5 h/week budget.

Remaining work, estimated: ~16 workbook chapters, the v1.2 gap topics, 6 timed mock labs, and a second pass on weak chapters, for about 250–340 hours. Over 25–30 weeks that's 8–14 h/week.

The checkpoints below catch slippage early. **If you're more than two weeks behind a checkpoint, move the exam window to Aug–Oct 2027** rather than compressing the mock-lab phase.

## Phases and checkpoints

| By | Checkpoint | Workbook scope |
| --- | --- | --- |
| 2027-01-03 | Data models done | Finish Ch 2, then Ch 3 YANG, Ch 4 NETCONF, Ch 6 RESTCONF (skip Ch 5 NSO) |
| 2027-01-31 | Device automation done | Ch 7 CLI scraping, Ch 8 Jinja2, Ch 9 Telemetry, Ch 10 pyATS |
| 2027-02-28 | IaC and security done | Ch 11 Ansible, Ch 12 Terraform + NaC, Ch 13 Certificates, Ch 14 Vault |
| 2027-03-21 | First pass complete | Ch 15 Git/CI-CD, Ch 16 Docker, Ch 18 DC APIs, Ch 21 Secure coding, Ch 22 RADKit (skip Ch 17, 19, 20) |
| 2027-04-18 | v1.2 gaps closed | MCP servers (2.4), AI design (1.6), NaC SD-WAN (2.9), FMC/Splunk/SD-WAN/Catalyst Center APIs (3.1), automation diagnosis (1.5), tool comparison (1.1). Rebuild the dev env against the v1.2 workstation package list |
| 2027-05-16 | Mock labs done | Mock labs A–F, timed. Redo weak chapters as Pass 2. Book or confirm the exam date |
| Late May–June | Exam | |

## How a week works

- Work the workbook in order. Watch the video, do the task cold, then check against the solution.
- Log every item in `workbook-tracker.md` the same day: status, date, and one line of notes on anything that tripped you up.
- When all the workbook items behind a blueprint item are done and you can redo them at exam speed, tick it in `blueprint-tracker.md`.
- Take each chapter quiz. A miss means a Pass 2 note.
- Keep notes in `study_notes/ccie-auto-notes.md` (chapter-ordered) and code in `output/<NN>-<chapter-slug>/`.

## Booking

- US lab sites are RTP and San Jose. Richardson has been closed for renovation since Aug 1, 2026. RTP is closest.
- Check seat availability for late May and June now. Book once the 2027-03-21 checkpoint is met.
- Rescheduling isn't allowed within 3 days of the exam, and a US$500 fee applies. Confirm how this works with employee vouchers.

## Watch list

- **v1.2 workstation:** Cisco hasn't published the v1.2 Candidate Workstation image or Python package list (pyproject.toml, uv.lock). They'll show the MCP SDK version and whether Nornir, Scrapli, pynetbox and nac-validate are installed. Watch the [v1.2 Equipment and Software List](https://learningnetwork.cisco.com/s/article/CCIE-Automation-v1-2-Equipment-and-Software-List).
- **Workbook v1.2 chapters:** the course says it targets v1.2, but its outline has no FMC, Splunk, SD-WAN NaC or MCP-server chapters yet. Check for additions monthly.
- **MCP churn:** the MCP spec revision of 2026-07-28 and Python SDK v2 (`FastMCP` renamed `MCPServer`). Learn the concepts now, pin versions later.
- **First-wave risk:** a late-May sitting is about 9 weeks after v1.2 launches, so there will be little candidate feedback by then.

## References

- [v1.2 Exam Topics](https://learningnetwork.cisco.com/s/ccie-automation-v1-2-exam-topics) · [v1.2 Release Notes](https://learningnetwork.cisco.com/s/article/CCIE-Automation-Practical-Exam-Revision-1-2) · [v1.2 Equipment and Software List](https://learningnetwork.cisco.com/s/article/CCIE-Automation-v1-2-Equipment-and-Software-List)
- [CCIE Practical Exam Format](https://learningnetwork.cisco.com/s/article/ccie-practical-exam-format) · [AI DOO module schedule](https://learningnetwork.cisco.com/s/article/CCIE-Practical-Exam-Format-with-AI-Module) · [Exam policies](https://www.cisco.com/site/us/en/learn/training-certifications/exams/policies.html)
- v1.1 vs v1.2 analysis (2026-11-30): [Claude doc](https://claude.ai/artifact/MWB6AXeHuBZiAiCNLiBhKP)
