---
name: add-endpoint
description: 'Add a new API endpoint to the Flask application. Use this skill when the task involves creating a new route, resource, or API path. Guides you through Blueprint creation, handler implementation, testing, and registration.'
argument-hint: 'Name of the resource to add (e.g. "comments", "users")'
---

# Add a New API Endpoint

<!-- ARTIFACT TYPE: Skill (GitHub Copilot)
     ─────────────────────────────────────────────────────
     WHERE:  .github/skills/<name>/SKILL.md
     LOADS:  On demand — when the agent recognises the task matches
             or when explicitly invoked
     JOB:    Repeatable multi-step procedure with ordered steps,
             gotchas, and examples

     FILTERING QUESTION: "Is this a repeatable procedure with multiple
     steps and gotchas that you'll need again and again?"
     If YES → it's a skill.

     WHAT DOES NOT BELONG HERE:
     ❌ One-liner rules like "use snake_case" (those are instructions)
     ❌ Agent conduct rules like "stop before deleting" (those are agent files)
     ─────────────────────────────────────────────────────  -->

## When to Use

Use this skill when adding a new route to the Flask application — creating a new
resource endpoint, adding a new HTTP method to an existing resource, or building a
new Blueprint module.

## Steps

### 1. Create or locate the route file

New resources get their own file in `app/routes/`. For a "comments" resource,
create `app/routes/comments.py`. If the file already exists, open it.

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
    try:
        comments = db.query(models.Comment).all()
        return jsonify({"data": [c.to_dict() for c in comments], "error": None}), 200
    finally:
        db.close()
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

## Common Gotchas

- **Forgetting to register the Blueprint** — the route exists but returns 404 on
  every request. Always check `app/__init__.py` after creating a new route file.
- **404 vs 400 confusion** — 404 means "I couldn't find that resource"; 400 means
  "your request is malformed". Use them precisely.
- **Business logic in the route** — if the route handler is more than ~15 lines,
  pull logic into a service function in `app/services/`.
