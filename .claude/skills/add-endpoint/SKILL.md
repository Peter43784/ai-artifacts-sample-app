# Skill: Add a New API Endpoint

<!-- ARTIFACT TYPE: Skill (Claude Code) -->
<!-- WHY A SKILL, NOT CUSTOM INSTRUCTIONS:
     This procedure only applies when the developer is adding a new endpoint —
     not every task. It has multiple ordered steps and specific gotchas that
     would bloat the always-on context if placed in CLAUDE.md.
     It earns its own file because it has steps, ordering, and things that go wrong. -->

## When to use this skill

Use this when adding a new route to the Flask application.

---

## Steps

### 1. Create or locate the route file

New resources get their own file in `app/routes/`. For a "comments" resource, create
`app/routes/comments.py`. If the file already exists, open it.

### 2. Define the Blueprint (new files only)

```python
from __future__ import annotations
from flask import Blueprint

comments_bp = Blueprint("comments", __name__, url_prefix="/api/comments")
```

### 3. Write the route handler

```python
from flask import Blueprint, request, jsonify
from app.database import get_db
from app import models

@comments_bp.route("/", methods=["GET"])
def list_comments() -> tuple:
    db = get_db()
    comments = db.query(models.Comment).all()
    return jsonify({"data": [c.to_dict() for c in comments], "error": None}), 200
```

Key rules:
- Annotate parameters and return type on every handler.
- Always use the envelope response format: `{"data": ..., "error": null}`.
- Put business logic in a service function, not here. The route should only
  validate input, call a service, and format the response.

### 4. Handle errors correctly

| Situation | Status code |
|-----------|-------------|
| Resource not found | `404` |
| Invalid request payload | `400` |
| Unauthorised | `401` |
| Server error | `500` |

Do not return a `404` for a bad payload — that is a `400`.

### 5. Write the test first (or immediately after)

Create or open `tests/test_<resource>.py`:

```python
def test_list_comments_returns_envelope(client):
    response = client.get("/api/comments/")
    assert response.status_code == 200
    body = response.get_json()
    assert "data" in body
    assert "error" in body
```

### 6. Register the Blueprint (new files only)

In `app/__init__.py`, add:

```python
from app.routes.comments import comments_bp
app.register_blueprint(comments_bp)
```

### 7. Run the tests

```bash
pytest tests/test_comments.py -v
```

Fix any failures before moving on.

---

## Common gotchas

- **Forgetting to register the Blueprint** — the route exists but returns 404 on every
  request. Always check `app/__init__.py` after creating a new route file.
- **404 vs 400 confusion** — 404 means "I couldn't find that resource"; 400 means
  "your request is malformed". Use them precisely.
- **Business logic in the route** — if the route handler is more than ~15 lines,
  pull logic into a service function in `app/services/`.
