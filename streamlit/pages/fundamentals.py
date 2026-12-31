import streamlit as st
import pandas as pd
import altair as alt

data = pd.read_csv('app_data/longform_ratios_2026-12-30_202317.csv', parse_dates=['period'])
symbol_select = st.selectbox('Company', sorted(data['symbol'].unique()))
company = data[data["symbol"] == symbol_select]

company['year'] = company['period'].dt.year #dt.year gets just the year out of the date

for metric, group in company.groupby("metric"):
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