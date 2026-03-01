"""Reusable metric UI blocks for TradeArena."""

import streamlit as st


def render_metric(label: str, value: str, delta: str = None, delta_color: str = "normal"):
    """Render a styled metric using Streamlit's metric component."""
    st.metric(label=label, value=value, delta=delta, delta_color=delta_color)


def render_stock_header(symbol: str, company_name: str, market: str):
    """Render the stock header with symbol badge and company name."""
    st.markdown(f"""
    <div style="margin-bottom: 8px;">
        <span class="ticker-badge">{symbol} · {market}</span>
    </div>
    <h2 style="margin: 0; font-family: 'IBM Plex Mono', monospace; color: #FFFFFF;">
        {company_name}
    </h2>
    """, unsafe_allow_html=True)
    st.markdown("---")


def render_key_metrics(info: dict, currency: str = "$"):
    """Render 6 key stock metrics in a 3-column grid."""
    price = info.get("currentPrice") or info.get("regularMarketPrice", 0)
    prev_close = info.get("previousClose", 0)
    change = ((price - prev_close) / prev_close * 100) if prev_close else 0

    mkt_cap = info.get("marketCap", 0)
    mkt_cap_str = f"{currency}{mkt_cap / 1e9:.2f}B" if mkt_cap else "N/A"

    pe = info.get("trailingPE", None)
    pe_str = f"{pe:.2f}x" if pe else "N/A"

    high52 = info.get("fiftyTwoWeekHigh", 0)
    low52 = info.get("fiftyTwoWeekLow", 0)
    volume = info.get("regularMarketVolume", 0)

    c1, c2, c3 = st.columns(3)
    with c1:
        render_metric("💰 Current Price", f"{currency}{price:,.2f}", f"{change:+.2f}%",
                      "normal" if change >= 0 else "inverse")
    with c2:
        render_metric("📊 Market Cap", mkt_cap_str)
    with c3:
        render_metric("📉 P/E Ratio", pe_str)

    c4, c5, c6 = st.columns(3)
    with c4:
        render_metric("🔼 52W High", f"{currency}{high52:,.2f}")
    with c5:
        render_metric("🔽 52W Low", f"{currency}{low52:,.2f}")
    with c6:
        render_metric("📈 Volume", f"{volume:,}" if volume else "N/A")


def render_portfolio_summary(summary: dict, currency: str = "$"):
    """Render portfolio-level summary metrics."""
    if not summary:
        return
    pnl = summary["total_pnl"]
    pnl_pct = summary["total_pnl_pct"]
    pnl_color = "#00C87F" if pnl >= 0 else "#FF3D5A"

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_metric("💼 Total Invested", f"{currency}{summary['total_invested']:,.2f}")
    with c2:
        render_metric("📊 Current Value", f"{currency}{summary['total_current_value']:,.2f}")
    with c3:
        render_metric("📈 Net P&L", f"{currency}{pnl:,.2f}", f"{pnl_pct:+.2f}%",
                      "normal" if pnl >= 0 else "inverse")
    with c4:
        render_metric("🏷 Positions", str(summary["position_count"]))