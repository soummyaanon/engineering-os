# Whole-project audit with ASCII diagrams

Use when a messy project needs a full sweep for broken, inconsistent or unneeded code and you want proof the agent understands how it connects before it changes anything.

## Prompt

```text
Read this entire project and find everything that's broken, inconsistent, inefficient, or no longer needed. Before you touch any code, prove you get how everything connects and where it can break, in plain English and ASCII diagrams. Fix what you're sure about and list the rest for me to review.
```

## How to use

- Paste it into chat in the project, ideally with the strongest model available.
- Ask the agent to post the plain-English explanation and ASCII diagrams first, and have the user check them before any fix lands.
- "Fix what you're sure about" still means a branch and passing tests or build; everything else comes back as a list to review.

## Why it works

Making the agent explain the wiring and failure points before editing catches misunderstandings while they are cheap. Splitting sure fixes from a review list keeps risky changes in the user's hands.

---
Adapted from Copybook, "Whole-project audit with ASCII diagrams" (https://copybook.page/t/audit-your-messiest-project-on-fable-5-2), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2120954788762255438). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
