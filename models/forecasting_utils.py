"""Date transformation and forecasting helper utilities for TradeArena."""

import numpy as np
import pandas as pd


def dates_to_numeric(dates: pd.DatetimeIndex) -> np.ndarray:
    """Convert DatetimeIndex to numeric (ordinal) values for ML input."""
    return np.array([d.toordinal() for d in dates], dtype=float)


def generate_future_dates(last_date: pd.Timestamp, days: int) -> pd.DatetimeIndex:
    """Generate business day dates for future predictions."""
    future = pd.bdate_range(start=last_date + pd.Timedelta(days=1), periods=days)
    return future


def numeric_to_dates(numeric_array: np.ndarray) -> pd.DatetimeIndex:
    """Convert ordinal numeric array back to datetime index."""
    return pd.DatetimeIndex([pd.Timestamp.fromordinal(int(n)) for n in numeric_array])