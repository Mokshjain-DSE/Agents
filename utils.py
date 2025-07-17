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
