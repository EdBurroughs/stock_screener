import defs
from utils.is_data_stale import is_data_stale


from get_stock_universe_V2 import get_stock_universe_V2
from dl_universe_ticker_data import dl_universe_ticker_data
from apply_fundamental_ratios_longform import apply_fundamental_ratios_longform
from utils.get_latest_universe import latest_universe


def update_stock_universe(force = False):
    if force or is_data_stale(latest_universe(defs.APP_DATA)):
        get_stock_universe_V2()
        dl_universe_ticker_data()
        apply_fundamental_ratios_longform()
    