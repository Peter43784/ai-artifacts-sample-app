---
agent: 'agent'
description: 'Audit a route file against project standards'
---

<!-- ARTIFACT TYPE: Prompt File (GitHub Copilot)
     ─────────────────────────────────────────────────────
     WHERE:  .github/prompts/<name>.prompt.md
     LOADS:  On demand — invoked in Copilot Chat as /audit-route
     JOB:    A reusable, parameterised prompt for a specific task.
             Unlike custom instructions (always-on rules) and skills
             (step-by-step procedures), a prompt file is a template
             you invoke when you want a structured interaction.

     FILTERING QUESTION: "Is this a one-off request I want to make
     repeatable with variable inputs?"
     If YES → prompt file.

     WHAT DOES NOT BELONG HERE:
     ❌ Always-on rules like "use snake_case" (those are instructions)
     ❌ How-to procedures like "steps to add an endpoint" (those are skills)
     ─────────────────────────────────────────────────────  -->

Review the route file at `${input:file:Path to the route file, e.g. app/routes/tasks.py}`.

Check each item below and report **pass**, **fail**, or **N/A**:

1. Every handler has type annotations on parameters and return type
2. All responses use the envelope format `{"data": ..., "error": ...}`
3. Business logic is in a service function — the handler is under ~15 lines
4. No direct SQLAlchemy session imports in the route file (database access via `app/database.py` only)
5. At least one test exists in `tests/` for each handler in this file
6. The Blueprint is registered in `app/__init__.py`

For each failure, quote the offending line and suggest the fix.
Do not modify any files — report only.
