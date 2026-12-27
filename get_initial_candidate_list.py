from yfinance import EquityQuery, screen
import pandas as pd
import time

def get_inital_candidate_list(min_ttm_gross_margin = 60, min_tt_intcover=15, min_avg_vol = 10_000):
    
    filters = [
        EquityQuery("gt", ["grossprofitmargin.lasttwelvemonths", min_ttm_gross_margin]),
        EquityQuery("gt", ["ebitinterestexpense.lasttwelvemonths", min_tt_intcover]),
        EquityQuery("gt", ["avgdailyvol3m", min_avg_vol])
    ]

    results = []
    for region in ["us", "gb", "de", "fr", "nl", "ch"]:
        query = EquityQuery("and",[*filters,EquityQuery('eq',["region",region])])
        offset= 0
        while True:
            page = screen(query,offset=offset,size=250)
            results += [{**q, "search_region": region} for q in page["quotes"]]
            offset += 250
            time.sleep(1)

            if not page["quotes"] or offset >= page["total"]:
                break

    return pd.DataFrame(results).drop_duplicates("symbol")



