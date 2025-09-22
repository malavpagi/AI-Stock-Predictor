from src.Data_preprocessing import load_data, handle_missing_values, scale_features, split_data
from sklearn.preprocessing import PolynomialFeatures
from src.model_training import test_model, train_model
import numpy as np
import seaborn as sns
from sklearn.metrics import mean_squared_error
import matplotlib.pyplot as plt
import pandas as pd
import pickle

if __name__ == '__main__':

    filename = 'zomato_stock_prices.csv'
    data = load_data(f'..\\Projects\\Stock_Price_AI\\Data\\{filename}')
    data = data.iloc[-30:]
    print('Data loaded successfully.')

    data = handle_missing_values(data)
    print('Missing values handled successfully.')

    x = data[['Open', 'High', 'Low', 'Volume']]


    x_scaled, scaler = scale_features(x)

    deg = 1
    poly = PolynomialFeatures(deg)
    x_poly = poly.fit_transform(x_scaled)

   #  x_train, x_test, y_train, y_test, scaler = split_data(data)
   #  print('Data split into training and testing sets.')

    # Train and Test model
   #  model = train_model(x_train, y_train)
   #  print('Model trained successfully.')
    with open("..\\Projects\\Stock_Price_AI\\Models\\poly_reg_model_zomato_stock_prices.pkl", 'rb') as file:
       model = pickle.load(file)

    prediction = model.predict(x_poly[-1].reshape(1, -1))  # Predict for the most recent data
    print(f'Predicted closing price:', prediction[0])

   #  y_test_pred, mse, r2 = test_model(model, x_test, y_test)
   #  y_train_pred = model.predict(x_train)
   #  train_mse = mean_squared_error(y_train, y_train_pred)

    # Save model
   #  modelpath = f'..\\Projects\\Stock_Price_AI\\Models\\poly_reg_model_{filename[:-4]}.pkl'
   #  with open(modelpath, 'wb') as file:
   #      pickle.dump(model, file)
   #  print('Model saved successfully.\n')

   #  print(f"\n---------------------------------\nwipro_stock_prices\n => Training MSE: {train_mse:.2f}")
   #  print(f" => Testing MSE: {mse:.2f}")
   #  print(f" => R2: {r2:0.2f}\n---------------------------------\n")

   #  plt.figure(figsize=(10, 6))
   #  plt.plot(y_test.values, label='Actual Prices', color='blue')
   #  plt.plot(y_test_pred, label='Predicted Prices', color='red')
   #  plt.title(f"Actual vs Predicted Prices of Wipro")
   #  plt.xlabel("Test Data Points")
   #  plt.ylabel("Close Price")
   #  plt.legend()
   #  plt.show()

   #  train_residuals = y_train - y_train_pred
   #  test_residuals = y_test - y_test_pred
   #  threshold = 3 * np.std(test_residuals)
   #  outliers = np.where(np.abs(test_residuals) > threshold)
    
   #  # # # Residuals vs. Predicted Values
   #  # # # plt.figure(figsize=(14, 6))

   #  # # # plt.subplot(1, 2, 1)
   #  # # # plt.scatter(y_train_pred, train_residuals, alpha=0.7, label='Training')
   #  # # # plt.axhline(0, color='red', linestyle='--', linewidth=1)
   #  # # # plt.title("Residuals vs. Predicted Values (Training)")
   #  # # # plt.xlabel("Predicted Values")
   #  # # # plt.ylabel("Residuals")
   #  # # # plt.legend()

   #  # # # plt.subplot(1, 2, 2)
   #  # # # plt.scatter(y_test_pred, test_residuals, alpha=0.7, color='orange', label='Testing')
   #  # # # plt.axhline(0, color='red', linestyle='--', linewidth=1)
   #  # # # plt.title("Residuals vs. Predicted Values (Testing)")
   #  # # # plt.xlabel("Predicted Values")
   #  # # # plt.ylabel("Residuals")
   #  # # # plt.legend()

   #  # # # plt.tight_layout()
   #  # # # plt.show()

   # # Histogram and KDE of Residuals
   #  plt.figure(figsize=(12, 6))
   #  sns.histplot(train_residuals, kde=True, color='blue', label='Training Residuals', alpha=0.6)
   #  sns.histplot(test_residuals, kde=True, color='orange', label='Testing Residuals', alpha=0.6)
   #  plt.axvline(0, color='red', linestyle='--', linewidth=1)
   #  plt.title("Distribution of Residuals of wipro")
   #  plt.xlabel("Residuals")
   #  plt.legend()
   #  plt.show()
