# Feedback Analyzer

A full stack app that classifies feedback as positive, neutral or negative and keeps the history.

**Live demo:** https://feedback-analyzer-2-2tin.onrender.com
(free hosting: the first request after idle time can take about a minute)

## Tech stack
React (Vite), FastAPI, SQLAlchemy, PostgreSQL, Hugging Face Transformers, VADER, Docker, GitHub Actions, Render, Neon

## How it works
React sends the text to FastAPI, which validates it, predicts the sentiment, saves it to PostgreSQL and returns the label.

| Environment | Model |
|---|---|
| Local and Docker | Twitter RoBERTa sentiment model |
| Live demo (`SENTIMENT_ENGINE=vader`) | VADER, which fits in free hosting memory but is less accurate |

## API
| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/analyze` | Body `{"text": "..."}` (1 to 1000 characters) |
| GET | `/reviews` | Saved reviews, newest first |

Interactive docs are at `/docs` on the backend.

## Run with Docker
Copy `.env.example` to `.env`, set a password (letters and numbers), then:

    docker compose up --build

Open http://localhost:5173

## Run without Docker
You need PostgreSQL with a database named `feedback`. Copy `backend/.env.example` to `backend/.env` and set your password.

Backend (Windows PowerShell):

    cd backend
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    fastapi dev main.py

Frontend, in a second terminal:

    cd frontend
    npm install
    npm run dev

## Tests
    cd backend
    python -m pytest

GitHub Actions runs the backend tests and the frontend build on every pull request.
