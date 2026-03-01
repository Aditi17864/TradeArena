"""Navigation sidebar for TradeArena."""

import streamlit as st
from config.settings import APP_NAME, APP_VERSION, POPULAR_US_STOCKS, POPULAR_NSE_STOCKS


def render_sidebar():
    """Render the global sidebar with navigation info and quick tips."""
    with st.sidebar:
        st.markdown(f"""
        <div style="text-align: center; padding: 20px 0 10px 0;">
            <h1 style="font-family: 'IBM Plex Mono', monospace; color: #00FF94;
                       font-size: 1.4rem; margin: 0; letter-spacing: 0.1em;">
                ⚡ {APP_NAME}
            </h1>
            <p style="color: #8B9EC7; font-size: 0.7rem; margin: 4px 0 0 0;
                      font-family: 'IBM Plex Mono', monospace; letter-spacing: 0.15em;">
                v{APP_VERSION} · ANALYTICS PLATFORM
            </p>
        </div>
        <hr style="border-color: #1E2D50; margin: 10px 0;">
        """, unsafe_allow_html=True)

        st.markdown("### 📌 Quick Stocks")

        with st.expander("🇺🇸 US Stocks"):
            for s in POPULAR_US_STOCKS:
                st.code(s, language=None)

        with st.expander("🇮🇳 NSE Stocks"):
            for s in POPULAR_NSE_STOCKS:
                st.code(s, language=None)

        st.markdown("---")

        st.markdown("""
        <div style="font-family: 'IBM Plex Mono', monospace; color: #8B9EC7; font-size: 0.7rem;">
            <p>📖 <strong>Pages</strong></p>
            <ul style="padding-left: 16px; line-height: 2;">
                <li>🏠 Home</li>
                <li>📊 Dashboard</li>
                <li>🔁 Compare Stocks</li>
                <li>📈 Technical Indicators</li>
                <li>💼 Portfolio Tracker</li>
                <li>🤖 AI Prediction</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("""
        <p style="font-family: 'IBM Plex Mono', monospace; color: #8B9EC7;
                  font-size: 0.65rem; text-align: center;">
            ⚠️ For educational purposes only.<br>Not financial advice.
        </p>
        """, unsafe_allow_html=True)