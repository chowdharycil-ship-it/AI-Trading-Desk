import streamlit as st

st.set_page_config(
    page_title="Parikshit AI Trading Desk",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Parikshit AI Trading Desk")

st.success("Application Started Successfully")

st.markdown("---")

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "📊 Dashboard",
        "💼 Portfolio",
        "📰 News",
        "📅 Earnings",
        "🤖 AI Trades"
    ]
)

with tab1:
    st.header("Dashboard")
    col1, col2, col3 = st.columns(3)

    col1.metric("Portfolio Value", "₹0")
    col2.metric("Today's MTM", "₹0")
    col3.metric("Cash", "₹0")

with tab2:
    st.header("Portfolio")

with tab3:
    st.header("News Scanner")

with tab4:
    st.header("Quarterly Results")

with tab5:
    st.header("AI Trade Recommendations")