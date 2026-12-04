"""Pytest tests for MCP Author Skills Starter.

All tests run offline without network access.
"""

from fastapi.testclient import TestClient
from run_server import app

client = TestClient(app)


def test_health():
    """Health endpoint returns ok."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"


def test_optimize_prompt_basic():
    """Prompt optimization works with basic input."""
    response = client.post(
        "/api/v1/prompt/optimize",
        json={"prompt": "Write a chapter about AI for beginners", "model": "openai"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["optimized_prompt"] == 'Write a chapter about AI for beginners.'
    assert data["model_used"] == "openai"
    assert len(data["tips"]) > 0


def test_optimize_prompt_with_ollama():
    """Prompt optimization works with ollama model."""
    response = client.post(
        "/api/v1/prompt/optimize",
        json={"prompt": "Outline a book about chess strategy", "model": "ollama"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["model_used"] == "ollama"


def test_kdp_metadata_generation():
    """KDP metadata groomer generates description, categories, keywords."""
    response = client.post(
        "/api/v1/kdp/metadata",
        json={
            "title": "The Massive AI Manual",
            "author": "Dylan Asdale",
            "genre": "AI education",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert "description" in data
    assert len(data["categories"]) > 0
    assert len(data["keywords"]) > 0


def test_kdp_metadata_missing_title():
    """KDP metadata returns 422 (validation error) without title."""
    response = client.post(
        "/api/v1/kdp/metadata",
        json={
            "author": "Dylan Asdale",
            "genre": "AI education",
        },
    )
    assert response.status_code == 422


def test_kdp_metadata_missing_author():
    """KDP metadata returns 422 (validation error) without author."""
    response = client.post(
        "/api/v1/kdp/metadata",
        json={
            "title": "The Massive AI Manual",
            "genre": "AI education",
        },
    )
    assert response.status_code == 422


def test_research_shortcut():
    """Research shortcutter generates outline and research suggestions."""
    response = client.post(
        "/api/v1/research/shortcut",
        json={"topic": "prompt optimization", "key_points": ["clarity", "structure"]},
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data["outline"]) > 0
    assert len(data["suggested_research"]) > 0


def test_research_shortcut_empty_topic():
    """Research shortcutter fails with empty topic."""
    response = client.post(
        "/api/v1/research/shortcut",
        json={"topic": ""},
    )
    assert response.status_code == 400