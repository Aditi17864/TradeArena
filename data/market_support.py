"""US / NSE symbol handling for TradeArena."""

from config.settings import POPULAR_US_STOCKS, POPULAR_NSE_STOCKS


def format_symbol(symbol: str, market: str) -> str:
    """Append .NS suffix for Indian NSE stocks if not already present."""
    symbol = symbol.strip().upper()
    if market == "NSE":
        if not symbol.endswith(".NS"):
            symbol = f"{symbol}.NS"
    return symbol


def get_currency_symbol(market: str) -> str:
    """Return currency symbol based on market."""
    return "₹" if market == "NSE" else "$"


def get_popular_stocks(market: str) -> list:
    """Return list of popular stocks for given market."""
    return POPULAR_NSE_STOCKS if market == "NSE" else POPULAR_US_STOCKS


def detect_market(symbol: str) -> str:
    """Auto-detect market from symbol suffix."""
    return "NSE" if symbol.upper().endswith(".NS") else "US"


def get_exchange_label(market: str) -> str:
    """Return human-readable exchange label."""
    labels = {
        "US": "NASDAQ / NYSE",
        "NSE": "National Stock Exchange (India)",
    }
    return labels.get(market, "Unknown Exchange")# US / NSE symbol handling
