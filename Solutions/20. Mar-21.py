# Assignment Name : Build a Text Cleaner
# Description : Write code to remove punctuation, lowercase text, remove stopwords and test it.
import re
import string
from nltk.corpus import stopwords
# Function to clean text
def clean_text(text):
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    # Convert to lowercase
    text = text.lower()
    # Remove stopwords
    stop_words = set(stopwords.words('english'))
    cleaned_text = ' '.join(word for word in text.split() if word not in stop_words)
    return cleaned_text
# Test the function
sample_text = "Hello! This is a sample text, with punctuation and stopwords."
cleaned_text = clean_text(sample_text)
print(f"Original: {sample_text}")
print(f"Cleaned: {cleaned_text}")
# Observations:
# 1. The text cleaner successfully removes punctuation, converts text to lowercase, and eliminates common stopwords, resulting in a cleaner version of the original text.
# 2. This preprocessing step is essential for improving the performance of natural language processing models, as it reduces noise and focuses on the meaningful content of the text.
# 3. The cleaned text can now be used for various NLP tasks such as sentiment analysis, topic modeling, or text classification, where the presence of punctuation and stopwords might have hindered the model's ability to learn effectively.   
    