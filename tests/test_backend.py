from fastapi.testclient import TestClient
import pytest
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from backend.main import app
from unittest.mock import patch

client = TestClient(app)

@pytest.fixture(autouse=True)
def mock_llms_disabled():
    with patch("services.llm.FallbackLLMProvider.is_available", return_value=False):
        yield


def test_get_contexts():
    response = client.get("/api/contexts")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    ids = [context["id"] for context in data]
    assert "traveller" in ids
    assert "pet_parent" in ids

def test_post_context():
    behaviour = {
        "searches": ["travel adapter", "flight pillow"],
        "purchases": [],
        "views": []
    }
    response = client.post("/api/context", json=behaviour)
    assert response.status_code == 200
    data = response.json()
    assert data["context"] == "Traveller"
    assert data["context_id"] == "traveller"
    assert data["source"] == "heuristic"
    assert data["confidence"] > 0

def test_post_experience():
    behaviour = {
        "searches": ["protein powder", "workout gloves"],
        "purchases": [],
        "views": []
    }
    response = client.post("/api/experience", json=behaviour)
    assert response.status_code == 200
    data = response.json()
    
    assert "inferred" in data
    assert data["inferred"]["context"] == "Fitness Journey"
    assert data["inferred"]["source"] == "heuristic"
    
    assert "experience" in data
    exp = data["experience"]
    assert exp["context"] == "Fitness Journey"
    assert "headline" in exp
    assert "subtitle" in exp
    assert "layout" in exp
    assert isinstance(exp["layout"], list)
    assert len(exp["layout"]) > 0
    
    first_section = exp["layout"][0]
    assert "job" in first_section
    assert "products" in first_section
    assert len(first_section["products"]) > 0
