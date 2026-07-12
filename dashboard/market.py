import streamlit as st
import yfinance as yf


def get_index_data(symbol):
    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period="2d")

        current = hist["Close"].iloc[-1]
        previous = hist["Close"].iloc[-2]

        change = current - previous
        pct = (change / previous) * 100

        return round(current, 2), round(change, 2), round(pct, 2)

    except:
        return 0, 0, 0


def market_dashboard():

    st.title("📈 Parikshit AI Trading Desk")

    st.subheader("Live Market Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    nifty = get_index_data("^NSEI")
    bank = get_index_data("^NSEBANK")
    sensex = get_index_data("^BSESN")
    vix = get_index_data("^INDIAVIX")

    col1.metric("NIFTY 50", nifty[0], f"{nifty[1]} ({nifty[2]}%)")
    col2.metric("BANK NIFTY", bank[0], f"{bank[1]} ({bank[2]}%)")
    col3.metric("SENSEX", sensex[0], f"{sensex[1]} ({sensex[2]}%)")
    col4.metric("INDIA VIX", vix[0], f"{vix[1]} ({vix[2]}%)")