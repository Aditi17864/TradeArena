"""Compare Stocks page for TradeArena."""

import streamlit as st
import pandas as pd
from config.theme import CUSTOM_CSS
from config.settings import APP_NAME, PERIOD_OPTIONS
from components.sidebar import render_sidebar
from components.charts import comparison_chart, correlation_heatmap
from data.fetch_data import fetch_stock_data
from data.preprocess import clean_ohlcv
from utils.error_handling import show_empty_state
from utils.helpers import df_to_csv

st.set_page_config(page_title=f"{APP_NAME} – Compare", page_icon="🔁", layout="wide")
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
render_sidebar()

st.markdown("""
<h1 style="font-family: 'IBM Plex Mono', monospace; color: #FFFFFF;">🔁 Compare Stocks</h1>
<p style="color: #8B9EC7; font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem;">
    Side-by-side normalized growth, correlation, and % difference
</p>
""", unsafe_allow_html=True)

# ── Inputs ────────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns([2, 2, 2, 1])
with c1:
    sym1 = st.text_input("Stock 1", value="AAPL", placeholder="e.g. AAPL").strip().upper()
with c2:
    sym2 = st.text_input("Stock 2", value="MSFT", placeholder="e.g. MSFT").strip().upper()
with c3:
    period_label = st.selectbox("Period", list(PERIOD_OPTIONS.keys()), index=3)
    period = PERIOD_OPTIONS[period_label]
with c4:
    st.markdown("<br>", unsafe_allow_html=True)
    compare = st.button("🔄 Compare", use_container_width=True)

if compare and sym1 and sym2:
    with st.spinner("Fetching data for both symbols…"):
        df1 = fetch_stock_data(sym1, period=period)
        df2 = fetch_stock_data(sym2, period=period)

    if df1.empty or df2.empty:
        st.error("Could not fetch data for one or both symbols. Please verify them.")
        st.stop()

    df1 = clean_ohlcv(df1)
    df2 = clean_ohlcv(df2)

    # Align to common dates
    common_idx = df1.index.intersection(df2.index)
    df1 = df1.loc[common_idx]
    df2 = df2.loc[common_idx]

    close_data = {sym1: df1["Close"], sym2: df2["Close"]}
    combined_df = pd.DataFrame(close_data)

    # ── Normalized comparison chart ───────────────────────────────────────
    st.plotly_chart(comparison_chart(close_data), use_container_width=True)

    # ── Metrics ───────────────────────────────────────────────────────────
    st.markdown("---")
    c1, c2, c3 = st.columns(3)

    ret1 = ((df1["Close"].iloc[-1] / df1["Close"].iloc[0]) - 1) * 100
    ret2 = ((df2["Close"].iloc[-1] / df2["Close"].iloc[0]) - 1) * 100
    diff = ret1 - ret2
    corr = df1["Close"].corr(df2["Close"])

    with c1:
        st.metric(f"📈 {sym1} Growth", f"{ret1:+.2f}%")
    with c2:
        st.metric(f"📈 {sym2} Growth", f"{ret2:+.2f}%")
    with c3:
        st.metric("🔀 Growth Difference", f"{diff:+.2f}%")

    # ── Correlation ───────────────────────────────────────────────────────
    st.markdown("---")
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("#### 🔗 Correlation Matrix")
        corr_df = combined_df.corr()
        st.plotly_chart(correlation_heatmap(corr_df), use_container_width=True)
        st.caption(f"Pearson Correlation: **{corr:.4f}**")

    with col_b:
        st.markdown("#### 📋 Combined Price Data")
        st.dataframe(combined_df.tail(30).round(2), use_container_width=True)
        st.download_button(
            "⬇ Download Combined CSV",
            data=df_to_csv(combined_df),
            file_name=f"{sym1}_vs_{sym2}.csv",
            mime="text/csv"
        )
else:
    show_empty_state("Enter two stock symbols and click Compare.")