import requests
from config import ROUTER_URL, ROUTER_USER, ROUTER_PASSWORD, VERIFY_SSL, TIMEOUT


class MikroTikClient:
    def __init__(
        self,
        base_url=ROUTER_URL,
        user=ROUTER_USER,
        password=ROUTER_PASSWORD,
        verify_ssl=VERIFY_SSL,
        timeout=TIMEOUT,
    ):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.auth = (user, password)
        self.session.verify = verify_ssl
        self.session.headers.update({"Accept": "application/json"})

    def request(self, method, endpoint, payload=None):
        url = f"{self.base_url}/rest/{endpoint.lstrip('/')}"
        try:
            response = self.session.request(
                method=method,
                url=url,
                json=payload,
                timeout=self.timeout,
            )
        except requests.RequestException as err:
            return False, None, f"Chyba pripojenia na {url}: {err}"

        if response.status_code == 204:
            return True, None, None

        if response.status_code in (200, 201):
            if not response.text.strip():
                return True, None, None
            try:
                return True, response.json(), None
            except ValueError:
                return True, response.text, None

        error_text = self._parse_error(response)
        return False, response.status_code, error_text

    def _parse_error(self, response):
        try:
            data = response.json()
            message = data.get("message", "Neznama chyba")
            detail = data.get("detail", "")
            if detail:
                return f"HTTP {response.status_code} ({message}): {detail}"
            return f"HTTP {response.status_code} ({message})"
        except ValueError:
            return f"HTTP {response.status_code}: {response.text.strip()}"

    def get(self, endpoint):
        return self.request("GET", endpoint)

    def put(self, endpoint, payload):
        return self.request("PUT", endpoint, payload)

    def patch(self, endpoint, payload):
        return self.request("PATCH", endpoint, payload)

    def post(self, endpoint, payload):
        return self.request("POST", endpoint, payload)

    def delete(self, endpoint):
        return self.request("DELETE", endpoint)

    def over_spojenie(self):
        ok, data, error = self.get("system/resource")
        if not ok:
            print(f"[CHYBA] Nepodarilo sa pripojit k smerovacu: {error}")
            return False

        print("[OK] Pripojenie k MikroTik CHR uspesne.")
        print(f"     Platforma: {data.get('platform', '-')} ({data.get('board-name', '-')})")
        print(f"     RouterOS:  {data.get('version', '-')}")
        print(f"     Uptime:    {data.get('uptime', '-')}")
        print(f"     CPU load:  {data.get('cpu-load', '-')}%")
        return True
