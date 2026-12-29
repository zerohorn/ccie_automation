"""Append-only audit trail for netchange (gap lab 2.4.c).

One JSON object per line (JSON Lines). Works as shipped; Task 4 makes it
tamper-evident with a hash chain.

    python audit_store.py show   audit.jsonl
    python audit_store.py verify audit.jsonl     # exit 0 = intact, 1 = broken
"""

import hashlib  # noqa: F401  (Task 4)
import json
import sys
from pathlib import Path

GENESIS = "0" * 64  # Task 4: "prev" of the first record


def canonical(record: dict) -> str:
    """One stable text form per record: sorted keys, no spaces."""
    return json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


class AuditStore:
    def __init__(self, path: str | Path = "audit.jsonl") -> None:
        self.path = Path(path)
        self.path.touch(exist_ok=True)

    def append(self, record: dict) -> dict:
        """Write one record as one line and return what was written."""
        with self.path.open("a", encoding="utf-8") as f:
            f.write(canonical(record) + "\n")
        return record

    def records(self) -> list[dict]:
        lines = self.path.read_text(encoding="utf-8").splitlines()
        return [json.loads(line) for line in lines if line.strip()]


def verify(path: str | Path) -> tuple[bool, str]:
    """Check the chain. Returns (True, "OK: N records") or (False, reason)."""
    # TODO Task 4
    n = len(AuditStore(path).records())
    return True, f"OK: {n} records (not checked: no chain yet)"


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("show", "verify"):
        sys.exit(__doc__)
    if sys.argv[1] == "show":
        for r in AuditStore(sys.argv[2]).records():
            print(canonical(r))
    else:
        ok, why = verify(sys.argv[2])
        print(why)
        sys.exit(0 if ok else 1)
