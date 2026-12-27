import pandas as pd

#todo: optionally adjust for debt/leverage

def fcf_yield(financials:pd.DataFrame,cashflow:pd.DataFrame, close_price_hist:pd.Series):

    fcf = cashflow.loc['Free Cash Flow'].dropna().sort_index()
    avg_shares = financials.loc['Diluted Average Shares'].dropna().sort_index()
    close_price_hist.index = close_price_hist.index.tz_localize(None)

    report_date_prices = close_price_hist.asof(avg_shares.index)
    market_cap = report_date_prices * avg_shares
    fcf_yield_pc = (fcf/market_cap)*100

    return fcf_yield_pc




