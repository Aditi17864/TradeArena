"""Dashboard page for TradeArena."""

import streamlit as st
from config.theme import CUSTOM_CSS
from config.settings import APP_NAME, MARKETS, PERIOD_OPTIONS
from components.sidebar import render_sidebar
from components.metrics_cards import render_stock_header, render_key_metrics
from components.charts import candlestick_chart, line_chart_with_ma
from data.fetch_data import fetch_stock_data, fetch_stock_info
from data.preprocess import clean_ohlcv, add_daily_returns
from data.market_support import format_symbol, get_currency_symbol, detect_market
from indicators.moving_averages import add_sma
from utils.helpers import df_to_csv
from utils.error_handling import show_empty_state

st.set_page_config(page_title=f"{APP_NAME} – Dashboard", page_icon="📊", layout="wide")
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
render_sidebar()

st.markdown("""
<h1 style="font-family: 'IBM Plex Mono', monospace; color: #FFFFFF; margin-bottom: 4px;">
    📊 Dashboard
</h1>
<p style="color: #8B9EC7; font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem;">
    Real-time stock data, charts, and key metrics
</p>
""", unsafe_allow_html=True)

# ── Controls ──────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns([2, 2, 2, 1])
with c1:
    market_label = st.selectbox("Market", list(MARKETS.keys()), key="dash_market")
    market = MARKETS[market_label]
with c2:
    default_sym = st.session_state.get("symbol", "AAPL")
    symbol_raw = st.text_input("Stock Symbol", value=default_sym, key="dash_symbol").strip().upper()
with c3:
    period_label = st.selectbox("Period", list(PERIOD_OPTIONS.keys()), index=3)
    period = PERIOD_OPTIONS[period_label]
with c4:
    st.markdown("<br>", unsafe_allow_html=True)
    load = st.button("🔄 Load", use_container_width=True)

symbol = format_symbol(symbol_raw, market)
currency = get_currency_symbol(market)

if symbol_raw and (load or "dash_loaded" not in st.session_state):
    st.session_state["dash_loaded"] = True
    with st.spinner(f"Fetching data for {symbol}…"):
        df = fetch_stock_data(symbol, period=period)
        info = fetch_stock_info(symbol)

    if df.empty:
        show_empty_state(f"No data returned for {symbol}. Check the symbol and try again.")
        st.stop()

    df = clean_ohlcv(df)
    df = add_daily_returns(df)
    df = add_sma(df, periods=[20, 50])

    company_name = info.get("longName") or info.get("shortName") or symbol
    render_stock_header(symbol, company_name, market)
    render_key_metrics(info, currency=currency)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Candlestick ──────────────────────────────────────────────────────────
    st.plotly_chart(candlestick_chart(df, symbol), use_container_width=True)

    # ── Line + MA ────────────────────────────────────────────────────────────
    st.plotly_chart(line_chart_with_ma(df, symbol), use_container_width=True)

    # ── Data Table + Download ─────────────────────────────────────────────────
    st.markdown("---")
    col_a, col_b = st.columns([3, 1])
    with col_a:
        st.markdown("#### 📋 Historical Data")
        st.dataframe(
            df[["Open", "High", "Low", "Close", "Volume", "Daily_Return"]].tail(30).round(2),
            use_container_width=True
        )
    with col_b:
        st.markdown("#### ⬇ Download")
        st.download_button(
            label="Download CSV",
            data=df_to_csv(df),
            file_name=f"{symbol}_{period}.csv",
            mime="text/csv",
            use_container_width=True
        )

        about = info.get("longBusinessSummary", "")
        if about:
            st.markdown("#### 🏢 About")
            st.markdown(f"""
            <p style="color: #8B9EC7; font-size: 0.78rem; font-family: 'Space Grotesk', sans-serif;
                      line-height: 1.6;">
                {about[:400]}...
            </p>
            """, unsafe_allow_html=True)
else:
    show_empty_state("Enter a stock symbol and click Load to view the dashboard.")