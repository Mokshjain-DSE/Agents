# equity_tracker/
# Project: Equity Tracker for Rotational Trading Strategy

## 📝 Description
A modular trading assistant for daily rotational equity trading in Indian markets based on:
- Market Cap > ₹5000 Cr
- Beta > 1
- RSI between 40 and 50
- Price range ₹200–₹600

It:
- Pulls live stock picks from Chartink
- Logs each day’s filtered results to Google Sheets
- Tracks trades in a Trade Manager sheet
- Fetches real-time prices from NSE
- Computes P&L and trade exit status

---

## 🗂️ Folder Structure
```
📂 equity_tracker/
├── main.py                  # Main orchestrator
├── config.py                # Constants and config values
├── screener/chartink.py     # Chartink screener logic
├── sheets/google_sync.py    # Google Sheets sync helpers
├── trade/trade_manager.py   # Trade update + P&L logic
└── utils/nse_price.py       # Live NSE price fetcher
```

---

## 🔧 Setup Instructions

### 1. 📦 Install Requirements
```bash
pip install -r requirements.txt
```

### 2. 🔑 Google Sheets Credentials
- Create a project in Google Cloud Console
- Enable Google Sheets & Drive APIs
- Download `credentials.json` file
- Place it in the root folder

### 3. 🧪 Run
```bash
python main.py
```

---

## 🛠 requirements.txt
```
gspread
oauth2client
pandas
requests
schedule
```

---

## ✅ Features
- Automatically logs daily screener results
- Manages trade lifecycle from entry to exit
- Calculates real-time profit/loss
- Modular for reuse and extension

---

## ⏰ Cron Job Setup (Optional)
To run daily at 9:20 AM (Linux/Mac):
```bash
crontab -e
```
Then add:
```
20 9 * * 1-5 /usr/bin/python3 /your/path/to/main.py
```

---

## 📈 Future Add-ons
- Telegram alert integration
- Backtesting past trades
- Portfolio performance dashboard
