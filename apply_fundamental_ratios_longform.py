import pandas as pd
from datetime import datetime
import defs
from utils.load_company import load_company

from utils.is_data_stale import is_data_stale
import calc_fundamental_ratios as calc

def apply_fundamental_ratios_longform():

    if is_data_stale(defs.LONGFORM_RATIOS):
        return print('Ratio Calculations are up to date')

    rows = []
    for symbol in sorted(defs.COMPANY_DATA.iterdir()):
        print(f"Calculating company quality screen for {symbol}")

        try:
            data = load_company(defs.COMPANY_DATA, symbol) #get data in dict
            income = data['income']
            cashflow = data['cashflow']
            bs = data['bs']
            close_prices = data['close']

            quality = {
                'roce':  calc.roce(income,bs),
                'gross_margin' : calc.gross_margin(income),
                'operating_margin': calc.op_margin(income),
                'fcf_conversion': calc.fcf_conversion(income,cashflow),
                'ocf_conversion': calc.ocf_conversion(income,cashflow),
                'interest_cover': calc.interest_cover(income),
   
            }
            growth = {"revenue_growth": calc.revenue_growth(income)}

            valuation = {"fcf_yield": calc. fcf_yield(income, cashflow, close_prices)}

            groups = {"quality": quality, "growth": growth, "valuation": valuation}

            for group, metrics in groups.items():
                for metric, series in metrics.items():
                    for period, value in series.items():
                        rows.append(
                        {"symbol": symbol, 
                         "group": group,
                        "metric": metric,
                        "period": period, 
                        "value": value})

        except (FileNotFoundError, KeyError) as e:
            print(f"{symbol}: {repr(e)}")

    result = pd.DataFrame(rows)
    time_stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    result.to_csv(f"{defs.APP_DATA}/longform_ratios_{time_stamp}.csv", index =False)







