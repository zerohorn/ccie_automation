"""Task 4: long-running watch. Polls the host objects every JOB_INTERVAL seconds
for JOB_SECONDS and logs the count. On a real FMC the defaults run for 45 minutes,
longer than one access token lives.

Mock run (compressed time):
  MOCK_TOKEN_TTL=4 python3 mock_fmc.py          # in another terminal
  JOB_INTERVAL=1 JOB_SECONDS=30 python3 drift_watch.py
"""
import os
import time

from fmc_client import FMC

interval = float(os.environ.get("JOB_INTERVAL", 60))
duration = float(os.environ.get("JOB_SECONDS", 2700))

fmc = FMC()
start = time.monotonic()
polls = 0
while time.monotonic() - start < duration:
    data = fmc.get("object/hosts", limit=1000)
    polls += 1
    print(f"{time.strftime('%H:%M:%S')} poll {polls} hosts={len(data.get('items', []))}", flush=True)
    time.sleep(interval)
print(f"completed {polls} polls")
