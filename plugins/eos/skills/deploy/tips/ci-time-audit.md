# CI time audit

Use when PRs wait too long on CI and you want to know where the time goes and which line to change for each fix.

## Prompt

```text
Audit this repo's CI:
1. Use gh to pull the last 150 CI runs and split each job's time into three parts: waiting in the queue for a machine, setup (checkout, installing dependencies, restoring the cache), and actually running the task. List the 5 slowest jobs and how many seconds each part takes.
2. Check these 9 things one by one: queueing on the default runners; slow lint; slow typechecking; tests that aren't sharded, or machines that are too small; every test file reloading the whole app; slow setup (cache misses, clones that aren't blobless, more parallel tasks than cores); jobs that don't run in parallel; every PR running the full test suite; no local checks before push.
3. For each problem, tell me how many seconds it costs now, which line of which file to change, and roughly how much it would save. List the ones that cost more money (new runners, bigger machines) or run fewer tests separately for me to decide.
Give me the report first. Don't change anything.
```

## How to use

- Paste it into chat in the repo. It needs an authenticated `gh` CLI with read access to the repo's Actions runs.
- The user gets the 5 slowest jobs split into queue, setup and run time, and for each problem the seconds it costs, the file and line to change, and the expected saving. Nothing is changed.
- Fixes that cost money (bigger or extra runners) or run fewer tests are listed separately for the user to decide.

## Why it works

Splitting job time into queue, setup and run shows whether the problem is machines, caching or the tests themselves. Per the original post, this split showed half the test jobs weren't using the dependency cache, and nine changes took CI from up to 40 minutes to 2.

---
Adapted from Copybook, "CI time audit: 150 runs, 9 checks" (https://copybook.page/t/audit-where-your-ci-time-goes), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2116636332344889391). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
