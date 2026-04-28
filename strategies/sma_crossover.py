"""Simple SMA crossover strategy.

Signal:
    fast SMA crosses above slow SMA -> BUY
    fast SMA crosses below slow SMA -> SELL
"""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
from typing import Literal

Signal = Literal["BUY", "SELL", "HOLD"]


@dataclass
class SMACrossover:
    fast_period: int = 10
    slow_period: int = 30
    prices: deque[float] = field(default_factory=lambda: deque(maxlen=100))
    last_state: str = "NEUTRAL"  # FAST_ABOVE | FAST_BELOW | NEUTRAL

    def update(self, price: float) -> Signal:
        self.prices.append(price)
        if len(self.prices) < self.slow_period:
            return "HOLD"

        prices_list = list(self.prices)
        fast = sum(prices_list[-self.fast_period:]) / self.fast_period
        slow = sum(prices_list[-self.slow_period:]) / self.slow_period

        new_state = "FAST_ABOVE" if fast > slow else "FAST_BELOW"

        signal: Signal = "HOLD"
        if self.last_state == "FAST_BELOW" and new_state == "FAST_ABOVE":
            signal = "BUY"
        elif self.last_state == "FAST_ABOVE" and new_state == "FAST_BELOW":
            signal = "SELL"

        self.last_state = new_state
        return signal
