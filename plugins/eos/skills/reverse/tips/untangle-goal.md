# Untangle spaghetti code

Use when a codebase is knotted with leaky abstractions, drifted copy-paste and leftover workarounds and you want them mapped, ranked and fixed one at a time.

## Prompt

```text
/goal Untangle the knotted code in this repo: leaky abstractions, copy-paste that has drifted apart, temporary workarounds that never got deleted, and empty wrappers. First, draw a wiring diagram that fits on one screen, as an HTML page: a line from each feature to every file it touches, with the worst knots marked in red and numbered. For each one, give the file, the line and how to untangle it.

Then, on a new branch, untangle them starting with the worst. After each one, run the tests and the build (if there are no tests, at least make sure the build passes), and if anything fails, roll that one back. Don't push, and don't merge. At the end, give me one comparison image: before on the left, after on the right.
```

## How to use

- Paste it into chat in the repo. `/goal` is a Codex command; in other agents drop that word and send the rest.
- The user first gets a one-screen HTML wiring diagram with the worst knots numbered in red, each with file, line and proposed fix. Have them review it before the fixes start.
- Fixes land on a new branch, worst first, with tests and build after each and a rollback on failure; nothing is pushed or merged.

## Why it works

Drawing feature-to-file wiring makes the tangles visible and gives a ranked worklist. Fixing one knot at a time with a test or build gate means a bad untangle is rolled back alone instead of poisoning the whole pass.

---
Adapted from Copybook, "Untangle /goal for spaghetti code" (https://copybook.page/t/untangle-goal-for-spaghetti-code), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2118810656241529199). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
