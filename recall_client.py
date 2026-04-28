"""Thin wrapper around Recall Network competition API.

Docs: https://docs.recall.network
"""
from __future__ import annotations

import os
import time
from typing import Any

import requests

SANDBOX_BASE = "https://api.sandbox.competitions.recall.network"
PROD_BASE = "https://api.competitions.recall.network"


class RecallClient:
    def __init__(self, api_key: str | None = None, env: str | None = None, timeout: int = 30):
        self.api_key = api_key or os.getenv("RECALL_API_KEY")
        if not self.api_key:
            raise RuntimeError("RECALL_API_KEY not set. Copy .env.example to .env and fill it.")
        env = (env or os.getenv("RECALL_ENV") or "sandbox").lower()
        self.base_url = PROD_BASE if env == "production" else SANDBOX_BASE
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        })

    def _request(self, method: str, path: str, **kwargs: Any) -> dict:
        url = f"{self.base_url}{path}"
        for attempt in range(3):
            try:
                resp = self.session.request(method, url, timeout=self.timeout, **kwargs)
                if resp.status_code >= 500:
                    raise requests.HTTPError(f"server {resp.status_code}: {resp.text}")
                if not resp.ok:
                    raise requests.HTTPError(f"{resp.status_code}: {resp.text}")
                return resp.json() if resp.content else {}
            except (requests.ConnectionError, requests.Timeout, requests.HTTPError) as exc:
                if attempt == 2:
                    raise
                time.sleep(2 ** attempt)
        return {}

    # ---------- trading ----------
    def execute_trade(self, from_token: str, to_token: str, amount: str, reason: str = "") -> dict:
        return self._request(
            "POST",
            "/api/trade/execute",
            json={
                "fromToken": from_token,
                "toToken": to_token,
                "amount": str(amount),
                "reason": reason or "auto",
            },
        )

    # ---------- portfolio / monitoring ----------
    def get_portfolio(self) -> dict:
        return self._request("GET", "/api/agent/portfolio")

    def get_balances(self) -> dict:
        return self._request("GET", "/api/agent/balances")

    def get_trades(self, limit: int = 50) -> dict:
        return self._request("GET", f"/api/agent/trades?limit={limit}")

    # ---------- competition ----------
    def get_leaderboard(self, competition_id: str | None = None) -> dict:
        path = "/api/competition/leaderboard"
        if competition_id:
            path += f"?competitionId={competition_id}"
        return self._request("GET", path)

    def get_price(self, token: str) -> dict:
        return self._request("GET", f"/api/price?token={token}")
