import nasdaqdatalink as nsdq
import pandas as pd

nsdq.ApiConfig.api_key = 's-wvxAg-fxUmZ2kVfMxg'
NVDAPricesLast5Yrs = nsdq.get_table('WIKI/PRICES', qopts={'columns': ['date', 'adj_close', 'close']}, ticker='NVDA', date={'gte': '2013-01-01', 'lte': '2018-12-31'})

df = pd.DataFrame(NVDAPricesLast5Yrs)
df['date'] = pd.to_datetime(df['date'])
df.set_index('date', inplace=True)
pricesAtYearEnds = df.resample('YE').last()
adj_close_prices = pricesAtYearEnds['adj_close']
print("Adjusted close prices at year ends:")
print(adj_close_prices)
close_prices = pricesAtYearEnds['close']
print("Raw close prices at year ends:")
print(close_prices)

if len(adj_close_prices) > 1:
    start_price_adj = adj_close_prices.iloc[0]
    end_price_adj = adj_close_prices.iloc[-1]
    percInc_adj = ((end_price_adj - start_price_adj) / start_price_adj) * 100
    print("Percentage increase in the adjusted closing price from the end of 2013 to the end of 2018:")
    print("{} %".format(percInc_adj))
else:
    print("Not enough data to calculate the percentage increase for adjusted closing prices.")

if len(close_prices) > 1:
    start_price_close = close_prices.iloc[0]
    end_price_close = close_prices.iloc[-1]
    percInc_close = ((end_price_close - start_price_close) / start_price_close) * 100
    print("Percentage increase in the raw closing price from the end of 2013 to the end of 2018:")
    print("{} %".format(percInc_close))
else:
    print("Not enough data to calculate the percentage increase for raw closing prices.")
