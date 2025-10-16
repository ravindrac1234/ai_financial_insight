import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.linear_model import LinearRegression

# ---------------------------------------------------
# APP TITLE AND INTRODUCTION
# ---------------------------------------------------
st.set_page_config(page_title="Stock Prediction Dashboard", layout="wide")
st.title("📊 AI-Based Stock Market Prediction Dashboard (Offline Mode)")
st.write("This app predicts stock price trends using simple Linear Regression — no external API required.")

# ---------------------------------------------------
# DATA INPUT SECTION
# ---------------------------------------------------
st.sidebar.header("📂 Upload or Select Dataset")
upload_file = st.sidebar.file_uploader("Upload CSV file with Date and Close columns", type=["csv"])

sample_option = st.sidebar.selectbox(
    "Or choose a sample stock dataset:",
    ["Select", "TCS", "INFY", "RELIANCE"]
)

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------
if upload_file:
    data = pd.read_csv(upload_file)
elif sample_option != "Select":
    # Generate sample dummy data (simulate 100 days)
    np.random.seed(42)
    days = pd.date_range("2024-01-01", periods=100)
    price = np.linspace(3200, 3600, 100) + np.random.normal(0, 25, 100)
    data = pd.DataFrame({"Date": days, "Close": price})
else:
    st.warning("Please upload a dataset or select a sample stock.")
    st.stop()

# ---------------------------------------------------
# DISPLAY DATA AND GRAPH
# ---------------------------------------------------
data['Date'] = pd.to_datetime(data['Date'])
st.subheader("📈 Historical Stock Data")
st.dataframe(data.tail())

fig = px.line(data, x="Date", y="Close", title="Stock Closing Prices", markers=True)
st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------
# PREDICTION SECTION
# ---------------------------------------------------
st.header("🤖 AI-Based Price Prediction")

data["Days"] = np.arange(len(data))
X = data[["Days"]]
y = data["Close"]

model = LinearRegression()
model.fit(X, y)

# Predict next 30 days
future_days = 30
X_future = np.arange(len(data), len(data) + future_days).reshape(-1, 1)
preds = model.predict(X_future)

# Combine past and predicted
future_dates = pd.date_range(data["Date"].iloc[-1] + pd.Timedelta(days=1), periods=future_days)
pred_df = pd.DataFrame({"Date": future_dates, "Predicted_Close": preds})

# Display results
st.subheader("🔮 Predicted Next 30 Days")
st.line_chart(pred_df.set_index("Date"))

st.success(f"Predicted 30-Day Price Range: ₹{preds.min():.2f} – ₹{preds.max():.2f}")

# ---------------------------------------------------
# DOWNLOAD SECTION
# ---------------------------------------------------
st.download_button(
    label="⬇️ Download Predicted Data as CSV",
    data=pred_df.to_csv(index=False).encode("utf-8"),
    file_name="Predicted_Stock_Prices.csv",
    mime="text/csv"
)

st.info("Tip: You can upload your own CSV file containing Date and Close columns to test predictions.")