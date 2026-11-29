# One-way door rules for AGENTS.md: when to ask

Use this when the agent asks questions the user would only rubber-stamp, or doesn't stop before actions that can't be undone.

## Prompt

```markdown
Walk through two-way doors and show me after. Stop at one-way doors.

Two-way door: anything you can undo. Code, branches, PRs, test data, dev infra.
One-way door: anything you can't. Prod data, deploys to users, force-pushing a shared branch, deleting what you didn't make, a message sent to another person.

If my answer would be a rubber stamp, don't ask. If running something could answer the question, run it instead. Save questions for taste and product calls only I can make. Ask one at a time, with your recommendation, using your built-in question tool.
```

## How to use

- Add the rules to the project's AGENTS.md or CLAUDE.md.
- Show the user the text before adding it to their CLAUDE.md or AGENTS.md.
- These rules don't override stricter project or user rules (for example, "commit or push only when asked").
- The user gets questions only for taste and product calls, one at a time, each with a recommendation.

## Why it works

Sorting actions by whether they can be undone gives the agent a simple test for when to act and when to stop, so the user's attention goes to the decisions that actually need them.

---
Adapted from Copybook, "One-way door rules for AGENTS.md: when to ask" (https://copybook.page/t/walk-through-two-way-doors-stop-at-one-way-doors), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2121672008421568810). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes; omitted Copybook's optional PreToolUse hook.
