# HANDOFF.md for the next agent

Use this when a task will run longer than one session and another agent (or the user) needs to pick it up.

## Prompt

```text
Implement [REQUIREMENT] and keep HANDOFF.md updated with current progress, key decisions and why you made them, relevant files, verification results, unresolved issues, and next steps. Keep both DX (developer experience) and AX (agent experience) in mind. Retain only information that’s still current, so I can understand and review the work, and the next agent can read it, check the current state, and continue the task.
```

## How to use

- Fill in [REQUIREMENT] and send it in the project.
- The user gets a HANDOFF.md kept current as the agent works, which they can review and the next agent can continue from.
- Decide with the user whether HANDOFF.md is committed or git-ignored.

## Why it works

Keeping only what is still current means the file stays short and trustworthy, so a fresh session can check the real state and continue instead of rediscovering it.

---
Adapted from Copybook, "HANDOFF.md for the next agent" (https://copybook.page/t/keep-a-handoff-md-while-the-agent-works), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2101325439805583554). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
