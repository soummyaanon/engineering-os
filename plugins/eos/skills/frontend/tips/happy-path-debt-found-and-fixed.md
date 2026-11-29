# Happy-path debt, found and fixed

Use this when an app's screens only work when data loads fast, nothing fails, lists are full, text is short and the screen is wide.

## Prompt

```text
Find all the happy-path debt in my app: every screen that only works when data loads fast, nothing fails, lists aren't empty, text is short, and the screen is wide. Fix missing states and layout breaks, one component at a time, without changing my design and without breaking anything. Summarize by file: what happened before vs. how it works now.
```

## How to use
- Paste it into the chat in the app's project.
- Verify each fix in a browser at mobile and desktop widths and run the existing tests before calling it done.
- The user gets missing states and layout breaks fixed one component at a time, plus a before/now summary by file.

## Why it works
Agents build for the demo, where everything goes right; real use doesn't. Naming each happy-path assumption (fast data, no failures, non-empty lists, short text, wide screen) gives the agent a concrete checklist instead of a vague "polish it".

---
Adapted from Copybook, "Happy-path debt, found and fixed" (https://copybook.page/t/fix-happy-path-debt-across-your-app), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2120864199324889469). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
