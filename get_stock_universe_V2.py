from yfinance import EquityQuery, screen
import pandas as pd
from pathlib import Path
import time
from datetime import datetime
import defs

def get_stock_universe_V2(check_missing: bool=False):

    DATA = Path(defs.APP_DATA)
    DATA.mkdir(parents=True, exist_ok=True)

    filters = {
    #core#
    "grossprofitmargin.lasttwelvemonths": ('gte',50),
    "ebitinterestexpense.lasttwelvemonths":('gte', 15),
    "returnontotalcapital.lasttwelvemonths":('gte',10), #inital proxy for ROCE
    "ebitdamargin.lasttwelvemonths":('gte',10), #initial proxy for Operating profit margin

    #additional#
    "totalrevenues1yrgrowth.lasttwelvemonths":('gte',-10), #not shrinking fast
    "netdebtebitda.lasttwelvemonths": ('lte',4), #not heavily indebted
    "netincomemargin.lasttwelvemonths": ('gt',0), #profitable
    "leveredfreecashflow.lasttwelvemonths":('gt',0) # not burning cash
    }

    print('Scanning for stocks with:','\n')
    print(filters, '\n')

    min_volume = EquityQuery('gte',['avgdailyvol3m', 100_000])
    initial_filter = run_equity_query([min_volume] + [EquityQuery(op, [f,t]) for f, (op,t) in filters.items()])

    print(f"{len(initial_filter.index)} symbols passed initial screening")

    if check_missing: check_missing_fields(initial_filter,filters,min_volume)

    df = cleanse_data(initial_filter)
    print(f"{len(df)} Companies in universe after de-duplication...\n")

    time_stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    df.to_csv(DATA/f"stock_universe_{time_stamp}.csv", index=False)
    
    print(f"Universe data saved in {DATA}/...")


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

def check_missing_fields(initial_filter, filters, min_vol):
        
    for field, (op, threshold) in filters.items():
        print(f"Testing for missing valuation metric: {field}")
        others = [EquityQuery(op ,[f,t]) for f, (op,t) in filters.items() if f !=field]

        #stocks that pass INCLUDING all filters
        passed = initial_filter
    
        #stocks that pass all EXCEPT the current filter
        everyone = run_equity_query(others + [min_vol])

        #stocks that fail INCLUDING the current filter
        opposite = {"gte": "lt", "gt": "lte", "lte": "gt"}
        failed = run_equity_query(others + [min_vol] + [EquityQuery(opposite[op], [field, threshold])])
            
        #sybols with a known value for the currently excluded filter
        has_known_val = set(passed['symbol']) | set(failed['symbol'])

        #symbols that are in everyone but do not have a value for the currently excluded filter
        #hence we know that the query fails to provide a value for that filter
        missing = everyone[~everyone['symbol'].isin(has_known_val)]
        missing = cleanse_data(missing)
        print(f"{len(missing)} companies do not have {field} data...\n")
        missing.to_csv(f"./company_data/missing_value_for_{field}.csv", index=False)


def cleanse_data(df: pd.DataFrame):
    print('Removing duplicate symbols...')
    
    keep_columns = [
        'longName',
        'shortName',
        'symbol',
        'fullExchangeName',   
        'currency',
        'financialCurrency',
        'averageDailyVolume3Month'
    ]
    df = df.reindex(columns=keep_columns)

    #prefer exchanges where currencies match reporting currency
    df['mismatch'] = (df['currency'].str.upper() != df['financialCurrency'].str.upper())

    df['name'] = (df['longName'].replace('',pd.NA)
                      .fillna(df['shortName'])
                      .fillna(df['symbol']))
    
    #lowercase and strip so that alternate listings dont pass through
    df['name'] = df['name'].str.lower().str.strip()

    df = (df.sort_values(['mismatch', 'averageDailyVolume3Month'], ascending=[True, False])
          .drop_duplicates('name')
          .drop(columns=['longName', 'shortName'])
    )
    return df
