# Helper functions
"""Common helper functions for TradeArena."""

import pandas as pd


def format_number(value: float, prefix: str = "", suffix: str = "", decimals: int = 2) -> str:
    """Format a number with thousand separators and optional prefix/suffix."""
    if value is None:
        return "N/A"
    return f"{prefix}{value:,.{decimals}f}{suffix}"


def format_large_number(value: float, currency: str = "$") -> str:
    """Format large numbers to T/B/M/K notation."""
    if value is None:
        return "N/A"
    if abs(value) >= 1e12:
        return f"{currency}{value/1e12:.2f}T"
    if abs(value) >= 1e9:
        return f"{currency}{value/1e9:.2f}B"
    if abs(value) >= 1e6:
        return f"{currency}{value/1e6:.2f}M"
    if abs(value) >= 1e3:
        return f"{currency}{value/1e3:.2f}K"
    return f"{currency}{value:.2f}"


def pct_change_color(pct: float) -> str:
    """Return green or red hex color based on sign of pct change."""
    return "#00C87F" if pct >= 0 else "#FF3D5A"


def df_to_csv(df: pd.DataFrame) -> bytes:
    """Convert DataFrame to CSV bytes for download."""
    return df.to_csv(index=True).encode("utf-8")


def safe_get(d: dict, key: str, default=None):
    """Safely get a value from a dict."""
    return d.get(key, default) if d else default