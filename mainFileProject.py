import logging
import time
import numpy as np
import pandas as pd
import yfinance as yf
import requests
import tkinter as tk
from tkinter import scrolledtext, messagebox
from scipy.optimize import minimize
from sklearn.preprocessing import MinMaxScaler
from keras.models import Sequential
from keras.layers import Dense, LSTM
import ta
from alpaca_trade_api import REST
from textblob import TextBlob
from pycoingecko import CoinGeckoAPI
from binance.client import Client as BinanceClient
from decouple import config
from pypfopt import EfficientFrontier, risk_models, expected_returns

# Logging Configuration
logging.basicConfig(level=logging.INFO, filename='trading_bot.log',
                    format='%(asctime)s - %(levelname)s - %(message)s')

# Initialize API Clients
alpaca_client = None
binance_client = None
coingecko_client = CoinGeckoAPI()

# Hypothetical Mode Flag
hypothetical_mode = True

# Performance Metrics
performance_metrics = {
    'total_return': 0,
    'win_rate': 0,
    'max_drawdown': 0,
    'sharpe_ratio': 0,
}

def fetch_stock_data(tickers, start, end):
    """Fetch adjusted close price data for given stock tickers."""
    return yf.download(tickers, start=start, end=end)['Adj Close']

def fetch_crypto_data(tickers, start, end):
    """Fetch historical price data for given cryptocurrencies."""
    data = {}
    for ticker in tickers:
        result = coingecko_client.get_coin_market_chart_range_by_id(
            id=ticker,
            vs_currency='usd',
            from_timestamp=start,
            to_timestamp=end
        )
        prices = result['prices']
        df = pd.DataFrame(prices, columns=['timestamp', 'price'])
        df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
        df.set_index('timestamp', inplace=True)
        data[ticker] = df['price']
    return pd.concat(data.values(), axis=1, keys=data.keys())

def fetch_tweets_sentiment(accounts, count=100):
    """Fetch and analyze sentiment from specified Twitter accounts using RapidAPI."""
    sentiment_score = 0
    total_tweets = 0
    url = "https://twitter154.p.rapidapi.com/tweets" 
    headers = {
        "X-RapidAPI-Key": config('RAPIDAPI_KEY'),
        "X-RapidAPI-Host": "twitter154.p.rapidapi.com",
        "Content-Type": "application/json"
    }

    for account in accounts:
        querystring = {"username": account, "limit": count}
        try:
            response = requests.get(url, headers=headers, params=querystring)
            tweets = response.json().get('data', [])
            for tweet in tweets:
                analysis = TextBlob(tweet['text'])
                sentiment_score += analysis.sentiment.polarity
                total_tweets += 1
        except Exception as e:
            logging.error(f"Error fetching tweets for {account}: {e}")

    return sentiment_score / total_tweets if total_tweets > 0 else 0

def max_drawdown(returns):
    """Calculate the maximum drawdown from a series of returns."""
    cumulative_returns = (1 + returns).cumprod()
    peak = cumulative_returns.cummax()
    drawdown = (cumulative_returns - peak) / peak
    return drawdown.min()

def optimize_weights_nonlinear(sentiment_score, technical_score, sharpe_ratio, prediction):
    """Optimize weights based on given metrics using nonlinear optimization."""
    def objective(weights):
        return -(weights[0] * sentiment_score + 
                 weights[1] * technical_score + 
                 weights[2] * sharpe_ratio + 
                 weights[3] * prediction)

    constraints = [{'type': 'eq', 'fun': lambda x: np.sum(x) - 1}]  # Weights sum to 1
    bounds = [(0, 1) for _ in range(4)]  # Bounds for weights

    initial_guess = [0.25] * 4  # Initial guess for weights
    result = minimize(objective, initial_guess, bounds=bounds, constraints=constraints)

    return result.x if result.success else [0.25] * 4  # Default if optimization fails

def sharpe_ratio(returns, risk_free_rate=0.01):
    """Calculate the Sharpe Ratio for a given series of returns."""
    excess_returns = returns - risk_free_rate
    return np.mean(excess_returns) / np.std(excess_returns)

def calculate_technical_indicators(data):
    """Calculate technical indicators and determine trading signals."""
    signals = pd.DataFrame(index=data.index)
    signals['SMA'] = data.rolling(window=20).mean()
    signals['RSI'] = ta.momentum.RSIIndicator(data).rsi()
    bollinger = ta.volatility.BollingerBands(data)
    signals['BB_High'] = bollinger.bollinger_hband()
    signals['BB_Low'] = bollinger.bollinger_lband()
    macd = ta.trend.MACD(data)
    signals['MACD'] = macd.macd()
    signals['MACD_Signal'] = macd.macd_signal()
    
    technical_score = 0
    if signals['RSI'].iloc[-1] < 30 and data.iloc[-1] < signals['BB_Low'].iloc[-1]:
        technical_score = 1  # Buy signal
    elif signals['RSI'].iloc[-1] > 70 and data.iloc[-1] > signals['BB_High'].iloc[-1]:
        technical_score = -1  # Sell signal
    else:
        technical_score = 0  # Neutral

    return technical_score

def train_deep_learning_model(stock_data):
    """Train a deep learning model (LSTM) to predict stock prices."""
    scaler = MinMaxScaler(feature_range=(0, 1))
    scaled_data = scaler.fit_transform(stock_data.values.reshape(-1, 1))
    
    X, y = []
    for i in range(60, len(scaled_data)):
        X.append(scaled_data[i-60:i])
        y.append(scaled_data[i, 0])  # Predict the next closing price
    X, y = np.array(X), np.array(y)

    from sklearn.model_selection import train_test_split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = Sequential()
    model.add(LSTM(50, return_sequences=True, input_shape=(X_train.shape[1], 1)))
    model.add(LSTM(50))
    model.add(Dense(1))  # Output layer
    model.compile(optimizer='adam', loss='mean_squared_error')

    model.fit(X_train, y_train, epochs=100, batch_size=32, verbose=1)

    return model, scaler

def optimize_portfolio(stock_data):
    """Optimize the portfolio using expected returns and risk models."""
    mu = expected_returns.mean_historical_return(stock_data)
    S = risk_models.sample_cov(stock_data)

    ef = EfficientFrontier(mu, S)
    weights = ef.max_sharpe()  # Optimize for maximum Sharpe Ratio
    cleaned_weights = ef.clean_weights()  # Clean up weights to sum to 1
    return cleaned_weights

def backtest_strategy(stock_data, sentiment_score, technical_score, prediction):
    """Backtest the trading strategy and calculate performance metrics."""
    initial_balance = 10000  # Starting balance
    balance = initial_balance
    shares = 0
    total_trades = 0
    profitable_trades = 0

    for i in range(1, len(stock_data)):
        # Buy signal
        if sentiment_score > 0.5 and technical_score == 1:
            shares_to_buy = balance // stock_data['Close'].iloc[i]
            shares += shares_to_buy
            balance -= shares_to_buy * stock_data['Close'].iloc[i]
            logging.info(f"Buying {shares_to_buy} shares at {stock_data['Close'].iloc[i]}")
            total_trades += 1

        # Sell signal
        elif sentiment_score < -0.5 and technical_score == -1 and shares > 0:
            balance += shares * stock_data['Close'].iloc[i]
            logging.info(f"Selling {shares} shares at {stock_data['Close'].iloc[i]}")
            shares = 0  # Reset shares after selling
            profitable_trades += 1

    final_balance = balance + shares * stock_data['Close'].iloc[-1]
    total_return = (final_balance - initial_balance) / initial_balance * 100
    max_dd = max_drawdown(np.log(stock_data['Close'] / stock_data['Close'].shift(1)).dropna())

    # Update performance metrics
    performance_metrics['total_return'] = total_return
    performance_metrics['win_rate'] = profitable_trades / total_trades if total_trades > 0 else 0
    performance_metrics['max_drawdown'] = max_dd
    performance_metrics['sharpe_ratio'] = sharpe_ratio(np.log(stock_data['Close'] / stock_data['Close'].shift(1)).dropna())

    logging.info(f"Backtest completed. Final balance: {final_balance}, Total return: {total_return:.2f}%, Win rate: {performance_metrics['win_rate']:.2f}, Max Drawdown: {max_dd:.2f}")

    return final_balance, total_return, performance_metrics

def buy_crypto(client, ticker, amount):
    """Execute a market buy order for the specified cryptocurrency."""
    if hypothetical_mode:
        logging.info(f"Hypothetical buy of {amount} {ticker}")
    else:
        try:
            order = client.order_market_buy(
                symbol=ticker,
                quantity=amount
            )
            logging.info(f"Bought {amount} {ticker}: {order}")
        except Exception as e:
            logging.error(f"Error buying {ticker}: {e}")

def sell_crypto(client, ticker, amount):
    """Execute a market sell order for the specified cryptocurrency."""
    if hypothetical_mode:
        logging.info(f"Hypothetical sell of {amount} {ticker}")
    else:
        try:
            order = client.order_market_sell(
                symbol=ticker,
                quantity=amount
            )
            logging.info(f"Sold {amount} {ticker}: {order}")
        except Exception as e:
            logging.error(f"Error selling {ticker}: {e}")

def buy_stock(client, ticker):
    """Execute a market buy order for the specified stock."""
    if hypothetical_mode:
        logging.info(f"Hypothetical buy of {ticker}")
    else:
        try:
            current_price = client.get_last_trade(ticker).price
            quantity = 1  # Adjust based on your strategy
            order = client.submit_order(
                symbol=ticker,
                qty=quantity,
                side='buy',
                type='market',
                time_in_force='gtc'
            )
            logging.info(f"Order response: {order}")
        except Exception as e:
            logging.error(f"Error buying {ticker}: {e}")

def sell_stock(client, ticker):
    """Execute a market sell order for the specified stock."""
    if hypothetical_mode:
        logging.info(f"Hypothetical sell of {ticker}")
    else:
        try:
            positions = client.list_positions()
            for pos in positions:
                if pos.symbol == ticker:
                    quantity = int(pos.qty)
                    order = client.submit_order(
                        symbol=ticker,
                        qty=quantity,
                        side='sell',
                        type='market',
                        time_in_force='gtc'
                    )
                    logging.info(f"Order response: {order}")
        except Exception as e:
            logging.error(f"Error selling {ticker}: {e}")

def trading_bot(client, stock_tickers, crypto_tickers):
    """Main trading bot function to analyze and execute trades."""

    # Fetch and process stock data
    stock_data = fetch_stock_data(stock_tickers, "2024-01-01", "2024-12-31")
    stock_data['Close'] = stock_data.mean(axis=1)  # Average close if multiple tickers
    technical_score_stock = calculate_technical_indicators(stock_data['Close'])

    # Fetch and analyze sentiment for stocks
    twitter_accounts_stocks = ['account1', 'account2', 'account3']  # Replace with actual Twitter accounts
    sentiment_score_stock = fetch_tweets_sentiment(twitter_accounts_stocks, count=100)

    # Train LSTM model and make a prediction for stocks
    model_stock, scaler_stock = train_deep_learning_model(stock_data['Close'])
    prediction_stock = model_stock.predict(scaler_stock.transform(stock_data['Close'].values.reshape(-1, 1))[-60:].reshape(1, 60, 1))
    prediction_stock = prediction_stock[0][0]  # Get the predicted value

    # Optimize portfolio weights for stocks
    optimal_weights_stock = optimize_portfolio(stock_data)

    # Backtest the strategy for stocks
    final_balance_stock, total_return_stock, metrics_stock = backtest_strategy(stock_data, sentiment_score_stock, technical_score_stock, prediction_stock)

    # Calculate final Investment Surety score for stocks
    final_is_score_stock = (optimal_weights_stock.get(stock_tickers[0], 0) * sentiment_score_stock + 
                            optimal_weights_stock.get(stock_tickers[1], 0) * technical_score_stock + 
                            metrics_stock['sharpe_ratio'])

    logging.info(f"Final Investment Surety for Stocks: {final_is_score_stock}")

    # Trading logic for stocks
    for ticker in stock_tickers:
        if final_is_score_stock > 0.5:  # Adjust this threshold as needed
            buy_stock(client, ticker)
            logging.info(f"Buying {ticker} based on Investment Surety score.")
        elif final_is_score_stock < -0.5:  # Adjust this threshold as needed
            sell_stock(client, ticker)
            logging.info(f"Selling {ticker} based on Investment Surety score.")

    # Fetch and process crypto data
    start_timestamp = int(time.mktime(time.strptime("2024-01-01", "%Y-%m-%d")))
    end_timestamp = int(time.mktime(time.strptime("2024-12-31", "%Y-%m-%d")))
    crypto_data = fetch_crypto_data(crypto_tickers, start_timestamp, end_timestamp)
    crypto_data['Close'] = crypto_data.mean(axis=1)  # Average close if multiple tickers
    technical_score_crypto = calculate_technical_indicators(crypto_data['Close'])

    # Fetch and analyze sentiment for crypto
    twitter_accounts_crypto = ['crypto_account1', 'crypto_account2', 'crypto_account3']  # Replace with actual Twitter accounts
    sentiment_score_crypto = fetch_tweets_sentiment(twitter_accounts_crypto, count=100)

    # Train LSTM model and make a prediction for crypto
    model_crypto, scaler_crypto = train_deep_learning_model(crypto_data['Close'])
    prediction_crypto = model_crypto.predict(scaler_crypto.transform(crypto_data['Close'].values.reshape(-1, 1))[-60:].reshape(1, 60, 1))
    prediction_crypto = prediction_crypto[0][0]  # Get the predicted value

    # Optimize portfolio weights for crypto
    optimal_weights_crypto = optimize_portfolio(crypto_data)

    # Backtest the strategy for crypto
    final_balance_crypto, total_return_crypto, metrics_crypto = backtest_strategy(crypto_data, sentiment_score_crypto, technical_score_crypto, prediction_crypto)

    # Calculate final Investment Surety score for crypto
    final_is_score_crypto = (optimal_weights_crypto.get(crypto_tickers[0], 0) * sentiment_score_crypto + 
                             optimal_weights_crypto.get(crypto_tickers[1], 0) * technical_score_crypto + 
                             metrics_crypto['sharpe_ratio'])

    logging.info(f"Final Investment Surety for Crypto: {final_is_score_crypto}")

    # Trading logic for crypto
    for crypto_ticker in crypto_tickers:
        if final_is_score_crypto > 0.5:
            buy_crypto(binance_client, crypto_ticker, 1)  # Example amount
        elif final_is_score_crypto < -0.5:
            sell_crypto(binance_client, crypto_ticker, 1)  # Example amount

    return (final_balance_stock, total_return_stock, metrics_stock,
            final_balance_crypto, total_return_crypto, metrics_crypto)  # Return results for GUI display

class InvestmentApp:
    def __init__(self, master):
        """Initialize the main application window."""
        self.master = master
        master.title("Investment Optimizer")

        # Hypothetical Mode Toggle
        self.hypothetical_var = tk.BooleanVar(value=hypothetical_mode)
        self.hypothetical_checkbox = tk.Checkbutton(master, text="Hypothetical Mode", variable=self.hypothetical_var, command=self.toggle_hypothetical)
        self.hypothetical_checkbox.pack()

        # API Key Input Section
        self.label_api_keys = tk.Label(master, text="Enter API Keys:")
        self.label_api_keys.pack()
        
        self.label_alpaca_key = tk.Label(master, text="Alpaca API Key (in .env):")
        self.label_alpaca_key.pack()
        
        self.label_alpaca_secret = tk.Label(master, text="Alpaca API Secret (in .env):")
        self.label_alpaca_secret.pack()
        
        self.label_binance_key = tk.Label(master, text="Binance API Key (in .env):")
        self.label_binance_key.pack()
        
        self.label_binance_secret = tk.Label(master, text="Binance API Secret (in .env):")
        self.label_binance_secret.pack()
        
        self.label_rapidapi_key = tk.Label(master, text="RapidAPI Key (in .env):")
        self.label_rapidapi_key.pack()

        # Stock and Crypto Input Section
        self.label_stocks = tk.Label(master, text="Enter Stock Tickers (comma-separated):")
        self.label_stocks.pack()
        self.ticker_entry = tk.Entry(master)
        self.ticker_entry.pack()

        self.label_crypto = tk.Label(master, text="Enter Crypto Tickers (comma-separated):")
        self.label_crypto.pack()
        self.crypto_entry = tk.Entry(master)
        self.crypto_entry.pack()

        # Analyze Button
        self.analyze_button = tk.Button(master, text="Analyze", command=self.analyze)
        self.analyze_button.pack()

        # Result and Debugging Output
        self.result_label = scrolledtext.ScrolledText(master, width=50, height=20)
        self.result_label.pack()

    def toggle_hypothetical(self):
        """Toggle hypothetical mode on or off."""
        global hypothetical_mode
        hypothetical_mode = self.hypothetical_var.get()

    def analyze(self):
        """Analyze stock and cryptocurrency data based on user input."""
        global alpaca_client, binance_client

        # Set API keys from the environment variables
        try:
            API_KEY = config('ALPACA_API_KEY')
            API_SECRET = config('ALPACA_API_SECRET')
            BINANCE_API_KEY = config('BINANCE_API_KEY')
            BINANCE_API_SECRET = config('BINANCE_API_SECRET')
            RAPIDAPI_KEY = config('RAPIDAPI_KEY')
        except KeyError as e:
            messagebox.showerror("Error", f"Missing environment variable: {e}")
            return

        # Initialize Alpaca API client
        alpaca_client = REST(API_KEY, API_SECRET, base_url="https://paper-api.alpaca.markets")

        # Initialize Binance API client
        binance_client = BinanceClient(BINANCE_API_KEY, BINANCE_API_SECRET)

        # Get tickers and run the trading bot
        stock_tickers = self.ticker_entry.get().split(',')
        crypto_tickers = self.crypto_entry.get().split(',')

        # Run trading bot and get backtest results
        try:
            (final_balance_stock, total_return_stock, metrics_stock,
             final_balance_crypto, total_return_crypto, metrics_crypto) = trading_bot(alpaca_client, stock_tickers, crypto_tickers)

            # Display results in the GUI
            self.result_label.delete(1.0, tk.END)
            self.result_label.insert(tk.END, f"Stocks:\n")
            self.result_label.insert(tk.END, f"Final Balance: ${final_balance_stock:.2f}\n")
            self.result_label.insert(tk.END, f"Total Return: {total_return_stock:.2f}%\n")
            self.result_label.insert(tk.END, f"Win Rate: {metrics_stock['win_rate']:.2f}\n")
            self.result_label.insert(tk.END, f"Max Drawdown: {metrics_stock['max_drawdown']:.2f}\n")
            self.result_label.insert(tk.END, f"Sharpe Ratio: {metrics_stock['sharpe_ratio']:.2f}\n")
            self.result_label.insert(tk.END, "\nCryptocurrencies:\n")
            self.result_label.insert(tk.END, f"Final Balance: ${final_balance_crypto:.2f}\n")
            self.result_label.insert(tk.END, f"Total Return: {total_return_crypto:.2f}%\n")
            self.result_label.insert(tk.END, f"Win Rate: {metrics_crypto['win_rate']:.2f}\n")
            self.result_label.insert(tk.END, f"Max Drawdown: {metrics_crypto['max_drawdown']:.2f}\n")
            self.result_label.insert(tk.END, f"Sharpe Ratio: {metrics_crypto['sharpe_ratio']:.2f}\n")

            logging.info("Analysis complete, results displayed in the GUI.")
        except Exception as e:
            logging.error(f"Error during trading bot execution: {e}")
            messagebox.showerror("Error", f"An error occurred during analysis: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = InvestmentApp(root)
    root.mainloop()
