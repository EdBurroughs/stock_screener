
import utils
import defs

from get_stock_universe_V2 import get_stock_universe_V2
from dl_universe_ticker_data import dl_universe_ticker_data
from apply_fundamental_ratios_longform import apply_fundamental_ratios_longform

if __name__ == '__main__':
    defs.APP_DATA.mkdir(exist_ok=True)

    if utils.is_universe_stale():
        get_stock_universe_V2(check_missing=False)
    else:
        print('Stock Universe is up to date')

    dl_universe_ticker_data()
    apply_fundamental_ratios_longform()

        






