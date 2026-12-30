import pandas as pd
from glob import glob
from pathlib import Path
import yfinance as yf
import defs
from datetime import date


def latest_universe(folder = defs.APP_DATA):
    return max(folder.glob('stock_universe_*.csv'), default=None)

def is_universe_stale(max_days = 30):
    '''
    If no universe data exists or it is older than max_days return True
    '''
    path = latest_universe()
    if path is None:
        return True
    saved = date.fromisoformat(path.stem.removeprefix('stock_universe_')[:10])
    return  (date.today() - saved).days >max_days


def get_symbol_list(data_folder:str, file_path = None)-> pd.Series:
    if file_path is None:
        files = sorted(Path(data_folder).glob('stock_universe_*.csv'))
        if not files:
            raise FileNotFoundError(f"No universe files in {data_folder}")
        file_path = files[-1]
    print(f"Using {Path(file_path).name}")
    return pd.read_csv(file_path)['symbol']


def load_company(data_folder: str, symbol:str):

    #make sure collumns are date objects so we can do comparisons without crashing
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




