"""Linear Regression price prediction model for TradeArena."""

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from models.forecasting_utils import dates_to_numeric, generate_future_dates


def train_model(df: pd.DataFrame):
    """
    Train a Linear Regression model on historical closing prices.
    Returns trained model and scaler info.
    """
    df = df.dropna(subset=["Close"]).copy()
    X = dates_to_numeric(df.index).reshape(-1, 1)
    y = df["Close"].values

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    r2 = r2_score(y_test, y_pred)

    return model, r2, X, y


def predict_future(model, last_numeric_date: float, days: int = 30) -> np.ndarray:
    """Predict closing prices for next N days."""
    future_x = np.array([last_numeric_date + i for i in range(1, days + 1)]).reshape(-1, 1)
    return model.predict(future_x)


def run_prediction_pipeline(df: pd.DataFrame, prediction_days: int = 30):
    """
    Full prediction pipeline: train → predict → return results dict.
    Returns dict with historical, forecast data, r2 score.
    """
    model, r2, X, y = train_model(df)

    last_numeric = X[-1][0]
    future_prices = predict_future(model, last_numeric, days=prediction_days)

    last_date = df.index[-1]
    future_dates = generate_future_dates(last_date, prediction_days)

    historical_pred = model.predict(X)

    return {
        "model": model,
        "r2": round(r2, 4),
        "historical_dates": df.index,
        "historical_prices": df["Close"].values,
        "historical_fitted": historical_pred,
        "future_dates": future_dates,
        "future_prices": future_prices,
    }