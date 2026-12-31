import streamlit as st
import pandas as pd
from datetime import datetime
from utils.get_latest_universe import latest_universe
from app_functions import update_stock_universe
import defs

#retrieve most recent stock data
latest = latest_universe(defs.APP_DATA)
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

force = st.checkbox("Re-run the screen even if it's recent")
if st.button("Run update"):
    with st.spinner("Updating, this can take a while..."):
        update_stock_universe(force)
    st.cache_data.clear()
    st.rerun()




