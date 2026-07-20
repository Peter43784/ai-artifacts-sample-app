---
name: database-migration
description: 'Create and apply an Alembic database migration. Use this skill when changing the database schema: adding a table, adding or removing a column, or changing a column type. Guides you through model changes, autogeneration, review, and verification.'
argument-hint: 'Description of the schema change (e.g. "add priority column to tasks")'
---

# Run a Database Migration

<!-- ARTIFACT TYPE: Skill (GitHub Copilot)
     ─────────────────────────────────────────────────────
     WHERE:  .github/skills/<name>/SKILL.md
     LOADS:  On demand — when the agent recognises a schema change task
     JOB:    Repeatable multi-step procedure with ordered steps and
             known failure modes

     FILTERING QUESTION: "Is this a repeatable procedure with multiple
     steps and gotchas that you'll need again and again?"
     If YES → it's a skill.

     This is NOT an instruction because it doesn't apply to every task.
     This is NOT an agent file because it's about what to DO, not how
     to BEHAVE.
     ─────────────────────────────────────────────────────  -->

## When to Use

Use this skill when you need to change the database schema: adding a table,
adding or removing a column, or changing a column type.

## Steps

### 1. Edit the model in `app/models.py`

```python
class Task(Base):
    __tablename__ = "tasks"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    done: Mapped[bool] = mapped_column(default=False)
    priority: Mapped[int] = mapped_column(default=0)   # ← new column
```

### 2. Generate the migration

```bash
alembic revision --autogenerate -m "add priority to tasks"
```

This creates a new file in `alembic/versions/`.

### 3. Review the generated file before applying it

Open the generated migration and check:
- The `upgrade()` function does what you intended.
- The `downgrade()` function reverses it cleanly.
- No unexpected table drops or renames were auto-detected.

**Do not skip this step.** Alembic sometimes misses renamed columns (treating
them as a drop + add) or generates incorrect nullable constraints.

### 4. Apply the migration

```bash
alembic upgrade head
```

### 5. Verify in the database

```bash
python3 -c "
from app.database import engine
from sqlalchemy import inspect
inspector = inspect(engine)
cols = [c['name'] for c in inspector.get_columns('tasks')]
print(cols)
"
```

### 6. Update tests if needed

If existing tests assert on model structure or fixtures, update them now.

## Common Gotchas

- **Renamed columns look like drop + add** — Alembic cannot detect renames. If
  you rename a column in the model, manually edit the migration to use
  `op.alter_column()` or `op.rename_column()` instead of the drop/add pair.

- **Never delete a migration file that has been applied to production.** If a
  migration needs to be undone, write a new `downgrade` migration instead.

- **Never edit an already-applied migration file.** The migration history is
  stored in the `alembic_version` table. Editing an applied file causes checksum
  errors.

- **Empty migration** — if `autogenerate` produces an empty migration, your model
  changes may not be connected to the correct `Base`. Check the import in
  `alembic/env.py`.
