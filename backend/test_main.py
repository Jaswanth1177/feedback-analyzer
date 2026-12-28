import os, sys, types

# use a throwaway database and a fake model
os.environ["DATABASE_URL"] = "sqlite:///./test.db"
fake = types.ModuleType("model")
fake.predict = lambda text: "positive"
sys.modules["model"] = fake

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_analyze_saves_review():
    res = client.post("/analyze", json={"text": "nice"})
    assert res.status_code == 200
    assert res.json()["label"] == "positive"
    assert client.get("/reviews").json()[0]["text"] == "nice"

def test_empty_text_is_rejected():
    assert client.post("/analyze", json={"text": ""}).status_code == 422