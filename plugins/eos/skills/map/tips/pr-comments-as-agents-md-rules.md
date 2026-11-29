# Repeated PR comments as AGENTS.md rules

Use this when a reviewer keeps flagging the same issues across PRs and those fixes should become standing agent rules.

## Prompt

```text
Use gh to scan the 50 most recent PRs in each GitHub repo under [CODE DIRECTORY]. Find the issues [REVIEWER GITHUB USERNAME] keeps flagging. Rank them by frequency and link the relevant PRs. Wait for my approval, then add only the rules I choose to ~/.codex/AGENTS.md.
```

## How to use

- Fill in the code folder and the reviewer's GitHub username; it needs the `gh` CLI signed in.
- For Claude Code, swap the target file for `~/.claude/CLAUDE.md` or the project's CLAUDE.md/AGENTS.md.
- The user gets the reviewer's repeat issues ranked by count with PR links, then picks which become rules.
- Show the user the text before adding it to their CLAUDE.md or AGENTS.md.

## Why it works

The agent reads its instruction file at the start of every run, so the reviewer's recurring points get applied up front instead of depending on the reviewer repeating them.

---
Adapted from Copybook, "Repeated PR comments as AGENTS.md rules" (https://copybook.page/t/turn-repeated-pr-review-comments-into-agents-md-rules), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2095951726452847071). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
