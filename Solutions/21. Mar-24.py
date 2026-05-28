# Assignment Name :Word Importance Explorer
# Description : Use TF-IDF on 5 documents and identify top keywords with explanation.
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer 
# Sample documents (replace with your actual documents)
documents = [
    "The cat sat on the mat.",
    "The dog sat on the log.",
    "The cat and the dog are friends.",
    "The mat is comfortable for the cat.",
    "The log is a good place for the dog."
]
# Create a TF-IDF vectorizer
vectorizer = TfidfVectorizer(stop_words='english')
# Fit and transform the documents
tfidf_matrix = vectorizer.fit_transform(documents)
# Get feature names (words)
feature_names = vectorizer.get_feature_names_out()
# Get the TF-IDF scores for each document
tfidf_scores = tfidf_matrix.toarray()
# Identify top keywords for each document
for i, doc in enumerate(documents):
    print(f"\nDocument {i+1}: {doc}")
    # Get the TF-IDF scores for the current document
    scores = tfidf_scores[i]
    # Get the top 3 keywords based on TF-IDF scores
    top_indices = scores.argsort()[-3:][::-1]  # Get indices of top 3 scores
    top_keywords = [feature_names[index] for index in top_indices]
    print(f"Top keywords: {', '.join(top_keywords)}")
# Explanation:
# TF-IDF (Term Frequency-Inverse Document Frequency) is a technique used to evaluate the importance of a word in a document relative to a collection of documents (corpus).
# The TF-IDF score increases with the number of times a word appears in a document but is offset by the frequency of the word in the corpus, which helps to identify words that are more unique to a document.
# In this example, the top keywords for each document are identified based on their TF-IDF scores, which can help in understanding the main themes or topics of each document. For instance, words like "cat", "dog", "mat", and "log" are likely to be among the top keywords due to their relevance in the context of the documents.      
# Observations:
# 1. The TF-IDF scores help to identify the most important words in each document, which can be useful for tasks such as text summarization, keyword extraction, and information retrieval.
# 2. The top keywords can provide insights into the main topics or themes of each document, allowing for better understanding and analysis of the text data.
# 3. The use of stop words (common words that are often removed) helps to focus on more meaningful words that contribute to the uniqueness of each document, enhancing the effectiveness of the TF-IDF analysis.    

