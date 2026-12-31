# Gap lab 1.5: diagnose automation issues (2026-12-31)

Page: `daily/pages/2026-12-31_gaplab_1.5_diagnose-automation-issues.html` (tasks, hints, solutions).
This folder has the **starting point only**. Solutions live in the page's collapsed blocks.

## Files

| File | What it is |
| --- | --- |
| `mock_ios.py` | Six IOS-like SSH devices (edge-sw1..6) on 127.0.0.1:2201-2206. Not Cisco software. Knobs in `lab_devices.json` |
| `lab_devices.json` | Mock device farm: vty lines, users and privilege, enable secret, slow `show tech-support` on edge-sw1 |
| `mock_restconf.py` | RESTCONF mock (ietf-interfaces + ietf-ip) on http://127.0.0.1:8080, RFC 8040 PUT/PATCH rules |
| `inventory.json`, `labcommon.py` | Targets for the scripts; credentials come from the environment |
| `tac_bundle.py` | T1 starter: TAC bundle collector (send_command_timing version) |
| `backup_configs.py` | T2 starter: nightly config backup |
| `port_watch.py` | T3 starter: long-running interface poller |
| `set_descriptions.py`, `descriptions.csv` | T4 starter: interface descriptions over RESTCONF |
| `interfaces_backup.json` | T4 evidence: last night's GET of the mock's interfaces |
| `descriptions_router1.csv` | T4 replay on HORNLAB01 router1 (Loopback100 only) |

## Setup (Candidate Workstation or any Python 3.13)

```bash
cd daily/labs/2026-12-31_1.5
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export LAB_USER=svc-backup LAB_PASS=Lab-Backup-1 LAB_SECRET=Lab-Enable-1
```

Terminal 1 (leave running): `python mock_ios.py` (first start writes `.mock_hostkey`).
Terminal 2 (leave running, T4 only): `python mock_restconf.py`.
Restart a mock to reset it. Every mock log line starts with `[mock]`.

## Runs

| Task | Command | Time |
| --- | --- | --- |
| T1 | `python tac_bundle.py edge-sw1` then look in `bundle/edge-sw1/` | ~12 s |
| T2 | `python backup_configs.py; echo "exit=$?"` then look in `backups/` | ~5 s |
| T3 | `python port_watch.py --interval 5 --cycles 3` (start the mock fresh first) | ~20 s |
| T4 | `python set_descriptions.py` (start `mock_restconf.py` fresh first) | ~1 s |

Useful while diagnosing:

```bash
ss -tnp state established '( dport = :2201 or dport = :2202 )'   # T3: who holds sessions
curl -s -u admin:Lab-Rest-1 http://127.0.0.1:8080/restconf/data/ietf-interfaces:interfaces/interface=Loopback0
python -m pydoc netmiko.BaseConnection.send_command_timing
```

`port_watch.py` prints paramiko tracebacks on stderr; add `2>/dev/null` to read the summary lines.

## Optional replay on HORNLAB01 (real IOS XE, ⚠ behaviour not tested by the tutor)

Use router1 (Cat8000V, 10.0.0.251) and the day-0 credentials from `cml_labs/`. Lab only, never Gi1.
Make an inventory file with `{"name": "router1", "host": "10.0.0.251", "port": 22, "device_type": "cisco_xe"}`
and point the scripts at it (edit `WATCH` / pass the name).

- **T2:** `username svc-test privilege 1 secret <pw>`, run the backup as svc-test, compare the output with the mock's.
- **T3:** check `show running-config | section line vty`; temporarily leave two SSH-capable lines
  (for example `line vty 2 15` + `transport input none`), run the T3 starter with `WATCH = ["router1"]`,
  then `show users` and `show ssh` on the console. Free lines with `clear line vty N`. Put the vty config back.
- **T4:** create `interface Loopback100` with an IP on the CLI, then
  `RESTCONF_URL=https://10.0.0.251 RESTCONF_USER=... RESTCONF_PASS=... RESTCONF_VERIFY=0 python set_descriptions.py descriptions_router1.csv`
  and `show running-config interface Loopback100`. Note the status codes.
- **T1:** `python tac_bundle.py router1` with the starter and the fixed version; compare file sizes and the first lines.
