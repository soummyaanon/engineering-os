# Code cleanup prompt: fewer, deeper modules

Use this right after a feature works, when the code that got it working repeats itself and spreads core logic across many places.

## Prompt

```text
Fewer, deeper modules, smaller interfaces. Check data once where it comes in, then just use it. Write one-off logic right where it's used instead of splitting it into a function ahead of time. Skip try/catch wherever you can.
```

## How to use
- Paste it into the chat each time a feature is working and its tests pass.
- Run the tests and typecheck after the cleanup; behavior must not change.
- The user gets duplicates removed, a lower line count and the core logic in one place behind a smaller interface.

## Why it works
"Fewer, deeper modules, smaller interfaces" names a clear target, so the agent consolidates duplicate code into a few modules that hide more behind simpler interfaces instead of adding layers. The original post reports the line count dropping and bugs getting fixed along the way.

---
Adapted from Copybook, "Code cleanup prompt: fewer, deeper modules" (https://copybook.page/t/clean-up-code-into-fewer-deeper-modules), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2119777023845417175). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
