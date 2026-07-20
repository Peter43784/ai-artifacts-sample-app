---
description: 'Review a database migration before running it'
---

<!-- ARTIFACT TYPE: Prompt File (Claude Code)
     ─────────────────────────────────────────────────────
     WHERE:  .claude/prompts/<name>.md
     LOADS:  On demand — invoked in Claude Code as /review-migration
     JOB:    Reusable investigation template for use before the
             task-runner agent's "pause and confirm" gate.

     NOTE:   The task-runner agent file (.claude/agents/task-runner.md)
             requires explicit confirmation before running any migration.
             This prompt file is what you use during that pause — it gives
             you a structured review to base your decision on.

     Prompt file → what to investigate
     Agent file  → when to stop and ask
     These two artifact types work together; neither replaces the other.
     ─────────────────────────────────────────────────────  -->

Review the migration file at `$ARGUMENTS`.

1. **What it does** — describe the schema change in plain English
2. **Risk level** — low / medium / high, with reasoning
3. **Rollback check** — confirm a `downgrade()` function exists and correctly reverses the change
4. **Data loss risk** — flag any DROP, column removal, or NOT NULL addition on existing rows
5. **Side effects** — list any routes, models, or queries that will be affected by this change

Do not run the migration. This is a review only.

After completing the review, ask: "Do you want to proceed with `alembic upgrade head`?"
