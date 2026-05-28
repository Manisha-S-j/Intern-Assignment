# # Assignment Name : Data Doctor
# Description : Clean a dataset by handling missing values, removing duplicates, standardizing text, and explain why cleaning matters.
import pandas as pd
# Load the dataset
dataset = pd.read_csv('your_dataset.csv')  # Replace with your dataset path
# Handle missing values (example: fill with mean for numerical columns)
dataset.fillna(dataset.mean(), inplace=True)
# Remove duplicates
dataset.drop_duplicates(inplace=True)
# Standardize text (example: convert to lowercase)
dataset['text_column'] = dataset['text_column'].str.lower()  # Replace 'text_column' with your actual column name
# Save the cleaned dataset
dataset.to_csv('cleaned_dataset.csv', index=False)
# Explanation of why cleaning matters:
# Data cleaning is crucial because it ensures the accuracy and reliability of the analysis.
# Handling missing values prevents skewed results and allows for more accurate insights.
# Removing duplicates ensures that the analysis is not biased by repeated entries, which can distort trends and
# patterns in the data.
# Standardizing text helps in maintaining consistency, especially when performing text analysis or categorization.
# Clean data leads to better decision-making, as it provides a more accurate representation of the underlying information.
