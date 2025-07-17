import gspread
from oauth2client.service_account import ServiceAccountCredentials
from config import SHEET_ID, CREDENTIALS_FILE

def get_sheet(sheet_name):
    scope = ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name(CREDENTIALS_FILE, scope)
    client = gspread.authorize(creds)
    spreadsheet = client.open_by_key(SHEET_ID)
    try:
        return spreadsheet.worksheet(sheet_name)
    except:
        return spreadsheet.add_worksheet(title=sheet_name, rows="1000", cols="20")

def update_historical_log(df):
    sheet = get_sheet("Historical_Log")
    df.insert(0, "Date", pd.Timestamp.today().strftime("%Y-%m-%d"))
    sheet.append_rows(df.values.tolist(), value_input_option="USER_ENTERED")

def update_trade_manager(df):
    sheet = get_sheet("Trade_Manager")
    df_trade = df.copy()
    df_trade['Current Price'] = ''
    df_trade['P&L %'] = ''
    df_trade['Exit Status'] = ''
    df_trade['Remarks'] = ''
    sheet.clear()
    sheet.update([df_trade.columns.values.tolist()] + df_trade.values.tolist())

# -------------------------
# utils/nse_price.py
# -------------------------
import requests
import time

def get_nse_price(symbol):
    try:
        url = f'https://www.nseindia.com/api/quote-equity?symbol={symbol.upper()}'
        headers = {"User-Agent": "Mozilla/5.0", "Referer": "https://www.nseindia.com/"}
        session = requests.Session()
        session.get("https://www.nseindia.com", headers=headers)
        response = session.get(url, headers=headers)
        if response.status_code == 200:
            return float(response.json()['priceInfo']['lastPrice'])
    except:
        pass
    return None
