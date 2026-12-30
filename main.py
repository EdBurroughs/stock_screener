from get_stock_universe_V2 import get_stock_universe_V2
from apply_fundamental_ratios_longform import apply_fundamental_ratios_longform

if __name__ == '__main__':
    universe = get_stock_universe_V2(check_missing=True)
    apply_fundamental_ratios_longform(universe)




