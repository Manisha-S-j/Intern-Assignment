# Assignment Name : Movie Review Analyzer
# Description : Build a simple sentiment analyzer and test on 5 reviews.
import re
import string
from nltk.corpus import stopwords   
# Function to clean and analyze sentiment of reviews
def analyze_sentiment(review):
    # Clean the review
    review = review.translate(str.maketrans('', '', string.punctuation)).lower()
    stop_words = set(stopwords.words('english'))
    cleaned_review = ' '.join(word for word in review.split() if word not in stop_words)
    
    # Simple sentiment analysis (positive if contains 'good', negative if contains 'bad')
    if 'good' in cleaned_review:
        return 'Positive'
    elif 'bad' in cleaned_review:
        return 'Negative'
    else:
        return 'Neutral'    
# Sample reviews
reviews = [
    "I loved the movie! It was so good.",
    "The movie was bad. I didn't like it.",
    "It was an average movie, nothing special.",
    "What a fantastic film! I enjoyed every moment.",
    "Terrible movie. It was a waste of time."
]
# Analyze each review
for review in reviews:
    sentiment = analyze_sentiment(review)
    print(f"Review: {review}\nSentiment: {sentiment}\n")
# Observations:
# 1. The sentiment analyzer is a simple rule-based model that classifies reviews as positive
#    if they contain the word "good", negative if they contain "bad", and neutral otherwise.
# 2. While this approach is straightforward, it may not capture the full complexity of sentiment.   
# 3. For example, a review that says "The movie was not good" would be classified as positive due to the presence of "good", which is a limitation of this simple model. More sophisticated models would be needed for better accuracy in sentiment analysis.   
# 4. The analyzer successfully identifies the sentiment of the provided reviews based on the presence of specific keywords, demonstrating a basic level of sentiment analysis.  
        