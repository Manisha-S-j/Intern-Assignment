# Assignment Name : Customer Segmentation
# Description : Perform K-Means clustering on a mall dataset and describe customer groups.
import pandas as pd
from sklearn.cluster import KMeans
# Load the dataset (replace with your dataset path)
dataset = pd.read_csv('mall_customers.csv')  # Example dataset path
# Prepare the data (assuming 'Annual Income' and 'Spending Score' are the features)
features = dataset[['Annual Income (k$)', 'Spending Score (1-100)']]
# Perform K-Means clustering
kmeans = KMeans(n_clusters=5, random_state=42)  # Choose number of clusters
dataset['Cluster'] = kmeans.fit_predict(features)
# Describe the customer groups
print("Customer Segmentation:")
for i in range(5):
    cluster_data = dataset[dataset['Cluster'] == i]
    print(f"\nCluster {i}:")
    print(f"Number of customers: {len(cluster_data)}")
    print(f"Average Annual Income: {cluster_data['Annual Income (k$)'].mean():.2f} k$")
    print(f"Average Spending Score: {cluster_data['Spending Score (1-100)'].mean():.2f}")
# Observations:
# 1. The K-Means algorithm has segmented customers into 5 distinct groups based on
#    their annual income and spending score, allowing for targeted marketing strategies.
# 2. Each cluster represents a different customer profile, such as high-income high-spenders or low-income low-spenders, which can help businesses tailor their offerings and promotions to specific customer segments.
# 3. The average annual income and spending score for each cluster provide insights into the purchasing behavior of customers, enabling businesses to identify potential high-value customers and develop strategies to increase customer loyalty and sales.        

        