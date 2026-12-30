import pandas as pd
from glob import glob
from pathlib import Path
import yfinance as yf

def get_symbol_list(data_folder:str):
    universe = glob(data_folder + '/stock_universe_*.csv')

    if len(universe) != 1:
        raise FileNotFoundError(f"Cannot find a unique stock universe file in {data_folder}")

    df = pd.read_csv(universe[0])
    return df['symbol']

def load_company(data_folder: str, symbol:str):

    #make sure collumns are date object so we can do comparisons without crashing
    def load_statement(path):
        df = pd.read_csv(path, index_col = 0)
        df.columns = pd.to_datetime(df.columns)
        return df.sort_index(axis=1) #oldest column first (ascending defaults to True)

    p = Path(data_folder)/symbol
    return {
        'close':  pd.read_csv(p/'hist.csv', index_col=0, parse_dates=True)['Close'],
        'income': load_statement(p/'income.csv'),
        'cashflow': load_statement(p/'cashflow.csv'),
        'bs': load_statement(p/'balance.csv'),
    }

def get_long_bond_yield_percent():
    ten_year_bond = yf.Ticker('^TNX')
    hist = ten_year_bond.history(period = '1mo')['Close'].dropna()
    return hist.tail(20).mean()


    