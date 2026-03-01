"""SMA and EMA calculation module for TradeArena."""

import pandas as pd


def add_sma(df: pd.DataFrame, periods: list = [20, 50]) -> pd.DataFrame:
    """Add Simple Moving Average columns for given periods."""
    df = df.copy()
    for period in periods:
        df[f"SMA_{period}"] = df["Close"].rolling(window=period).mean()
    return df


def add_ema(df: pd.DataFrame, periods: list = [12, 26]) -> pd.DataFrame:
    """Add Exponential Moving Average columns for given periods."""
    df = df.copy()
    for period in periods:
        df[f"EMA_{period}"] = df["Close"].ewm(span=period, adjust=False).mean()
    return df


def add_all_moving_averages(df: pd.DataFrame) -> pd.DataFrame:
    """Add all standard moving averages to dataframe."""
    df = add_sma(df, periods=[20, 50, 200])
    df = add_ema(df, periods=[12, 26])
    return df