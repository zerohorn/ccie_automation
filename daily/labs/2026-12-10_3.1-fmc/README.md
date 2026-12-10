# 3.1-fmc gap lab: FMC REST API scripts (2026-12-10)

Page: `daily/pages/2026-12-10_gaplab_3.1-fmc_fmc-api-scripts.html`. Solutions are only in the page's collapsed blocks.

| File | Task | What it is |
| --- | --- | --- |
| `fmc_client.py` | T1 (troubleshoot), T4 (modify) | Shared client. Broken on purpose. |
| `list_networks.py` | T2 (troubleshoot) | Network-object report. Broken on purpose. |
| `import_hosts.py` + `hosts.csv` | T3 (troubleshoot) | Host import, 40 rows. Broken on purpose. |
| `drift_watch.py` | T4 (modify) | Long-running poller that outlives one token. |
| `mock_fmc.py` | all | Local mock of the FMC endpoints used here. Standard library only. Not Cisco code. |
| `mock_openapi.json` | primer | OpenAPI 3.0.3 description of the **mock** (not of FMC). Practice `jq` on it. |
| `requirements.txt` | | `requests` |

## Run against the mock

```bash
cd ~/ccie_automation && git pull
cd daily/labs/2026-12-10_3.1-fmc
python3 -m pip install -r requirements.txt   # skip if requests is already there

# terminal 1
python3 mock_fmc.py                          # http://127.0.0.1:18443

# terminal 2
export FMC_HOST=http://127.0.0.1:18443 FMC_USER=apiuser FMC_PASS=C1sco12345
python3 fmc_client.py
```

Mock knobs (set before starting `mock_fmc.py`, restart to change):

| Variable | Default | Lab use |
| --- | --- | --- |
| `MOCK_TOKEN_TTL` | 1800 s | `4` for Task 4 |
| `MOCK_MAX_REFRESH` | 3 | |
| `MOCK_GET_LIMIT` / `MOCK_RATE_WINDOW` | 300 per 60 s | `10` per `5` for the Task 4 rate-limit check |
| `MOCK_MAX_CONN` | 10 | |
| `MOCK_WRITE_DELAY` | 0.2 s | how long one write holds the write slot |

Debug endpoints (no auth): `curl -s $FMC_HOST/mock/stats` and `curl -s -X POST $FMC_HOST/mock/reset`.

## Run against a real FMC (dCloud)

```bash
export FMC_HOST=https://<FMC address from the dCloud session> FMC_USER=<api user> FMC_PASS=<password>
```

- Use a dedicated API account. The same account in the GUI and the API logs the other session out without warning.
- Tasks 2–4 only read objects or create host objects with lab names. Delete the `WEB-DMZ-*` and `APP-DC-*` hosts afterwards.
- Every behavior the mock marks `[mock]` in its comments is unverified against FMC 10.0.
