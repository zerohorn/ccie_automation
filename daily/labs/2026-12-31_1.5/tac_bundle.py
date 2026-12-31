#!/usr/bin/env python3
"""Collect a TAC bundle from one device: show tech-support plus two quick commands.

v2 (teammate, Dec 2026): v1 used send_command() and died with ReadTimeout on
edge-sw1, so v2 switched to send_command_timing(). No more errors since.
"""
import argparse
import time
from pathlib import Path

from netmiko import ConnectHandler

from labcommon import load_inventory, params

COMMANDS = ["show tech-support", "show version", "show ip interface brief"]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("device", help="inventory name, e.g. edge-sw1")
    ap.add_argument("--out", default="bundle", help="output folder")
    args = ap.parse_args()

    dev = next(d for d in load_inventory() if d["name"] == args.device)
    out = Path(args.out) / args.device
    out.mkdir(parents=True, exist_ok=True)

    with ConnectHandler(**params(dev)) as conn:
        for cmd in COMMANDS:
            start = time.monotonic()
            text = conn.send_command_timing(cmd)
            path = out / (cmd.replace(" ", "_") + ".txt")
            path.write_text(text)
            print(f"{cmd:<24} {len(text):>6} bytes {time.monotonic() - start:5.1f} s  -> {path}")


if __name__ == "__main__":
    main()
