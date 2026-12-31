"""Shared helpers for the 1.5 lab scripts: inventory and credentials."""
import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_inventory(path: str | None = None) -> list[dict]:
    return json.loads(Path(path or HERE / "inventory.json").read_text())["devices"]


def params(dev: dict, **extra) -> dict:
    """Netmiko ConnectHandler kwargs for one inventory entry."""
    p = {
        "device_type": dev.get("device_type", "cisco_ios"),
        "host": dev["host"],
        "port": dev.get("port", 22),
        "username": os.environ["LAB_USER"],
        "password": os.environ["LAB_PASS"],
    }
    p.update(extra)
    return p
