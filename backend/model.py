import os

MODEL = "cardiffnlp/twitter-roberta-base-sentiment-latest"

if os.getenv("HF_TOKEN"):
    from huggingface_hub import InferenceClient
    client = InferenceClient(provider="hf-inference", token=os.environ["HF_TOKEN"])

    def predict(text: str) -> str:
        return client.text_classification(text, model=MODEL)[0].label.lower()
else:
    from transformers import pipeline
    classifier = pipeline("sentiment-analysis", model=MODEL)

    def predict(text: str) -> str:
        return classifier(text, truncation=True)[0]["label"].lower()