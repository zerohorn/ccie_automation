"""Small Splunk management-API client used by failed_logins.py.

BROKEN ON PURPOSE for the 3.1-splunk gap lab (Tasks 1 and 2). Don't read the page's
solutions before you have tried. Keep the session-key login: the task requires it.

Env: SPLUNK_HOST (https://<docker-host>:8089), SPLUNK_USER, SPLUNK_PASS,
     SPLUNK_VERIFY (true | false | /path/to/ca.pem, default true)
"""
import os

import requests


def _verify(value):
    return {"true": True, "false": False}.get(str(value).lower(), value)


class SplunkClient:
    def __init__(self, base=None, user=None, password=None, verify=None, timeout=30):
        self.base = (base or os.environ["SPLUNK_HOST"]).rstrip("/")
        self.user = user or os.environ["SPLUNK_USER"]
        self.password = password or os.environ["SPLUNK_PASS"]
        self.timeout = timeout
        self.s = requests.Session()
        self.s.verify = _verify(verify or os.environ.get("SPLUNK_VERIFY", "true"))

    def login(self):
        """Get a session key and use it on every later call."""
        r = self.s.post(f"{self.base}/services/auth/login",
                        data={"username": self.user, "password": self.password},
                        timeout=self.timeout)
        r.raise_for_status()
        key = r.json()["sessionKey"]
        self.s.headers["Authorization"] = f"Splunk {key}"
        return key

    def create_job(self, spl, **params):
        """Start a search job and return its sid."""
        r = self.s.post(f"{self.base}/services/search/jobs",
                        params={"output_mode": "json"},
                        json={"search": spl, **params},
                        timeout=self.timeout)
        r.raise_for_status()
        return r.json()["sid"]

    def results(self, sid):
        """Return the job's result rows as a list of dicts."""
        r = self.s.get(f"{self.base}/services/search/jobs/{sid}/results",
                       params={"output_mode": "json"},
                       timeout=self.timeout)
        r.raise_for_status()
        return r.json()["results"]

    def search(self, spl, **params):
        sid = self.create_job(spl, **params)
        return self.results(sid)


if __name__ == "__main__":
    c = SplunkClient()
    c.login()
    print("logged in")
    print("sid:", c.create_job("index=netops | head 3"))
