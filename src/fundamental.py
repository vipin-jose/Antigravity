def analyze_fundamental(info):
    """
    Analyzes fundamental data and returns a score (0-100).
    """
    score = 0
    details = {}
    
    if not info:
        return 0, {"Error": "No Data"}

    # P/E Ratio
    pe = info.get('trailingPE', None)
    details['PE'] = pe
    if pe:
        if 10 < pe < 30: # Reasonable valuation
            score += 30
        elif pe <= 10: # Undervalued?
            score += 20
        else: # Overvalued
            score += 10
    
    # P/B Ratio
    pb = info.get('priceToBook', None)
    details['PB'] = pb
    if pb:
        if pb < 3:
            score += 20
        elif pb < 6:
            score += 10
            
    # ROE (Return on Equity)
    roe = info.get('returnOnEquity', None)
    details['ROE'] = roe
    if roe:
        if roe > 0.15: # > 15% is good
            score += 30
        elif roe > 0.10:
            score += 15

    # Profit Margins
    pm = info.get('profitMargins', None)
    details['ProfitMargin'] = pm
    if pm and pm > 0.10:
        score += 20

    return score, details
