import streamlit as st
import pandas as pd
from datetime import datetime
from utils import latest_universe


latest = latest_universe()
if latest is None:
    st.warning('No stock universe found! Run the initial screen first')
    st.stop()

raw_data = pd.read_csv(latest)
time_stamp = latest.stem.removeprefix('stock_universe_')
updated = datetime.strptime(time_stamp, "%Y-%m-%d_%H%M%S")


table_data = raw_data[['symbol','name', 'averageDailyVolume3Month']]

st.info(len(raw_data), title='Number of Equities')
st.info(f"{updated:%d %b %Y at %H:%M}", title='Universe last updated')
st.dataframe(table_data, hide_index=True)
