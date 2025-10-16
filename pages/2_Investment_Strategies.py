import streamlit as st

st.title("🧠 AI Investment Strategy Advisor")
choice = st.selectbox("Select Investment Type:", ["Short-Term", "Swing", "Long-Term", "Value Investing", "Dividend Strategy"])

if choice == "Short-Term":
    st.markdown("""
    ✅ *Short-Term Strategy*
    - Focus on momentum stocks breaking 50-DMA.  
    - Use 1–2% stop-loss; avoid low-liquidity stocks.  
    - Track RSI, MACD, and Bollinger Bands daily.
    """)
elif choice == "Swing":
    st.markdown("""
    ✅ *Swing Trading*
    - Select fundamentally strong midcaps in uptrend.  
    - Hold 2–4 weeks. Entry near 20-DMA retracement.  
    - Exit when RSI > 70 or volume divergence observed.
    """)
elif choice == "Long-Term":
    st.markdown("""
    ✅ *Long-Term Wealth Creation*
    - Focus on index funds, blue chips, and SIPs.  
    - Rebalance half-yearly.  
    - Sectors: Banking, IT, Infrastructure, Renewable.
    """)
elif choice == "Value Investing":
    st.markdown("""
    ✅ *Value Investing*
    - Identify underpriced assets with P/E < sector avg.  
    - Check strong ROE & cash flow consistency.  
    - Patience > 1–2 years.
    """)
else:
    st.markdown("""
    ✅ *Dividend Strategy*
    - Pick companies with >3% dividend yield.  
    - Reinvest dividends (DRIP).  
    - Examples: ITC, Coal India, Power Grid.
    """)