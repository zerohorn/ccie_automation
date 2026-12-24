"""Forward JSON-lines events to Splunk HEC and wait until the indexer acknowledges them.

BROKEN ON PURPOSE for the 3.1-splunk gap lab (Task 3). Task 4 then modifies your fixed copy.

Usage: python3 hec_forward.py sample.jsonl
Env:   SPLUNK_HEC (https://<docker-host>:8088), SPLUNK_HEC_TOKEN (from setup_lab.py),
       SPLUNK_VERIFY (true | false | /path/to/ca.pem, default true)
"""
import json
import os
import sys
import time

import requests

HEC = os.environ["SPLUNK_HEC"].rstrip("/")
TOKEN = os.environ["SPLUNK_HEC_TOKEN"]
VERIFY = {"true": True, "false": False}.get(os.environ.get("SPLUNK_VERIFY", "true").lower(),
                                            os.environ.get("SPLUNK_VERIFY"))


def load(path):
    with open(path) as fh:
        return [json.loads(line) for line in fh if line.strip()]


def send(s, events):
    """POST one batch to the event endpoint and return its ack id."""
    body = "".join(json.dumps(e) for e in events)
    r = s.post(f"{HEC}/services/collector/event", data=body, timeout=30)
    r.raise_for_status()
    return r.json()["ackID"]


def wait_ack(s, ack_id, timeout=30):
    """Poll the ack endpoint until the batch is acknowledged or the timeout runs out."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        r = s.post(f"{HEC}/services/collector/ack", json={"acks": [ack_id]}, timeout=30)
        r.raise_for_status()
        if r.json()["acks"][str(ack_id)]:
            return True
        time.sleep(2)
    return False


def main(path):
    s = requests.Session()
    s.verify = VERIFY
    s.headers["Authorization"] = f"Bearer {TOKEN}"
    events = load(path)
    ack_id = send(s, events)
    print(f"sent {len(events)} events, ack id {ack_id}")
    print("acknowledged" if wait_ack(s, ack_id) else "NOT acknowledged within 30 s")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "sample.jsonl")
