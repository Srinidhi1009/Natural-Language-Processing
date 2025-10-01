# Task 3: NLP Sentiment Analysis
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.download('vader_lexicon')
sia = SentimentIntensityAnalyzer()

# Sample text
text = "I love machine learning, but debugging is frustrating."
score = sia.polarity_scores(text)

print("Sentiment:", score)
