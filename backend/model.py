from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
)

def predict(text: str) -> str:
    return classifier(text, truncation=True)[0]["label"].lower()