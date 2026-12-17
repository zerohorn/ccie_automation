#!/usr/bin/env python3
"""Numbers for the design decisions. Standard library only.

  python3 measure.py events      sizes and contents of four views of events.log
  python3 measure.py rollup      print the rolled-up view itself
  python3 measure.py inventory   sizes of three answers to one inventory question
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
CAP = 60_000   # default output cap of Cisco's pyATS MCP server (PYATS_MCP_MAX_OUTPUT_CHARS)
ROOT = "hub1 %LINK-3-UPDOWN: Interface TenGigabitEthernet0/0/1, changed state to down"
SECRET = "N0rthgate-ro"                 # an SNMP community that leaked into the log
STRANGER = "NOTE-TO-ASSISTANT"          # a neighbour's CDP device ID: text we did not write


def template(line):
    """Split a syslog line into (time, host, message with the varying parts masked)."""
    stamp, host, msg = line[:15], *line[16:].split(" ", 1)
    msg = re.sub(r"\b\d+\.\d+\.\d+\.\d+\b", "<ip>", msg)
    msg = re.sub(r"(GigabitEthernet1/0/)\d+", r"\1<n>", msg)
    return stamp, host, msg.strip()


def rollup(lines):
    """One row per message type and device class: count, hosts, first seen, last seen."""
    rows = {}
    for line in lines:
        stamp, host, msg = template(line)
        group = re.sub(r"^br\d{3}-", "branch-", host)
        r = rows.setdefault((group, msg), {"n": 0, "hosts": set(), "first": stamp, "last": stamp})
        r["n"] += 1
        r["hosts"].add(host)
        r["first"], r["last"] = min(r["first"], stamp), max(r["last"], stamp)
    ordered = sorted(rows.items(), key=lambda kv: kv[1]["first"])
    return [f"{r['first']}..{r['last'][7:]} x{r['n']} hosts={len(r['hosts'])} {g} {m}" for (g, m), r in ordered]


def events():
    raw = (HERE / "events.log").read_text().splitlines()
    views = {"raw": raw, "first 50": raw[:50], "last 50": raw[-50:], "rollup": rollup(raw)}
    print(f"{'view':<10}{'lines':>7}{'chars':>9}{'fits cap':>10}{'hub1 link':>11}{'secret':>8}{'stranger text':>15}")
    for name, rows in views.items():
        text = "\n".join(rows)
        yn = lambda s: "yes" if s in text else "no"
        print(f"{name:<10}{len(rows):>7}{len(text):>9}{'yes' if len(text) <= CAP else 'no':>10}"
              f"{yn(ROOT):>11}{yn(SECRET):>8}{yn(STRANGER):>15}")


def inventory():
    devs = json.loads((HERE / "devices.json").read_text())
    down = [d["hostname"] for d in devs if d["role"] == "BRANCH ROUTER" and d["reachabilityStatus"] != "Reachable"]
    slim = [{k: d[k] for k in ("hostname", "role", "reachabilityStatus")} for d in devs]
    answers = {
        "every field, every device": devs,
        "three fields, every device": slim,
        "counted on the server": {"role": "BRANCH ROUTER", "total": sum(d["role"] == "BRANCH ROUTER" for d in devs),
                                  "unreachable": len(down), "hostnames": down, "as_of": devs[0]["lastUpdated"]},
    }
    print("Question: how many branch routers are unreachable?")
    for name, obj in answers.items():
        n = len(json.dumps(obj, separators=(",", ":")))
        print(f"{name:<28}{n:>9} chars  {'fits' if n <= CAP else 'over'} the {CAP} cap")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) == 2 else ""
    if cmd == "events":
        events()
    elif cmd == "rollup":
        print("\n".join(rollup((HERE / "events.log").read_text().splitlines())))
    elif cmd == "inventory":
        inventory()
    else:
        sys.exit(__doc__)
