# Decision page rule for long tasks

Use this when a long task ends with a "everything went well" summary that hides the choices the agent made on its own.

## Prompt

```markdown
## Before you say a long task is done
Over a long task you make a lot of small decisions for me: the defaults, what's out of scope, which request wins when two of them clash. A summary that says everything went well hides all of that. So before you say it's done, ask yourself "Did I miss anything?" and fix what you find. Then put every decision you made without asking on a one-screen HTML page outside the repo, in words a 10-year-old can follow. Only the ones that change the result, with the ones I need to confirm at the top, in red.
```

## How to use

- Add the paragraph to the project's AGENTS.md or CLAUDE.md.
- Show the user the text before adding it to their CLAUDE.md or AGENTS.md.
- Before finishing, the agent fixes what it missed and produces one screen of the decisions that change the result, with those needing confirmation at the top.

## Why it works

Unasked decisions (defaults, scope cuts, conflict resolutions) are where long tasks quietly drift from what the user wanted. Listing only the ones that change the result keeps the review to one screen.

---
Adapted from Copybook, "Decision page rule for long tasks" (https://copybook.page/t/list-every-decision-made-without-asking), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2118025481769681120). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
