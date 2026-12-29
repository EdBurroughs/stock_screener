import time,random, glob, pandas, pathlib
from datetime import date
from yfinance.exceptions import YFRateLimitError
from defs import COMPANY_DATA_FOLDER ,MAX_DATA_AGE
from save_financial_data import save_financial_data


def download_universe_ticker_data(symbol_list: pandas.Series):

    for symbol in symbol_list:
        folder = pathlib.Path(COMPANY_DATA_FOLDER)/symbol
        if not is_data_stale(folder):
            print(f"Data for {folder} is up to date")
            continue
        try:
            save_financial_data(symbol)
        except YFRateLimitError:
            print("Rate limited. Stopping.")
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

def is_data_stale(data_folder: pathlib.Path):
    flag = data_folder/'done'

    #new entrants and failed downloads on previous run
    if not flag.exists():
        return True

    #if the flag exists is it older than the allowed maximum?
    last_date = flag.read_text().strip()
    return (date.today() - date.fromisoformat(last_date)).days > MAX_DATA_AGE
    
                                
symbols = get_symbol_list(COMPANY_DATA_FOLDER)
download_universe_ticker_data(symbols)