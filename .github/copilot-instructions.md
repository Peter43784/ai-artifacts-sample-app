# Copilot Instructions — Task API

<!-- ARTIFACT TYPE: Custom Instructions (GitHub Copilot)
     ─────────────────────────────────────────────────────
     WHERE:  .github/copilot-instructions.md
     LOADS:  Automatically — every Copilot Chat message and inline suggestion
     JOB:    Persistent project standards that apply to ALL tasks

     FILTERING QUESTION (from session): "Does this apply to nearly every
     task in the repo?"
     If YES → put it here.
     If NO  → it's probably a skill (.github/skills/) or an agent file
              (.github/agents/).

     WHAT DOES NOT BELONG HERE:
     ❌ Multi-step procedures (those are Skills → .github/skills/<name>/SKILL.md)
     ❌ Agent conduct rules like "stop and ask before deleting" (those are
        Agent files → .github/agents/<name>.agent.md)
     ─────────────────────────────────────────────────────  -->

## Language and Typing

This project uses Python 3.11+. All functions must have type annotations on both
parameters and return values. Use `from __future__ import annotations` at the top
of every module.

## Definition of Done

Every work item must include documentation and testing. Do not consider a task
complete unless:
- At least one test exists for each new function or route.
- Any user-facing changes are reflected in docstrings or relevant docs.

## Testing

We use pytest exclusively — never unittest. Every new function or route must have
at least one test in `tests/`.

## Project Structure

- Database access goes through `app/database.py` only.
- Business logic lives in service functions, not route handlers.
- New routes go in `app/routes/` as Blueprints, registered in `app/__init__.py`.

## API Response Format

All responses must use the envelope pattern:

```json
{ "data": <payload or null>, "error": <message string or null> }
```

## Naming Conventions

- Python identifiers: `snake_case`
- Constants: `UPPER_SNAKE_CASE`
- URL paths: `kebab-case` (e.g. `/api/task-items`)

## Commit Messages

Use Conventional Commits: `<type>(<scope>): <description>`
Types: `feat`, `fix`, `refactor`, `test`, `docs`, `chore`
