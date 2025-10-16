import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ---------------------------------------------------
# PAGE TITLE
# ---------------------------------------------------
st.set_page_config(page_title="Dollar-Rupee Exchange", layout="wide")
st.title("💵 Dollar–Rupee Exchange Trend (Offline Mode)")
st.write("This dashboard simulates USD-INR trends and provides AI insights — no internet or APIs required.")

# ---------------------------------------------------
# DATA GENERATION OR UPLOAD
# ---------------------------------------------------
st.sidebar.header("📂 Data Source")
option = st.sidebar.selectbox(
    "Choose Data Source:",
    ["Generate Sample Data", "Upload Your Own CSV"]
)

if option == "Upload Your Own CSV":
    upload_file = st.sidebar.file_uploader("Upload CSV file with 'Date' and 'Close' columns", type=["csv"])
    if upload_file:
        data = pd.read_csv(upload_file)
    else:
        st.warning("Please upload a valid CSV file to continue.")
        st.stop()
else:
    # Generate 1-year dummy USD-INR data (simulate daily rate)
    np.random.seed(42)
    days = pd.date_range("2024-10-01", periods=365)
    base = 83.0
    trend = np.linspace(83, 86, 365) + np.random.normal(0, 0.2, 365)
    data = pd.DataFrame({"Date": days, "Close": trend})

# ---------------------------------------------------
# DISPLAY DATA
# ---------------------------------------------------
data["Date"] = pd.to_datetime(data["Date"])
st.subheader("📊 Exchange Rate Data (USD → INR)")
st.dataframe(data.tail())

# ---------------------------------------------------
# CHART
# ---------------------------------------------------
fig = px.line(data, x="Date", y="Close", title="💹 USD-INR Daily Exchange Rate Trend", markers=True)
st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------
# ANALYTICS
# ---------------------------------------------------
st.subheader("📉 Historical Overview")
highest = data["Close"].max()
lowest = data["Close"].min()
avg_rate = data["Close"].mean()

st.write(f"*1-Year High:* ₹{highest:.2f}")
st.write(f"*1-Year Low:* ₹{lowest:.2f}")
st.write(f"*Average Exchange Rate:* ₹{avg_rate:.2f}")

# Percentage change calculation
percent_change = ((data["Close"].iloc[-1] - data["Close"].iloc[0]) / data["Close"].iloc[0]) * 100
st.info(f"📈 INR has changed by *{percent_change:.2f}%* over the last year.")

# ---------------------------------------------------
# AI INSIGHT SECTION
# ---------------------------------------------------
st.markdown("""
### 💬 AI Insight:
- INR has experienced *mild depreciation* due to interest rate gaps and global demand for USD.  
- *Exporters* may benefit from a weaker INR.  
- *Importers* and *travelers* should hedge currency exposure.  
- Investors can explore *Forex ETFs* or *USD-based mutual funds* for risk management.
""")

# ---------------------------------------------------
# DOWNLOAD OPTION
# ---------------------------------------------------
st.download_button(
    label="⬇️ Download Exchange Data as CSV",
    data=data.to_csv(index=False).encode("utf-8"),
    file_name="USD_INR_Exchange_Data.csv",
    mime="text/csv"
)