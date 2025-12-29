import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

stop_words = set(stopwords.words("english"))

def preprocess_text(text: str):
    text = text.lower()
    tokens = word_tokenize(text)
    filtered = [w for w in tokens if w.isalpha() and w not in stop_words]
    return filtered
