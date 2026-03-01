"""yfinance data retrieval module for TradeArena."""

import yfinance as yf
import pandas as pd
from utils.error_handling import handle_fetch_error


def fetch_stock_data(symbol: str, period: str = "1y", interval: str = "1d") -> pd.DataFrame:
    """Fetch historical OHLCV data for a stock symbol."""
    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(period=period, interval=interval)
        if df.empty:
            raise ValueError(f"No data found for symbol: {symbol}")
        df.index = pd.to_datetime(df.index)
        df.index = df.index.tz_localize(None)
        return df
    except Exception as e:
        handle_fetch_error(symbol, e)
        return pd.DataFrame()


def fetch_stock_info(symbol: str) -> dict:
    """Fetch stock metadata and company info."""
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info
        return info
    except Exception as e:
        handle_fetch_error(symbol, e)
        return {}


def fetch_multiple_stocks(symbols: list, period: str = "1y") -> dict:
    """Fetch closing prices for multiple stock symbols."""
    data = {}
    for sym in symbols:
        df = fetch_stock_data(sym, period=period)
        if not df.empty:
            data[sym] = df["Close"]
    return data


def get_current_price(symbol: str) -> float:
    """Get the most recent closing price."""
    try:
        ticker = yf.Ticker(symbol)
        todays_data = ticker.history(period="1d")
        if todays_data.empty:
            return 0.0
        return round(todays_data["Close"].iloc[-1], 2)
    except Exception:
        return 0.0