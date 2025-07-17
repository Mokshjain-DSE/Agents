import requests
import pandas as pd
from config import HEADERS, CHARTINK_SCAN_CLAUSE

def fetch_chartink_data():
    url = 'https://chartink.com/screener/process'
    response = requests.post(url, data={'scan_clause': CHARTINK_SCAN_CLAUSE}, headers=HEADERS)
    if response.status_code == 200:
        data = response.json()['data']
        df = pd.DataFrame(data)
        df = df[['nsecode', 'name', 'close', 'rsi', 'beta']]
        df.columns = ['Symbol', 'Company Name', 'Price', 'RSI', 'Beta']
        df['Target Price (2%)'] = (df['Price'] * 1.02).round(2)
        df['Stop Loss (1.5%)'] = (df['Price'] * 0.985).round(2)
        return df
    return None
