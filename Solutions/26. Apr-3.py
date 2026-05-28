# Assignment Name : NLP Mini App
# Description : Build a chatbot, fake news detector, or keyword extractor.
import re
import string
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer     
# Simple Chatbot Implementation
class SimpleChatbot:
    def __init__(self):
        self.responses = {
            'hello': 'Hi there! How can I help you today?',
            'how are you': 'I am just a chatbot, but I am doing great! Thanks for asking.',
            'what is your name': 'I am a simple chatbot created for NLP practice.',         
        }
    def get_response(self, user_input): 
        user_input = user_input.lower()
        for key in self.responses:
            if key in user_input:
                return self.responses[key]
        return "I'm sorry, I don't understand that."
# Test the chatbot
chatbot = SimpleChatbot()
user_inputs = [
    "Hello!",
    "How are you?",
    "What is your name?",
    "Can you help me with something?"
]
for user_input in user_inputs:
    response = chatbot.get_response(user_input)
    print(f"User: {user_input}\nChatbot: {response}\n")
# Observations:
# 1. The chatbot is a simple rule-based model that responds to specific keywords or phrases
#    in the user's input. It can provide predefined responses based on the presence of certain words.   
# 2. While this chatbot can handle basic interactions, it lacks the ability to understand context or generate responses dynamically, which limits its functionality.
# 3. For a more advanced chatbot, techniques such as natural language understanding (NLU) and machine learning could be implemented to allow for more complex interactions and better understanding of user inputs.     
            