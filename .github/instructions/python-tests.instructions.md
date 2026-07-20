---
applyTo: "tests/**/*.py"
---

# Test File Instructions

<!-- ARTIFACT TYPE: Scoped Custom Instructions (GitHub Copilot)
     ─────────────────────────────────────────────────────
     WHERE:  .github/instructions/<name>.instructions.md
     LOADS:  Automatically — but ONLY when working on files matching the
             applyTo glob pattern above (here: test files in tests/)
     JOB:    Same as copilot-instructions.md but narrower scope

     This is a variation of Custom Instructions. The rules still apply
     "always" — but only when the file being edited matches the pattern.
     Use this when a rule genuinely applies to every task involving a
     certain file type, but would be noise for other files.

     FILTERING QUESTION: "Does this apply to every task touching THIS type
     of file?" If YES → put it here with the right applyTo glob.
     ─────────────────────────────────────────────────────  -->

## Test Structure

- Use pytest fixtures for shared setup. Never use `setUp`/`tearDown` from unittest.
- Group tests by feature, not by HTTP method.
- Name test functions as `test_<behaviour_under_test>` — describe what's being verified,
  not the method name being called.

## Assertions

- Prefer specific assertions: `assert response.status_code == 200` over `assert response.ok`.
- Always check both the `"data"` and `"error"` keys in envelope responses.
- Use `pytest.raises` for expected exceptions — never bare try/except in tests.

## Fixtures

- The `client` fixture provides a Flask test client with a fresh in-memory database.
- Do not create your own database session in tests — use the `client` fixture.
- If a test needs seed data, create it via API calls within the test, not by
  inserting directly into the database.
