# No compatibility code yet: AGENTS.md rules

Use this on projects with no real users yet, when the agent keeps adding backward-compatibility code, migrations and leftover old code.

## Prompt

```markdown
# AGENTS.md
Only for projects with no real users yet.

## Ground rules
- No backward compatibility, no data migrations
- Replace what you change with the simplest code that works, and update every caller in the same change

## Every change, in this order
1. Docs first: update the relevant docs and make sure they don't contradict the code or each other
2. Tests: test behavior, skip the small details, and watch them fail first
3. Smallest implementation: write only enough to pass the tests, nothing extra
4. Clean up: delete the code, files and docs this change made unused. Not sure? Ask me

## Don't
- Keep old code "just in case"
- Delete a database or reset data without asking me

## Before you say done
- Run the tests and read the output yourself
- Tell me what you deleted
- Didn't run a check? Say so

## When I correct you
- Add a line at the top of Lessons: "When X, do Y"
- Same mistake twice means that lesson is unclear. Rewrite it, don't add another
- Over 20 lessons? Merge duplicates, delete outdated ones, then show me

## Lessons
```

## How to use
- Confirm the project really has no users or production data first; these rules are wrong once it does.
- Save it as AGENTS.md in the project root; if there is a CLAUDE.md, import it with an `@AGENTS.md` line.
- Show the user the text before adding it to their CLAUDE.md or AGENTS.md.
- The user gets no compatibility code, and every change runs docs, tests, smallest implementation, then cleanup.

## Why it works
It targets three habits directly: backward-compatible code for a project nobody uses yet, never deleting code and docs that are no longer needed, and piling on tests for trivial changes. The Lessons section turns each correction into a rule that gets rewritten, not duplicated.

---
Adapted from Copybook, "No compatibility code yet: AGENTS.md rules" (https://copybook.page/t/agents-md-for-projects-with-no-users-yet), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2106783910055006342). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
