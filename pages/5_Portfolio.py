"""Portfolio Tracker page for TradeArena."""

import streamlit as st
import plotly.express as px
from config.theme import CUSTOM_CSS, COLORS
from config.settings import APP_NAME
from components.sidebar import render_sidebar
from components.metrics_cards import render_portfolio_summary
from portfolio.portfolio_manager import (
    init_portfolio, add_position, remove_position, clear_portfolio,
    calculate_portfolio_metrics
)
from portfolio.portfolio_metrics import get_portfolio_summary, get_allocation_data
from utils.error_handling import show_empty_state

st.set_page_config(page_title=f"{APP_NAME} – Portfolio", page_icon="💼", layout="wide")
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
render_sidebar()
init_portfolio()

st.markdown("""
<h1 style="font-family: 'IBM Plex Mono', monospace; color: #FFFFFF;">💼 Portfolio Tracker</h1>
<p style="color: #8B9EC7; font-family: 'IBM Plex Mono', monospace; font-size: 0.8rem;">
    Track your investments and monitor P&L in real time
</p>
""", unsafe_allow_html=True)

# ── Add Position Form ─────────────────────────────────────────────────────────
st.markdown("#### ➕ Add Position")
c1, c2, c3, c4 = st.columns([2, 2, 2, 1])
with c1:
    new_sym = st.text_input("Symbol", placeholder="e.g. AAPL, RELIANCE.NS", key="port_sym").strip().upper()
with c2:
    qty = st.number_input("Quantity", min_value=0.001, value=1.0, step=0.001, format="%.3f")
with c3:
    buy_price = st.number_input("Buy Price", min_value=0.01, value=100.0, step=0.01, format="%.2f")
with c4:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("➕ Add", use_container_width=True):
        if new_sym and qty > 0 and buy_price > 0:
            add_position(new_sym, qty, buy_price)
            st.success(f"✅ Added {qty} × {new_sym} @ {buy_price:.2f}")
            st.rerun()
        else:
            st.warning("Please fill in all fields correctly.")

st.markdown("---")

# ── Portfolio Table ───────────────────────────────────────────────────────────
portfolio_df = calculate_portfolio_metrics()

if portfolio_df.empty:
    show_empty_state("No positions yet. Add your first stock position above.")
else:
    # Summary metrics
    summary = get_portfolio_summary(portfolio_df)
    render_portfolio_summary(summary)

    st.markdown("<br>", unsafe_allow_html=True)

    # Styled table
    st.markdown("#### 📋 Positions")

    def style_pnl(val):
        color = "#00C87F" if val >= 0 else "#FF3D5A"
        return f"color: {color}; font-weight: 600"

    styled = portfolio_df.style.applymap(style_pnl, subset=["P&L", "P&L %"])
    st.dataframe(styled, use_container_width=True, hide_index=True)

    # ── Allocation Chart ──────────────────────────────────────────────────
    col_a, col_b = st.columns(2)

    alloc = get_allocation_data(portfolio_df)
    with col_a:
        st.markdown("#### 🥧 Allocation by Value")
        fig = px.pie(
            alloc, values="Current Value", names="Symbol",
            hole=0.55,
            color_discrete_sequence=[COLORS["accent_blue"], COLORS["accent_green"],
                                     COLORS["accent_yellow"], COLORS["accent_red"], "#9B5DE5"]
        )
        fig.update_layout(
            paper_bgcolor=COLORS["bg_secondary"],
            plot_bgcolor=COLORS["bg_secondary"],
            font={"color": "#FFFFFF"},
            margin={"l": 10, "r": 10, "t": 10, "b": 10},
            legend={"bgcolor": COLORS["bg_card"]},
            showlegend=True
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_b:
        st.markdown("#### 📊 P&L by Position")
        pnl_colors = [COLORS["accent_green"] if v >= 0 else COLORS["accent_red"]
                      for v in portfolio_df["P&L"]]
        import plotly.graph_objects as go
        bar_fig = go.Figure(go.Bar(
            x=portfolio_df["Symbol"], y=portfolio_df["P&L"],
            marker_color=pnl_colors, text=portfolio_df["P&L"].round(2),
            textposition="auto"
        ))
        bar_fig.update_layout(
            paper_bgcolor=COLORS["bg_secondary"],
            plot_bgcolor=COLORS["bg_primary"],
            font={"color": "#FFFFFF", "family": "IBM Plex Mono"},
            xaxis={"gridcolor": COLORS["border"]},
            yaxis={"gridcolor": COLORS["border"]},
            margin={"l": 40, "r": 10, "t": 10, "b": 40},
        )
        st.plotly_chart(bar_fig, use_container_width=True)

    # ── Remove positions ──────────────────────────────────────────────────
    st.markdown("---")
    col_x, col_y = st.columns([3, 1])
    with col_x:
        remove_sym = st.selectbox("Remove Position", portfolio_df["Symbol"].tolist())
    with col_y:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🗑 Remove", use_container_width=True):
            remove_position(remove_sym)
            st.rerun()

    if st.button("🧹 Clear Portfolio", type="secondary"):
        clear_portfolio()
        st.rerun()