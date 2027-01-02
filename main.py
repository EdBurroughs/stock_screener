import defs

from utils.is_data_stale import is_data_stale
from utils.get_latest_universe import latest_universe

from get_stock_universe_V2 import get_stock_universe_V2
from dl_universe_ticker_data import dl_universe_ticker_data
from apply_fundamental_ratios_longform import apply_fundamental_ratios_longform

if __name__ == '__main__':
    defs.APP_DATA.mkdir(exist_ok=True)

    if is_data_stale(latest_universe()):
        get_stock_universe_V2(defs.FILTERS, check_missing=False)
    else:
        print('Stock Universe is up to date')

    dl_universe_ticker_data()
    apply_fundamental_ratios_longform()

        






