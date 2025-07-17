from config import SHEET_ID
from screener.chartink import fetch_chartink_data
from sheets.google_sync import update_historical_log, update_trade_manager
from trade.trade_manager import update_live_trade_sheet

def main():
    print("\n✅ Starting Equity Tracker Workflow")

    df = fetch_chartink_data()
    if df is not None:
        update_historical_log(df)
        update_trade_manager(df)
        update_live_trade_sheet()
    else:
        print("❌ Failed to fetch data from Chartink")

if __name__ == "__main__":
    main()
