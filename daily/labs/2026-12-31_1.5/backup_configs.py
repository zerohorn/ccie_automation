#!/usr/bin/env python3
"""Nightly running-config backup for every device in inventory.json.

Writes backups/<name>.cfg and prints one line per device. Cron runs it at 02:00
and the change-review job diffs today's files against yesterday's.
"""
import argparse
from pathlib import Path

from netmiko import ConnectHandler

from labcommon import load_inventory, params


def backup(dev: dict, out: Path) -> str:
    with ConnectHandler(**params(dev)) as conn:
        config = conn.send_command("show running-config")
    path = out / f"{dev['name']}.cfg"
    path.write_text(config)
    return f"OK    {dev['name']:<9} {len(config):>5} bytes -> {path}"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default="backups")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(exist_ok=True)

    for dev in load_inventory():
        try:
            print(backup(dev, out))
        except Exception as exc:  # keep going, one bad device must not stop the run
            print(f"FAIL  {dev['name']:<9} {type(exc).__name__}: {str(exc).splitlines()[0]}")


if __name__ == "__main__":
    main()
