"""Portfolio add/remove and P&L calculation for TradeArena."""

import streamlit as st
import pandas as pd
from data.fetch_data import get_current_price


def init_portfolio():
    """Initialize portfolio in session state if not exists."""
    if "portfolio" not in st.session_state:
        st.session_state["portfolio"] = []


def add_position(symbol: str, quantity: float, buy_price: float):
    """Add a stock position to the portfolio."""
    init_portfolio()
    # Check if symbol already exists, update if so
    for pos in st.session_state["portfolio"]:
        if pos["symbol"].upper() == symbol.upper():
            pos["quantity"] += quantity
            pos["buy_price"] = (
                (pos["buy_price"] * (pos["quantity"] - quantity) + buy_price * quantity)
                / pos["quantity"]
            )
            return
    st.session_state["portfolio"].append({
        "symbol": symbol.upper(),
        "quantity": quantity,
        "buy_price": buy_price,
    })


def remove_position(symbol: str):
    """Remove a stock position from the portfolio."""
    init_portfolio()
    st.session_state["portfolio"] = [
        p for p in st.session_state["portfolio"] if p["symbol"] != symbol.upper()
    ]


def clear_portfolio():
    """Clear all portfolio positions."""
    st.session_state["portfolio"] = []


def get_portfolio() -> list:
    """Return current portfolio list."""
    init_portfolio()
    return st.session_state["portfolio"]


def calculate_portfolio_metrics() -> pd.DataFrame:
    """
    Fetch current prices and compute P&L for all portfolio positions.
    Returns a DataFrame with metrics per position.
    """
    portfolio = get_portfolio()
    if not portfolio:
        return pd.DataFrame()

    rows = []
    for pos in portfolio:
        symbol = pos["symbol"]
        qty = pos["quantity"]
        buy_price = pos["buy_price"]
        current_price = get_current_price(symbol)

        invested = qty * buy_price
        current_value = qty * current_price
        pnl = current_value - invested
        pnl_pct = (pnl / invested * 100) if invested > 0 else 0

        rows.append({
            "Symbol": symbol,
            "Quantity": qty,
            "Buy Price": round(buy_price, 2),
            "Current Price": round(current_price, 2),
            "Invested": round(invested, 2),
            "Current Value": round(current_value, 2),
            "P&L": round(pnl, 2),
            "P&L %": round(pnl_pct, 2),
        })

    return pd.DataFrame(rows)