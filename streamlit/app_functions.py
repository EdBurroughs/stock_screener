import defs
import utils.utils as utils

from get_stock_universe_V2 import get_stock_universe_V2
from dl_universe_ticker_data import dl_universe_ticker_data
from apply_fundamental_ratios_longform import apply_fundamental_ratios_longform


def update_stock_universe(force = False):
    if force or utils.is_universe_stale():
        get_stock_universe_V2()
        dl_universe_ticker_data()
        apply_fundamental_ratios_longform()
    