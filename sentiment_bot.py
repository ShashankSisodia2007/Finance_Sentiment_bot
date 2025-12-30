import pandas as pd
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk

# NLTK tool setup
nltk.download('vader_lexicon', quiet=True)
sia = SentimentIntensityAnalyzer()

# 1. Jo CSV file aapne abhi banayi hai use load karna
df = pd.read_csv('company_data.csv')

print("--- 🤖 Smart Finance Advisor Bot ---")
print("Analyzing market mood for your portfolio...\n")

results = []

for index, row in df.iterrows():
    company = row['Company']
    
    # Automation Idea: Maan lo ye news market se fetch hui hai
    news_headlines = [
        f"{company} stock prices expected to soar after record profits",
        f"Investors cautious about {company} due to market volatility"
    ]
    
    # Data Science: Sentiment Score nikalna (-1 se +1 ke beech…