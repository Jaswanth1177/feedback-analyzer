from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Review(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
def analyze(review: Review):
    label = "positive" if "good" in review.text.lower() else "negative"
    return {"text": review.text, "label": label}

@app.get("/about")
def about():
    return {"project": "Feedback Analyzer"}

@app.get("/hello/{name}")
def hello(name:str):
    return {"message": "Hello Jessu"}