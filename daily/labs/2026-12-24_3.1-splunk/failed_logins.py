"""Login failures per device over the last 24 hours, from index netops.

BROKEN ON PURPOSE for the 3.1-splunk gap lab (Task 2). The bugs are in splunk_client.py;
this file is the report the NOC reads.
"""
from collections import Counter

from splunk_client import SplunkClient

SPL = ('search index=netops sourcetype=cisco:ios "%SEC_LOGIN-4-LOGIN_FAILED" '
       '| rex "\\[Source: (?<src_ip>[^\\]]+)\\]" '
       '| table _time host src_ip')


def main():
    c = SplunkClient()
    c.login()
    rows = c.search(SPL, earliest_time="-24h", latest_time="now")
    per_host = Counter(row["host"] for row in rows)
    print(f"{'device':8} {'failures':>8}")
    for host, n in sorted(per_host.items()):
        print(f"{host:8} {n:8}")
    print(f"{'TOTAL':8} {sum(per_host.values()):8}")


if __name__ == "__main__":
    main()
