# STATE.md and new-session rules for CLAUDE.md

Use this when long sessions are burning through usage limits and context keeps piling up across a multi-step task.

## Prompt

```markdown
from now on, in this project:
- keep a STATE.md of at most 40 lines per task, with what has already been approved, what's left and the decisions. update it at every milestone.
- when a milestone is approved or the context passes 200 thousand tokens, tell me it's time to switch chats and hand me the summary to paste into the new session.
- every image analysis runs in a subagent, which gives me back only text.
- no forking to continue. a new session starts from zero, reading the STATE.md.
```

## How to use

- Add the rules to the project's CLAUDE.md.
- Show the user the text before adding it to their CLAUDE.md or AGENTS.md.
- The user gets a short STATE.md per task and a prompt to start a fresh session at each approved milestone, resuming from STATE.md instead of a long forked history.

## Why it works

Every turn re-reads the whole session, so long or forked sessions cost more each turn. A capped state file plus fresh sessions keeps context small, and pushing image analysis into a subagent keeps heavy inputs out of the main thread.

---
Adapted from Copybook, "STATE.md and new-session rules for CLAUDE.md" (https://copybook.page/t/keep-a-state-md-and-start-new-sessions-to-cut-usage), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2124246472883601720). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
