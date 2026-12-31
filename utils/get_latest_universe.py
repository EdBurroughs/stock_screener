from glob import glob
import defs

def latest_universe(folder = defs.APP_DATA):
    return max(folder.glob('stock_universe_*.csv'), default=None)