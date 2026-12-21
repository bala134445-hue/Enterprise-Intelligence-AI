
import sys
from pathlib import Path

# Add app folder to Python import path
APP_PATH = Path(__file__).resolve().parent.parent / "app"
sys.path.insert(0, str(APP_PATH))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert "message" in response.json()


def test_research():
    response = client.post(
        "/research",
        json={
            "question": "What are the applications of artificial intelligence?"
        }
    )

    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_invalid_question():
    response = client.post(
        "/research",
        json={
            "question": "AI"
        }
    )

    assert response.status_code == 422
