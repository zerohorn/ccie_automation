"""Task 2: network-object report for the change board.

Prints every network object as NAME  VALUE, then a total line.
The FMC GUI (Objects > Object Management > Network) shows 60 objects on the mock.
"""
from fmc_client import FMC

fmc = FMC()
data = fmc.get("object/networks")
rows = data.get("items", [])
for obj in rows:
    print(f"{obj['name']:<12} {obj.get('value', '')}")
print(f"total: {len(rows)}")
