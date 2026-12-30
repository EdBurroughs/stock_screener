import pandas as pd

'''
Free cash flow (FCF) is the cash a business has left over after paying for its day-to-day operations and maintaining or expanding its physical assets (capital expenditures). 
In plain terms, it's the discretionary cash pile a company can use to pay down debt, fund dividends, buy back shares, or invest in new opportunities.

The Core Formula

Free CashFlow =Operating CashFlow- Capital Expenditures
• Example: If a bakery brings in £100,000 in operating cash from sales and spends £30,000 on a new oven, its FCF is £70,000.
• Alternative view: Analysts also calculate Free Cash Flow to the Firm (FCFF / unlevered)—cash available before lender payments—and Free Cash Flow to Equity (FCFE / levered)—cash available to shareholders after debt obligations.
'''

#todo: optionally adjust for debt/leverage
def fcf_yield(income:pd.DataFrame,cashflow:pd.DataFrame, close_price_hist:pd.Series)->pd.Series:

    fcf = cashflow.loc['Free Cash Flow'].dropna().sort_index()
    avg_shares = income.loc['Diluted Average Shares'].dropna().sort_index()
    close_price_hist.index = close_price_hist.index.tz_localize(None)

    report_date_prices = close_price_hist.asof(avg_shares.index)
    market_cap = report_date_prices * avg_shares
    fcf_yield_pc = ((fcf/market_cap)*100).dropna()

    return fcf_yield_pc

'''
ROCE:
The formula for return on capital employed (ROCE) is ROCE = EBIT ÷ Capital Employed

• EBIT (operating profit): Earnings before interest and tax (or taxation), taken from the income statement.
• Capital employed: Usually calculated in one of two ways from the balance sheet:
	• Total assets − Current liabilities
	• Total equity + Non-current liabilities (share capital, retained earnings, and long-term borrowings)

Quick example;
If a business has an operating profit of £300,000, equity of £1,000,000, and non-current liabilities of £200,000:
1. Capital employed = £1,000,000 + £200,000 = £1,200,000
2. ROCE = £300,000 ÷ £1,200,000 = 0.25 (or 25%)
'''

def roce(income:pd.DataFrame, bs: pd.DataFrame):

    capital = bs.loc['Total Assets'] - bs.loc['Current Liabilities']
    #excluding -ve capital and loss making years
    return (income.loc['EBIT']/capital.where(capital>0)).dropna().sort_index()

'''
Gross margin measures product-level profitability after direct production costs (COGS), 
whereas operating margin measures whole-company profitability after also subtracting operating expenses.
Because operating margin deducts everything gross margin deducts plus overheads it sits lower on the income statement 
and acts as a stricter test of core business efficiency (before interest and taxes).

Core questions:	
    Are the unit economics and pricing solid?-->Gross margin	
    Does the organization make money running itself?-->Operating margin

'''

def gross_margin(income: pd.DataFrame):
    return (income.loc["Gross Profit"] / income.loc["Total Revenue"]).dropna().sort_index()

def op_margin(income: pd.DataFrame):
    return (income.loc["Operating Income"] / income.loc["Total Revenue"]).dropna().sort_index()


def ocf_conversion(income:pd.DataFrame, cashflow:pd.DataFrame):
    profit = income.loc["Net Income"]
    return (cashflow.loc["Operating Cash Flow"] / profit.where(profit > 0)).dropna().sort_index()

def fcf_conversion(income:pd.DataFrame, cashflow:pd.DataFrame):
    profit = income.loc["Net Income"]
    return (cashflow.loc["Free Cash Flow"] / profit.where(profit > 0)).dropna().sort_index()


def interest_cover(income):
    if "Interest Expense" not in income.index:
        return pd.Series(dtype=float)
    interest = income.loc["Interest Expense"]
    return (income.loc["EBIT"] / interest.where(interest > 0))

def revenue_growth(income):
    rev = income.loc["Total Revenue"].dropna().sort_index()
    return rev.pct_change().dropna()
