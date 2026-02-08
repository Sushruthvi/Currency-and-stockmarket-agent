"""Country → currency, stock exchanges, and index tickers for the agent."""

# Country name variants (user input) → (currency_code, currency_name)
COUNTRY_CURRENCY = {
    "japan": ("JPY", "Japanese Yen"),
    "india": ("INR", "Indian Rupee"),
    "us": ("USD", "US Dollar"),
    "usa": ("USD", "US Dollar"),
    "united states": ("USD", "US Dollar"),
    "south korea": ("KRW", "South Korean Won"),
    "korea": ("KRW", "South Korean Won"),
    "china": ("CNY", "Chinese Yuan Renminbi"),
    "uk": ("GBP", "British Pound Sterling"),
    "united kingdom": ("GBP", "British Pound Sterling"),
    "britain": ("GBP", "British Pound Sterling"),
}

# For each country: list of (exchange_name, city, indices with yfinance ticker)
# Ticker format: ^SYMBOL or .SS for Shanghai etc.
COUNTRY_EXCHANGES = {
    "japan": [
        ("Tokyo Stock Exchange (TSE)", "Tokyo, Japan", ["^N225", "^TPX"]),  # Nikkei 225, TOPIX
    ],
    "india": [
        ("National Stock Exchange (NSE)", "Mumbai, India", ["^NSEI", "^CNXIT"]),  # Nifty 50, Nifty IT
        ("Bombay Stock Exchange (BSE)", "Mumbai, India", ["^BSESN"]),  # Sensex
    ],
    "us": [
        ("New York Stock Exchange (NYSE)", "New York, USA", ["^DJI", "^GSPC"]),  # Dow, S&P 500
        ("NASDAQ", "New York, USA", ["^IXIC"]),  # NASDAQ Composite
    ],
    "usa": [
        ("New York Stock Exchange (NYSE)", "New York, USA", ["^DJI", "^GSPC"]),
        ("NASDAQ", "New York, USA", ["^IXIC"]),
    ],
    "united states": [
        ("New York Stock Exchange (NYSE)", "New York, USA", ["^DJI", "^GSPC"]),
        ("NASDAQ", "New York, USA", ["^IXIC"]),
    ],
    "south korea": [
        ("Korea Exchange (KRX)", "Seoul, South Korea", ["^KS11", "^KQ11"]),  # KOSPI, KOSDAQ
    ],
    "korea": [
        ("Korea Exchange (KRX)", "Seoul, South Korea", ["^KS11", "^KQ11"]),
    ],
    "china": [
        ("Shanghai Stock Exchange (SSE)", "Shanghai, China", ["000001.SS", "^SSEC"]),
        ("Shenzhen Stock Exchange (SZSE)", "Shenzhen, China", ["399001.SZ"]),
    ],
    "uk": [
        ("London Stock Exchange (LSE)", "London, UK", ["^FTSE", "^FTMC"]),  # FTSE 100, FTSE 250
    ],
    "united kingdom": [
        ("London Stock Exchange (LSE)", "London, UK", ["^FTSE", "^FTMC"]),
    ],
    "britain": [
        ("London Stock Exchange (LSE)", "London, UK", ["^FTSE", "^FTMC"]),
    ],
}

# Human-readable index names for display (yfinance ticker -> name)
INDEX_NAMES = {
    "^N225": "Nikkei 225",
    "^TPX": "TOPIX",
    "^NSEI": "Nifty 50",
    "^CNXIT": "Nifty IT",
    "^BSESN": "BSE Sensex",
    "^DJI": "Dow Jones Industrial Average",
    "^GSPC": "S&P 500",
    "^IXIC": "NASDAQ Composite",
    "^KS11": "KOSPI",
    "^KQ11": "KOSDAQ",
    "000001.SS": "Shanghai Composite",
    "^SSEC": "Shanghai Composite (SSEC)",
    "399001.SZ": "Shenzhen Component",
    "^FTSE": "FTSE 100",
    "^FTMC": "FTSE 250",
}
