import time,random, pandas, pathlib
from datetime import date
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

# def is_data_stale(data_folder: pathlib.Path):
#     flag = data_folder/'done'
#     #new entrants and failed downloads on previous run
#     if not flag.exists():
#         return True
#     #if the flag exists is it older than the allowed maximum?
#     last_date = flag.read_text().strip()
#     return (date.today() - date.fromisoformat(last_date)).days > defs.MAX_DATA_AGE
                            