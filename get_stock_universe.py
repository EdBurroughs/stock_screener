from yfinance import EquityQuery, screen
import pandas as pd
import time

#todo: add filters for roce etc in intial screen
MIN_ROTC_PREFILTER = 15.0
MIN_EBITDA_MARGIN_PREFILTER = 15.0

def get_stock_universe():
    universe_raw_df = run_initial_query()
    df = cleanse_data(universe_raw_df)
    df.to_csv('./company_data/stock_universe.csv')


def run_initial_query(min_ttm_gross_margin = 60, min_ttm_int_cover=15, min_avg_vol = 100_000):
    
    print(f"Screening stocks: \n min_gross_margin: {min_ttm_gross_margin} \n min_interest_cover: {min_ttm_int_cover} \n min_avg_volume: {min_avg_vol} \n min_rotc: {MIN_ROTC_PREFILTER} \n min_ebitda_margin: {MIN_EBITDA_MARGIN_PREFILTER}")
  
    
    filters = [
        EquityQuery("gt", ["grossprofitmargin.lasttwelvemonths", min_ttm_gross_margin]),
        EquityQuery("gt", ["ebitinterestexpense.lasttwelvemonths", min_ttm_int_cover]),
        EquityQuery("gt", ["avgdailyvol3m", min_avg_vol]),
        EquityQuery("gt",["returnontotalcapital.lasttwelvemonths",MIN_ROTC_PREFILTER]),
        EquityQuery("gt",["ebitdamargin.lasttwelvemonths", MIN_EBITDA_MARGIN_PREFILTER])
    ]

    results = []
    for region in ["us", "gb", "de", "fr", "nl", "ch"]:
        query = EquityQuery("and",[*filters,EquityQuery('eq',["region",region])])
        query_dict = query.to_dict()
        print(query_dict)
        offset= 0
        while True:
            page = screen(query,offset=offset,size=250)
            results += [{**q, "search_region": region} for q in page["quotes"]]
            offset += 250
            time.sleep(1)

            if not page["quotes"] or offset >= page["total"]:
                break

    df = pd.DataFrame(results).drop_duplicates("symbol")
    print(f"{len(df.index)} stocks found.")
    return df


def cleanse_data(df: pd.DataFrame):
    keep_columns = [
        'longName',
        'symbol',
        'exchange',   
        'region',
        'currency',
        'financialCurrency',
        'marketCap',
        'averageDailyVolume3Month',
        'dividendDate',
        'sharesOutstanding',	
        'impliedSharesOutstanding',
        'search_region'	
    ]
    df = df.reindex(columns=keep_columns)
    #prefer exchanges where currecies match reporting currency
    df['mismatch'] = (df['currency'].str.upper() != df['financialCurrency'].str.upper())
    df = df.sort_values(['mismatch', 'averageDailyVolume3Month'], ascending=[True, False]).drop_duplicates('longName')
    return df


