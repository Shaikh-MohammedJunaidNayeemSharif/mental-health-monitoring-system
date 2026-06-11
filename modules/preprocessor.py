import re

def preprocess_text(text):
    """
    Clean and preprocess input text for classification.
    - Removes URLs, mentions, special characters
    - Lowercases the text
    - Strips extra whitespace
    Note: We keep stopwords because BERT needs full sentence context.
    """
    # Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    # Remove user mentions (@username)
    text = re.sub(r'@\w+', '', text)
    # Remove HTML tags
    text = re.sub(r'<.*?>', '', text)
    # Remove special characters but keep letters, digits, spaces and basic punctuation
    text = re.sub(r'[^\w\s\.\!\?\,\']', ' ', text)
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    # Lowercase
    text = text.lower()

    return text if text else "neutral"
