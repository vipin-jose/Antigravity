import pandas as pd
from src.data_fetcher import get_nifty50_tickers, fetch_stock_data, fetch_fundamentals
from src.technical import analyze_technical
from src.fundamental import analyze_fundamental
import json
import os

def main():
    print("Fetching Nifty 50 tickers...")
    tickers = get_nifty50_tickers()
    
    results = []
    
    print(f"Analyzing {len(tickers)} stocks. This may take a moment...")
    
    for ticker in tickers:
        print(f"Processing {ticker}...")
        
        # Technical Analysis
        hist_data = fetch_stock_data(ticker)
        tech_score, tech_details = analyze_technical(hist_data)
        
        # Fundamental Analysis
        # Note: Fetching fundamentals for 50 stocks can be slow and rate-limited.
        # For this demo, we will only fetch fundamentals if technical score is promising (>50)
        # to save time and API calls.
        fund_score = 0
        fund_details = {}
        
        if tech_score >= 50:
            fund_info = fetch_fundamentals(ticker)
            fund_score, fund_details = analyze_fundamental(fund_info)
        
        total_score = tech_score + fund_score
        
        # Construct Rationale
        reasons = []
        if tech_details.get('RSI') and tech_details['RSI'] <= 30:
            reasons.append(f"Oversold RSI ({tech_details['RSI']:.1f})")
        elif tech_details.get('RSI') and 40 < tech_details['RSI'] < 70:
            reasons.append("Strong Momentum")
            
        if tech_details.get('MACD') == "Bullish":
            reasons.append("Bullish MACD Crossover")
            
        if tech_details.get('Trend_Long') == "Bullish":
            reasons.append("Long-term Uptrend")
            
        if fund_details.get('PE') and fund_details['PE'] < 30:
            reasons.append(f"Attractive Valuation (P/E: {fund_details['PE']:.1f})")
            
        if fund_details.get('ROE') and fund_details['ROE'] > 0.15:
            reasons.append(f"High ROE ({fund_details['ROE']*100:.1f}%)")

        rationale = ", ".join(reasons) if reasons else "Moderate signals"

        results.append({
            "ticker": ticker,
            "total_score": total_score,
            "tech_score": tech_score,
            "fund_score": fund_score,
            "tech_details": tech_details,
            "fund_details": fund_details,
            "rationale": rationale
        })

    # Sort by Total Score
    results.sort(key=lambda x: x['total_score'], reverse=True)
    
    # Top 5
    top_5 = results[:5]
    
    print("\nTop 5 Candidates:")
    for item in top_5:
        print(f"{item['ticker']}: Score {item['total_score']}")
        print(f"  Rationale: {item['rationale']}")
        
    # Save to file for the Agent to read
    with open("top_stocks.json", "w") as f:
        json.dump(top_5, f, indent=4)
        
    print("\nAnalysis complete. Results saved to top_stocks.json")

if __name__ == "__main__":
    main()
