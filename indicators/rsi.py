"""RSI (Relative Strength Index) calculation for TradeArena."""

import pandas as pd
from config.settings import RSI_PERIOD


def calculate_rsi(df: pd.DataFrame, period: int = RSI_PERIOD) -> pd.DataFrame:
    """
    Calculate RSI using Wilder's smoothing method.
    Returns dataframe with RSI column added.
    """
    df = df.copy()
    delta = df["Close"].diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(com=period - 1, min_periods=period).mean()
    avg_loss = loss.ewm(com=period - 1, min_periods=period).mean()

    rs = avg_gain / avg_loss
    df["RSI"] = 100 - (100 / (1 + rs))

    return df


def get_rsi_signal(rsi_value: float) -> str:
    """Return Buy/Sell/Neutral signal based on RSI value."""
    if rsi_value < 30:
        return "🟢 Oversold – Potential BUY"
    elif rsi_value > 70:
        return "🔴 Overbought – Potential SELL"
    else:
        return "🟡 Neutral"