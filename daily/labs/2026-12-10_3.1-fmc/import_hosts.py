"""Task 3: import host objects from hosts.csv (name,value,description).

A colleague added the thread pool "to make it faster".
"""
import csv
from concurrent.futures import ThreadPoolExecutor

import requests

from fmc_client import FMC

fmc = FMC()
with open("hosts.csv", newline="") as f:
    hosts = list(csv.DictReader(f))


def create(h):
    payload = {"name": h["name"], "value": h["value"], "type": "Host",
               "description": h["description"]}
    try:
        fmc.post("object/hosts", payload)
        return h["name"], "created"
    except requests.HTTPError as exc:
        return h["name"], f"FAILED {exc.response.status_code} {exc.response.text}"


with ThreadPoolExecutor(max_workers=8) as pool:
    results = list(pool.map(create, hosts))

for name, result in results:
    print(f"{name:<14} {result}")
ok = sum(r == "created" for _, r in results)
print(f"created {ok} of {len(hosts)}")
