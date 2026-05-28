# Assignment Name : House Price Predictor
# Description : Train a Linear Regression model, predict prices, and test with new input.
import pandas as pd
from sklearn.linear_model import LinearRegression
# Load the dataset (replace with your dataset path)
dataset = pd.read_csv('house_prices.csv')  # Example dataset path
# Prepare the data (assuming 'Size' is the feature and 'Price' is the label)
features = dataset['Size'].values.reshape(-1, 1)  # Reshape for sklearn
labels = dataset['Price'].values
# Train the Linear Regression model
model = LinearRegression()
model.fit(features, labels)
# Predict prices for the training data
predicted_prices = model.predict(features)
# Test the model with new input (e.g., predict price for a house of size 1500)
new_size = [[1500]]  # New input for prediction
predicted_price = model.predict(new_size)
print(f"Predicted price for a house of size 1500: ${predicted_price[0]:.2f}")
# Observations:
# 1. The Linear Regression model has learned the relationship between house size and price, allowing it to make predictions based on the training data.
# 2. The predicted price for a house of size 1500 can be compared to actual market prices to evaluate the model's performance and accuracy.
# 3. The model's performance can be further improved by including more features (e.g., number of bedrooms, location) and using more complex algorithms if necessary.
