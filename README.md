# 📈 Interactive Stock Market Dashboard

## 📌 Project Overview

The **Interactive Stock Market Dashboard** is a Python-based web application developed using Streamlit and Plotly. It helps users explore historical stock market data and understand stock price movements through interactive charts and visualizations.

Users can select different companies, choose a date range, analyze stock prices, view moving averages, and download historical stock data.

## 🎯 Project Objectives

- To visualize historical stock market data.
- To analyze stock price trends using moving averages.
- To understand daily trading volume.
- To calculate important stock market performance indicators.
- To provide an interactive and user-friendly dashboard.

## ✨ Features

- **Stock Selection:** Select companies such as Apple, Google, Microsoft, Amazon, Tesla, NVIDIA and Meta.
- **Historical Data:** Fetch historical stock market data using Yahoo Finance.
- **Date Filters:** Select the required start date and end date.
- **Moving Averages:** Calculate and display 20-day SMA and 50-day SMA.
- **KPI Cards:** Display Highest High, Lowest Low and Net Period Return.
- **Interactive Price Chart:** Visualize closing prices and moving averages.
- **Trading Volume Analysis:** Display stock trading volume through bar charts.
- **Historical Data Table:** View stock information in tabular format.
- **CSV Download:** Download historical stock data for further analysis.
- **Responsive Design:** User-friendly dashboard with a modern dark theme.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web dashboard development |
| Pandas | Data processing and analysis |
| yfinance | Fetching historical stock data |
| Plotly | Interactive charts and visualizations |

## 📊 Dashboard Preview

![Stock Market Dashboard](screenshots/dashboard.png)

## 📂 Project Structure

```text
Interactive-Stock-Market-Dashboard/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── sample_stock_data.csv
│
└── screenshots/
    └── dashboard.png
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Interactive-Stock-Market-Dashboard.git
```

### Step 2: Open the Project Folder

```bash
cd Interactive-Stock-Market-Dashboard
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

### Step 5: Open the Dashboard

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open this address in your web browser to access the dashboard.

## 📈 Key Performance Indicators (KPIs)

1. **Highest High:** Displays the highest stock price during the selected period.
2. **Lowest Low:** Displays the lowest stock price during the selected period.
3. **Net Period Return:** Shows the percentage change between the first and last available closing prices.

## 📉 Moving Average Analysis

The dashboard uses two Simple Moving Averages:

- **SMA 20:** Calculates the average closing price over the previous 20 trading days.
- **SMA 50:** Calculates the average closing price over the previous 50 trading days.

These indicators help users understand short-term and longer-term price trends.

## 📁 Dataset Information

The project uses historical stock market data fetched from Yahoo Finance through the `yfinance` Python library.

The dataset contains information such as:

- Date
- Opening Price
- Highest Price
- Lowest Price
- Closing Price
- Trading Volume

A sample CSV dataset is also included in the `data` folder for reference.

## 🚀 Future Enhancements

- Add more companies and stock exchanges.
- Include additional technical indicators such as RSI and MACD.
- Add stock price prediction using Machine Learning.
- Include real-time market information where available.
- Deploy the dashboard online for public access.

## 👩‍💻 Conclusion

The Interactive Stock Market Dashboard provides a simple and effective way to explore and analyze historical stock market data. It combines Python, data analysis and interactive visualization to make stock market information easier to understand.

---

**Developed using Python, Streamlit, Pandas, yfinance and Plotly.**