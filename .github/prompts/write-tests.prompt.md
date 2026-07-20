---
agent: 'agent'
description: 'Write pytest tests for a route or service function'
---

<!-- ARTIFACT TYPE: Prompt File (GitHub Copilot)
     ─────────────────────────────────────────────────────
     WHERE:  .github/prompts/<name>.prompt.md
     LOADS:  On demand — invoked in Copilot Chat as /write-tests
     JOB:    Reusable test-generation prompt scoped to this project's
             conventions. Complements the add-endpoint skill:
             the skill tells the agent how to build an endpoint;
             this prompt file gives the team a reusable way to generate
             tests for any function, on demand, in the right style.

     Prompt file → parameterised, on-demand test generation
     Skill       → step-by-step procedure for building a full endpoint
     Instructions → always-on rules (naming, pytest-only, envelope format)
     ─────────────────────────────────────────────────────  -->

Write pytest tests for `${input:target:Function or route to test, e.g. GET /api/tasks or create_task()}`.

Scenarios to cover: `${input:scenarios:Describe the cases, e.g. happy path, missing field, 404}`

Rules to follow:
- Use **pytest only** — never unittest
- Name tests as `test_<what>_<when>_<expected>`, e.g. `test_create_task_with_missing_title_returns_400`
- Every response test must assert both `data` and `error` keys exist (envelope format)
- Use the existing `client` fixture from `tests/` — do not create a new one
- If testing a service function directly, use a real in-memory SQLite session, not mocks

Output the tests ready to paste into the correct file under `tests/`.
