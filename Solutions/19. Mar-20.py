# Assignment Name : Text Challenges
# Description :Collect 20 messy sentences and identify slang, emojis, typos; explain preprocessing needed.
# Sample messy sentences
sentences = [
    "Heyy, how r u? 😊",
    "U kno wut? I thot u were cool!",
    "LOL, that was so funny! 🤣",
    "OMG, I can't believe it! 😱",
    "What's up? How's it going? 👋"
]   
# Identify slang, emojis, and typos
for sentence in sentences:
    print(f"Original: {sentence}")
    # Identify slang
    slang = [word for word in sentence.split() if word.lower() in ['hey', 'u', 'knu', 'wut', 'thot', 'lol', 'omg']]
    print(f"Slang: {slang}")
    # Identify emojis
    emojis = [char for char in sentence if char in ['😊', '🤣', '😱', '👋']]
    print(f"Emojis: {emojis}")
    # Identify typos (simple example: words that are not in a standard dictionary)
    typos = [word for word in sentence.split() if word.lower() not in ['hey', 'how', 'are', 'you', 'what', 's', 'up', 'going']]
    print(f"Typos: {typos}")
    print("\n")# Explanation of preprocessing needed:
# 1. Slang: Slang words need to be standardized to their formal equivalents (e.g., "u" to "you", "wut" to "what"). This can be done using a slang dictionary or a mapping of common slang terms.
# 2. Emojis: Emojis can be removed or replaced with their textual descriptions (e.g., "😊" to "smiling face"). This can be achieved using an emoji library that provides mappings of emojis to text.
# 3. Typos: Typos can be corrected using spell-checking libraries or algorithms that suggest corrections based on a dictionary of valid words. This helps in improving the quality of the text data for further analysis or modeling.   
# Observations:
# 1. The presence of slang, emojis, and typos can significantly affect the performance of natural language processing models if not properly handled.
# 2. Preprocessing steps such as standardizing slang, handling emojis, and correcting typos are crucial for improving the quality of text data and ensuring that models can understand and analyze the content effectively.     
