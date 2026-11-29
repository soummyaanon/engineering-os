# Delete-first pass on a messy project

Use when a messy app needs a cleanup sweep across code and UI, favoring deletion over new abstraction, with every page checked in a real browser.

## Prompt

```text
Read this entire project and find everything that's broken, inconsistent, inefficient, or no longer needed. Prefer deleting over simplifying, simplifying over optimizing, and optimizing over automating. Run my app, open every page in Chrome yourself and screenshot it. List the 5 biggest hierarchy and density problems first. Fix what you're sure about and list the rest for me to review.
```

## How to use

- Paste it into chat in the project. It needs a way to run the app and drive a browser (for example Playwright or a browser extension) to screenshot every page.
- The user gets screenshots, the 5 biggest hierarchy and density problems first, fixes the agent is sure of, and a list to review.
- Ask for deletions on a branch and a test or build run before calling it done.
- Worth rerunning after a model upgrade, since a stronger model may spot more.

## Why it works

The order "delete, then simplify, then optimize, then automate" pushes the agent to remove before it adds. Looking at real screenshots catches layout problems that reading code alone misses.

---
Adapted from Copybook, "Delete-first prompt for your messiest project" (https://copybook.page/t/run-a-delete-first-pass-when-a-new-model-drops), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2124548469540974596). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
