import pandas as pd
import matplotlib.pyplot as plt
import mplfinance as mpf

def plot_close_price(data_path):

    # Load Data
    data = pd.read_csv(data_path, parse_dates=['Date'], index_col='Date')

    # Plot closing price
    plt.figure(figsize=(12,6))
    plt.plot(data.index, data['Close'], color='blue', label='Close Price')
    plt.title('Stock Closing Price Over Time')
    plt.xlabel('Date')
    plt.ylabel('Closing Price (USD)')
    plt.legend()
    plt.grid()
    plt.show()

def plot_volume(data_path):

    # Load Data
    data = pd.read_csv(data_path, parse_dates=['Date'], index_col='Date')

    # Plot volume
    plt.figure(figsize=(12,6))
    plt.plot(data.index, data['Volume'], color='orange')
    plt.title("Stock Volume Over Time")
    plt.xlabel('Date')
    plt.ylabel('Volume')
    plt.grid()
    plt.show()

def plot_candlestick(data_path):

    # Load Data
    data = pd.read_csv(data_path, parse_dates=['Date'], index_col='Date')

    # Plot Candlestick
    mpf.plot(data, type='candle', style='charles', title='Candlestick Chart', ylabel='Price (USD)', volume=True)

