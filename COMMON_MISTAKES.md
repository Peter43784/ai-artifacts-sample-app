# Common Mistakes — ?

Four mistakes that come up repeatedly when teams start classifying their first
artifacts. Each one is taken from the session activity. Use these as coaching
prompts: read the wrong version aloud and ask *"what's the problem here?"* before
revealing the fix.

---

## Mistake 1 — Overstuffed Custom Instructions

The team writes 8 rules into `CLAUDE.md` / `copilot-instructions.md`. A few of
them are actually procedures that only apply in specific situations.

### ❌ Wrong — everything crammed into CLAUDE.md

```markdown
# Project Instructions

- Use snake_case for all Python identifiers
- Use pytest
- Always use the envelope response format
- When adding a new endpoint: create the route file, define a Blueprint,
  write the handler, validate input, add tests, register the Blueprint
  in __init__.py, then run pytest
- When running a migration: generate with alembic, review the file,
  run upgrade head, verify in the database
- Use Conventional Commits
- Never modify .env files
- Stop and ask before deleting database records
```

### ✅ Correct — filtered into the right artifact types

**CLAUDE.md** (always applies to every task):
```markdown
- Use snake_case for all Python identifiers
- Use pytest
- Always use the envelope response format
- Use Conventional Commits
```

**`.claude/skills/add-endpoint/SKILL.md`** (on-demand, not every task):
The step-by-step endpoint procedure → lives here because it only applies
when adding an endpoint.

**`.claude/agents/task-runner.md`** (agent conduct, not code appearance):
```markdown
- Never modify .env files without explicit instruction
- Stop and ask before deleting database records
```

**Coaching redirect:** *"Does 'when adding a new endpoint' apply to every task?
If not, it's a skill."*

---

## Mistake 2 — Writing a Skill for a One-Liner

A participant captures the rule *"use pnpm, not npm"* and decides it should be a
skill because it's a tool choice.

### ❌ Wrong — a one-line rule as a skill file

```markdown
# Skill: Package Manager

Use pnpm instead of npm for all package installs.
```

### ✅ Correct — a one-liner belongs in custom instructions

```markdown
# CLAUDE.md

- Use pnpm for all package installs. Never use npm.
```

**The test:** If you can write the entire thing in one sentence, and there are no
ordered steps or gotchas, it's a custom instruction — not a skill. Skills earn
their own file when there are multiple steps, a specific order, or known failure
modes to document.

---

## Mistake 3 — Mixing Agent Behaviour with Coding Standards

A participant puts *"Always use TypeScript strict mode"* in an agent file, and
*"Stop and ask before deleting files"* in custom instructions.

### ❌ Wrong — agent conduct rule in CLAUDE.md

```markdown
# CLAUDE.md

- Always use TypeScript strict mode
- Stop and ask before deleting any files   ← this is agent conduct, not a standard
```

### ❌ Wrong — coding standard in agent file

```markdown
# .claude/agents/coder.md

Always use TypeScript strict mode   ← this is about code appearance, not agent behaviour
- Stop and ask before deleting any files
```

### ✅ Correct — split by what each type owns

**CLAUDE.md** (what the code looks like):
```markdown
- Always use TypeScript strict mode
```

**`.claude/agents/coder.md`** (how the agent behaves):
```markdown
- Stop and ask before deleting any files
```

**The test (from session):** *"Is this about what the code looks like, or how the
agent operates while working?"* Code appearance → CLAUDE.md. Agent behaviour → agent file.

---

## Mistake 4 — Everything Is a Skill

The team defaults to skills for every captured item because skills feel familiar.
After a week of captures, they have 12 skill files — many of which are one-liners
or always-applicable rules.

### ❌ Wrong — rules that should be custom instructions filed as skills

```
.claude/skills/naming-conventions/SKILL.md  ← "use snake_case"
.claude/skills/commit-format/SKILL.md       ← "use Conventional Commits"
.claude/skills/test-runner/SKILL.md         ← "use pytest"
```

### ✅ Correct — run each item through the three filtering questions

1. *Does this apply to nearly every task in the repo?*
   → "use snake_case" → yes → Custom Instructions (CLAUDE.md)

2. *Is this about how the agent should behave, or how to do a specific task?*
   → "stop before deleting records" → agent behaviour → Agent File

3. *Is this a repeatable procedure with steps that you'll need to use again and again?*
   → "how to add an endpoint" → yes, multi-step with gotchas → Skill

Only items that fail questions 1 and 2 but pass question 3 are skills.

**Coaching redirect:** *"Walk through the filtering questions again. Does this apply
to every task? If yes, some of your skills might be custom instructions."*


---

## Mistake 5 — The Test That Passes for the Wrong Reason

A participant writes a test that asserts on the exact output of the implementation.
The test passes — but it would also pass if the implementation returned a plausible
but incorrect value.

### ❌ Wrong — testing implementation output, not intent

```python
def test_list_tasks_returns_correct_data(client):
    client.post("/api/tasks/", json={"title": "Buy milk"})
    response = client.get("/api/tasks/")
    body = response.get_json()
    # This asserts on the exact shape — if the implementation changes
    # to return a wrong but structurally valid response, this still passes
    assert body == {"data": [{"id": 1, "title": "Buy milk", "done": False}], "error": None}
```

### ✅ Correct — testing the behaviour and intent

```python
def test_list_tasks_includes_created_task(client):
    client.post("/api/tasks/", json={"title": "Buy milk"})
    response = client.get("/api/tasks/")
    body = response.get_json()
    assert response.status_code == 200
    assert len(body["data"]) == 1
    assert body["data"][0]["title"] == "Buy milk"
    assert body["data"][0]["done"] is False
    assert body["error"] is None
```

**The test:** "Would this test still pass if the implementation returned a plausible
but incorrect value?" If you change the `done` field to `True` in the implementation,
the wrong test still passes (because it checks exact equality with a snapshot that
would also need updating). The correct test would catch it immediately.

**Coaching redirect:** *"Green CI does not mean the code is correct. It means the
tests agree with the implementation. That is not the same thing."*

---

## Mistake 6 — Approving Because Tests Pass

A participant reviews an agent-generated PR. CI is green. They approve immediately
without applying their review checklist.

### ❌ Wrong — "CI green → merge"

```
Reviewer: "Tests pass, LGTM 👍"
```

Two weeks later: the edge case the agent silently assumed was out of scope surfaces
in production. The tests never checked it because the agent wrote the tests too.

### ✅ Correct — apply checklist, then decide

```
Reviewer applies checklist:
  1.1 Implementation matches task: ✅ Pass
  1.2 Edge cases handled: ❌ Fail — no handling for empty title after trim
  1.3 Tests verify intent: ❌ Fail — test_create_task doesn't check whitespace-only
  2.1 Envelope format: ✅ Pass
  3.2 Documentation: N/A

Rating: Evidence partial → Request changes
Comment: "Please add handling for whitespace-only titles and a test that
verifies the 400 response when title.strip() is empty."
```

**The test:** Can you point to evidence in the diff that each checklist item was
satisfied? If you cannot, the PR is not ready — you are hunting for evidence
rather than signing it off.

**Coaching redirect:** *"What evidence do you have that the edge cases were handled?
Can you point to it in the diff? If not, why are you approving?"*
