---
description: Run the Nifty 50 Stock Analysis and Research Workflow
---

# Nifty 50 Stock Analysis Workflow

This workflow will identify top Nifty 50 stocks based on technical and fundamental analysis, and then perform a deep-dive news research on them.

## Step 1: Quantitative Analysis
Run the Python script to fetch data, calculate indicators, and rank the stocks.

// turbo
```bash
python main.py
```

## Step 2: Read Results
Read the generated `top_stocks.json` file to get the list of top candidates.

```bash
cat top_stocks.json
```

## Step 3: Qualitative Research (News Search)
For each of the top 5 stocks found in the previous step, perform the following:
1.  **Search**: Use `search_web` to find recent news (last 7 days) for the stock. Focus on financial news sites like Moneycontrol, Economic Times, and LiveMint.
    *   Query example: `[Stock Name] share news last week financial results targets`
2.  **Analyze**: Look for positive or negative sentiment, upcoming earnings, major deal announcements, or regulatory issues.

## Step 4: Final Report
Create a new artifact called `stock_analysis_report.md`.
*   List the Top 5 Stocks.
*   For each stock, provide:
    *   **Ticker**
    *   **Technical Score** & Key Signals (e.g., "RSI Oversold", "Bullish MACD")
    *   **Fundamental Score** & Key Ratios (e.g., "Low P/E")
    *   **News Summary**: A brief summary of the news found in Step 3.
    *   **Recommendation**: "Strong Buy", "Buy", or "Watch" based on the combined analysis.

## Step 5: Notify User
Notify the user that the analysis is complete and ask them to review the `stock_analysis_report.md`.
