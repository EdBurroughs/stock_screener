import pandas as pd
from datetime import date
from defs import COMPANY_DATA_FOLDER
from utils import get_symbol_list, load_company
import calc_fundamental_ratios as calc

universe = get_symbol_list(COMPANY_DATA_FOLDER)

def calculate_fundamental_ratios_longform(universe:pd.Series):
    rows = []
    for symbol in universe:
        print(f"Calculating company quality screen for {symbol}")

        try:
            data = load_company(COMPANY_DATA_FOLDER, symbol) #get data in dict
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
    result.to_csv(f"{COMPANY_DATA_FOLDER}/longform_ratios_{date.today()}.csv", index =False)


calculate_fundamental_ratios_longform(universe)







