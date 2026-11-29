# Logging plan and daily fix list

Use this when an app has users but no clear view of what breaks for them, and the user wants a daily, log-driven list of what to fix next.

## Prompt

### Step 1: add proper logging

```text
Help me plan logging for this app so we can fully replay one user's experience: what they did, the key steps inside the app, and what they saw in the end. Give every session an ID, and never log passwords, tokens or personal data. Store the logs where an agent running on a daily schedule can read them. Show me the plan first, and don't write any code until I approve it.
```

### Step 2: run once a day

```text
Read this app's logs from the past 24 hours. Find broken features, places where users got stuck, and steps that are slow or unnecessary. Rank them by how many users each one affects, and quote the log lines behind each one. Turn the worst one into a test that reproduces it. Don't change any code yet.
```

## How to use
- Send Step 1 in the app's project; the user approves the logging plan before any code is written.
- Once logs are flowing, set up Step 2 as a daily scheduled agent run (for example `/schedule` in Claude Code); it needs read access to the logs, so confirm with the user where they live and what access it gets.
- Each morning the user gets a ranked list with log lines as evidence, and a failing test for the worst issue to fix next.

## Why it works
Session-scoped logs let an agent replay what a user actually experienced, and ranking by users affected picks the fix that matters most. Turning the worst one into a test first means the fix is done when that test passes.

---
Adapted from Copybook, "Logging plan and daily fix list" (https://copybook.page/t/daily-fix-list-from-your-apps-logs), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2115228299400196368). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
