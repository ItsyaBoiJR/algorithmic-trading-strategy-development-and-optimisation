import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.preprocessing import MinMaxScaler

class TradingStrategy:
    def __init__(self, window_size=14):
        self.window_size = window_size
        self.scaler = MinMaxScaler()

    def calculate_technical_indicators(self, data):
        data['SMA'] = data['Close'].rolling(window=self.window_size).mean()
        data['Momentum'] = data['Close'] - data['Close'].shift(self.window_size)
        data['Volatility'] = data['Close'].rolling(window=self.window_size).std()
        data = data.dropna()
        return data

    def integrate_sentiment(self, data, sentiment_scores):
        data['Sentiment'] = sentiment_scores[:len(data)]
        return data

    def generate_signals(self, data):
        data['Signal'] = 0
        data.loc[(data['Close'] > data['SMA']) & (data['Sentiment'] > 0), 'Signal'] = 1
        data.loc[(data['Close'] < data['SMA']) & (data['Sentiment'] < 0), 'Signal'] = -1
        return data

    def backtest(self, data):
        data['Strategy_Return'] = data['Signal'].shift(1) * (data['Close'].pct_change())
        data['Cumulative_Return'] = (1 + data['Strategy_Return']).cumprod()
        return data

class SentimentModel(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super(SentimentModel, self).__init__()
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(hidden_dim, output_dim)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)
        x = self.sigmoid(x)
        return x

def generate_dummy_sentiment_scores(data_length):
    np.random.seed(42)
    return np.random.uniform(-1, 1, data_length)

if __name__ == '__main__':
    # Generate dummy market data
    np.random.seed(42)
    dates = pd.date_range(start="2020-01-01", periods=200)
    close_prices = np.cumsum(np.random.randn(200)) + 100
    market_data = pd.DataFrame({'Date': dates, 'Close': close_prices})
    
    # Initialize trading strategy
    strategy = TradingStrategy(window_size=14)
    market_data = strategy.calculate_technical_indicators(market_data)
    
    # Generate dummy sentiment scores
    sentiment_scores = generate_dummy_sentiment_scores(len(market_data))
    market_data = strategy.integrate_sentiment(market_data, sentiment_scores)
    
    # Generate trading signals
    market_data = strategy.generate_signals(market_data)
    
    # Backtest the strategy
    market_data = strategy.backtest(market_data)
    
    # Print results
    print(market_data[['Date', 'Close', 'SMA', 'Momentum', 'Volatility', 'Sentiment', 'Signal', 'Cumulative_Return']].tail())