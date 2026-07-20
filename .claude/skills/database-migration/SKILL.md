# Skill: Run a Database Migration

<!-- ARTIFACT TYPE: Skill (Claude Code) -->
<!-- WHY A SKILL, NOT CUSTOM INSTRUCTIONS:
     You only need this procedure when changing the database schema — not for
     every task. The steps must be followed in order and skipping any of them
     can corrupt the migration history in production. That combination of
     "specific situation + ordered steps + known failure modes" is exactly
     what a skill is for. -->

## When to use this skill

Use this when you need to change the database schema: adding a table, adding or
removing a column, or changing a column type.

---

## Steps

### 1. Make your changes to the model

Edit `app/models.py`. For example, to add a `priority` column to `Task`:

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

**Do not skip this step.** Alembic sometimes misses renamed columns (treating them
as a drop + add) or generates incorrect nullable constraints.

### 4. Apply the migration

```bash
alembic upgrade head
```

### 5. Verify in the database

```bash
# Quick sanity check — confirm the column is present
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

---

## Common gotchas

- **Renamed columns look like drop + add** — Alembic cannot detect renames. If you
  rename a column in the model, manually edit the migration to use
  `op.alter_column()` or `op.rename_column()` instead of a drop/add pair.

- **Never delete a migration file that has been applied to production.** If a
  migration needs to be undone, write a new `downgrade` migration instead.

- **Never edit an already-applied migration file.** The migration history is stored
  in the `alembic_version` table in the database. Editing an applied file causes
  checksum errors.

- **Empty migration** — if `autogenerate` produces an empty migration, your model
  changes may not be connected to the correct `Base`. Check the import in
  `alembic/env.py`.
