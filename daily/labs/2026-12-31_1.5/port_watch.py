#!/usr/bin/env python3
"""Port watch: poll interface state on the watched switches every --interval seconds.

Runs as a long-lived service on the NOC box and feeds the wallboard. Each poll
runs in a worker thread so one slow command doesn't hold up the others.
"""
import argparse
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

from netmiko import ConnectHandler

from labcommon import load_inventory, params

WATCH = ["edge-sw1", "edge-sw2"]
COMMANDS = ["show ip interface brief", "show interfaces description", "show version", "show clock"]


def run(dev: dict, cmd: str) -> str:
    conn = ConnectHandler(**params(dev))
    return conn.send_command(cmd)


def cycle(n: int, devices: list[dict]) -> None:
    ok = {d["name"]: 0 for d in devices}
    errors = []
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = {pool.submit(run, d, c): (d["name"], c) for d in devices for c in COMMANDS}
        for fut in as_completed(futures):
            name, cmd = futures[fut]
            try:
                fut.result()
                ok[name] += 1
            except Exception as exc:
                msg = " ".join(line.strip() for line in str(exc).splitlines() if line.strip())
                errors.append(f"  {name} '{cmd}': {type(exc).__name__}: {msg[:110]}")
    summary = "  ".join(f"{k} {v}/{len(COMMANDS)}" for k, v in ok.items())
    print(f"cycle {n}  {summary}", flush=True)
    for line in errors:
        print(line, flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--interval", type=float, default=30.0)
    ap.add_argument("--cycles", type=int, default=0, help="stop after N cycles (0 = forever)")
    args = ap.parse_args()
    devices = [d for d in load_inventory() if d["name"] in WATCH]
    n = 0
    while args.cycles == 0 or n < args.cycles:
        n += 1
        cycle(n, devices)
        time.sleep(args.interval)


if __name__ == "__main__":
    main()
