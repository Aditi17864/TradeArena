"""Data cleaning and transformation for TradeArena."""

import pandas as pd
import numpy as np


def clean_ohlcv(df: pd.DataFrame) -> pd.DataFrame:
    """Remove nulls, sort by date, and ensure correct dtypes."""
    if df.empty:
        return df
    df = df.dropna(subset=["Open", "High", "Low", "Close", "Volume"])
    df = df.sort_index()
    for col in ["Open", "High", "Low", "Close"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["Volume"] = pd.to_numeric(df["Volume"], errors="coerce").astype("int64")
    return df


def add_daily_returns(df: pd.DataFrame) -> pd.DataFrame:
    """Add daily percentage return column."""
    df = df.copy()
    df["Daily_Return"] = df["Close"].pct_change() * 100
    return df


def add_log_returns(df: pd.DataFrame) -> pd.DataFrame:
    """Add log return column."""
    df = df.copy()
    df["Log_Return"] = np.log(df["Close"] / df["Close"].shift(1))
    return df


def normalize_prices(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize closing prices to start at 100 for comparison."""
    df = df.copy()
    df["Normalized"] = (df["Close"] / df["Close"].iloc[0]) * 100
    return df


def filter_date_range(df: pd.DataFrame, start_date, end_date) -> pd.DataFrame:
    """Filter dataframe by date range."""
    mask = (df.index >= pd.Timestamp(start_date)) & (df.index <= pd.Timestamp(end_date))
    return df.loc[mask]


def resample_to_weekly(df: pd.DataFrame) -> pd.DataFrame:
    """Resample OHLCV data to weekly frequency."""
    return df.resample("W").agg({
        "Open": "first",
        "High": "max",
        "Low": "min",
        "Close": "last",
        "Volume": "sum"
    }).dropna()