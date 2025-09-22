import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.preprocessing import PolynomialFeatures
from sklearn.model_selection import train_test_split

def load_data(data_path):
    
    # Read data.
    data = pd.read_csv(data_path, skiprows=3)

    data.columns = ['Date', 'Adj_Close', 'Close', 'High', 'Low', 'Open', 'Volume']

    # Convert the 'Date' column to datetime and set it as the index.
    data['Date'] = pd.to_datetime(data['Date'])
    data.set_index('Date', inplace=True)
    return data

def handle_missing_values(data):

    # Handle missing values in the dataset.
    data = data.dropna() # Remove rows with no data.
    return data

def scale_features(X):

    # Scale the features using MinMaxScaler.
    scaler = MinMaxScaler()
    X_scaled = scaler.fit_transform(X)
    return X_scaled, scaler

def split_data(data):

    # Split data into training set and testing set.
    # Select features X and Y.
    data = data.sample(frac=1, random_state=42).reset_index(drop=True)
    x = data[['Open', 'High', 'Low', 'Volume']]
    y = data[['Close']]

    # scale features
    x_scaled, scaler = scale_features(x)

    deg = 1
    poly = PolynomialFeatures(deg)
    x_poly = poly.fit_transform(x_scaled)

    # Split data
    x_train,x_test,y_train,y_test = train_test_split(x_poly, y, test_size=0.2, random_state=42)
    # x_train = scaler.fit_transform(x_train)
    # x_test = scaler.transform(x_test)
    # y_train = scaler.fit_transform(y_train.values.reshape(-1, 1))
    # y_test = scaler.transform(y_test.values.reshape(-1, 1))
    return x_train, x_test, y_train, y_test, scaler

