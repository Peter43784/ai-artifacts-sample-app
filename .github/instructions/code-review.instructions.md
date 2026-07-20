---
applyTo: "**/*.py"
---

# Code Review Instructions

<!-- ARTIFACT TYPE: Scoped Custom Instructions (GitHub Copilot)
     ─────────────────────────────────────────────────────
     WHERE:  .github/instructions/<name>.instructions.md
     LOADS:  Automatically — but ONLY when working on files matching the
             applyTo glob pattern above (here: all Python files)
     JOB:    Review criteria the agent should check when evaluating code

     This is the artifact type that  asks participants to create
     as their mission: a Copilot review instruction that captures what to
     check when reviewing PRs.

     FILTERING QUESTION: "Does this apply to every task touching THIS type
     of file?" If YES → put it here with the right applyTo glob.
     ─────────────────────────────────────────────────────  -->

## When Reviewing Code

When reviewing or evaluating Python code in this project, check for all of the
following. Flag any item that fails.

### Correctness

- Every route returns the envelope format: `{"data": ..., "error": ...}`.
- Edge cases are handled explicitly — not deferred with a `# TODO` or silently
  assumed to be out of scope.
- Error status codes are used precisely: 400 for bad payloads, 404 for missing
  resources, 500 for server errors. Never 404 for a bad payload.

### Type Safety

- All new functions have type annotations on parameters and return values.
- `from __future__ import annotations` is present at the top of the module.

### Tests

- At least one test exists for each new function or route.
- Tests verify **intent**, not just implementation output. A test should fail if
  the implementation returns a plausible but incorrect value.
- Tests use pytest fixtures — never `setUp`/`tearDown` from unittest.

### Documentation

- Docstrings are present on new public functions.
- If the change affects user-facing behaviour, docs or README are updated.

### Security and Secrets

- No `.env` files or secrets are modified or committed.
- No hardcoded credentials, tokens, or API keys appear in the diff.

### Consistency

- Naming follows project conventions: `snake_case` for identifiers,
  `UPPER_SNAKE_CASE` for constants, `kebab-case` for URL paths.
- New routes are registered as Blueprints in `app/__init__.py`.
- Database access goes through `app/database.py` — never direct session imports
  in route files.
