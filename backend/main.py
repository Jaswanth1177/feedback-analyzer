from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import select
from database import Base, engine, SessionLocal, Feedback


app = FastAPI()
Base.metadata.create_all(engine)
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"],
                   allow_methods=["*"], allow_headers=["*"])

class Review(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
def analyze(review: Review):
    label = "positive" if "good" in review.text.lower() else "negative"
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