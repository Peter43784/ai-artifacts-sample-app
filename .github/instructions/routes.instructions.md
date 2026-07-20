---
applyTo: "app/routes/**/*.py"
---

# Route File Instructions

<!-- ARTIFACT TYPE: Scoped Custom Instructions (GitHub Copilot)
     ─────────────────────────────────────────────────────
     WHERE:  .github/instructions/<name>.instructions.md
     LOADS:  Automatically — but ONLY when working on route files
     JOB:    Standards specific to API route handlers

     These rules apply every time someone works on a route file, but they
     would be distracting noise when working on tests or models. That makes
     them scoped instructions, not global instructions.
     ─────────────────────────────────────────────────────  -->

## Route Handlers

- Keep route handlers thin: validate input, call a service function, format response.
- If a handler exceeds 15 lines of logic, extract the logic into `app/services/`.
- Every route must return a tuple of `(jsonify(envelope), status_code)`.

## Error Handling

- Wrap database calls in try/finally to ensure `db.close()` is always called.
- Return `400` for malformed request payloads — not `404` or `500`.
- Return `404` only when a specific resource is not found by ID.
- Include a human-readable message in the `"error"` field of the envelope.

## Blueprints

- One Blueprint per resource (tasks, comments, users, etc.).
- Blueprint URL prefix always starts with `/api/`.
- Blueprint name matches the module filename: `tasks.py` → `Blueprint("tasks", ...)`.
