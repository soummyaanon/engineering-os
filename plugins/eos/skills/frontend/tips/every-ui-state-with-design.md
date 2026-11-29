# Every UI state mocked up before code

Use this when designing a new page or feature, to get static mockups of the default, loading, empty, error and success states before any app code changes.

## Prompt

```text
Create static UI mockups for [page or feature]. First, read [requirements files and relevant pages] in the current project, and follow its existing design system and components. Then browse the reference repository below, choose a suitable DESIGN.md, and read it in full. Use it to inform layout, typography, and visual styling that the project hasn’t already defined.

Use my project’s content and functionality, and make the primary actions and feedback clear. Alongside the default view, use separate artboards for any loading, empty, error, and success states relevant to this feature. Show me the design first. Don’t modify the application code yet.
```

## How to use
- Fill in the page or feature and the requirements files from what the user said, or ask.
- Paste it into a design-capable agent session (for example Claude Code's design mode, if available) and append a link to a design reference repo of DESIGN.md files; the original used https://github.com/VoltAgent/awesome-design-md, but any suitable reference works.
- The user gets mockups of each relevant state on separate artboards to review and refine; implement only after they approve.

## Why it works
Attaching a design reference repo as context gives a noticeably better result than the same prompt without one, per the original post. Asking for every state up front stops the design from covering only the happy path.

---
Adapted from Copybook, "Every UI state mocked up with Claude Design" (https://copybook.page/t/mock-up-every-ui-state-with-claude-design-in-claude-code), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2100341922749374950). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
