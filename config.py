SHEET_ID = "1JlJgkADRW5YiOcpv-KTtNNbLZrAZEngmQZ3HL7herFo"
CREDENTIALS_FILE = "credentials.json"
HEADERS = {"x-requested-with": "XMLHttpRequest"}
CHARTINK_SCAN_CLAUSE = """
[
    [0],["close"],["greater than equal"],[200],
    "and",
    [0],["close"],["less than equal"],[600],
    "and",
    [0],["rsi"],["greater than equal"],[40],
    "and",
    [0],["rsi"],["less than equal"],[50],
    "and",
    [0],["market_cap"],["greater than"],[5000],
    "and",
    [0],["beta"],["greater than"],[1]
]
"""