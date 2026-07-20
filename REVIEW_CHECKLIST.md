# Code Review Checklist

A living checklist derived from Done Verification Logs. Each item comes from a
real completion gap — a time the agent declared "done" and something was missing.

Add items when the gap log gives you evidence. Remove items that are fully
automated in CI (they no longer need a human check).

---

## How to use this checklist

Apply it to every agent-generated PR before merging. For each item, mark:

- **Pass** — evidence is visible in the diff
- **Fail** — the diff contradicts the item or the evidence is missing
- **N/A** — the item does not apply to this change

If you are hunting for evidence outside the diff, the PR is not ready.

---

## Layer 1: Correctness

These items verify the code does what was asked.

| # | Check | Automatable? |
|---|-------|:---:|
| 1.1 | The implementation matches the task description / done-when conditions | 🧑 Human |
| 1.2 | Edge cases are handled explicitly, not deferred or silently assumed | 🧑 Human |
| 1.3 | Tests verify intent — they would fail if the implementation returned a plausible but incorrect value | 🧑 Human |
| 1.4 | No new assumptions were introduced that were not in the requirements | 🧑 Human |
| 1.5 | The adversarial prompt ("what could break?") surfaced nothing unaddressed | 🧑 Human |

---

## Layer 2: Standards Compliance

These items verify the code follows project conventions.

| # | Check | Automatable? |
|---|-------|:---:|
| 2.1 | All routes return the envelope format `{"data": ..., "error": ...}` | ✅ CI (linter rule) |
| 2.2 | All new functions have type annotations (params + return) | ✅ CI (mypy) |
| 2.3 | `from __future__ import annotations` at top of every module | ✅ CI (linter rule) |
| 2.4 | Naming conventions followed: snake_case, UPPER_SNAKE_CASE, kebab-case URLs | ✅ CI (linter rule) |
| 2.5 | New routes registered as Blueprints in `app/__init__.py` | 🧑 Human |
| 2.6 | Database access goes through `app/database.py` only | ✅ CI (import check) |
| 2.7 | Commit message follows Conventional Commits format | ✅ CI (commitlint) |
| 2.8 | No `.env` files or secrets in the diff | ✅ CI (secret scanner) |

---

## Layer 3: Evidence Completeness

These items verify the PR has everything needed for a confident merge decision.

| # | Check | Automatable? |
|---|-------|:---:|
| 3.1 | At least one test exists for each new function or route | ✅ CI (coverage gate) |
| 3.2 | Documentation updated if user-facing behaviour changed | 🧑 Human |
| 3.3 | The PR summary explains what was changed and why | 🧑 Human |
| 3.4 | Any limitations or deferred work are noted explicitly, not hidden | 🧑 Human |
| 3.5 | The reviewer can sign off without hunting — all evidence is in the diff | 🧑 Human |

---

## Rating scale

After applying the checklist:

| Rating | When to use | Action |
|--------|-------------|--------|
| **Evidence complete** | All items pass or N/A | Merge |
| **Evidence partial** | Minor items fail; easily fixable | Request changes |
| **Evidence missing** | Multiple items fail or cannot be verified | Request rework |

---

## CI/CD gap candidates

Items marked ✅ above should be automated. If they are not yet in your CI pipeline,
each one is a ticket:

- Envelope format linter
- mypy strict mode in CI
- Import restriction check (no direct SQLAlchemy session in routes)
- Secret scanner (e.g. truffleHog, gitleaks)
- Commit message linter (commitlint)
- Coverage gate (minimum % on new code)

Every repeated manual check you eliminate is time you get back for the work that
actually needs your judgement.
