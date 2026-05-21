from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_root():
    response = client.get("/")
    assert response.status_code == 200

def test_summarize_empty_text():
    response = client.post("/summarize", json={"text": "", "style": "concise"})
    assert response.status_code == 400

def test_summarize_invalid_style():
    response = client.post("/summarize", json={"text": "Some text here", "style": "invalid"})
    assert response.status_code == 400

def test_summarize_text_too_long():
    response = client.post("/summarize", json={"text": "a" * 10001, "style": "concise"})
    assert response.status_code == 400