"""Main agent loop: poll prices for tracked pairs, run strategy, execute trades.

Usage:
    python trading_agent.py
"""
from __future__ import annotations

import logging
import os
import time

from dotenv import load_dotenv

from recall_client import RecallClient
from strategies.sma_crossover import SMACrossover

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
log = logging.getLogger("agent")

# Mainnet token addresses (Recall sandbox is a mainnet fork)
USDC = "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48"
TOKENS = {
    "WETH": "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2",
    "WBTC": "0x2260FAC5E5542a773Aa44fBCfeDf7C193bc2C599",
    # Add more as needed. Verify addresses on-chain before live use.
}


def run() -> None:
    load_dotenv()
    interval = int(os.getenv("TRADE_INTERVAL_SECONDS", "300"))
    position_usd = float(os.getenv("POSITION_SIZE_USD", "100"))

    client = RecallClient()
    log.info("agent starting, base_url=%s, interval=%ss", client.base_url, interval)

    strategies = {symbol: SMACrossover(fast_period=10, slow_period=30) for symbol in TOKENS}

    while True:
        for symbol, address in TOKENS.items():
            try:
                price_resp = client.get_price(address)
                price = float(price_resp.get("price") or price_resp.get("data", {}).get("price") or 0)
                if price <= 0:
                    log.warning("[%s] no price returned: %s", symbol, price_resp)
                    continue

                signal = strategies[symbol].update(price)
                log.info("[%s] price=%.4f signal=%s", symbol, price, signal)

                if signal == "BUY":
                    res = client.execute_trade(USDC, address, str(position_usd), reason=f"sma_xover BUY {symbol}")
                    log.info("[%s] BUY executed: %s", symbol, res)
                elif signal == "SELL":
                    bals = client.get_balances()
                    held = _balance_for(bals, address)
                    if held > 0:
                        res = client.execute_trade(address, USDC, str(held), reason=f"sma_xover SELL {symbol}")
                        log.info("[%s] SELL executed: %s", symbol, res)
                    else:
                        log.info("[%s] SELL signal but no balance, skip", symbol)
            except Exception as exc:
                log.exception("[%s] error in loop: %s", symbol, exc)

        time.sleep(interval)


def _balance_for(balances: dict, token_address: str) -> float:
    """Best-effort lookup of held amount for a given token address."""
    items = balances.get("balances") or balances.get("data") or balances
    if isinstance(items, list):
        for entry in items:
            addr = (entry.get("token") or entry.get("address") or "").lower()
            if addr == token_address.lower():
                return float(entry.get("amount") or entry.get("balance") or 0)
    return 0.0


if __name__ == "__main__":
    run()
