"""Operator log for netchange (gap lab 2.4.c).

The ops log is for whoever runs the server: one text line per event,
in a file. It is not the audit trail (audit_store.py) and it is not
what the MCP client sees (ctx.info and friends).
Written by a teammate. Do not change it before Task 3.
"""

import logging
import re

SECRET_WORDS = re.compile(r"\b(community|secret|password|key)\s+(\S+)", re.IGNORECASE)


class RedactFilter(logging.Filter):
    """Mask the word after 'community', 'secret', 'password' or 'key'."""

    def filter(self, record: logging.LogRecord) -> bool:
        record.msg = SECRET_WORDS.sub(r"\1 ***", record.getMessage())
        record.args = None
        return True


def setup_ops_logging(path: str = "ops.log") -> logging.Logger:
    log = logging.getLogger("netchange")
    for h in log.handlers[:]:
        log.removeHandler(h)
        h.close()
    for f in log.filters[:]:
        log.removeFilter(f)
    log.setLevel(logging.INFO)
    log.propagate = False

    handler = logging.FileHandler(path, encoding="utf-8")
    handler.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s")
    )
    log.addHandler(handler)
    log.addFilter(RedactFilter())
    return log
