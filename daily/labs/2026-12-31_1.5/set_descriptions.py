#!/usr/bin/env python3
"""Set interface descriptions from a CSV over RESTCONF (ietf-interfaces).

CSV columns: interface,description
Target: RESTCONF_URL (default http://127.0.0.1:8080, the lab mock),
        RESTCONF_USER / RESTCONF_PASS, RESTCONF_VERIFY=0 for a self-signed lab cert.
"""
import argparse
import csv
import os
from urllib.parse import quote

import requests

BASE = os.environ.get("RESTCONF_URL", "http://127.0.0.1:8080")
URL = BASE + "/restconf/data/ietf-interfaces:interfaces/interface={}"
HEADERS = {"Content-Type": "application/yang-data+json", "Accept": "application/yang-data+json"}
TYPES = {"GigabitEthernet": "iana-if-type:ethernetCsmacd", "Loopback": "iana-if-type:softwareLoopback"}


def payload(name: str, description: str) -> dict:
    kind = next(v for k, v in TYPES.items() if name.startswith(k))
    return {"ietf-interfaces:interface": {
        "name": name, "description": description, "type": kind, "enabled": True}}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv", nargs="?", default="descriptions.csv")
    args = ap.parse_args()

    s = requests.Session()
    s.auth = (os.environ.get("RESTCONF_USER", "admin"), os.environ.get("RESTCONF_PASS", "Lab-Rest-1"))
    s.headers.update(HEADERS)
    s.verify = os.environ.get("RESTCONF_VERIFY", "1") != "0"

    with open(args.csv, newline="") as fh:
        for row in csv.DictReader(fh):
            name = row["interface"]
            r = s.put(URL.format(quote(name, safe="")), json=payload(name, row["description"]), timeout=10)
            r.raise_for_status()
            print(f"{name:<18} {r.status_code}  description set")


if __name__ == "__main__":
    main()
