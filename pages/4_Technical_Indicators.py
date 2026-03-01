"""Technical Indicators page for TradeArena."""

import streamlit as st
from config.theme import CUSTOM_CSS
from config.settings import APP_NAME, MARKETS, PERIOD_OPTIONS
from components.sidebar import render_sidebar
from components.charts import rsi_chart, macd_chart, volatility_chart, daily_returns_chart, line_chart_with_ma
from data.fetch_data import fetch_stock_data
from data.preprocess import clean_ohlcv, add_daily_returns
from data.market_support import format_symbol
from indicators.moving_averages import add_sma, add_ema
from indicators.rsi import calculate_rsi, get_rsi_signal
from indicators.macd import calculate_macd, get_macd_signal
from indicators.volatility import calculate_volatility, get_annualized_stats
from utils.error_handling import show_empty_state

st.set_page_config(page_title=f"{APP_NAME} – Indicators", page_icon="📈", layout="wide")
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
render_sidebar()

st.markdown("""
<h1 style="font-family: 'IBM Plex Mono', monospace; color: #FFFFFF;">📈 Technical Indicators</h1>
<p style="color: #8B9EC7; font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem;">
    RSI · MACD · EMA · Volatility · Daily Returns
</p>
""", unsafe_allow_html=True)

# ── Controls ──────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns([2, 2, 2, 1])
with c1:
    market_label = st.selectbox("Market", list(MARKETS.keys()))
    market = MARKETS[market_label]
with c2:
    default = st.session_state.get("symbol", "AAPL")
    sym_raw = st.text_input("Stock Symbol", value=default).strip().upper()
with c3:
    period_label = st.selectbox("Period", list(PERIOD_OPTIONS.keys()), index=3)
    period = PERIOD_OPTIONS[period_label]
with c4:
    st.markdown("<br>", unsafe_allow_html=True)
    load = st.button("🔄 Load", use_container_width=True)

symbol = format_symbol(sym_raw, market)

if sym_raw and (load or st.session_state.get("tech_loaded")):
    st.session_state["tech_loaded"] = True
    with st.spinner(f"Computing indicators for {symbol}…"):
        df = fetch_stock_data(symbol, period=period)

    if df.empty:
        show_empty_state(f"No data for {symbol}.")
        st.stop()

    df = clean_ohlcv(df)
    df = add_daily_returns(df)
    df = add_sma(df, [20, 50])
    df = add_ema(df, [12, 26])
    df = calculate_rsi(df)
    df = calculate_macd(df)
    df = calculate_volatility(df)
    df = df.dropna(subset=["RSI"])

    # ── Summary signals ───────────────────────────────────────────────────
    stats = get_annualized_stats(df)
    rsi_val = df["RSI"].iloc[-1]
    macd_sig = get_macd_signal(df)
    rsi_sig = get_rsi_signal(rsi_val)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("RSI (14)", f"{rsi_val:.2f}", help="< 30 = Oversold | > 70 = Overbought")
    with c2:
        st.metric("Ann. Return", f"{stats['annualized_return']:+.2f}%")
    with c3:
        st.metric("Ann. Volatility", f"{stats['annualized_volatility']:.2f}%")
    with c4:
        st.metric("Sharpe Ratio", f"{stats['sharpe_ratio']:.2f}")

    st.info(f"**RSI Signal:** {rsi_sig}  |  **MACD Signal:** {macd_sig}")

    # ── Moving Averages ───────────────────────────────────────────────────
    st.markdown("---")
    st.plotly_chart(line_chart_with_ma(df, symbol), use_container_width=True)

    # ── RSI ───────────────────────────────────────────────────────────────
    st.plotly_chart(rsi_chart(df), use_container_width=True)

    # ── MACD ─────────────────────────────────────────────────────────────
    st.plotly_chart(macd_chart(df), use_container_width=True)

    # ── Volatility + Returns ──────────────────────────────────────────────
    col_a, col_b = st.columns(2)
    with col_a:
        st.plotly_chart(volatility_chart(df.dropna(subset=["Volatility"])), use_container_width=True)
    with col_b:
        st.plotly_chart(daily_returns_chart(df.dropna(subset=["Daily_Return"])), use_container_width=True)
else:
    show_empty_state("Enter a stock symbol and click Load to view technical indicators.")