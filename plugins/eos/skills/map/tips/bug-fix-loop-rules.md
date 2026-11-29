# Bug-fix loop rules for CLAUDE.md or AGENTS.md

Use this when agents that both fix and review code keep going back and forth on the same bug.

## Prompt

```markdown
When fixing bugs, follow these rules:
1. If the same bug survives two fixes, stop. Tell me what you tried, what you changed, what still fails, and what I need to decide.
2. Only change code tied to this bug. List any old problems you spot; don't fix them.
3. When you find a problem, search for the same pattern first and fix every copy at once, not one spot at a time.
4. When reviewing, whether you do it yourself or hand it to another agent, look only at this round's changes. Don't repeat findings already raised.
```

## How to use

- Add the rules to the project's CLAUDE.md or AGENTS.md, or send them as a message before a bug fix.
- Show the user the text before adding it to their CLAUDE.md or AGENTS.md.
- The agent then fixes every copy of a bug, stops after two failed fixes, and reviews only new changes.

## Why it works

Per the original post, 59% of what keeps getting flagged in fix-review loops is old code that was already there in the first round, and after the Claude Code team added similar limits to their own agent reviews, PRs needing 5+ rounds dropped from 8.9% to 1.5%.

---
Adapted from Copybook, "Bug-fix loop rules for CLAUDE.md or AGENTS.md" (https://copybook.page/t/end-bug-fix-loops-with-4-rules), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2116968517157212271). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
