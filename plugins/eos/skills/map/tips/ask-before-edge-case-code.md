# Ask before edge-case code: one AGENTS.md line

Use this when the agent keeps adding code for race conditions or security edge cases that are unlikely to ever happen.

## Prompt

```text
Before you add code for a race condition or security edge case that is unlikely or purely hypothetical, tell me exactly what would go wrong, how likely that is, and how much complexity the extra code adds, in words a 10-year-old could understand. Then wait for my OK. Don't quietly widen the scope to guard against problems that only exist in theory.
```

## How to use

- Add the line to the project's AGENTS.md or CLAUDE.md.
- Show the user the text before adding it to their CLAUDE.md or AGENTS.md.
- It covers hypothetical cases only; baseline security (input validation, authorization checks, parameterized queries) still goes in without asking.
- The user gets a plain-language risk and cost summary and decides whether the extra code is worth it.

## Why it works

Agents reflexively guard against problems that almost never happen. Making the agent state the failure, its odds and the added complexity turns that reflex into a decision the user makes.

---
Adapted from Copybook, "Ask before edge-case code: one AGENTS.md line" (https://copybook.page/t/ask-before-adding-code-for-unlikely-edge-cases), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2113632785759973649). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
