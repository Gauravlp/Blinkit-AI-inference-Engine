import json
from pathlib import Path

import pytest

from services.context_engine import ContextEngine
from utils.data_loader import load_json
from utils.paths import get_data_path


@pytest.fixture
def contexts():
    return load_json(get_data_path("contexts.json"))


@pytest.fixture
def users():
    return load_json(get_data_path("users.json"))


@pytest.fixture
def engine(contexts):
    return ContextEngine(contexts=contexts, gemini_api_key=None)


@pytest.mark.parametrize(
    ("user_id", "expected_context"),
    [
        ("user_traveller", "Traveller"),
        ("user_pet", "Pet Parent"),
        ("user_fitness", "Fitness Journey"),
        ("user_student", "Student"),
        ("user_parent", "New Parent"),
        ("user_professional", "Working Professional"),
        ("user_home_cook", "Home Cook"),
        ("user_host", "Host"),
        ("user_moved", "Recently Moved"),
        ("user_festival", "Festival Shopper"),
    ],
)
def test_heuristic_inference_for_mock_users(engine, users, user_id, expected_context):
    user = next(item for item in users if item["id"] == user_id)
    result = engine.infer_context(user["behaviour"])

    assert result.context == expected_context
    assert result.source == "heuristic"
    assert 0.0 < result.confidence <= 1.0
    assert result.reason


def test_inference_result_serializes_to_dict(engine, users):
    user = next(item for item in users if item["id"] == "user_traveller")
    result = engine.infer_context(user["behaviour"])
    payload = result.to_dict()

    assert payload["context"] == "Traveller"
    assert isinstance(payload["confidence"], float)
    assert payload["source"] == "heuristic"


def test_empty_behaviour_returns_low_confidence_default(engine):
    result = engine.infer_context({"searches": [], "purchases": [], "views": []})

    assert result.source == "heuristic"
    assert result.confidence <= 0.4
    assert result.reason


def test_build_prompt_includes_behaviour(contexts):
    engine = ContextEngine(contexts=contexts, gemini_api_key=None)
    behaviour = {"searches": ["travel adapter"], "purchases": [], "views": []}
    prompt = engine._build_prompt(behaviour)

    assert "Traveller" in prompt
    assert "travel adapter" in prompt


def test_parse_json_response_strips_markdown_fence(contexts):
    engine = ContextEngine(contexts=contexts, gemini_api_key=None)
    response = """```json
{
  "context": "Traveller",
  "confidence": 0.91,
  "reason": "User searched for travel essentials."
}
```"""
    payload = engine._parse_json_response(response)

    assert payload["context"] == "Traveller"
    assert payload["confidence"] == 0.91
