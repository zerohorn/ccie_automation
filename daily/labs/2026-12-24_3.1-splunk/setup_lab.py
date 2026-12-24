"""One-time setup for the 3.1-splunk gap lab. NOT broken: run it once, then start Task 1.

What it does on the Splunk management port (8089), as the admin user:
  1. creates the event index `netops` (skips it if it exists)
  2. creates the HEC token `netops-ack` (indexer acknowledgment on, allowed index netops only)
  3. seeds 760 IOS-style syslog lines (made up for the lab) for r1-r6 over the last 6 hours
     through POST /services/receivers/simple (not HEC, so Tasks 3-4 stay yours)

It parses the default XML (Atom) replies on purpose, so it doesn't give away Task 1.

Env: SPLUNK_HOST (https://<docker-host>:8089), SPLUNK_USER, SPLUNK_PASS,
     SPLUNK_VERIFY (true | false | /path/to/ca.pem, default true)
"""
import os
import random
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

import requests

NS = {"atom": "http://www.w3.org/2005/Atom", "s": "http://dev.splunk.com/ns/rest"}
INDEX = "netops"
HEC_NAME = "netops-ack"
HOSTS = ["r1", "r2", "r3", "r4", "r5", "r6"]
FAILED = {"r1": 120, "r2": 95, "r3": 60, "r4": 40, "r5": 25, "r6": 0}   # 340 in total
OTHER = {"LINEPROTO": 200, "BGP": 120, "CONFIG": 100}                    # 420 in total


def verify_setting():
    v = os.environ.get("SPLUNK_VERIFY", "true")
    return {"true": True, "false": False}.get(v.lower(), v)


def token_from_feed(xml_text):
    root = ET.fromstring(xml_text)
    for key in root.iterfind(".//atom:entry/atom:content/s:dict/s:key", NS):
        if key.get("name") == "token":
            return key.text
    return None


def ensure_index(s, base):
    r = s.post(f"{base}/services/data/indexes", data={"name": INDEX}, timeout=30)
    if r.status_code == 201:
        print(f"index {INDEX}: created")
    elif r.status_code == 409:
        print(f"index {INDEX}: already there")
    else:
        sys.exit(f"index {INDEX}: HTTP {r.status_code}\n{r.text[:500]}")


def ensure_hec_token(s, base):
    url = f"{base}/servicesNS/nobody/splunk_httpinput/data/inputs/http"
    r = s.post(url, data={"name": HEC_NAME, "index": INDEX, "indexes": INDEX,
                          "useACK": "1", "sourcetype": "netops:hec"}, timeout=30)
    if r.status_code == 201:
        print(f"HEC token {HEC_NAME}: created")
    elif r.status_code == 409:
        print(f"HEC token {HEC_NAME}: already there")
        r = s.get(f"{url}/{HEC_NAME}", timeout=30)
        r.raise_for_status()
    else:
        sys.exit(f"HEC token {HEC_NAME}: HTTP {r.status_code}\n{r.text[:500]}")
    return token_from_feed(r.text)


def stamp(t):
    # IOS "service timestamps log datetime msec show-timezone year" style
    return t.strftime("%b %d %Y %H:%M:%S.") + f"{t.microsecond // 1000:03d} UTC"


def build_lines(now):
    rnd = random.Random(324)
    lines = {h: [] for h in HOSTS}

    def when():
        return now - timedelta(seconds=rnd.randint(60, 6 * 3600))

    for host, n in FAILED.items():
        for _ in range(n):
            t = when()
            src = f"192.0.2.{rnd.randint(10, 60)}"
            user = rnd.choice(["admin", "netops", "cisco", "root"])
            lines[host].append((t, f"{stamp(t)} {host} %SEC_LOGIN-4-LOGIN_FAILED: Login failed "
                                   f"[user: {user}] [Source: {src}] [localport: 22] "
                                   f"[Reason: Login Authentication Failed]"))
    for _ in range(OTHER["LINEPROTO"]):
        host, t = rnd.choice(HOSTS), when()
        intf = f"GigabitEthernet0/0/{rnd.randint(0, 3)}"
        state = rnd.choice(["up", "down"])
        lines[host].append((t, f"{stamp(t)} {host} %LINEPROTO-5-UPDOWN: Line protocol on "
                               f"Interface {intf}, changed state to {state}"))
    for _ in range(OTHER["BGP"]):
        host, t = rnd.choice(HOSTS), when()
        peer = f"10.255.0.{rnd.randint(1, 6)}"
        state = rnd.choice(["Up", "Down BGP Notification sent"])
        lines[host].append((t, f"{stamp(t)} {host} %BGP-5-ADJCHANGE: neighbor {peer} {state}"))
    for _ in range(OTHER["CONFIG"]):
        host, t = rnd.choice(HOSTS), when()
        lines[host].append((t, f"{stamp(t)} {host} %SYS-5-CONFIG_I: Configured from "
                               f"console by netops on vty0 (192.0.2.5)"))
    return {h: [text for _, text in sorted(v)] for h, v in lines.items()}


def seed(s, base):
    total = 0
    for host, rows in build_lines(datetime.now(timezone.utc)).items():
        r = s.post(f"{base}/services/receivers/simple",
                   params={"index": INDEX, "sourcetype": "cisco:ios", "host": host},
                   data="\n".join(rows).encode(), timeout=60)
        r.raise_for_status()
        total += len(rows)
        print(f"seeded {host}: {len(rows)} lines")
    print(f"seeded {total} lines (340 are %SEC_LOGIN-4-LOGIN_FAILED)")


def main():
    base = os.environ["SPLUNK_HOST"].rstrip("/")
    s = requests.Session()
    s.auth = (os.environ["SPLUNK_USER"], os.environ["SPLUNK_PASS"])
    s.verify = verify_setting()
    ensure_index(s, base)
    token = ensure_hec_token(s, base)
    if "--no-seed" not in sys.argv:
        seed(s, base)
    print("\nexport SPLUNK_HEC_TOKEN=" + (token or "<not found: check Settings > Data inputs > HTTP Event Collector>"))


if __name__ == "__main__":
    main()
