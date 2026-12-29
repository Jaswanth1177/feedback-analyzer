import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import select
from database import Base, engine, SessionLocal, Feedback
from model import predict
from pydantic import BaseModel, Field




app = FastAPI()
Base.metadata.create_all(engine)
app.add_middleware(CORSMiddleware, allow_origins=[os.getenv("FRONTEND_URL", "http://localhost:5173")],
                   allow_methods=["*"], allow_headers=["*"])

class Review(BaseModel):
    text: str = Field(min_length=1, max_length=1000)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
def analyze(review: Review):
    label = predict(review.text)
    with SessionLocal() as db:
        db.add(Feedback(text=review.text, label=label))
        db.commit()
    return {"text": review.text, "label": label}

@app.get("/reviews")
def reviews():
    with SessionLocal() as db:
        rows = db.scalars(select(Feedback).order_by(Feedback.id.desc())).all()
        return [{"id": r.id, "text": r.text, "label": r.label} for r in rows]

@app.get("/about")
def about():
    return {"project": "Feedback Analyzer"}

@app.get("/hello/{name}")
def hello(name:str):
    return {"message": f"Hello {name}"}