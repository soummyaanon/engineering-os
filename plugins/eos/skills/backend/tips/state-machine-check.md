# State machine check: wrong transitions in red

Use this when a feature with many states (forms, checkout, auth, sync) has bugs that hide between states, from the UI to the server.

## Prompt

### Map the states (read-only)

```text
Treat the repo as read-only. Pick the feature with the most states and draw every state and transition it has, from the UI to the server, as a single HTML page that fits on one screen. Mark the transitions that shouldn't happen in red and number them. Underneath, list the file, the line and why each one is wrong. For any you can reproduce, write a small script and run it.
```

### /goal prompt: fix the red transitions

```text
/goal Fix every red transition on the state chart: each one has a test that failed before the fix and passes after it, the full test suite passes, and the redrawn chart has no red left, or every red one still there says why it needs my call.

→ Group the red ones first. Anything that touches the same file goes in one group. Send one subagent per group, each in its own worktree, all working in parallel
→ Each subagent first writes a test that reproduces the problem, then changes the code, and hands back the diff, the test command and its output
→ Check each group yourself. It doesn't count as fixed until you've seen the test output. Once everything is merged, run the full test suite again yourself

Don't push, don't release, and don't touch a single line of code unrelated to the red ones. If a group gets stuck, note it and move on to the next.

At the end, give me:
→ What got fixed, one line each on what changed
→ What didn't, where it's stuck and what you need from me
→ The redrawn chart, side by side with the original
```

## How to use
- Send the first prompt in the repo; it is read-only. Name the feature if the user already knows which one.
- Show the user the chart and the numbered list, then run the `/goal` prompt only after they agree with the red transitions.
- The user gets an HTML state chart with wrong transitions numbered, then fixes with failing-first tests and a redrawn chart.

## Why it works
Drawing the implicit state machine makes impossible or missing transitions visible in one place; the original post found 47 states and 12 bugs in one ordinary email signup form. Requiring a failing test per fix keeps parallel subagents honest.

---
Adapted from Copybook, "State machine check: wrong transitions in red" (https://copybook.page/t/state-machine-check-for-wrong-transitions), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2118780460545532415). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
