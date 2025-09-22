import pandas as pd
import yfinance as yf

def fetch_stock_data(com_name, start_date, end_date, save_path):

    # Fetch data
    print(f'Fetching data for {com_name}')
    data = yf.download(com_name, start=start_date, end=end_date)
    data.to_csv(save_path)
    print(f'Data saved to {save_path}')

if __name__ == '__main__':

    fetch_stock_data('ITC.NS', '2020-01-01', '2025-01-25', '..\\Projects\\Stock_Price_AI\\Data\\itc_stock_prices_recent.csv')