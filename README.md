# Sample App — ? () + Code Review ()

A reference scaffold for the *?* and *Code Review for
AI-Generated Code* coaching sessions.

This is a minimal Python/Flask task-management API. The code is real enough to give
the artifact files genuine context, but the **artifacts themselves are the point** —
not the app.

---

## The three capture moments ()

The activity asks participants to notice three kinds of moments in their work:

1. **Rules you keep applying.** "I always do this." "We always avoid that."
   Conventions you'd want teammates to know on day one.
   → These become **Custom Instructions**.

2. **Procedures you keep figuring out.** "How do I do this kind of task again?"
   Multi-step things with gotchas.
   → These become **Skills**.

3. **Things you wish agents knew about how to behave.** "I wish it would stop and
   check before doing this." "I wish it would always verify X before claiming done."
   → These become **Agent Files**.

---

## The three artifact types at a glance

| Type | Loads when? | Job |
|------|-------------|-----|
| **Custom Instructions** | Always — every prompt, every task | Persistent team rules and standards (what the code looks like) |
| **Skills** | On demand — when the agent recognises a specific situation | Repeatable multi-step procedures with ordered steps and gotchas |
| **Agent Files** | When the agent operates autonomously on a task | How the agent should *behave* — pause points, verification, guardrails |

### Where each type lives (by tool)

| Type | Claude Code | GitHub Copilot |
|------|-------------|----------------|
| Custom Instructions (global) | `CLAUDE.md` | `.github/copilot-instructions.md` |
| Custom Instructions (scoped) | — | `.github/instructions/<name>.instructions.md` (with `applyTo` glob) |
| Skills | `.claude/skills/<name>/SKILL.md` | `.github/skills/<name>/SKILL.md` |
| Agent Files | `.claude/agents/<name>.md` | `.github/agents/<name>.agent.md` |

---

## The filtering questions (use these to sort any captured item)

These are the three questions from the session's "Artifact Classification Review":

1. **Does this apply to nearly every task in the repo?**
   If yes → **Custom Instructions**. Custom instructions load always, for every
   task and every prompt — the agent will have this in front of it.

2. **Is this about how the agent should behave, or how to do a specific task?**
   If it's about behaviour → **Agent File**. Agent files load when the agent is
   operating autonomously.

3. **Is this a repeatable procedure with steps that you'll need to use again and again?**
   If yes → **Skill**. Skills load on demand when the agent recognises the situation.

If none of these match cleanly, it probably doesn't need an artifact yet.

---

## Code Review artifacts ()

 adds a new layer to the scaffold: artifacts specifically designed for
reviewing agent-generated code. These demonstrate how the classification system
from  applies to the code review workflow.

### The key additions

| File | Type | Purpose |
|------|------|---------|
| `code-reviewer` agent | Agent File | How a review agent should *behave* — never approve without evidence, apply checklist item by item |
| `code-review` skill | Skill | The repeatable procedure: summarise → checklist → adversarial → rate |
| `code-review.instructions.md` | Scoped Instruction | What to check when reviewing Python files — the Copilot review instruction the session asks participants to create |
| `REVIEW_CHECKLIST.md` | Team document | Living checklist with three layers and automatable/human markers |
| `SAMPLE_PR_DIFF.md` | Drill material | A flawed agent-generated PR for practice when no real PR is available |

### How they work together

The **code-reviewer agent** knows *how to behave* (never approve without evidence)
but not *what steps to follow* — for that, it defers to the **code-review skill**.
The skill references the **REVIEW_CHECKLIST.md** for the specific items to check.
The **scoped instruction** ensures Copilot automatically applies review criteria
when working on Python files.

This separation mirrors 's classification: conduct goes in agent files,
procedures go in skills, always-on rules go in instructions.

### Contrast: task-runner vs code-reviewer

| | task-runner | code-reviewer |
|---|---|---|
| **Role** | Implements | Evaluates |
| **Modifies code?** | Yes | Never |
| **Tools (Copilot)** | edit, execute, read, search | read, search only |
| **Pause points** | Before destructive actions | Before approving without evidence |
| **Declares done when** | Tests pass + checklist verified | Checklist applied + rating assigned |

This contrast is a key teaching moment: agents can have different roles with
different conduct rules. A "read-only" reviewer agent is a valid and useful design.

---

## Files in this scaffold

```
Sample App/
├── README.md                              ← you are here
├── COMMON_MISTAKES.md                     ← Six common mistakes + corrected versions
├── REVIEW_CHECKLIST.md                    ← Living review checklist ()
├── SAMPLE_PR_DIFF.md                      ← Flawed PR for drill practice ()
│
│── ─── CLAUDE CODE ARTIFACTS ────────────────────────────────
│
├── CLAUDE.md                              ← Custom Instructions (always-on, global)
├── .claude/
│   ├── skills/
│   │   ├── add-endpoint/SKILL.md          ← Skill (on-demand procedure)
│   │   ├── database-migration/SKILL.md    ← Skill (on-demand procedure)
│   │   └── code-review/SKILL.md           ← Skill (review procedure — )
│   └── agents/
│       ├── task-runner.md                 ← Agent File (implementation conduct)
│       └── code-reviewer.md               ← Agent File (review conduct — )
│
│── ─── GITHUB COPILOT ARTIFACTS ─────────────────────────────
│
├── .github/
│   ├── copilot-instructions.md            ← Custom Instructions (always-on, global)
│   ├── instructions/
│   │   ├── python-tests.instructions.md   ← Custom Instructions (scoped to tests/**/*.py)
│   │   ├── routes.instructions.md         ← Custom Instructions (scoped to app/routes/**/*.py)
│   │   └── code-review.instructions.md    ← Custom Instructions (scoped to **/*.py — )
│   ├── skills/
│   │   ├── add-endpoint/SKILL.md          ← Skill (on-demand procedure)
│   │   ├── database-migration/SKILL.md    ← Skill (on-demand procedure)
│   │   └── code-review/SKILL.md           ← Skill (review procedure — )
│   └── agents/
│       ├── task-runner.agent.md           ← Agent File (implementation conduct)
│       └── code-reviewer.agent.md         ← Agent File (review conduct — )
│
│── ─── APPLICATION CODE (gives artifacts real context) ──────
│
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   └── routes/
│       └── tasks.py
├── tests/
│   └── test_tasks.py
├── requirements.txt
└── pyproject.toml
```

---

## How to use this in a coaching session

###  walk-through (?)

1. Open `CLAUDE.md` or `.github/copilot-instructions.md` — read each rule aloud
   and ask: *"Why does this belong here rather than in a skill?"*
   Answer: it applies to *every* task in this repo.

2. Open `.github/instructions/routes.instructions.md` — show the `applyTo` glob
   and ask: *"How is this different from copilot-instructions.md?"*
   Answer: still always-on, but scoped — it only loads when editing route files.

3. Open a skill file (e.g. `.claude/skills/add-endpoint/SKILL.md` or
   `.github/skills/add-endpoint/SKILL.md`) — contrast with the single-line rule
   `use snake_case` in instructions. The skill *earns* its file because it has
   ordered steps, gotchas, and examples. Note the frontmatter (`name`,
   `description`, `argument-hint`) that tells the agent when to activate this skill.

4. Open an agent file (e.g. `.claude/agents/task-runner.md` or
   `.github/agents/task-runner.agent.md`) — note these rules are about the
   *agent's conduct* (stop, ask, verify) not about what the code should look like.
   These capture "things you wish agents knew about how to behave."

5. Open `COMMON_MISTAKES.md` — use the wrong/right pairs to drive the coaching
   redirect conversations from the session plan.

###  walk-through (Code Review)

6. Open the `code-reviewer` agent alongside `task-runner`. Ask: *"How are these
   two agents different? What does each one own?"*
   Answer: task-runner implements (pause before destructive actions); code-reviewer
   evaluates (never approve without evidence). Different roles, different conduct.

7. Open the `code-review` skill. Ask: *"Why is this a skill and not just rules in
   the agent file?"*
   Answer: it's a repeatable multi-step procedure with ordering and gotchas. Agent
   files govern conduct; skills govern procedure.

8. Open `code-review.instructions.md`. Ask: *"This is what the session mission asks
   you to create. What checklist items from your Done Verification Log would you
   add here?"*
   Answer: items that apply to every PR review of Python code in this project.

9. Open `REVIEW_CHECKLIST.md`. Note the three layers (correctness, standards,
   evidence) and the automatable/human markers. Ask: *"Which items on this
   checklist are you currently checking manually that could run in CI?"*

10. Open `SAMPLE_PR_DIFF.md` and run the drill: apply the checklist, use the review
    prompts, rate the PR. Debrief with the questions at the bottom.

---

## Key takeaways

### From  (?)

1. **Context for agents is a stack of layered mechanisms** — not one thing.
2. **Custom instructions, skills, and agent files have different loading behaviours
   and different jobs.** A rule stuffed into a skill won't get loaded when it should.
   A procedure stuffed into custom instructions will bloat the context window.
3. **The behaviour of spotting opportunities is what will enable a productivity lift.**
   The drill isn't about writing perfect artifacts on day one — it's about building
   the muscle of *noticing* capture-worthy moments.
4. **Definition of Done items are a natural fit for custom instructions** — the
   copilot-instructions file should insist on documentation and testing with every
   work item.

### From  (Code Review)

5. **Trust agent-written code less than your own — verify more, not less.** The agent
   is confident and fluent; its mistakes are harder to spot, not easier.
6. **"Tests pass" is not the bar to merge.** Your checklist is the bar.
7. **Asking the agent to summarise and critique its own PR surfaces issues fast.**
   The agent knows what it did not check — it just does not tell you until you ask.
8. **The perfect PR has all the evidence in front of you before you review it.**
   If you are hunting for evidence, the PR is not ready.
9. **Every repeated manual check that could run in CI is a CI/CD gap.** Turn it into
   a ticket.

---

## Key design principle

Each file has a clear annotation comment at the top explaining:

- **What artifact type it is** (and the equivalent in the other tool)
- **When it loads** (always, on-demand, or autonomously)
- **The filtering question** that determines why this content belongs here
- **What does NOT belong** in this type of file

This makes the scaffold self-documenting — participants can open any file and
understand the classification reasoning without needing the README open.
