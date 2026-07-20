# Skill: Review an Agent-Generated PR

<!-- ARTIFACT TYPE: Skill (Claude Code) -->
<!-- WHY A SKILL, NOT CUSTOM INSTRUCTIONS:
     This procedure only applies when reviewing a PR — not every task.
     It has multiple ordered steps and specific gotchas. The five review
     prompts must be used in sequence to be effective, and skipping steps
     leads to false confidence.
     It earns its own file because it has steps, ordering, and things that go wrong. -->

## When to use this skill

Use this when reviewing a pull request or diff that was generated (in whole or in
part) by an AI coding agent. The goal is to compress review time without skipping
the human quality gate.

---

## Steps

### 1. Ask the agent to summarise its own changes

Before reading the diff, ask the agent:

> "Summarise the changes you made and identify anything you were uncertain about."

Compare the summary to the original task description or done-when conditions.
If the summary mentions something that was not in the requirements, investigate it.
If the requirements mention something the summary omits, flag it.

### 2. Compare against the review checklist

Apply the review checklist item by item. For each item, mark:
- **Pass** — evidence is visible in the diff
- **Fail** — the diff contradicts the item or omits it
- **N/A** — the item does not apply to this change

If you cannot determine pass/fail without hunting outside the diff, the PR is
not ready — the evidence should be in front of you.

### 3. Ask the agent to explain its approach

Ask:

> "Why did you choose this approach? What alternatives did you consider?"

Look for assumptions the agent made that were not specified in the task.
Look for alternatives that might have been simpler or more consistent with
the existing codebase.

### 4. Run the adversarial prompt

Ask:

> "What could break that you did not check? What edge cases did you defer?"

The agent will name assumptions and deferred cases. Cross-reference these
against the review checklist — any item the agent names that is also on the
checklist is a red flag if it was not already covered.

### 5. Check tests for intent vs implementation

For each new or modified test, ask:

> "Would this test still pass if the implementation returned a plausible but
> incorrect value?"

If the answer is yes, the test is testing the implementation — not the intent.
Flag it for rewrite.

### 6. Rate the PR

Based on the evidence gathered:

| Rating | Meaning | Action |
|--------|---------|--------|
| **Evidence complete** | All checklist items pass or N/A; no unresolved flags | Sign off |
| **Evidence partial** | Some items need clarification or minor fixes | Request changes |
| **Evidence missing** | Multiple items fail or cannot be verified from the diff | Request rework |

---

## Common gotchas

- **Trusting the summary without reading the diff** — the summary is a
  starting point, not a replacement. If the summary says "added input
  validation" but the diff shows no validation code, that is a critical miss.

- **Conflating "tests pass" with "code is correct"** — green CI means the
  tests agree with the implementation. It does not mean the implementation
  matches the intent. Always check tests for intent.

- **Skipping the adversarial prompt because the code "looks fine"** — agent
  code looks fluent and confident. That is what makes its mistakes hard to
  spot. The adversarial prompt surfaces things the diff will not show you.

- **Approving because the change is small** — small diffs can still introduce
  incorrect assumptions or break edge cases. Apply the checklist regardless
  of diff size.
