"""MACD (Moving Average Convergence Divergence) calculation for TradeArena."""

import pandas as pd
from config.settings import MACD_FAST, MACD_SLOW, MACD_SIGNAL


def calculate_macd(
    df: pd.DataFrame,
    fast: int = MACD_FAST,
    slow: int = MACD_SLOW,
    signal: int = MACD_SIGNAL,
) -> pd.DataFrame:
    """
    Calculate MACD line, Signal line, and Histogram.
    Adds MACD, MACD_Signal, MACD_Hist columns to dataframe.
    """
    df = df.copy()
    ema_fast = df["Close"].ewm(span=fast, adjust=False).mean()
    ema_slow = df["Close"].ewm(span=slow, adjust=False).mean()

    df["MACD"] = ema_fast - ema_slow
    df["MACD_Signal"] = df["MACD"].ewm(span=signal, adjust=False).mean()
    df["MACD_Hist"] = df["MACD"] - df["MACD_Signal"]

    return df


def get_macd_signal(df: pd.DataFrame) -> str:
    """Return Buy/Sell signal based on latest MACD crossover."""
    if len(df) < 2:
        return "Insufficient data"
    latest = df["MACD"].iloc[-1]
    signal = df["MACD_Signal"].iloc[-1]
    prev_macd = df["MACD"].iloc[-2]
    prev_signal = df["MACD_Signal"].iloc[-2]

    if prev_macd <= prev_signal and latest > signal:
        return "🟢 Bullish Crossover – BUY Signal"
    elif prev_macd >= prev_signal and latest < signal:
        return "🔴 Bearish Crossover – SELL Signal"
    elif latest > signal:
        return "🟢 MACD above Signal – Bullish"
    else:
        return "🔴 MACD below Signal – Bearish"