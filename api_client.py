from __future__ import annotations

import httpx


class APIClient:
    def __init__(self, base_url: str = "http://localhost:8000/api"):
        self.base_url = base_url

    def get_health(self):
        return httpx.get(f"{self.base_url}/health").json()
