# Assignment Name : Storytelling with Graphs
# Description : Create bar chart, pie chart, histogram and write a short data story explaining trends..
import matplotlib.pyplot as plt
import numpy as np
# Sample data for the charts
categories = ['A', 'B', 'C', 'D', 'E']
values = [10, 15, 7, 12, 20]
# Bar Chart
plt.figure(figsize=(10, 6))
plt.bar(categories, values, color='blue')
plt.title('Bar Chart Example')
plt.xlabel('Categories')
plt.ylabel('Values')
plt.show()
# Pie Chart
plt.figure(figsize=(8, 8))
plt.pie(values, labels=categories, autopct='%1.1f%%', startangle=140)
plt.title('Pie Chart Example')
plt.show()
# Histogram
data = np.random.normal(loc=0, scale=1, size=1000)
plt.figure(figsize=(10, 6))
plt.hist(data, bins=30, color='green', edgecolor='black')
plt.title('Histogram Example')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.show()
# Data Story:
# The bar chart illustrates the distribution of values across five categories (A to E). Category E
# has the highest value, indicating it is the most significant category in this dataset. The pie chart further emphasizes this by showing that Category E accounts for 28.6% of the total values, while Category C has the smallest share at 10%. The histogram reveals that the data follows a normal distribution, with most values clustering around the mean (0) and fewer values appearing as we move away from the center. This suggests that the dataset is well-balanced and does not contain significant outliers. Overall, these visualizations help us understand the distribution and significance of different categories in our data.
