# 1.6 gap lab: design an AI-enabled automation solution (2026-12-17)

Page: `daily/pages/2026-12-17_gaplab_1.6_ai-automation-design.html`. Solutions are only in the page's collapsed blocks.

This is a design lab. You write decisions, not code. The script only gives you numbers to argue from.

| File | Task | What it is |
| --- | --- | --- |
| `scenario.md` | all | The company, six requests, six constraints |
| `decision-sheet.md` | all | Blank sheet for your answers. Work in a copy |
| `events.log` | T2 | 1,591 sample syslog lines from one WAN incident, in arrival order |
| `devices.json` | T3 | 480 sample inventory records |
| `measure.py` | T2, T3 | Sizes and contents of different views of that data. Standard library only |
| `draft-design.md` | T5 | A colleague's design to review. Ten decisions, some of them sound |

```bash
cd ~/ccie_automation && git pull
cd daily/labs/2026-12-17_1.6
cp decision-sheet.md ~/1.6-answers.md
python3 measure.py events
python3 measure.py rollup
python3 measure.py inventory
```

- No network, no containers, no model and no API key needed.
- All names, addresses, log lines and the SNMP community are made up. Message formats follow IOS XE syslog, but they were not captured from a device.
- `measure.py` compares sizes against 60,000 characters, the default output cap (`PYATS_MCP_MAX_OUTPUT_CHARS`) of Cisco's pyATS MCP server.
