# Assignment Name : Dataset Detective
# Description : Load a dataset, display top rows, find highest value column, count missing values, share 5 insights
import pandas as pd
# Load the dataset
dataset = pd.read_csv('your_dataset.csv')  # Replace with your dataset path
# Display the top 5 rows of the dataset
print("Top 5 rows of the dataset:")
print(dataset.head())
# Find the column with the highest value
highest_value_column = dataset.max().idxmax()
print(f"Column with the highest value: {highest_value_column}")
# Count missing values in each column
missing_values = dataset.isnull().sum()
print("Missing values in each column:")
print(missing_values)
# Insights (replace with actual insights based on your dataset)
print("Insights:")
print("1. The dataset contains a significant number of missing values in the 'Age' column, which may affect analysis.")
print("2. The 'Salary' column has the highest value, indicating a potential outlier that should be investigated.")
print("3. The majority of entries in the 'Department' column belong to the 'Sales' department, suggesting a possible bias in the dataset.")
print("4. The 'Experience' column shows a wide range of values, indicating a diverse workforce.")
print("5. The 'Performance' column has a strong correlation with 'Salary', suggesting that higher performance may lead to higher pay.")
    