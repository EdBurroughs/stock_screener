from yfinance import EquityQuery, screen
import pandas as pd
from pathlib import Path
import time
import json
import datetime

def get_stock_universe_V2():
   
    DATA = Path('./company_data')
    DATA.mkdir(parents=True, exist_ok=True)

    filters = {
    "grossprofitmargin.lasttwelvemonths": 50,
    "ebitinterestexpense.lasttwelvemonths": 15,
    "returnontotalcapital.lasttwelvemonths": 10, #inital proxy for ROCE
    "ebitdamargin.lasttwelvemonths": 10, #initial proxy for Operating profit margin
    }
    print('Scanning for stocks with:')
    print(json.dumps(filters))

    min_volume = EquityQuery('gte',['avgdailyvol3m', 50_000])
    initial_filter = run_equity_query([min_volume] + [EquityQuery('gte',[f,t]) for f,t in filters.items()])

    print(f"{len(initial_filter.index)} passed initial screening")
    print('Testing for missing valuation metrics ')
    
    for field, threshold in filters.items():
        others = [EquityQuery('gte',[f,t]) for f,t in filters.items() if f !=field]

        #stocks that pass INCLUDING all filters
        passed = initial_filter
   
        #stocks that pass all EXCEPT the current filter
        everyone = run_equity_query(others + [min_volume])

        #stocks that fail INCLUDING the current filter
        failed = run_equity_query(others + [min_volume] + [EquityQuery("lt", [field, threshold])])
        
        #sybols with a known value for the currently excluded filter
        has_known_val = set(passed['symbol']) | set(failed['symbol'])

        #symbols that are in everyone but do not have a value for the currently excluded filter
        #hence we know that the query fails to provide a value for that filter
        missing = everyone[~everyone['symbol'].isin(has_known_val)]
        missing = cleanse_data(missing)
        missing.to_csv(f"./company_data/missing_value_for_{field}.csv", index=False)

    df = cleanse_data(initial_filter)
    date_time = datetime.datetime.now()
    df.to_csv(DATA/f"stock_universe_{date_time.strftime("%c")}.csv", index=False)

def run_equity_query(query_list: list):
    query = EquityQuery('and', query_list)
    results = []
    offset= 0
    while True:
        page = screen(query ,offset=offset,size=250)
        results += [{**q} for q in page["quotes"]]
        offset += 250
        time.sleep(1)

        if not page["quotes"] or offset >= page["total"]:
            break

    if not results:
        return pd.DataFrame(columns=['symbol']) #avoiding key error if no matches
    return pd.DataFrame(results)
  

def cleanse_data(df: pd.DataFrame):
    keep_columns = [
        'longName',
        'shortName',
        'symbol',
        'exchange',   
        'region',
        'currency',
        'financialCurrency',
        'averageDailyVolume3Month'
    ]
    df = df.reindex(columns=keep_columns)
    #prefer exchanges where currencies match reporting currency
    df['mismatch'] = (df['currency'].str.upper() != df['financialCurrency'].str.upper())
    df['name_key'] = (df['longName'].replace('',pd.NA)
                      .fillna(df['shortName'])
                      .fillna(df['symbol']))
    
    #lowecase and strip so that alternate listings dont pass through
    df['name_key'] = df['name_key'].str.lower().str.strip()

    df = (df.sort_values(['mismatch', 'averageDailyVolume3Month'], ascending=[True, False])
          .drop_duplicates('name_key')
          .drop(columns='name_key')
    )
    return df


