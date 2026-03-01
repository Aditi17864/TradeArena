"""Exception handling utilities for TradeArena."""

import streamlit as st


def handle_fetch_error(symbol: str, error: Exception):
    """Display a user-friendly error message for data fetch failures."""
    msg = str(error)
    if "No data" in msg or "not found" in msg.lower():
        st.error(f"❌ Could not find data for **{symbol}**. Please verify the symbol and try again.")
    elif "timeout" in msg.lower() or "connection" in msg.lower():
        st.error("🔌 Network error. Please check your connection and try again.")
    else:
        st.error(f"⚠️ Error fetching data for **{symbol}**: {msg}")


def show_empty_state(message: str = "No data to display."):
    """Show a styled empty state message."""
    st.markdown(f"""
    <div style="
        background: #141D35;
        border: 1px dashed #1E2D50;
        border-radius: 10px;
        padding: 40px;
        text-align: center;
        color: #8B9EC7;
        font-family: 'IBM Plex Mono', monospace;
    ">
        📭 {message}
    </div>
    """, unsafe_allow_html=True)


def show_loading_error(symbol: str):
    """Show error when data loading fails entirely."""
    st.error(f"❌ Failed to load data for **{symbol}**. Please try a different symbol.")