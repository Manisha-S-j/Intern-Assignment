# Assignment Name : KNN in Real Life
# Description : Explain Netflix-like recommendations using KNN and create a small similarity example.
import numpy as np
from sklearn.neighbors import NearestNeighbors
# Sample user-item interaction data (e.g., user ratings for movies)
# Rows represent users, columns represent movies, and values represent ratings (0-5)
data = np.array([
    [5, 3, 0, 1],
    [4, 0, 2, 1],
    [1, 2, 5, 4],
    [0, 1, 4, 5]
])
# Initialize the KNN model
knn = NearestNeighbors(n_neighbors=2, metric='cosine')
# Fit the model on the data
knn.fit(data)   
# Example: Find similar users for the first user (index 0)
distances, indices = knn.kneighbors(data[0].reshape(1, -1))
print("Similar users to User 0:")
for i in range(1, len(indices[0])):
    print(f"User {indices[0][i]} with distance {distances[0][i]:.4f}")
# Explanation:
# In a Netflix-like recommendation system, KNN can be used to find users with similar preferences based on their ratings.
# For example, if User 0 has rated movies in a certain way, KNN can identify other users (like User 1 and User 2) who have similar rating patterns.
# The system can then recommend movies that similar users have liked but User 0 has not rated yet, enhancing the user experience by providing personalized recommendations.
