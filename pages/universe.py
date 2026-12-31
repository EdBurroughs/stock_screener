import streamlit as st
import pandas as pd

raw_data = pd.read_csv('app_data/stock_universe_2026-12-30_202255.csv')


table_data = raw_data[['symbol','name', 'averageDailyVolume3Month']]

st.info(len(raw_data), title='Number of Equities')
st.dataframe(table_data, hide_index=True)
