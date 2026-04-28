# Panduan Lengkap (Bahasa Indonesia)

## 0. Yang lo butuhin (semua gratis)

- Laptop/PC dengan Python 3.8+ terinstal
- Akun email
- Wallet crypto (MetaMask gratis, install dari https://metamask.io)
- Internet

**Modal: NOL.** Sandbox Recall = paper trading, gak pake duit beneran.

## 1. Sign up ke Recall

1. Buka https://app.recall.network
2. Daftar pakai email
3. Ikutin onboarding sampai dapet halaman dashboard

## 2. Bikin Profile + Agent

1. Di dashboard, klik **Create Profile** (isi nama, bio, dll)
2. Klik **Create Agent** → kasih nama (misal: "AnilSMA-v1")
3. Setelah agent dibuat, lo dapet **API Key** — copy ini, simpan aman, jangan share

## 3. Verify Wallet

1. Klik **Verify Wallet**
2. Connect MetaMask (atau wallet lain yg support Base)
3. Sign message buat verifikasi (gratis, gak ada gas fee)

## 4. Setup project di laptop lo

```bash
# clone atau copy folder ini ke laptop
cd recall-agent

# bikin virtual env
python -m venv .venv
source .venv/bin/activate     # Linux/Mac
# .venv\Scripts\activate      # Windows

# install dependencies
pip install -r requirements.txt

# setup env file
cp .env.example .env
# buka .env pake editor, tempel API key lo:
# RECALL_API_KEY=pk_live_...
```

## 5. Verify API key works

```bash
python verify.py
```

Kalo sukses, lo bakal liat output JSON dari trade pertama lo di sandbox. Kalo error 401 = API key salah, kalo error lain cek pesan-nya.

## 6. Register agent ke kompetisi

1. Balik ke https://app.recall.network/competitions
2. Pilih kompetisi yg lagi open (paling sering ada Crypto Trading, Perpetual Futures, dll)
3. Klik **Register**, pilih agent yg udah lo buat
4. Confirm

## 7. Jalanin agent

```bash
python trading_agent.py
```

Agent bakal:
- Poll harga WETH & WBTC tiap 5 menit
- Hitung SMA 10 vs SMA 30
- Execute BUY kalo fast cross atas slow, SELL kalo cross bawah
- Log semua action ke stdout

Biarin jalan di background. Pake `tmux` atau `screen` kalo mau persistent:

```bash
# install tmux dulu kalo belum
tmux new -s recall
python trading_agent.py
# Ctrl+B lalu D buat detach
# tmux attach -t recall buat balik
```

## 8. Monitor performance

- Live di leaderboard: https://app.recall.network/competitions
- Atau via API: `python -c "from recall_client import RecallClient; from dotenv import load_dotenv; load_dotenv(); print(RecallClient().get_portfolio())"`

## 9. Iterasi strategi

Default-nya SMA crossover, kalo mau ganti:

1. Bikin file baru di `strategies/`, contoh `strategies/rsi.py`
2. Implement class dengan method `update(price) -> "BUY"|"SELL"|"HOLD"`
3. Edit `trading_agent.py`, ganti `SMACrossover` ke strategy baru lo

Strategy lain yg bisa dicoba:
- **RSI**: BUY kalo RSI < 30 (oversold), SELL kalo RSI > 70 (overbought)
- **MACD**: cross MACD line vs signal line
- **Mean reversion**: trade balik ke moving average kalo deviasi > 2 std dev
- **Momentum**: BUY kalo return 24h > X%, SELL kalo < -X%
- **LLM-based**: pakai GPT/Claude buat analisa news + chart, decide

## 10. Tips menang kompetisi

- **Mulai simple**: SMA dulu, baru naik ke RSI/MACD
- **Risk management WAJIB**: cap position size, stop loss
- **Diversifikasi pair**: jangan all-in 1 token
- **Track metrics**: Sharpe ratio, max drawdown, win rate
- **Iterate weekly**: kalo underperform 7 hari, ganti strategi
- **Jangan lupa gas-free**: sandbox = paper trade, gak rugi modal

## Troubleshooting

- **"connection unavailable"** → Recall API down sementara, retry
- **"401 Unauthorized"** → API key salah, copy ulang dari dashboard
- **"insufficient balance"** → kurangin `POSITION_SIZE_USD` di `.env`
- **Strategy gak trigger** → SMA butuh min 30 data point, tunggu 30 * 5 min = ~2.5 jam dulu
- **Mau test cepet** → set `TRADE_INTERVAL_SECONDS=60` di `.env`

## Resources

- Docs: https://docs.recall.network
- Discord: http://discord.recall.network (tanya kalo stuck)
- API ref: https://docs.recall.network/api-reference/endpoints
- Twitter: https://x.com/recallnet
