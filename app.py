import streamlit as st
from main import analyze_stock

st.set_page_config(page_title="AI Financial Analyst", page_icon="📈")
st.title("📈 AI Financial Research Analyst")
st.caption("Powered by LangChain LCEL + GPT-4o-mini + Yahoo Finance")

ticker = st.text_input("Enter Stock Ticker", placeholder="AAPL, TSLA, MSFT...")

if st.button("Generate Report") and ticker:
    with st.spinner(f"Analyzing {ticker.upper()}..."):
        report = analyze_stock(ticker)
    st.markdown(report)