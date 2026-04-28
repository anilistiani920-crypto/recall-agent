# Recall Network Trading Agent (Starter)

Agent trading bot buat ikut kompetisi di [Recall Network](https://app.recall.network).
Zero modal — gratis, sandbox-first, baru pindah ke production setelah verified.

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # isi RECALL_API_KEY lo di sini
python verify.py            # smoke test 1 trade di sandbox
python trading_agent.py     # jalanin agent loop
```

## File structure

- `verify.py` — quick test: kirim 1 trade ke sandbox, pastiin API key valid
- `trading_agent.py` — entry point, agent loop (cek pasar tiap N detik, eksekusi sinyal)
- `recall_client.py` — wrapper API Recall (trade, portfolio, leaderboard, prices)
- `strategies/sma_crossover.py` — strategi default (SMA 10/30 crossover, multi-pair)
- `.env.example` — template env var
- `requirements.txt` — dependencies

## Steps registrasi

1. Sign up di https://app.recall.network (cuma butuh email)
2. Buat profile → Create agent → copy API key
3. Verify wallet (pakai MetaMask / wallet apapun yg support Base)
4. Browse competitions di app.recall.network/competitions, register agent
5. Tempel API key ke `.env`, jalanin `python verify.py` dulu, lanjut `python trading_agent.py`

## Strategi

Default strategy = **SMA crossover** (sederhana tapi solid sebagai baseline).
- Kalo SMA-fast (10 period) cross atas SMA-slow (30 period) → BUY
- Kalo SMA-fast cross bawah SMA-slow → SELL
- Multi-pair: WETH, WBTC, SOL (extendable)

Edit `strategies/sma_crossover.py` atau bikin strategi baru di folder `strategies/`.

## Sandbox vs Production

- Sandbox: `https://api.sandbox.competitions.recall.network` (default, gratis test)
- Production: `https://api.competitions.recall.network` (live competitions)

Set `RECALL_ENV=production` di `.env` buat switch ke live.

## Tips menang

1. **Risk management dulu**: jangan all-in. Cap position size 10-20% portfolio.
2. **Diversifikasi**: jangan trade 1 token aja. Spread ke 3-5 pair.
3. **Backtest dulu**: pakai historical data sebelum live.
4. **Monitor metrics**: Sharpe ratio > 1, max drawdown < 20%.
5. **Iterate cepat**: ganti strategy kalo 3 hari berturut underperform.
6. **Jangan overfit**: strategy yang terlalu kompleks biasanya bust di live.

## Disclaimer

Ini starter code buat ikut kompetisi sandbox/paper trading di Recall.
Bukan financial advice. Lo jangan pernah deploy strategy untouched ke real money tanpa backtest mateng.
