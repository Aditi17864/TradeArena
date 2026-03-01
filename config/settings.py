"""App configuration & constants for TradeArena."""

APP_NAME = "TradeArena"
APP_SUBTITLE = "Advanced Stock Market Analytics Platform"
APP_VERSION = "1.0.0"

# Default stock symbols
DEFAULT_US_STOCK = "AAPL"
DEFAULT_IN_STOCK = "RELIANCE.NS"

# Data fetch defaults
DEFAULT_PERIOD = "1y"
DEFAULT_INTERVAL = "1d"

PERIOD_OPTIONS = {
    "1 Month": "1mo",
    "3 Months": "3mo",
    "6 Months": "6mo",
    "1 Year": "1y",
    "2 Years": "2y",
    "5 Years": "5y",
}

# Technical indicator settings
RSI_PERIOD = 14
RSI_OVERBOUGHT = 70
RSI_OVERSOLD = 30

MACD_FAST = 12
MACD_SLOW = 26
MACD_SIGNAL = 9

MA_SHORT = 20
MA_LONG = 50

# ML settings
PREDICTION_DAYS = 30

# Market options
MARKETS = {
    "🇺🇸 US Market": "US",
    "🇮🇳 India NSE": "NSE",
}

# Popular stocks by market
POPULAR_US_STOCKS = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "NVDA", "META", "NFLX"]
POPULAR_NSE_STOCKS = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "WIPRO.NS", "ITC.NS"]