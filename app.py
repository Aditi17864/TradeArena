"""
TradeArena – Advanced Stock Market Analytics Platform
Main entry point. Run with: streamlit run app.py
"""

import streamlit as st
from config.theme import CUSTOM_CSS
from config.settings import APP_NAME, APP_SUBTITLE, MARKETS
from components.sidebar import render_sidebar
from data.market_support import format_symbol

st.set_page_config(
    page_title=APP_NAME,
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "About": f"**{APP_NAME}** – {APP_SUBTITLE}\n\nFor educational purposes only.",
    }
)
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
render_sidebar()

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align: center; padding: 80px 0 40px 0;">
    <p style="font-family: 'IBM Plex Mono', monospace; color: #00FF94;
              font-size: 0.75rem; letter-spacing: 0.35em; text-transform: uppercase;
              margin-bottom: 12px;">
        ⚡ NEXT-GEN MARKET INTELLIGENCE
    </p>
    <h1 style="font-family: 'IBM Plex Mono', monospace; font-size: 4rem;
               color: #FFFFFF; margin: 0; line-height: 1.1; font-weight: 700;">
        Trade<span style="color: #00FF94;">Arena</span>
    </h1>
    <p style="font-family: 'Space Grotesk', sans-serif; color: #8B9EC7;
              font-size: 1.1rem; margin-top: 16px;">
        Advanced Stock Market Analytics Platform
    </p>
</div>
""", unsafe_allow_html=True)

# ── Quick launch ──────────────────────────────────────────────────────────────
c1, c2, c3 = st.columns([1, 2, 1])
with c2:
    market_label = st.selectbox("Select Market", list(MARKETS.keys()))
    market = MARKETS[market_label]
    sym = st.text_input("Enter Stock Symbol", placeholder="e.g. AAPL, TSLA, RELIANCE").strip().upper()

    if st.button("📊 Open Dashboard →", use_container_width=True):
        if sym:
            st.session_state["symbol"] = format_symbol(sym, market)
            st.session_state["market"] = market
            st.switch_page("pages/2_Dashboard.py")
        else:
            st.warning("Please enter a symbol first.")

# ── Features ──────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("---")
features = [
    ("📊", "Dashboard", "Candlestick, price, volume, and moving averages"),
    ("📈", "Indicators", "RSI, MACD, EMA, Volatility"),
    ("🔁", "Compare", "Side-by-side normalized growth & correlation"),
    ("💼", "Portfolio", "Real-time P&L and allocation tracking"),
    ("🤖", "AI Forecast", "30-day linear regression prediction"),
    ("🌏", "Multi-Market", "US & India NSE stocks supported"),
]
cols = st.columns(3)
for i, (ico, title, desc) in enumerate(features):
    with cols[i % 3]:
        st.markdown(f"""
        <div class="trade-card" style="margin-bottom: 12px;">
            <div style="font-size: 1.8rem;">{ico}</div>
            <h4 style="font-family: 'IBM Plex Mono', monospace; color: #00FF94;
                       margin: 6px 0 4px; font-size: 0.9rem;">{title}</h4>
            <p style="color: #8B9EC7; font-size: 0.8rem; margin: 0;">{desc}</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("""
<br>
<p style="text-align: center; font-family: 'IBM Plex Mono', monospace;
          color: #2A2A4A; font-size: 0.65rem;">
    ⚡ TRADEARENA · FOR EDUCATIONAL PURPOSES ONLY
</p>
""", unsafe_allow_html=True)