# Definition of Done — Task API

A task is **Done** when all items below are verified — not assumed.

The distinction matters most when an agent writes the code. An agent is confident
and fluent; it will tell you it's done whether the work is complete or not.
Explicit verification is the only reliable signal.

---

## The DoD checklist

Each item shows where it lives in the project's AI artifacts. The split between
custom instructions and agent file is intentional and is explained at the bottom
of this document.

| # | Check | Where it lives in the AI artifacts |
|---|-------|-------------------------------------|
| 1 | `pytest` runs clean — no failures, no errors | Agent file: task-runner (verification step 1) |
| 2 | Every new function has type annotations — parameters and return type | Custom instructions: CLAUDE.md / copilot-instructions.md |
| 3 | All route responses use `{"data": ..., "error": ...}` | Custom instructions: CLAUDE.md / copilot-instructions.md |
| 4 | At least one test per new route or function exists in `tests/` | Custom instructions: CLAUDE.md / copilot-instructions.md |
| 5 | Docstrings updated if behaviour changed; README updated if user-facing | Agent file: task-runner (verification step 5) |
| 6 | Commit message follows Conventional Commits: `<type>(<scope>): <desc>` | Custom instructions: CLAUDE.md / copilot-instructions.md |
| 7 | If a migration was applied, schema change verified — not just assumed | Agent file: task-runner (verification step 4) |
| 8 | Agent pause points triggered where required — no silent deletions, no unconfirmed schema drops | Agent file: task-runner (Pause and confirm section) |

---

## The verification habit

Before marking any task done, answer these five questions. If an agent did the
work, answer them as the reviewer — not the author.

**1. What changed and why?**
If you cannot say this clearly, the task scope may not have been well-defined.
This is also the test of whether the commit message will make sense in three months.

**2. How was it verified? What specifically was run or checked?**
"I ran `pytest` and it passed" is verification.
"I know it works because I wrote it" is not — and neither is "the agent said it was done."

**3. What could have broken that wasn't checked?**
Name at least one thing. Common candidates for this codebase:
- An existing route that shares the same database query
- Edge cases in request validation (empty string, None, out-of-range id)
- The migration `downgrade()` path if a schema change was made

**4. What would you want to know if someone else had written this code?**
Apply this question to all agent-generated work. You did not write it.
What evidence would you need before trusting it?

**5. If someone asked in three months why something was done a certain way,
could you explain it without looking at the code?**
If not, add a comment or docstring now. The cost is low.
The cost of rediscovering the reasoning later is much higher.

---

## Why the DoD is split across two artifact types

The checklist items above live in two places in this project's AI artifacts. This
is not an accident — it reflects 's classification.

**Custom Instructions** (`CLAUDE.md` / `copilot-instructions.md`) — items 2, 3, 4, 6

These are always-on standards that apply to every task in the repo. The agent loads
them for every prompt, every time. They answer the question: *"What does good code
look like in this project?"*

**Agent File** (`task-runner.md` / `task-runner.agent.md`) — items 1, 5, 7, 8

These govern how the agent behaves during autonomous operation. They answer the
question: *"How should the agent verify and conduct itself before declaring done?"*

The same DoD item in the wrong artifact type would still be readable — but it
would be loaded at the wrong time or not at all. Putting item 8 (pause before
destructive actions) in custom instructions would make it always-visible but it's
about agent conduct, not code appearance. Putting item 2 (type annotations) in the
agent file would make it conduct-scoped when it should apply universally.

The split is 's lesson applied directly: *"Is this about what the code
looks like, or how the agent operates while working?"*

---

## Verification anti-patterns to watch for

| Anti-pattern | What it looks like | Coaching redirect |
|---|---|---|
| **Author confidence** | "I know it works because I wrote it" | What specifically did you run? Point to the check. |
| **CI proxy** | "Tests pass so it's done" | Did the tests verify *intent*, or just the implementation? |
| **Silent assumption** | Agent declares done; one scenario was never mentioned | Go back to the DoR — was that scenario in the acceptance criteria? |
| **Deferred check** | "I'll know if it breaks" | Name the check. If you can name it, do it now. |
| **Agent trust** | "The agent said it was done" | Apply the checklist. The agent is confident whether or not the work is complete. |
