"""Plotly chart templates for TradeArena."""

import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
from config.theme import CHART_LAYOUT, COLORS


def _apply_layout(fig: go.Figure, title: str = "") -> go.Figure:
    """Apply TradeArena dark theme to a plotly figure."""
    layout = CHART_LAYOUT.copy()
    if title:
        layout["title"] = {"text": title, "font": {"size": 16, "color": COLORS["accent_green"]}}
    fig.update_layout(**layout)
    return fig


def candlestick_chart(df: pd.DataFrame, symbol: str) -> go.Figure:
    """Create an interactive candlestick chart with volume subplot."""
    fig = make_subplots(
        rows=2, cols=1, shared_xaxes=True,
        vertical_spacing=0.03,
        row_heights=[0.75, 0.25]
    )

    fig.add_trace(go.Candlestick(
        x=df.index,
        open=df["Open"], high=df["High"],
        low=df["Low"], close=df["Close"],
        name=symbol,
        increasing_line_color=COLORS["accent_green"],
        decreasing_line_color=COLORS["accent_red"],
        increasing_fillcolor=COLORS["accent_green"],
        decreasing_fillcolor=COLORS["accent_red"],
    ), row=1, col=1)

    colors = [COLORS["accent_green"] if c >= o else COLORS["accent_red"]
              for c, o in zip(df["Close"], df["Open"])]
    fig.add_trace(go.Bar(
        x=df.index, y=df["Volume"],
        name="Volume", marker_color=colors, opacity=0.7,
    ), row=2, col=1)

    fig = _apply_layout(fig, f"{symbol} – Price & Volume")
    fig.update_xaxes(rangeslider_visible=False)
    fig.update_yaxes(title_text="Price", row=1, col=1)
    fig.update_yaxes(title_text="Volume", row=2, col=1)
    return fig


def line_chart_with_ma(df: pd.DataFrame, symbol: str) -> go.Figure:
    """Line chart with SMA 20 and SMA 50 overlays."""
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df.index, y=df["Close"],
        name="Close", line=dict(color=COLORS["accent_blue"], width=1.5)
    ))

    if "SMA_20" in df.columns:
        fig.add_trace(go.Scatter(
            x=df.index, y=df["SMA_20"],
            name="SMA 20", line=dict(color=COLORS["accent_yellow"], width=1.2, dash="dot")
        ))

    if "SMA_50" in df.columns:
        fig.add_trace(go.Scatter(
            x=df.index, y=df["SMA_50"],
            name="SMA 50", line=dict(color="#FF8C00", width=1.2, dash="dash")
        ))

    return _apply_layout(fig, f"{symbol} – Close Price & Moving Averages")


def rsi_chart(df: pd.DataFrame) -> go.Figure:
    """RSI chart with overbought/oversold bands."""
    fig = go.Figure()

    fig.add_hrect(y0=70, y1=100, fillcolor=COLORS["accent_red"], opacity=0.07, line_width=0)
    fig.add_hrect(y0=0, y1=30, fillcolor=COLORS["accent_green"], opacity=0.07, line_width=0)

    fig.add_hline(y=70, line_dash="dot", line_color=COLORS["accent_red"], annotation_text="Overbought (70)")
    fig.add_hline(y=30, line_dash="dot", line_color=COLORS["accent_green"], annotation_text="Oversold (30)")

    fig.add_trace(go.Scatter(
        x=df.index, y=df["RSI"],
        name="RSI", line=dict(color="#9B5DE5", width=1.5)
    ))

    fig.update_yaxes(range=[0, 100])
    return _apply_layout(fig, "RSI (14)")


def macd_chart(df: pd.DataFrame) -> go.Figure:
    """MACD chart with signal and histogram."""
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True, vertical_spacing=0.05)

    fig.add_trace(go.Scatter(
        x=df.index, y=df["MACD"],
        name="MACD", line=dict(color=COLORS["accent_blue"], width=1.5)
    ), row=1, col=1)

    fig.add_trace(go.Scatter(
        x=df.index, y=df["MACD_Signal"],
        name="Signal", line=dict(color=COLORS["accent_red"], width=1.5, dash="dot")
    ), row=1, col=1)

    colors = [COLORS["accent_green"] if v >= 0 else COLORS["accent_red"] for v in df["MACD_Hist"]]
    fig.add_trace(go.Bar(
        x=df.index, y=df["MACD_Hist"],
        name="Histogram", marker_color=colors, opacity=0.7
    ), row=2, col=1)

    fig = _apply_layout(fig, "MACD (12, 26, 9)")
    return fig


def volatility_chart(df: pd.DataFrame) -> go.Figure:
    """Rolling volatility chart."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df.index, y=df["Volatility"],
        name="Volatility (Annualized %)",
        fill="tozeroy",
        line=dict(color=COLORS["accent_yellow"], width=1.5),
        fillcolor="rgba(255,215,0,0.1)"
    ))
    return _apply_layout(fig, "Rolling 20-Day Annualized Volatility")


def daily_returns_chart(df: pd.DataFrame) -> go.Figure:
    """Daily returns bar chart."""
    fig = go.Figure()
    colors = [COLORS["accent_green"] if v >= 0 else COLORS["accent_red"] for v in df["Daily_Return"]]
    fig.add_trace(go.Bar(
        x=df.index, y=df["Daily_Return"],
        name="Daily Return %", marker_color=colors
    ))
    return _apply_layout(fig, "Daily Returns (%)")


def comparison_chart(data_dict: dict) -> go.Figure:
    """Multi-stock normalized price comparison chart."""
    fig = go.Figure()
    palette = [COLORS["accent_blue"], COLORS["accent_green"], COLORS["accent_yellow"], COLORS["accent_red"]]
    for i, (symbol, series) in enumerate(data_dict.items()):
        normalized = (series / series.iloc[0]) * 100
        fig.add_trace(go.Scatter(
            x=series.index, y=normalized,
            name=symbol, line=dict(color=palette[i % len(palette)], width=1.8)
        ))
    fig.update_yaxes(title_text="Normalized Value (Base=100)")
    return _apply_layout(fig, "Normalized Price Comparison")


def prediction_chart(result: dict, symbol: str) -> go.Figure:
    """Forecast chart with historical prices and future prediction."""
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=result["historical_dates"], y=result["historical_prices"],
        name="Historical", line=dict(color=COLORS["accent_blue"], width=1.5)
    ))

    fig.add_trace(go.Scatter(
        x=result["historical_dates"], y=result["historical_fitted"],
        name="Fitted (Linear)", line=dict(color=COLORS["accent_yellow"], width=1, dash="dot")
    ))

    fig.add_trace(go.Scatter(
        x=result["future_dates"], y=result["future_prices"],
        name="Forecast (30d)",
        line=dict(color=COLORS["accent_green"], width=2, dash="dash"),
        mode="lines+markers",
        marker=dict(size=4)
    ))

    fig.add_vline(
        x=result["historical_dates"][-1],
        line_dash="dot", line_color=COLORS["text_secondary"],
        annotation_text="Forecast Start"
    )

    return _apply_layout(fig, f"{symbol} – AI Price Forecast (Linear Regression)")


def correlation_heatmap(corr_df: pd.DataFrame) -> go.Figure:
    """Correlation matrix heatmap."""
    fig = go.Figure(data=go.Heatmap(
        z=corr_df.values,
        x=corr_df.columns.tolist(),
        y=corr_df.index.tolist(),
        colorscale=[[0, COLORS["accent_red"]], [0.5, "#1E2D50"], [1, COLORS["accent_green"]]],
        zmin=-1, zmax=1,
        text=corr_df.round(2).values,
        texttemplate="%{text}",
    ))
    return _apply_layout(fig, "Correlation Matrix")