"""Fake device layer for netchange (gap lab 2.4.c).

Stands in for SSH/RESTCONF pushes to the HORNLAB01 access switches:
"pushing" a config line appends it to the switch's record in memory.
Written by a teammate. Do not change it before Task 3.
"""

import logging

log = logging.getLogger("netchange.devices")


def push(switch: dict, lines: list[str]) -> None:
    """Send config lines to one switch."""
    log.info("push to %s: %s", switch["name"], "; ".join(lines))
    switch.setdefault("config", []).extend(lines)
    # Progress for the CLI demo, so you can see each switch finish.
    print(f"{switch['name']} ok; ", end="", flush=True)


def remove_vlan(switch: dict, vlan_id: int) -> None:
    push(switch, [f"no vlan {vlan_id}"])
    switch["vlans"].pop(str(vlan_id), None)


def set_ro_community(switch: dict, community: str) -> None:
    old = switch.get("community")
    lines = [f"snmp-server community {community} RO"]
    if old:
        lines.insert(0, f"no snmp-server community {old}")
    push(switch, lines)
    switch["community"] = community
