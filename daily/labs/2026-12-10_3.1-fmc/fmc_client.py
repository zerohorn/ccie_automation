"""Small FMC REST API client shared by every script in this lab.

Environment:
  FMC_HOST    https://<fmc address> (dCloud) or http://127.0.0.1:18443 (mock_fmc.py)
  FMC_USER    API account (use a dedicated API user, not your GUI login)
  FMC_PASS
  FMC_VERIFY  "true" to verify TLS (default false: lab certificates are self-signed)

Task 1 starts here: `python3 fmc_client.py` should print the domain UUID and
"networks reachable: True".
"""
import os

import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

TOKEN_PATH = "/api/fmc_platform/v1/auth/generatetoken"


class FMC:
    def __init__(self):
        self.host = os.environ["FMC_HOST"].rstrip("/")
        self.auth = (os.environ["FMC_USER"], os.environ["FMC_PASS"])
        self.session = requests.Session()
        self.session.verify = os.environ.get("FMC_VERIFY", "false").lower() == "true"
        self.domain = None
        self.login()

    def login(self):
        r = self.session.post(self.host + TOKEN_PATH, auth=self.auth, timeout=30)
        r.raise_for_status()
        tokens = r.json()
        self.access_token = tokens["access_token"]
        self.refresh_token = tokens["refresh_token"]
        self.domain = r.headers["DOMAIN_UUID"]
        self.session.headers["Authorization"] = f"Bearer {self.access_token}"

    def url(self, path):
        return f"{self.host}/api/fmc_config/v1/domain/{self.domain}/{path.lstrip('/')}"

    def get(self, path, **params):
        r = self.session.get(self.url(path), params=params, timeout=30)
        r.raise_for_status()
        return r.json()

    def post(self, path, payload, **params):
        r = self.session.post(self.url(path), json=payload, params=params, timeout=60)
        r.raise_for_status()
        return r.json()


if __name__ == "__main__":
    fmc = FMC()
    print("domain", fmc.domain)
    page = fmc.get("object/networks", limit=1)
    print("networks reachable:", "items" in page)
