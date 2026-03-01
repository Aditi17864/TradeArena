"""Stock symbol validation for TradeArena."""

import re
import yfinance as yf


def is_valid_symbol_format(symbol: str) -> bool:
    """Check if symbol matches expected format (letters, optional .NS/.BO suffix)."""
    pattern = r'^[A-Za-z0-9]{1,10}(\.(NS|BO|L|TO|AX|HK))?$'
    return bool(re.match(pattern, symbol.strip()))


def symbol_exists(symbol: str) -> bool:
    """Verify that a symbol returns valid data from yfinance."""
    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period="5d")
        return not hist.empty
    except Exception:
        return False


def validate_stock_symbol(symbol: str) -> tuple:
    """
    Full validation pipeline.
    Returns (is_valid: bool, error_message: str)
    """
    symbol = symbol.strip().upper()

    if not symbol:
        return False, "Please enter a stock symbol."

    if not is_valid_symbol_format(symbol):
        return False, f"'{symbol}' doesn't look like a valid symbol. Try AAPL, RELIANCE.NS, etc."

    if not symbol_exists(symbol):
        return False, f"No data found for '{symbol}'. Check the symbol and try again."

    return True, ""


def validate_portfolio_inputs(symbol: str, quantity: float, buy_price: float) -> tuple:
    """Validate portfolio entry inputs."""
    if not symbol:
        return False, "Symbol is required."
    if quantity <= 0:
        return False, "Quantity must be greater than zero."
    if buy_price <= 0:
        return False, "Buy price must be greater than zero."
    return True, ""