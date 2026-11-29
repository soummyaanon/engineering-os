# Screenshot-first UI rebuild

Use this when an app's UI has hierarchy and density problems and the user wants it rebuilt on a small, consistent set of design tokens.

## Prompt

```text
Run my app, open every page in Chrome yourself and screenshot it. List the 5 biggest hierarchy and density problems first. Then define a spacing scale, type scale and max 5 color tokens. Rebuild using only those. No gradients. Screenshot at 1440 and 390, fix what looks off
```

## How to use
- Paste it into a session that has a browser tool (for example Claude Code started with `claude --chrome`).
- Show the user the 5 problems and the proposed scales before the rebuild starts, since it touches many files.
- The user gets the 5 biggest hierarchy and density problems, a rebuild on only the new scales, checked at 1440px and 390px.

## Why it works
Having the agent run the app and screenshot every page before it touches code means it critiques what users actually see, and limiting the rebuild to one spacing scale, one type scale and a few color tokens forces consistency.

---
Adapted from Copybook, "Screenshot-first UI rebuild prompt" (https://copybook.page/t/screenshot-every-page-then-rebuild-the-ui), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2121981549713457427). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text and model-specific setup, condensed the background, added usage notes.
