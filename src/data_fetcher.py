import yfinance as yf
import pandas as pd

def get_nifty50_tickers():
    """
    Returns a list of Nifty 50 tickers.
    Note: In a production environment, this should be scraped dynamically.
    For this implementation, we will use a hardcoded list of current Nifty 50 stocks
    appended with '.NS' for Yahoo Finance.
    """
    # As of late 2024/early 2025 (approximate list)
    tickers = [
        "ADANIENT", "ADANIPORTS", "APOLLOHOSP", "ASIANPAINT", "AXISBANK",
        "BAJAJ-AUTO", "BAJFINANCE", "BAJAJFINSV", "BEL", "BPCL",
        "BHARTIARTL", "BRITANNIA", "CIPLA", "COALINDIA", "DIVISLAB",
        "DRREDDY", "EICHERMOT", "GRASIM", "HCLTECH", "HDFCBANK",
        "HDFCLIFE", "HEROMOTOCO", "HINDALCO", "HINDUNILVR", "ICICIBANK",
        "ITC", "INDUSINDBK", "INFY", "JSWSTEEL", "KOTAKBANK",
        "LT", "LTIM", "M&M", "MARUTI", "NESTLEIND",
        "NTPC", "ONGC", "POWERGRID", "RELIANCE", "SBILIFE",
        "SBIN", "SUNPHARMA", "TATACONSUM", "TATAMOTORS", "TATASTEEL",
        "TCS", "TECHM", "TITAN", "ULTRACEMCO", "WIPRO"
    ]
    return [f"{t}.NS" for t in tickers]

def fetch_stock_data(ticker, period="1y"):
    """
    Fetches historical data for a given ticker.
    """
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period=period)
        return hist
    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        return pd.DataFrame()

def fetch_fundamentals(ticker):
    """
    Fetches fundamental info for a given ticker.
    """
    try:
        stock = yf.Ticker(ticker)
        return stock.info
    except Exception as e:
        print(f"Error fetching fundamentals for {ticker}: {e}")
        return {}
