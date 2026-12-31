import pandas as pd
from glob import glob
from pathlib import Path
import yfinance as yf
import defs
from datetime import date


def latest_universe(folder = defs.APP_DATA):
    return max(folder.glob('stock_universe_*.csv'), default=None)


def get_long_bond_yield_percent():
    ten_year_bond = yf.Ticker('^TNX')
    hist = ten_year_bond.history(period = '1mo')['Close'].dropna()
    return hist.tail(20).mean()



