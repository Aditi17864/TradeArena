# ⚡ TradeArena – Advanced Stock Market Analytics Platform

A production-ready, multi-page Streamlit application for stock market analysis with real-time data, technical indicators, AI price predictions, and portfolio tracking.

---

## 🚀 Quick Start

### 1. Clone / download the project

```bash
cd TradeArena
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the app

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`

---

## 📁 Project Structure

```
TradeArena/
├── app.py                    # Main entry point
├── requirements.txt
├── README.md
├── config/
│   ├── settings.py           # Constants & configuration
│   └── theme.py              # Dark theme CSS & Plotly layout
├── data/
│   ├── fetch_data.py         # yfinance API calls
│   ├── preprocess.py         # Data cleaning & transformation
│   └── market_support.py     # US / NSE symbol handling
├── indicators/
│   ├── moving_averages.py    # SMA / EMA
│   ├── rsi.py                # RSI (14)
│   ├── macd.py               # MACD (12, 26, 9)
│   └── volatility.py         # Rolling volatility & Sharpe
├── models/
│   ├── regression_model.py   # Linear Regression pipeline
│   └── forecasting_utils.py  # Date transforms
├── portfolio/
│   ├── portfolio_manager.py  # Session-state portfolio CRUD
│   └── portfolio_metrics.py  # Summary & allocation
├── pages/
│   ├── 1_Home.py
│   ├── 2_Dashboard.py
│   ├── 3_Compare_Stocks.py
│   ├── 4_Technical_Indicators.py
│   ├── 5_Portfolio.py
│   └── 6_AI_Prediction.py
├── components/
│   ├── charts.py             # All Plotly chart functions
│   ├── metrics_cards.py      # Reusable metric UI blocks
│   └── sidebar.py            # Navigation sidebar
└── utils/
    ├── helpers.py             # Format utilities
    ├── validation.py          # Symbol validation
    └── error_handling.py      # Error display helpers
```

---

## 📊 Features

| Page | Features |
|------|----------|
| 🏠 Home | Symbol input, market selector, feature overview |
| 📊 Dashboard | Candlestick, line chart, moving averages, key metrics, CSV download |
| 🔁 Compare | Normalized growth, correlation matrix, % difference |
| 📈 Indicators | RSI, MACD, EMA, Volatility, Daily Returns with signals |
| 💼 Portfolio | Add/remove positions, live P&L, allocation pie chart |
| 🤖 AI Prediction | Linear Regression 30-day forecast with R² score |

---

## 🌏 Supported Markets

- **US** – NASDAQ / NYSE (e.g. `AAPL`, `TSLA`, `NVDA`)
- **India NSE** – Append `.NS` (e.g. `RELIANCE.NS`, `TCS.NS`, `INFY.NS`)

---

## ⚠️ Disclaimer

This application is for **educational purposes only**. It does not constitute financial advice. Always consult a qualified financial advisor before making investment decisions.

---

## 🛠 Tech Stack

- **Streamlit** – Frontend & UI
- **yfinance** – Market data API
- **Pandas / NumPy** – Data processing
- **Plotly** – Interactive charts
- **Scikit-learn** – ML prediction model