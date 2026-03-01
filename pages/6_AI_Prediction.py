"""AI Price Prediction page for TradeArena."""

import streamlit as st
from config.theme import CUSTOM_CSS
from config.settings import APP_NAME, MARKETS, PERIOD_OPTIONS, PREDICTION_DAYS
from components.sidebar import render_sidebar
from components.charts import prediction_chart
from data.fetch_data import fetch_stock_data
from data.preprocess import clean_ohlcv
from data.market_support import format_symbol
from models.regression_model import run_prediction_pipeline
from utils.error_handling import show_empty_state

st.set_page_config(page_title=f"{APP_NAME} – AI Prediction", page_icon="🤖", layout="wide")
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
render_sidebar()

st.markdown("""
<h1 style="font-family: 'IBM Plex Mono', monospace; color: #FFFFFF;">🤖 AI Price Prediction</h1>
<p style="color: #8B9EC7; font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem;">
    Linear Regression model trained on historical data to forecast next 30 days
</p>
""", unsafe_allow_html=True)

st.warning("⚠️ **Disclaimer:** This prediction is for educational purposes only and does not constitute financial advice. Past performance does not guarantee future results.")

# ── Controls ──────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns([2, 2, 2, 1])
with c1:
    market_label = st.selectbox("Market", list(MARKETS.keys()))
    market = MARKETS[market_label]
with c2:
    default = st.session_state.get("symbol", "AAPL")
    sym_raw = st.text_input("Stock Symbol", value=default).strip().upper()
with c3:
    period_label = st.selectbox("Training Period", list(PERIOD_OPTIONS.keys()), index=4)
    period = PERIOD_OPTIONS[period_label]
with c4:
    st.markdown("<br>", unsafe_allow_html=True)
    run = st.button("🤖 Predict", use_container_width=True)

symbol = format_symbol(sym_raw, market)

if sym_raw and (run or st.session_state.get("ai_loaded")):
    st.session_state["ai_loaded"] = True
    with st.spinner(f"Training model for {symbol}…"):
        df = fetch_stock_data(symbol, period=period)

    if df.empty:
        show_empty_state(f"No data for {symbol}.")
        st.stop()

    df = clean_ohlcv(df)

    with st.spinner("Running Linear Regression…"):
        result = run_prediction_pipeline(df, prediction_days=PREDICTION_DAYS)

    # ── Model performance ─────────────────────────────────────────────────
    r2 = result["r2"]
    last_price = result["historical_prices"][-1]
    forecast_end = result["future_prices"][-1]
    forecast_change = ((forecast_end - last_price) / last_price) * 100

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("📐 R² Score", f"{r2:.4f}", help="Closer to 1.0 = better fit")
    with c2:
        st.metric("📅 Training Days", str(len(df)))
    with c3:
        st.metric("🔮 Forecast Days", str(PREDICTION_DAYS))
    with c4:
        st.metric("📈 Predicted Change", f"{forecast_change:+.2f}%")

    st.markdown("---")

    # ── Forecast Chart ────────────────────────────────────────────────────
    st.plotly_chart(prediction_chart(result, symbol), use_container_width=True)

    # ── Forecast Table ────────────────────────────────────────────────────
    st.markdown("#### 📅 30-Day Forecast")
    import pandas as pd
    forecast_df = pd.DataFrame({
        "Date": result["future_dates"].strftime("%Y-%m-%d"),
        "Predicted Price": result["future_prices"].round(2)
    })
    st.dataframe(forecast_df, use_container_width=True, hide_index=True)

    st.download_button(
        "⬇ Download Forecast CSV",
        data=forecast_df.to_csv(index=False).encode("utf-8"),
        file_name=f"{symbol}_forecast.csv",
        mime="text/csv"
    )

    # ── Model explanation ─────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("""
    <div class="trade-card">
        <h4 style="font-family: 'IBM Plex Mono', monospace; color: #00FF94;">🔬 How This Works</h4>
        <p style="color: #8B9EC7; font-family: 'Space Grotesk', sans-serif; font-size: 0.85rem; line-height: 1.7; margin: 0;">
            <strong style="color: #FFFFFF;">Model:</strong> Scikit-learn LinearRegression<br>
            <strong style="color: #FFFFFF;">Feature:</strong> Date → Ordinal integer (days since epoch)<br>
            <strong style="color: #FFFFFF;">Target:</strong> Historical closing price<br>
            <strong style="color: #FFFFFF;">Split:</strong> 80% train / 20% test<br>
            <strong style="color: #FFFFFF;">R² Score:</strong> Measures how well the line fits the data (1.0 = perfect fit)<br><br>
            <em>⚠️ Linear Regression is a simplified model. Real markets are non-linear and affected
            by countless external factors. Use this for learning purposes only.</em>
        </p>
    </div>
    """, unsafe_allow_html=True)
else:
    show_empty_state("Enter a stock symbol and click Predict to generate an AI forecast.")