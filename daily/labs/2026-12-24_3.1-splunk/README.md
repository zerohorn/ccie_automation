# 3.1-splunk gap lab: Splunk REST and HEC scripts (2026-12-24)

Page: `daily/pages/2026-12-24_gaplab_3.1-splunk_splunk-rest-hec-scripts.html`. Solutions are only in the page's collapsed blocks.

| File | Task | What it is |
| --- | --- | --- |
| `docker-compose.yml` | setup | Splunk Enterprise 10.2 (`splunk/splunk:10.2`, resolved to 10.2.11 on 2026-12-24) |
| `setup_lab.py` | setup | Creates index `netops`, HEC token `netops-ack` (ack on, index netops only) and seeds 760 syslog lines. **Not broken.** Run once. |
| `splunk_client.py` | T1, T2 | Management-API client. Broken on purpose. |
| `failed_logins.py` | T2 | Login-failure report per device. Uses the client. |
| `hec_forward.py` | T3, T4 | HEC sender with indexer acknowledgment. Broken on purpose (T3); T4 modifies your fixed copy. |
| `sample.jsonl` | T3 | 10 clean events (`source=hec:lab-t3`) |
| `events.jsonl` | T4 | 60 events (`source=hec:lab-t4`). Some are bad on purpose. |
| `requirements.txt` | | `requests==2.33.1` (v1.2 exam pin) |

The syslog lines and events are made up for the lab (IOS XE style), not captured from a device.

## 1. Start Splunk on the lab Docker host

```bash
cd ~/ccie_automation && git pull
cd daily/labs/2026-12-24_3.1-splunk
export SPLUNK_PASSWORD='<8+ characters>'
docker compose up -d
docker compose ps        # wait for "healthy" (2-3 minutes on first start)
```

`SPLUNK_GENERAL_TERMS` in the compose file means you accept the Splunk General Terms; 10.x images need it. Splunk Web is on port 8000 (admin / your password).

## 2. Point the workstation at it

```bash
cd ~/ccie_automation/daily/labs/2026-12-24_3.1-splunk
python3 -m pip install -r requirements.txt      # skip if requests is already there
export SPLUNK_HOST=https://<docker-host>:8089  SPLUNK_HEC=https://<docker-host>:8088
export SPLUNK_USER=admin  SPLUNK_PASS="$SPLUNK_PASSWORD"
export SPLUNK_VERIFY=false                       # lab only, see below
export PYTHONWARNINGS="ignore:Unverified HTTPS request"
python3 setup_lab.py                             # prints: export SPLUNK_HEC_TOKEN=...
export SPLUNK_HEC_TOKEN=<value it printed>
```

Run `setup_lab.py` once. A second run adds another 760 lines (use `--no-seed` to just print the token again).

If `env | grep -i ca_bundle` shows `REQUESTS_CA_BUNDLE` or `CURL_CA_BUNDLE`, unset them for the lab: requests 2.33.1 lets them override `Session.verify = False` (tested).

Why `SPLUNK_VERIFY=false`: the container's default certificate (CN `SplunkServerDefaultCert`, signed by `SplunkCommonCA`) has no subjectAltName, so Python refuses it by IP or by name even when you trust the CA. The real fix is a certificate with a SAN (workbook Ch 13). Never ship `verify=False`.

## 3. Work the tasks on the page

```bash
python3 splunk_client.py         # Task 1
python3 failed_logins.py         # Task 2 (expected TOTAL 340)
python3 hec_forward.py sample.jsonl   # Task 3
python3 hec_forward.py events.jsonl   # Task 4 (after your changes)
```

Check what landed, without Splunk Web (one call, results inline):

```bash
curl -sk -u "$SPLUNK_USER:$SPLUNK_PASS" "$SPLUNK_HOST/services/search/jobs?output_mode=json" \
  -d exec_mode=oneshot \
  --data-urlencode 'search=search index=netops source=hec:lab-t4 earliest=0 | spath seq | stats count by seq | stats count AS distinct_seq sum(count) AS events'
```

## Reset

```bash
docker compose down -v     # removes the container and both volumes (all lab data)
```

Compose needs `SPLUNK_PASSWORD` set for every command, `down` included (any value works for `down`).
