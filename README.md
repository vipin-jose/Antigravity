# Antigravity - Nifty 50 Stock Analysis

A Python-based stock analysis tool for identifying top investment opportunities in the Nifty 50 index using technical and fundamental analysis.

## Features

- **Technical Analysis**: RSI, MACD, moving averages, and volume analysis
- **Fundamental Analysis**: P/E ratio, debt-to-equity, ROE, and profit growth evaluation
- **Automated Data Fetching**: Real-time stock data retrieval
- **Scoring System**: Comprehensive scoring based on multiple indicators
- **JSON Output**: Results saved for easy integration with other tools

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/Antigravity.git
cd Antigravity
```

2. Install required dependencies:
```bash
pip install yfinance pandas numpy
```

## Usage

Run the main analysis script:
```bash
python main.py
```

The script will analyze all Nifty 50 stocks and output the top 5 recommendations to `top_stocks.json`.

## Project Structure

- `main.py` - Main orchestration script
- `src/data_fetcher.py` - Stock data retrieval module
- `src/technical.py` - Technical analysis indicators
- `src/fundamental.py` - Fundamental analysis metrics
- `top_stocks.json` - Output file with top stock recommendations

## Output Format

The analysis generates a JSON file with the following information for each recommended stock:
- Stock symbol and name
- Current price
- Technical score and signals
- Fundamental score and metrics
- Overall recommendation score

## License

MIT License
