# Definition of Ready — Task API

A task is **Ready** when the issue contains enough context for an agent to begin
work without asking clarifying questions.

This is the team-facing version of a prompt template. Every item in the checklist
below corresponds to a type of clarifying question an agent will ask if that item
is missing. Writing them upfront is cheaper than answering them after the fact.

*Aligned to Session 1: Writing Issues for Agents*

---

## The DoR checklist

Confirm all six items are present before assigning a task to an agent.

| # | Item | What happens if it's missing |
|---|------|------------------------------|
| 1 | **Goal clearly stated** — what the change should do, not how | Agent infers intent and may solve the wrong problem |
| 2 | **Acceptance criteria** — at least two verifiable outcomes (success + error path) | Agent decides what "correct" means; result may pass tests but not intent |
| 3 | **Constraints** — which project rules apply to this specific task | Agent may violate a standard it wasn't reminded of |
| 4 | **Out of scope** — what the agent must not touch | Agent makes plausible-but-unwanted changes to adjacent code |
| 5 | **Data shapes** — request body and response structure if the change involves an API | Agent invents a format; may be inconsistent with the envelope standard |
| 6 | **Test expectations** — which scenarios need a test | Agent writes tests that pass but don't verify intent |

---

## Worked example

### ❌ Under-specified — will generate clarifying questions

```
Add a way to complete a task.
```

An agent working from this will ask: What endpoint? What HTTP method? What should
the response look like? What if the task doesn't exist? Should I update a `done`
field or a `status` field? Do I need tests?

### ✅ Ready — agent can start without asking

```
Add a PATCH /api/tasks/<id>/complete endpoint that marks a task as done.

Acceptance criteria:
- 200 + {"data": {"id": <id>, "done": true}, "error": null} on success
- 404 + {"data": null, "error": "Task not found"} if the id is unknown
- 400 + {"data": null, "error": "Task is already complete"} if done is already true

Constraints:
- Database access through app/database.py only — no direct session imports in routes
- Business logic in a service function, not in the route handler
- All responses use the envelope format {"data": ..., "error": ...}

Out of scope:
- Do not modify the User model or any auth logic
- Do not change any existing tests

Data shape:
- No request body — completion is triggered by the PATCH route alone
- Response body: {"data": {"id": int, "done": bool}, "error": null or string}

Test expectations:
- test_complete_task_returns_200 (success case — task exists and is not done)
- test_complete_task_not_found_returns_404 (unknown id)
- test_complete_already_done_returns_400 (task already marked complete)
```

---

## The test: would the agent ask clarifying questions?

Read your issue as if you have never seen the codebase. What questions would you
ask before starting work?

- If you think of one, add the answer to the issue before sending it.
- If you keep thinking of new questions, the issue is not ready.
- If you genuinely have no questions, the issue is ready.

**Note:** Zero clarifying questions is the goal — but check the output too. An
agent that stops asking and produces something plausible-but-wrong has filled in
assumptions silently. Fewer questions *and* correct output is the real target.
Zero questions and wrong output means the prompt was unclear and the agent guessed.

---

## What this connects to in the AI artifacts

The constraints in item 3 (envelope format, database access rules, naming
conventions) are already encoded in `CLAUDE.md` and `.github/copilot-instructions.md`
— the agent loads them automatically on every task.

The DoR doesn't replace custom instructions. Custom instructions cover what the code
should always look like. The DoR covers what *this specific task* should do:
its goal, its acceptance criteria, its boundaries, and its test expectations. Those
are always task-specific and will never be in a shared instructions file.
