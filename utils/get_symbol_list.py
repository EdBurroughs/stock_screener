import pandas as pd
from pathlib import Path

def get_symbol_list(data_folder:str, file_path = None)-> pd.Series:
    if file_path is None:
        files = sorted(Path(data_folder).glob('stock_universe_*.csv'))
        if not files:
            raise FileNotFoundError(f"No universe files in {data_folder}")
        file_path = files[-1]
    print(f"Using {Path(file_path).name}")
    return pd.read_csv(file_path)['symbol']