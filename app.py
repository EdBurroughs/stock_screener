import streamlit as st
import pandas as pd

history = pd.read_csv('company_data/longform_ratios_2026-12-30.csv', parse_dates=['period'])

symbol = st.selectbox('Company', sorted(history['symbol'].unique()))

company = history[history["symbol"] == symbol]
for metric, group in company.groupby("metric"):
    st.subheader(metric)
    st.bar_chart(group.set_index("period")["value"])