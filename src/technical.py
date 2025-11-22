import pandas as pd
import numpy as np

def calculate_rsi(df, length=14):
    """Calculates RSI manually."""
    if df.empty: return pd.Series()
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=length).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=length).mean()
    
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def calculate_macd(df, fast=12, slow=26, signal=9):
    """Calculates MACD manually."""
    if df.empty: return pd.DataFrame()
    exp1 = df['Close'].ewm(span=fast, adjust=False).mean()
    exp2 = df['Close'].ewm(span=slow, adjust=False).mean()
    macd = exp1 - exp2
    signal_line = macd.ewm(span=signal, adjust=False).mean()
    return pd.DataFrame({'MACD_12_26_9': macd, 'MACDs_12_26_9': signal_line})

def calculate_sma(df, length=50):
    """Calculates Simple Moving Average."""
    if df.empty: return pd.Series()
    return df['Close'].rolling(window=length).mean()

def calculate_ema(df, length=200):
    """Calculates Exponential Moving Average."""
    if df.empty: return pd.Series()
    return df['Close'].ewm(span=length, adjust=False).mean()

def analyze_technical(df):
    """
    Analyzes the dataframe and returns a technical score (0-100).
    Higher score = Stronger Buy signal.
    """
    if df.empty or len(df) < 200:
        return 0, {}

    # Calculate Indicators
    df['RSI'] = calculate_rsi(df)
    macd_df = calculate_macd(df)
    df = pd.concat([df, macd_df], axis=1)
    df['SMA_50'] = calculate_sma(df, length=50)
    df['EMA_200'] = calculate_ema(df, length=200)

    latest = df.iloc[-1]
    
    score = 0
    details = {}

    # RSI Logic
    rsi_val = latest['RSI'] if not pd.isna(latest['RSI']) else 50
    details['RSI'] = rsi_val
    if 40 < rsi_val < 70:
        score += 20
    elif rsi_val <= 30: # Oversold
        score += 10
    
    # MACD Logic
    macd_col = 'MACD_12_26_9'
    signal_col = 'MACDs_12_26_9'
    if macd_col in latest and signal_col in latest:
        if latest[macd_col] > latest[signal_col]:
            score += 30
            details['MACD'] = "Bullish"
        else:
            details['MACD'] = "Bearish"

    # Trend Logic
    close_price = latest['Close']
    sma_50 = latest['SMA_50']
    ema_200 = latest['EMA_200']
    
    if not pd.isna(sma_50) and close_price > sma_50:
        score += 25
        details['Trend_Short'] = "Bullish"
    else:
        details['Trend_Short'] = "Bearish"

    if not pd.isna(sma_50) and not pd.isna(ema_200) and sma_50 > ema_200:
        score += 25
        details['Trend_Long'] = "Bullish"
    else:
        details['Trend_Long'] = "Bearish"

    return score, details
