# To-dos first in long reports: an AGENTS.md rule

Use this when the agent's long reports bury what it needs from the user somewhere in the middle.

## Prompt

```markdown
## 7. Lead with what you need from me
When a long task is done, or you're stuck and need me to do something, list what you need from me at the very top of your reply. One thing per item, numbered. Spell out what I should do, where, and what to send back to you when I'm done, e.g. "Log into Stripe, export the September refunds CSV, put it in inbox/". Whatever's blocking you most goes first. If you don't need anything from me, just say so.
```

## How to use

- Add it as a new section in the project's AGENTS.md or CLAUDE.md (renumber the heading to fit).
- Show the user the text before adding it to their CLAUDE.md or AGENTS.md.
- Long reports then open with numbered to-dos, the most blocking first.

## Why it works

A wall of text at the end of a long task hides the one action the user must take. Putting numbered, concrete asks at the top means nothing blocking gets missed.

---
Adapted from Copybook, "To-dos first in long reports: an AGENTS.md rule" (https://copybook.page/t/lead-with-what-you-need-from-me-in-long-reports), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2107123654219743712). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
