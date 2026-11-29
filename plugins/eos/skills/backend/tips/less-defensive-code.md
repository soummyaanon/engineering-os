# Less defensive code: 4 AGENTS.md rules

Use this when the agent keeps adding null checks, type checks and try/catch at every layer, even for tiny changes.

## Prompt

```markdown
- Validate unknown values once at the boundary that owns them. Pass typed values inward instead of repeating `typeof value === "object"` and property-existence checks.
- Do not defensively revalidate values already guaranteed by a schema, constructor, or internal type.
- Do not extract single-use helpers preemptively. Inline the logic at the call site unless the helper is reused, hides a genuinely complex boundary, or has a clear independent name that improves the caller.
- Avoid `try`/`catch` where possible
```

## How to use
- Add these rules to the project's AGENTS.md (or CLAUDE.md).
- Show the user the text before adding it to their CLAUDE.md or AGENTS.md.
- The user gets an agent that validates data once where it enters, passes typed values inward, inlines one-off logic and only catches errors at the boundary that owns the failure.

## Why it works
Repeated defensive checks deep inside the code hide where data is actually guaranteed. Validating once at the boundary, then trusting the types, keeps code shorter and makes the real failure points obvious.

---
Adapted from Copybook, "Less defensive code: 4 AGENTS.md rules" (https://copybook.page/t/stop-codex-writing-code-too-defensively), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2115198100465697038). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text and its optional ESLint check, condensed the background, added usage notes.
