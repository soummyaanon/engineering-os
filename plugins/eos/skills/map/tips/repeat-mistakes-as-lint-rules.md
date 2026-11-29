# Repeat mistakes as helpers and lint rules

Use this when the agent keeps making the same mistake in a repo and a written rule alone hasn't stopped it.

## Prompt

```text
Go through the corrections in AGENTS.md or CLAUDE.md and the last 50 commits in this repo (focus on fixes and reverts). Find patterns the agent keeps getting wrong that lint can catch, up to 3. If you find fewer, report fewer. For each one:
1. Write a helper function or type that wraps the right way to do it
2. Add a rule in the lint tool the project already uses that bans the old pattern, with an error message that names the helper to use. Prefer the tool's built-in ban rules
3. Replace the old pattern in existing code, then run lint and the tests to confirm they pass
Finally, add a line to AGENTS.md or CLAUDE.md (whichever the project uses): after writing code, run lint and switch to the helper the error points to. If the project has no lint tool, tell me first. Show me the list first, with where each pattern came from and how many current violations it has. Change nothing until I confirm.
```

## How to use

- Send it in the repo, then have the user confirm the list of patterns before anything changes.
- Show the user the text before adding it to their CLAUDE.md or AGENTS.md.
- The user gets helpers and lint rules for up to 3 repeat mistakes, so the agent fixes its own code from the lint error.

## Why it works

Wrap the right way in a ready-made helper and ban the other ways with lint, so the only path left is the one you want. When the lint error names the helper, the agent reads it and corrects itself without a human repeating the rule.

---
Adapted from Copybook, "Repeat mistakes as helpers and lint rules" (https://copybook.page/t/turn-repeat-agent-mistakes-into-lint-rules), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2106829206134931539). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes; omitted Copybook's optional pre-commit hook.
