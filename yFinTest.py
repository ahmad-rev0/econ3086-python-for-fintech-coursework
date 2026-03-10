import yfinance as yfin
import pandas as pd
from datetime import datetime, timedelta

def get_past_week_data(tickers):
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=7)
    
    def fetch_data(start_date, end_date):
        data = yfin.download(tickers, start=start_date, end=end_date, interval='1d')
        return data
    
    data = fetch_data(start_date, end_date)
    
    while len(data) < 7:
        start_date -= timedelta(days=7 - len(data))
        data = fetch_data(start_date, end_date)
    
    return data

tickers = ['AAPL', 'MSFT', 'NVDA', 'TSLA', 'MS', 'GS']
past_week_data = get_past_week_data(tickers)
closing_prices = past_week_data['Close']
change_over_week = (closing_prices.iloc[-1] - closing_prices.iloc[0]) / closing_prices.iloc[0]
best_performer = change_over_week.idxmax()

print("Closing prices over the past week:")
print(closing_prices)

print("Best-performing ticker over the past week:")
print(best_performer)
