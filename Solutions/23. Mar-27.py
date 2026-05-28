# Assignment Name : Semantic Meaning
# Description : Find 5 word pairs and explain semantic similarity.
# Word Pairs and Semantic Similarity
word_pairs = [
    ("happy", "joyful"),
    ("sad", "unhappy"),         
    ("fast", "quick"),
    ("big", "large"),
    ("smart", "intelligent")    
]
# Explanation of Semantic Similarity
print("Word Pairs and their Semantic Similarity:\n")
for word1, word2 in word_pairs:
    print(f"Word Pair: '{word1}' and '{word2}'")
    print("Semantic Similarity Explanation:")
    if word1 == "happy" and word2 == "joyful":
        print("Both words express a positive emotional state, indicating a high degree of similarity in meaning.")
    elif word1 == "sad" and word2 == "unhappy":
        print("Both words describe a negative emotional state, making them semantically similar.")
    elif word1 == "fast" and word2 == "quick":
        print("Both words describe a high speed, indicating that they are closely related in meaning.")
    elif word1 == "big" and word2 == "large":
        print("Both words refer to something of considerable size, showing that they are semantically similar.")
    elif word1 == "smart" and word2 == "intelligent":
        print("Both words describe someone with high cognitive abilities, making them semantically similar.")
    print("\n")

# Observations:
# 1. Semantic similarity refers to the degree to which two words have similar meanings or convey similar concepts.
# 2. The word pairs chosen demonstrate high semantic similarity, as they either describe similar emotional states (happy/joyful, sad/unhappy) or similar attributes (fast/quick, big/large, smart/intelligent).
# 3. Understanding semantic similarity is crucial in natural language processing tasks, such as word embeddings and language modeling, where capturing the meaning of words and their relationships is essential for effective communication and analysis.      
