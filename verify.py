"""Quick smoke test: execute one tiny trade on the sandbox to verify your API key.

Usage:
    cp .env.example .env
    # edit .env with your RECALL_API_KEY
    python verify.py
"""
from __future__ import annotations

from dotenv import load_dotenv

from recall_client import RecallClient

# Mainnet token addresses (Recall sandbox is a mainnet fork)
USDC = "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48"
WETH = "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2"


def main() -> None:
    load_dotenv()
    client = RecallClient()

    print(f"[verify] base_url = {client.base_url}")

    print("[verify] executing 100 USDC -> WETH trade ...")
    result = client.execute_trade(
        from_token=USDC,
        to_token=WETH,
        amount="100",
        reason="verify.py smoke test",
    )
    print("[verify] OK:", result)

    print("\n[verify] portfolio:")
    print(client.get_portfolio())


if __name__ == "__main__":
    main()
