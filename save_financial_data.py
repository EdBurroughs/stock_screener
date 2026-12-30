import yfinance as yf
from pathlib import Path
import json
from datetime import date
from defs import COMPANY_DATA_FOLDER

def save_financial_data(ticker:str,period='6y',interval='1d'):
    ticker_obj = yf.Ticker(ticker)

    #create a folder:
    file_path = Path(COMPANY_DATA_FOLDER)/f"{ticker.upper()}"
    file_path.mkdir(parents=True, exist_ok=True)

    (file_path/'info.json').write_text(json.dumps(ticker_obj.info, default=str), encoding='utf-8')

    price_data = ticker_obj.history(period=period,interval=interval, auto_adjust = False)
    #strip out timezone info
    price_data.index = price_data.index.tz_localize(None)
    price_data.to_csv(file_path/'hist.csv')

    data_frames = {
        'income': ticker_obj.income_stmt,
        'balance': ticker_obj.balance_sheet,
        'cashflow': ticker_obj.cash_flow
    }

    #check if any dataframes are empty; if so raise an error:
    empty_dfs = [name for name, df in data_frames.items() if df.empty]
    if empty_dfs or price_data.empty:
        raise ValueError(f"Missing data: {empty_dfs or 'price_data'}")

    for name, df in data_frames.items():
        df.to_csv(file_path/f"{name}.csv")

    #add 'done' flag: this is checked in get_universe_tickers to see if data is stale
    (file_path/'done').write_text(date.today().isoformat())
    print(f"Company data and price history saved for {ticker.upper()}")




    


    

    
