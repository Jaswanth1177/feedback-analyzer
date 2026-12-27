from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment-latest",
)

def predict(text: str) -> str:
    return classifier(text, truncation=True)[0]["label"].lower()