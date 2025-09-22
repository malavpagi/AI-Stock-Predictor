from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import pickle

def train_model(x_train, y_train):
    model = LinearRegression()
    model.fit(x_train,y_train)
    return model

def test_model(model, x_test, y_test):
    y_test_pred = model.predict(x_test)
    MSE = mean_squared_error(y_test, y_test_pred)
    r2 = r2_score(y_test, y_test_pred)
    return y_test_pred, MSE, r2

def save_model(model, filepath):
    with open(filepath, 'wb') as file:
        pickle.dump(model, file)
    print(f"Model saved to {filepath}")

