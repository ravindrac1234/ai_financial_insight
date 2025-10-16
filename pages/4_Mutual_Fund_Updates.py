import streamlit as st
import requests
import pandas as pd

st.title("💰 Mutual Fund Performance & Insights")

try:
    url = "https://api.mfapi.in/mf"
    funds = requests.get(url).json()
    st.success("✅ Mutual fund list fetched successfully!")

    search = st.text_input("Search Mutual Fund (e.g., SBI, HDFC, ICICI):")
    if search:
        filtered = [f for f in funds if search.lower() in f['schemeName'].lower()]
        df = pd.DataFrame(filtered)
        st.dataframe(df[['schemeCode', 'schemeName']].head(10))
    else:
        st.info("Enter mutual fund name to view details.")
except Exception as e:
    st.error(f"Error fetching data: {e}")