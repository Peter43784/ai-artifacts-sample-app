from __future__ import annotations

import pytest

from app import create_app
from app.database import Base, engine


@pytest.fixture()
def app():
    """Create a test app with a fresh in-memory database."""
    test_app = create_app()
    test_app.config["TESTING"] = True
    Base.metadata.create_all(bind=engine)
    yield test_app
    Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def client(app):
    return app.test_client()


# ---------------------------------------------------------------------------
# Envelope format checks
# Every response must include "data" and "error" keys (see CLAUDE.md)
# ---------------------------------------------------------------------------

def test_list_tasks_returns_envelope(client) -> None:
    response = client.get("/api/tasks/")
    assert response.status_code == 200
    body = response.get_json()
    assert "data" in body
    assert "error" in body


def test_create_task_returns_envelope(client) -> None:
    response = client.post("/api/tasks/", json={"title": "Buy milk"})
    assert response.status_code == 201
    body = response.get_json()
    assert "data" in body
    assert body["data"]["title"] == "Buy milk"
    assert body["error"] is None


def test_missing_title_returns_400(client) -> None:
    """Bad payload → 400, not 404. See CLAUDE.md error code rules."""
    response = client.post("/api/tasks/", json={})
    assert response.status_code == 400
    body = response.get_json()
    assert body["data"] is None
    assert body["error"] is not None


def test_get_nonexistent_task_returns_404(client) -> None:
    """Missing resource → 404. See CLAUDE.md error code rules."""
    response = client.get("/api/tasks/9999")
    assert response.status_code == 404


def test_update_task_done(client) -> None:
    created = client.post("/api/tasks/", json={"title": "Write tests"}).get_json()
    task_id = created["data"]["id"]

    response = client.patch(f"/api/tasks/{task_id}", json={"done": True})
    assert response.status_code == 200
    assert response.get_json()["data"]["done"] is True
