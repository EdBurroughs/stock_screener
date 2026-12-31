import streamlit as st
import pandas as pd
import altair as alt
import defs

from utils.get_latest_universe import latest_universe

data = pd.read_csv(defs.LONGFORM_RATIOS, parse_dates=['period'])
u = pd.read_csv(latest_universe(defs.APP_DATA))

names = dict(zip(u['symbol'],u['name'])) #bring in the company names from universe file


symbol_select = st.selectbox(
    'Company', sorted(data['symbol'].unique()),
    key = lambda s: names.get(s,s), # .get(key,default) key is symbol value is name
    format_func=lambda s: f"{names.get(s, s)} ({s})",
    )


current = data[data["symbol"] == symbol_select]
current['year'] = current['period'].dt.year #dt.year gets just the year out of the date

for metric, group in current.groupby("metric"):
    st.subheader(metric)
    chart =(
        alt.Chart(group)
        .mark_circle(size = 100)
        .encode(
            x = alt.X("year:O", title=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y('value:Q', title=None),
            tooltip=["period:T", "value:Q"]
        )
    )
    st.altair_chart(chart)

'''
"year:O" is Altair shorthand for column_name:type. So year is just the name of the column, and O says how to treat it:

Code	Type	Axis behaviour
T	temporal	a continuous timeline, so it may label months
O	ordinal	one slot per value, in order
N	nominal	categories with no order
Q	quantitative	a number line
'''