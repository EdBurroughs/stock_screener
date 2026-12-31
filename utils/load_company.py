from pathlib import Path
import pandas as pd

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
