import os

if os.getenv("SENTIMENT_ENGINE") == "vader":
    # lightweight analyzer for the free deployment
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

    analyzer = SentimentIntensityAnalyzer()

    def predict(text: str) -> str:
        score = analyzer.polarity_scores(text)["compound"]
        if score >= 0.05:
            return "positive"
        if score <= -0.05:
            return "negative"
        return "neutral"
else:
    from transformers import pipeline

    classifier = pipeline(
        "sentiment-analysis",
        model="cardiffnlp/twitter-roberta-base-sentiment-latest",
    )

    def predict(text: str) -> str:
        return classifier(text, truncation=True)[0]["label"].lower()
