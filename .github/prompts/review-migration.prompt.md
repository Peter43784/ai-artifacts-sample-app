---
agent: 'agent'
description: 'Review a database migration before running it'
---

<!-- ARTIFACT TYPE: Prompt File (GitHub Copilot)
     ─────────────────────────────────────────────────────
     WHERE:  .github/prompts/<name>.prompt.md
     LOADS:  On demand — invoked in Copilot Chat as /review-migration
     JOB:    Reusable investigation template for use before the
             task-runner agent's "pause and confirm" gate.

     NOTE:   The task-runner agent file (.github/agents/task-runner.agent.md)
             requires explicit confirmation before running any migration.
             This prompt file is what you use during that pause — it gives
             you a structured review to base your decision on.

     Prompt file → what to investigate
     Agent file  → when to stop and ask
     These two artifact types work together; neither replaces the other.
     ─────────────────────────────────────────────────────  -->

Review the migration file at `${input:file:Path to the migration file}`.

1. **What it does** — describe the schema change in plain English
2. **Risk level** — low / medium / high, with reasoning
3. **Rollback check** — confirm a `downgrade()` function exists and correctly reverses the change
4. **Data loss risk** — flag any DROP, column removal, or NOT NULL addition on existing rows
5. **Side effects** — list any routes, models, or queries that will be affected by this change

Do not run the migration. This is a review only.

After completing the review, ask: "Do you want to proceed with `alembic upgrade head`?"
