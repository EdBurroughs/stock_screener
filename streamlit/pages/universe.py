import streamlit as st
import altair as alt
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

#get fundamental ratios
data = pd.read_csv(defs.LONGFORM_RATIOS, parse_dates=['period'])

def reset_table():
    st.session_state.table_key += 1

if "table_key" not in st.session_state:
    st.session_state.table_key = 0

@st.dialog('Company', width='large', on_dismiss=reset_table)
def show_company_fundamentals(symbol,name):
    st.subheader(f"{name} ({symbol})")
    company = data[data['symbol']==symbol]
    if company.empty:
        st.info('No data available for this company')
        return
    cols = st.columns(3)
    for i, (metric,group) in enumerate(company.groupby('metric')):
        chart = (
            alt.Chart(group, title=metric.replace("_"," "))
            .mark_circle(size=50)
            .encode(
                x=alt.X('year(period):O', title=None),
                y= alt.Y('value:Q', title=None)
            )
            .properties(height=250)
            )
        cols[i%3].altair_chart(chart)

    
#Show info
time_stamp = latest.stem.removeprefix('stock_universe_')
updated = datetime.strptime(time_stamp, "%Y-%m-%d_%H%M%S")
st.info(len(raw_data), title='Number of Equities')
st.info(f"{updated:%d %b %Y at %H:%M}", title='Universe last updated')


table_data = raw_data[['symbol','name', 'averageDailyVolume3Month']]
#table click event listener
select_company = st.dataframe(
    table_data, 
    hide_index=True, 
    on_select='rerun', 
    selection_mode='single-cell',
    key=f"universe_{st.session_state.table_key}"  
    )
if select_company.selection.cells:
    row_number, column = select_company.selection.cells[0]
    row = table_data.iloc[row_number]
    show_company_fundamentals(row['symbol'],row['name'])


#re-run button
force = st.checkbox("Re-run the screen even if it's recent")
if st.button("Run update"):
    with st.spinner("Updating, this can take a while..."):
        update_stock_universe(force)
    st.cache_data.clear()
    st.rerun()




