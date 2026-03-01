"""Volatility and returns calculation for TradeArena."""

import pandas as pd
import numpy as np


def calculate_volatility(df: pd.DataFrame, window: int = 20) -> pd.DataFrame:
    """Calculate rolling annualized volatility."""
    df = df.copy()
    df["Daily_Return"] = df["Close"].pct_change()
    df["Volatility"] = df["Daily_Return"].rolling(window=window).std() * np.sqrt(252) * 100
    return df


def calculate_bollinger_bands(df: pd.DataFrame, window: int = 20, num_std: float = 2.0) -> pd.DataFrame:
    """Calculate Bollinger Bands (Upper, Middle, Lower)."""
    df = df.copy()
    df["BB_Mid"] = df["Close"].rolling(window=window).mean()
    rolling_std = df["Close"].rolling(window=window).std()
    df["BB_Upper"] = df["BB_Mid"] + (rolling_std * num_std)
    df["BB_Lower"] = df["BB_Mid"] - (rolling_std * num_std)
    return df


def get_annualized_stats(df: pd.DataFrame) -> dict:
    """Return annualized return, volatility, and Sharpe Ratio (risk-free=0)."""
    daily_ret = df["Close"].pct_change().dropna()
    ann_return = daily_ret.mean() * 252 * 100
    ann_vol = daily_ret.std() * np.sqrt(252) * 100
    sharpe = (daily_ret.mean() / daily_ret.std()) * np.sqrt(252) if daily_ret.std() != 0 else 0
    return {
        "annualized_return": round(ann_return, 2),
        "annualized_volatility": round(ann_vol, 2),
        "sharpe_ratio": round(sharpe, 2),
    }