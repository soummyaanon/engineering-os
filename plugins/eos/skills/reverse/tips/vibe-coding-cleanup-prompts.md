# Vibe-coding cleanup prompts

Use when a fast-built project has piled up dead code, duplicate logic, unneeded dependencies or forgotten scheduled jobs and you want each cleared out with evidence.

## Prompt

### Dead code

```text
/goal Find the code in this repo that nothing uses anymore, and prove it's really unused before you delete it.

→ Functions, classes, components and exports that nothing calls
→ Files and directories that no entry point references
→ Branches that can never run, feature flags hard-coded off, and whole blocks of commented-out code

For each one, show the evidence first: the repo-wide search results, whether it's reachable from an entry point, and whether any test uses it. Anything you're unsure about (dynamic imports, calls by string name, public APIs) goes on a separate list and stays.

Delete on a new branch. Run the tests and the build after each batch, and if anything breaks, restore that batch. Don't push, and don't merge the branch.

At the end, give me:
→ How many files and lines you deleted
→ What you kept, and why
→ The test and build results
```

### Duplicate implementations

```text
/goal Find the places in this repo where the same thing is written several times, and merge each into one.

→ Functions and helpers with different names that do the same job
→ Near-identical components, request wrappers and validation logic
→ Code that was copy-pasted and then tweaked a little in each place

For each group, say which version you're keeping and why, then point every other call site at it. Only merge code that behaves exactly the same. List anything with small differences and show it to me at the end.

Work on a new branch and run the tests after each group. Don't push, and don't merge the branch.

At the end, give me:
→ How many groups you merged, and how many lines that saved
→ The ones with differences that you didn't merge
→ The test results
```

### Dependencies you don't need

```text
/goal Check every dependency this project installs and remove the ones it doesn't need.

→ Installed but never used in the code
→ Used for one or two small features you could write yourself in a few dozen lines
→ Two libraries doing the same job

Delete the unused ones outright. For the ones you can write yourself, write the replacement and add tests first, then remove the dependency. Where two do the same job, keep one and move every call over to it. List any big dependency you're unsure about and let me decide at the end.

Work on a new branch and run the tests and the build after each change. Don't push, and don't merge the branch.

At the end, give me:
→ Which dependencies you removed, and how much smaller the install got
→ What you wrote yourself, and how many lines each
→ What you kept, and why
```

### Scheduled tasks

```text
/goal List every scheduled task I've set up: cron and launchd jobs on this machine, scheduled workflows in CI, and scripts in the project that run on a timer.

For each one, write down:
→ What it does and how often it runs
→ How many times it ran in the last month, and how many times it failed
→ Whether anyone actually uses what it produces
→ Whether it overlaps with another task

Sort them into "keep", "change how often" and "turn off". Don't change any settings. At the end, give me the list and how to turn each one off.
```

## How to use

- Pick one prompt per run and paste it into chat in the project. `/goal` is a Codex command; in other agents drop that word and send the rest.
- The first three work on a new branch, test after each batch and never push or merge. The user reviews the branch and the "kept, and why" list.
- The scheduled-tasks prompt is read-only and reads cron, launchd and CI schedules. Tell the user which locations it will read before it starts.
- Removing or replacing a dependency still needs the user's OK on the final list of big ones the prompt holds back.

## Why it works

Each prompt makes the agent prove something is unused or identical before it deletes or merges it, and park anything uncertain (dynamic imports, public APIs, small behavior differences). Small batches with tests in between make every step easy to roll back.

---
Adapted from Copybook, "Vibe-coding cleanup: 5 Codex /goal prompts" (https://copybook.page/t/five-goal-prompts-to-clean-up-after-vibe-coding), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2118357672106029272). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes; dropped the Codex-specific old-sessions-and-worktrees prompt.
