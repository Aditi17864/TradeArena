"""UI theme settings for TradeArena."""

# Color palette
COLORS = {
    "bg_primary": "#0A0E1A",
    "bg_secondary": "#0F1629",
    "bg_card": "#141D35",
    "accent_green": "#00FF94",
    "accent_blue": "#3D7EFF",
    "accent_red": "#FF3D5A",
    "accent_yellow": "#FFD700",
    "text_primary": "#FFFFFF",
    "text_secondary": "#8B9EC7",
    "border": "#1E2D50",
    "positive": "#00C87F",
    "negative": "#FF3D5A",
}

# Plotly chart template
CHART_LAYOUT = {
    "paper_bgcolor": "#0F1629",
    "plot_bgcolor": "#0A0E1A",
    "font": {"color": "#FFFFFF", "family": "IBM Plex Mono, monospace"},
    "xaxis": {
        "gridcolor": "#1E2D50",
        "showgrid": True,
        "zeroline": False,
    },
    "yaxis": {
        "gridcolor": "#1E2D50",
        "showgrid": True,
        "zeroline": False,
    },
    "legend": {
        "bgcolor": "#141D35",
        "bordercolor": "#1E2D50",
        "borderwidth": 1,
    },
    "margin": {"l": 40, "r": 20, "t": 50, "b": 40},
}

# CSS styles injected into Streamlit
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@300;400;500;600&family=Space+Grotesk:wght@300;400;500;600;700&display=swap');

/* Root overrides */
:root {
    --bg-primary: #0A0E1A;
    --bg-secondary: #0F1629;
    --bg-card: #141D35;
    --accent-green: #00FF94;
    --accent-blue: #3D7EFF;
    --accent-red: #FF3D5A;
    --text-primary: #FFFFFF;
    --text-secondary: #8B9EC7;
    --border: #1E2D50;
}

/* Main app background */
.stApp {
    background-color: var(--bg-primary);
    font-family: 'Space Grotesk', sans-serif;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #080C18 !important;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] .stMarkdown h1,
[data-testid="stSidebar"] .stMarkdown h2,
[data-testid="stSidebar"] .stMarkdown h3 {
    color: var(--accent-green) !important;
    font-family: 'IBM Plex Mono', monospace;
}

/* Headers */
h1, h2, h3, h4 {
    font-family: 'IBM Plex Mono', monospace !important;
    color: var(--text-primary) !important;
}

/* Metric cards */
[data-testid="metric-container"] {
    background-color: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 16px;
}

[data-testid="metric-container"] label {
    color: var(--text-secondary) !important;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
}

[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: var(--text-primary) !important;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 1.5rem;
    font-weight: 600;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, var(--accent-blue), #2855CC);
    color: white;
    border: none;
    border-radius: 6px;
    font-family: 'IBM Plex Mono', monospace;
    font-weight: 500;
    letter-spacing: 0.05em;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #5A9BFF, var(--accent-blue));
    transform: translateY(-1px);
    box-shadow: 0 4px 20px rgba(61, 126, 255, 0.4);
}

/* Input fields */
.stTextInput > div > div > input {
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    color: var(--text-primary) !important;
    border-radius: 6px;
    font-family: 'IBM Plex Mono', monospace;
}

.stSelectbox > div > div {
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    color: var(--text-primary) !important;
    border-radius: 6px;
}

/* Dataframe */
.stDataFrame {
    background-color: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 8px;
}

/* Divider */
hr {
    border-color: var(--border);
}

/* Info/Success/Error boxes */
.stAlert {
    background-color: var(--bg-card);
    border-radius: 8px;
    border: 1px solid var(--border);
    font-family: 'IBM Plex Mono', monospace;
}

/* Custom card styling */
.trade-card {
    background-color: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 20px;
    margin: 10px 0;
}

.trade-header {
    font-family: 'IBM Plex Mono', monospace;
    color: var(--accent-green);
    font-size: 0.7rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-bottom: 4px;
}

.trade-value {
    font-family: 'IBM Plex Mono', monospace;
    color: var(--text-primary);
    font-size: 1.8rem;
    font-weight: 600;
    margin: 0;
}

.positive { color: #00C87F !important; }
.negative { color: #FF3D5A !important; }

/* Ticker badge */
.ticker-badge {
    background: linear-gradient(135deg, #3D7EFF22, #3D7EFF44);
    border: 1px solid #3D7EFF;
    color: #3D7EFF;
    padding: 4px 12px;
    border-radius: 4px;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.9rem;
    font-weight: 600;
    display: inline-block;
    margin-bottom: 8px;
}

/* Number input */
.stNumberInput input {
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    color: var(--text-primary) !important;
    font-family: 'IBM Plex Mono', monospace;
}

/* Spinner */
.stSpinner > div {
    border-top-color: var(--accent-green) !important;
}

/* Tab styling */
.stTabs [data-baseweb="tab-list"] {
    background-color: var(--bg-card);
    border-radius: 8px;
    border: 1px solid var(--border);
}

.stTabs [data-baseweb="tab"] {
    color: var(--text-secondary);
    font-family: 'IBM Plex Mono', monospace;
}

.stTabs [aria-selected="true"] {
    color: var(--accent-green) !important;
}

/* Multiselect */
.stMultiSelect > div > div {
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
}

/* Slider */
.stSlider .st-bo {
    background-color: var(--accent-blue);
}

/* Download button */
.stDownloadButton > button {
    background: transparent;
    border: 1px solid var(--accent-green);
    color: var(--accent-green);
    border-radius: 6px;
    font-family: 'IBM Plex Mono', monospace;
}

.stDownloadButton > button:hover {
    background: rgba(0, 255, 148, 0.1);
}
</style>
"""