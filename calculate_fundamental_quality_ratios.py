import pandas as pd
from datetime import date
from defs import COMPANY_DATA_FOLDER
from utils import get_symbol_list, load_company
from fundamental_ratio_calculations import gross_margin, roce, ocf_conversion, fcf_conversion, interest_cover,op_margin,fcf_yield

universe = get_symbol_list(COMPANY_DATA_FOLDER)

def calculate_fundamental_quality_ratios(universe:pd.Series):
    
    rows = []
    for symbol in universe:
        print(f"Calculating company quality screen for {symbol}")
        row = {
            'symbol': symbol
        }
        try:
            data = load_company(COMPANY_DATA_FOLDER, symbol) #get data in dict
            income = data['income']
            cashflow = data['cashflow']
            bs = data['bs']
            close_prices = data['close']

            metrics = {
                'roce':  roce(income,bs),
                'gross_margin' : gross_margin(income),
                'operating_margin': op_margin(income),
                'fcf_conversion': fcf_conversion(income,cashflow),
                'ocf_conversion': ocf_conversion(income,cashflow),
                'interest_cover': interest_cover(income),
                'fcf_yield': fcf_yield(income,cashflow,close_prices)
            }
            
            for metric, series in metrics.items():
               
                row[f"{metric}_min"] = series.min()
                row[f"{metric}_latest"] = series.iloc[-1] if len(series) else None
                row[f"{metric}_years"] = len(series)

        except (FileNotFoundError, KeyError) as e:
            print(f"{symbol}: {repr(e)}")

        rows.append(row)

    result = pd.DataFrame(rows)
    result.to_csv(f"{COMPANY_DATA_FOLDER}/quality_screen_{date.today()}.csv", index =False)


    
calculate_fundamental_quality_ratios(universe)







