# Project Instructions — Task API

<!-- ARTIFACT TYPE: Custom Instructions (Claude Code)
     ─────────────────────────────────────────────────────
     WHERE:  CLAUDE.md (project root)
     LOADS:  Automatically — every prompt, every task, always in context
     JOB:    Persistent project standards that apply to ALL tasks

     FILTERING QUESTION (from session): "Does this apply to nearly every
     task in the repo?"
     If YES → put it here.
     If NO  → it's probably a skill (.claude/skills/) or an agent file
              (.claude/agents/).

     These are "rules you keep applying" — conventions you'd want
     teammates to know on day one.

     WHAT DOES NOT BELONG HERE:
     ❌ Multi-step procedures (those are Skills → .claude/skills/<name>/SKILL.md)
     ❌ Agent conduct rules like "stop and ask before deleting" (those are
        Agent files → .claude/agents/<name>.md)
     ─────────────────────────────────────────────────────  -->

## Definition of Done

- Every work item must include **documentation and testing**.
- Do not consider a task complete unless tests pass and any user-facing changes
  are reflected in docstrings or relevant docs.

## Language and Typing

- This project uses **Python 3.11+**. Use modern Python idioms.
- **All functions must have type annotations** — parameters and return types.
  Do not leave any function unannotated.
- Use `from __future__ import annotations` at the top of every module.

## Testing

- We use **pytest exclusively**. Never use `unittest`.
- Every new function or route must have at least one corresponding test in `tests/`.
- Run `pytest` before claiming any task is done. Do not mark a task complete if
  tests are failing.

## Project Structure Rules

- Database access goes through `app/database.py` only. Never import SQLAlchemy
  session objects directly in route files.
- Business logic lives in service functions, not in route handlers. Keep routes thin.
- New route files go in `app/routes/` and must be registered as Blueprints in
  `app/__init__.py`.

## API Response Format

All API responses must use the envelope pattern:

```json
{ "data": <payload or null>, "error": <message string or null> }
```

Never return a raw object or a bare error string from a route.

## Naming Conventions

- Use `snake_case` for all Python identifiers (variables, functions, modules).
- Use `UPPER_SNAKE_CASE` for constants.
- Route URL paths use kebab-case: `/api/task-items`, not `/api/taskItems`.

## Commit Messages

Follow **Conventional Commits** format:
`<type>(<scope>): <short description>`

Types: `feat`, `fix`, `refactor`, `test`, `docs`, `chore`

Example: `feat(tasks): add pagination to list endpoint`

## Dependencies

- Use `pip` with the `requirements.txt` file. Do not add packages without updating
  `requirements.txt`.
- Never commit `.env` files. Secrets go in `.env` (git-ignored) and are accessed
  via `os.environ`.
