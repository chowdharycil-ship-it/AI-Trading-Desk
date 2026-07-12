import streamlit as st
from dashboard.market import market_dashboard

st.set_page_config(
    page_title="Parikshit AI Trading Desk",
    layout="wide",
    page_icon="📈"
)

market_dashboard()