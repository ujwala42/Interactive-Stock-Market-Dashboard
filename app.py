
import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
from datetime import date, timedelta

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Stock Market Analytics",
    page_icon="📈",
    layout="wide"
)

# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #080f1e, #111c30, #172943);
    color: #f1f5f9;
}

header[data-testid="stHeader"] {
    background: transparent;
}

h1 {
    color: #60a5fa !important;
    font-size: 36px !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #93c5fd !important;
}

p, label {
    color: #cbd5e1;
}

section[data-testid="stSidebar"] {
    background-color: #101a2b;
    border-right: 1px solid #26364d;
}

section[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #1e293b, #263b55);
    border: 1px solid #334b68;
    padding: 22px;
    border-radius: 16px;
    box-shadow: 0 5px 18px rgba(0,0,0,0.25);
    transition: 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    border: 1px solid #38bdf8;
    transform: translateY(-4px);
}

div[data-testid="stMetricLabel"] {
    color: #94a3b8 !important;
}

div[data-testid="stMetricValue"] {
    color: #38bdf8 !important;
    font-weight: bold;
}

.stDownloadButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}

.stDownloadButton button:hover {
    background-color: #1d4ed8;
    color: white;
}

hr {
    border-color: #334155;
}

</style>
""", unsafe_allow_html=True)



# --------------------------------
# DASHBOARD HEADER
# --------------------------------

st.markdown("""
<div style="background: linear-gradient(120deg, #172554, #164e63);
            padding: 28px;
            border-radius: 18px;
            border: 1px solid #2563eb;
            margin-bottom: 25px;
            text-align: center;">

<h1 style="color: white !important; font-size: 34px;">
📈 STOCK MARKET ANALYTICS
</h1>
<p style="color: #bae6fd; font-size: 16px;">
Explore Market Trends | Analyze Stock Prices | Track Trading Volume
</p>

</div>
""", unsafe_allow_html=True)



# --------------------------------
# STOCK INFORMATION
# --------------------------------

stocks = {
    "Apple": "AAPL",
    "Google": "GOOGL",
    "Microsoft": "MSFT",
    "Amazon": "AMZN",
    "Tesla": "TSLA",
    "NVIDIA": "NVDA",
    "Meta": "META"
}


# --------------------------------
# SIDEBAR CONTROLS
# --------------------------------

st.sidebar.markdown("# ⚙️ Dashboard Controls")
st.sidebar.markdown("Customize your stock analysis below.")
st.sidebar.markdown("---")

selected_company = st.sidebar.selectbox(
    "Select Company",
    list(stocks.keys())
)

ticker = stocks[selected_company]

st.sidebar.markdown("---")

start_date = st.sidebar.date_input(
    "Start Date",
    value=date.today() - timedelta(days=365),
    max_value=date.today()
)

end_date = st.sidebar.date_input(
    "End Date",
    value=date.today(),
    max_value=date.today()
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Select a company and date range to explore its historical stock performance."
)


# --------------------------------
# DATE VALIDATION
# --------------------------------

if start_date > end_date:
    st.error("Start date cannot be after the end date.")
    st.stop()


# --------------------------------
# FETCH STOCK DATA
# --------------------------------

@st.cache_data(ttl=3600)
def load_stock_data(symbol, start, end):

    data = yf.Ticker(symbol).history(
        start=start,
        end=end + timedelta(days=1),
        auto_adjust=True
    )

    return data


try:

    with st.spinner("Fetching stock market data..."):

        data = load_stock_data(
            ticker,
            start_date,
            end_date
        )

    if data.empty:
        st.warning(
            "⚠️ No data available for this stock and date range. Please select another date range."
        )
        st.stop()

    # --------------------------------
    # DATA PREPROCESSING
    # --------------------------------

    data = data.dropna(
        subset=["Open", "High", "Low", "Close", "Volume"]
    )

    data = data.sort_index()

    data = data[
        ~data.index.duplicated(keep="last")
    ]

    if data.empty:
        st.warning("No valid stock data is available.")
        st.stop()

    # --------------------------------
    # CALCULATE MOVING AVERAGES
    # --------------------------------

    data["SMA_20"] = data["Close"].rolling(
        window=20
    ).mean()

    data["SMA_50"] = data["Close"].rolling(
        window=50
    ).mean()

    # --------------------------------
    # CALCULATE KPI VALUES
    # --------------------------------

    highest_high = data["High"].max()

    lowest_low = data["Low"].min()

    first_price = data["Close"].iloc[0]

    last_price = data["Close"].iloc[-1]

    net_return = (
        (last_price - first_price) / first_price
    ) * 100

    # --------------------------------
    # COMPANY INFORMATION
    # --------------------------------

    st.subheader(f"📊 {selected_company} ({ticker})")

    st.caption(
        f"Showing historical data from {start_date} to {end_date}"
    )

    # --------------------------------
    # KPI CARDS
    # --------------------------------

    st.markdown("### 📌 Market Performance Overview")

    col1, col2, col3 = st.columns(3, gap="large")

    with col1:
        st.metric(
            label="🏆 Highest High",
            value=f"${highest_high:,.2f}"
        )

    with col2:
        st.metric(
            label="📉 Lowest Low",
            value=f"${lowest_low:,.2f}"
        )

    with col3:
        st.metric(
            label="📈 Net Period Return",
            value=f"{net_return:.2f}%",
            delta=f"{net_return:.2f}%"
        )

    st.markdown("---")

    # --------------------------------
    # STOCK PRICE CHART
    # --------------------------------

    st.markdown("### 📈 Stock Price & Moving Averages")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["Close"],
            mode="lines",
            name="Closing Price",
            line=dict(color="#38bdf8", width=2.5)
        )
    )

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["SMA_20"],
            mode="lines",
            name="SMA 20",
            line=dict(color="#facc15", width=2)
        )
    )

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["SMA_50"],
            mode="lines",
            name="SMA 50",
            line=dict(color="#f472b6", width=2)
        )
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111c30",
        plot_bgcolor="#111c30",
        font=dict(color="#e2e8f0"),
        hovermode="x unified",
        height=500,
        margin=dict(l=20, r=20, t=40, b=30),
        xaxis_title="Date",
        yaxis_title="Stock Price (USD)",
        legend=dict(
            orientation="h",
            y=1.12,
            x=0
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    # --------------------------------
    # TRADING VOLUME CHART
    # --------------------------------

    st.markdown("### 📊 Trading Volume Analysis")

    volume_fig = go.Figure()

    volume_fig.add_trace(
        go.Bar(
            x=data.index,
            y=data["Volume"],
            name="Trading Volume",
            marker_color="#22c55e"
        )
    )

    volume_fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111c30",
        plot_bgcolor="#111c30",
        font=dict(color="#e2e8f0"),
        height=350,
        xaxis_title="Date",
        yaxis_title="Trading Volume",
        margin=dict(l=20, r=20, t=40, b=30)
    )

    st.plotly_chart(
        volume_fig,
        use_container_width=True
    )

    st.markdown("---")

    # --------------------------------
    # HISTORICAL DATA TABLE
    # --------------------------------

    st.markdown("### 📋 Historical Stock Data")

    display_data = data[
        ["Open", "High", "Low", "Close", "Volume",
         "SMA_20", "SMA_50"]
    ].copy()

    display_data.index = display_data.index.strftime(
        "%Y-%m-%d"
    )

    st.dataframe(
        display_data,
        use_container_width=True
    )

    # --------------------------------
    # DOWNLOAD CSV
    # --------------------------------

    csv_data = display_data.to_csv().encode("utf-8")

    st.download_button(
        label="⬇️ Download Historical Data (CSV)",
        data=csv_data,
        file_name=f"{ticker}_stock_data.csv",
        mime="text/csv"
    )

    # --------------------------------
    # FOOTER
    # --------------------------------

    st.markdown("---")

    st.markdown("""
    <div style="text-align:center; color:#94a3b8; padding:15px;">
        <p>📈 Stock Market Analytics Dashboard</p>
        <p>Built using Python | Streamlit | Plotly | Yahoo Finance</p>
    </div>
    """, unsafe_allow_html=True)


except Exception as e:

    st.error(
        "Unable to fetch stock market data. Please check your internet connection and try again."
    )

    st.caption(f"Technical details: {e}")
