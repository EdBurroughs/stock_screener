import time,random, glob, pandas, pathlib
from yfinance.exceptions import YFRateLimitError
from defs import COMPANY_DATA_FOLDER
from save_financial_data import save_financial_data


def download_universe_ticker_data(symbol_list: pandas.Series):

    for symbol in symbol_list:
        folder = pathlib.Path(COMPANY_DATA_FOLDER)/symbol
        if (folder/'done').exists():
            continue

        try:
            save_financial_data(symbol)
            (folder/'done').touch()   
        except YFRateLimitError:
            print("Rate limited. Stopping")
            break
        except Exception as e:
            print(f"{symbol}:{e}")

        time.sleep(random.uniform(1,3))


def get_symbol_list(data_folder:str):
    universe = glob.glob(data_folder + '/stock_universe_*.csv')

    if len(universe) != 1:
        raise FileNotFoundError(f"Cannot find a unique stock universe file in {data_folder}")

    df = pandas.read_csv(universe[0])
    symbols = df['symbol']
    return symbols
                                
    
symbols = get_symbol_list(COMPANY_DATA_FOLDER)
download_universe_ticker_data(symbols)