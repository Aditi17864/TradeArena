"""Portfolio-level performance calculations for TradeArena."""

import pandas as pd


def get_portfolio_summary(df: pd.DataFrame) -> dict:
    """Calculate aggregate portfolio statistics from metrics DataFrame."""
    if df.empty:
        return {}

    total_invested = df["Invested"].sum()
    total_current = df["Current Value"].sum()
    total_pnl = df["P&L"].sum()
    total_pnl_pct = (total_pnl / total_invested * 100) if total_invested > 0 else 0
    best = df.loc[df["P&L %"].idxmax()] if not df.empty else None
    worst = df.loc[df["P&L %"].idxmin()] if not df.empty else None

    return {
        "total_invested": round(total_invested, 2),
        "total_current_value": round(total_current, 2),
        "total_pnl": round(total_pnl, 2),
        "total_pnl_pct": round(total_pnl_pct, 2),
        "best_performer": best["Symbol"] if best is not None else "—",
        "best_pnl_pct": round(best["P&L %"], 2) if best is not None else 0,
        "worst_performer": worst["Symbol"] if worst is not None else "—",
        "worst_pnl_pct": round(worst["P&L %"], 2) if worst is not None else 0,
        "position_count": len(df),
    }


def get_allocation_data(df: pd.DataFrame) -> pd.DataFrame:
    """Return allocation breakdown by current value."""
    if df.empty:
        return pd.DataFrame()
    total = df["Current Value"].sum()
    df = df.copy()
    df["Allocation %"] = (df["Current Value"] / total * 100).round(2)
    return df[["Symbol", "Current Value", "Allocation %"]]