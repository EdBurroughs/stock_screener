import time,random

from yfinance.exceptions import YFRateLimitError
import defs
from save_financial_data import save_financial_data

from utils.get_symbol_list import get_symbol_list
from utils.is_data_stale import is_data_stale

def dl_universe_ticker_data():

    symbol_list = get_symbol_list(defs.APP_DATA)

    stale_or_missing = [
        s for s in symbol_list
        if is_data_stale(defs.COMPANY_DATA/s.upper()/'done', max_days=30)
    ]
    print(f"{len(stale_or_missing)} stale or missing symbols to download.")

    for symbol in stale_or_missing:
        try:
            
            save_financial_data(symbol)
        except YFRateLimitError:
            print("Rate limited. Stopping.")
            break
        except Exception as e:
            print(f"{symbol}:{e}")

        #add random sleep to avoid rate limits
        time.sleep(random.uniform(1,3))

                            