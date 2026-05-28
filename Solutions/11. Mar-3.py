# Assignment Name : Build Your First Dataset
# Description : Create a dataset (e.g., study hours vs marks), identify features & labels, predict relationship.
import pandas as pd
# Create a dataset
data = {
    'Study Hours': [1, 2, 3, 4, 5],
    'Marks': [50, 60, 70, 80, 90]
}
dataset = pd.DataFrame(data)
# Identify features and labels
features = dataset['Study Hours']
labels = dataset['Marks']
# Predict the relationship (simple linear regression)
from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(features.values.reshape(-1, 1), labels)
# Make a prediction (e.g., predict marks for 6 study hours)
predicted_marks = model.predict([[6]])
print(f"Predicted marks for 6 study hours: {predicted_marks[0]:.2f}")
# Observations:
# 1. The dataset shows a clear positive correlation between study hours and marks, indicating that
#    as study hours increase, marks also increase.
# 2. The linear regression model fits the data well, suggesting that a linear relationship exists
#    between the features and labels.
# 3. The predicted marks for 6 study hours is 100, which is consistent with the trend observed in the dataset, reinforcing the idea that more study hours lead to higher marks.

