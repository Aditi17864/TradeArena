"""Home page for TradeArena."""

import streamlit as st
from config.theme import CUSTOM_CSS
from config.settings import APP_NAME, APP_SUBTITLE, MARKETS
from components.sidebar import render_sidebar
from data.market_support import format_symbol

st.set_page_config(
    page_title=f"{APP_NAME} – Home",
    page_icon="⚡",
    layout="wide",
)
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
render_sidebar()


# ── Hero Section ─────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align: center; padding: 60px 0 30px 0;">
    <p style="font-family: 'IBM Plex Mono', monospace; color: #00FF94;
              font-size: 0.75rem; letter-spacing: 0.3em; text-transform: uppercase;
              margin-bottom: 12px;">
        ⚡ NEXT-GEN MARKET INTELLIGENCE
    </p>
    <h1 style="font-family: 'IBM Plex Mono', monospace; font-size: 3.5rem;
               color: #FFFFFF; margin: 0; line-height: 1.1; font-weight: 700;">
        Trade<span style="color: #00FF94;">Arena</span>
    </h1>
    <p style="font-family: 'Space Grotesk', sans-serif; color: #8B9EC7;
              font-size: 1.1rem; margin-top: 16px; max-width: 600px;
              margin-left: auto; margin-right: auto; line-height: 1.7;">
        Advanced Stock Market Analytics Platform — Real-time data, technical indicators,
        AI predictions, and portfolio tracking in one powerful workspace.
    </p>
</div>
""", unsafe_allow_html=True)

# ── Stock Input ───────────────────────────────────────────────────────────────
st.markdown("---")
c1, c2, c3 = st.columns([1, 2, 1])
with c2:
    st.markdown("""
    <h3 style="font-family: 'IBM Plex Mono', monospace; color: #FFFFFF;
               text-align: center; margin-bottom: 20px;">
        🔍 Start Analyzing
    </h3>
    """, unsafe_allow_html=True)

    market_label = st.selectbox("Select Market", list(MARKETS.keys()), key="home_market")
    market = MARKETS[market_label]

    symbol_input = st.text_input(
        "Enter Stock Symbol",
        placeholder="e.g. AAPL, TSLA, RELIANCE",
        key="home_symbol"
    ).strip().upper()

    if st.button("📊 Go to Dashboard →", use_container_width=True):
        if symbol_input:
            formatted = format_symbol(symbol_input, market)
            st.session_state["symbol"] = formatted
            st.session_state["market"] = market
            st.switch_page("pages/2_Dashboard.py")
        else:
            st.warning("Please enter a stock symbol.")

# ── Features Grid ─────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")
st.markdown("""
<h2 style="font-family: 'IBM Plex Mono', monospace; color: #FFFFFF;
           text-align: center; margin-bottom: 30px;">
    Platform Features
</h2>
""", unsafe_allow_html=True)

features = [
    ("📊", "Live Dashboard", "Candlestick charts, key metrics, and moving averages for any stock."),
    ("📈", "Technical Indicators", "RSI, MACD, EMA, Bollinger Bands, and Volatility analysis."),
    ("🔁", "Stock Comparison", "Compare two stocks side-by-side with normalized growth charts."),
    ("💼", "Portfolio Tracker", "Track investments, monitor P&L, and analyze allocation."),
    ("🤖", "AI Prediction", "Linear Regression model to forecast next 30 days of prices."),
    ("🌏", "Multi-Market", "Support for US stocks and Indian NSE/BSE markets."),
]

cols = st.columns(3)
for i, (icon, title, desc) in enumerate(features):
    with cols[i % 3]:
        st.markdown(f"""
        <div class="trade-card" style="margin-bottom: 16px;">
            <div style="font-size: 2rem; margin-bottom: 8px;">{icon}</div>
            <h4 style="font-family: 'IBM Plex Mono', monospace; color: #00FF94;
                       margin: 0 0 8px 0; font-size: 0.95rem;">{title}</h4>
            <p style="font-family: 'Space Grotesk', sans-serif; color: #8B9EC7;
                      font-size: 0.85rem; margin: 0; line-height: 1.6;">{desc}</p>
        </div>
        """, unsafe_allow_html=True)

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<p style="text-align: center; font-family: 'IBM Plex Mono', monospace;
          color: #3D3D5C; font-size: 0.7rem; letter-spacing: 0.1em;">
    ⚡ TRADEARENA · FOR EDUCATIONAL PURPOSES ONLY · NOT FINANCIAL ADVICE
</p>
""", unsafe_allow_html=True)