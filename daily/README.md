# Daily tutor (v1.2): gap labs + recall

Output of the "CCIE v1.2 Gap Labs + Recall" scheduled task. It runs Tuesday, Thursday and Friday mornings.

| Day | Output | Purpose |
| --- | --- | --- |
| Tue, Thu | **Gap lab**: a 45–75 min hands-on lab in workbook format | v1.2 topics the ccie-automation.com workbook doesn't cover: MCP, AI design, FMC/Splunk/SD-WAN/Catalyst Center APIs, NaC SD-WAN, nac-validate, automation diagnosis, tool comparison |
| Fri | **Recall quiz**: about 10 min | Retrieval practice on workbook items marked `done` in `workbook-tracker.md`, plus a pace check against `study-plan.md` |

## Layout

- `state/gap-queue.md`: the gap units in order. **You can edit it**: reorder lines, prefix one with `!` to run it next, add `weak:` to a done unit to repeat it, or mark a unit `covered by workbook` if the course adds a chapter for it.
- `state/history.md`: one entry per run (artifact URL, questions asked, link audit).
- `state/link-library.md`: verified-link registry, seeded from the v1.1 tutor's library in `archive/v1.1/daily-notes/`.
- `pages/`: every published page.
- `labs/<date>_<unit>/`: starter files for each gap lab (seeded code, data models, broken scripts). `git pull` on the Candidate Workstation to get them. Solutions are only in the page's collapsed blocks.

The task only writes under `daily/`. It reads `workbook-tracker.md`, `blueprint-tracker.md` and `study-plan.md` but never changes them. Track your own progress there.
