import pandas as pd
from sheets.google_sync import get_sheet
from utils.nse_price import get_nse_price
import time

def update_live_trade_sheet():
    sheet = get_sheet("Trade_Manager")
    data = sheet.get_all_records()
    df = pd.DataFrame(data)

    for i, row in df.iterrows():
        symbol = row['Symbol']
        entry = float(row['Entry Price'])
        target = float(row['Target Price (2%)'])
        stop = float(row['Stop Loss (1.5%)'])

        current = get_nse_price(symbol)
        time.sleep(1.5)

        if current:
            pnl = round(((current - entry) / entry) * 100, 2)
            if current >= target:
                status = "Hit Target"
            elif current <= stop:
                status = "Hit SL"
            else:
                status = "Open"
        else:
            current = ''
            pnl = ''
            status = 'Data Not Found'

        df.at[i, 'Current Price'] = current
        df.at[i, 'P&L %'] = pnl
        df.at[i, 'Exit Status'] = status

    sheet.clear()
    sheet.update([df.columns.values.tolist()] + df.values.tolist())
