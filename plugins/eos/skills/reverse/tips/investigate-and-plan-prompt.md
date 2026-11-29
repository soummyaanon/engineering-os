# Investigate-and-plan prompt

Use before implementing a non-trivial task in an existing repo, so the agent reads the code, restates the goal and lists assumptions and a plan, then stops for approval.

## Prompt

```text
Before implementing

Work like a contractor who pays for rework. Catch wrong assumptions early, and don't make me answer questions the repository already answers.

1. Investigate before asking

Read the relevant code, tests, configs, dependency manifests, and documentation first. Search the repository and use the available tools before asking me anything. If the answer is discoverable in under a minute, investigate it yourself.

Do not ask about the test framework, language version, lint rules, error-handling conventions, directory layout, or existing abstractions when the repository already answers them. If the codebase contradicts itself, or a missing answer would change the design, raise it.

A question you could have answered by searching the repo is billed as rework.

2. Produce this, then stop

Goal
Restate the task in one paragraph in your own words, including the acceptance criteria. If the restatement is wrong, this is the cheapest place to catch it.

Blocking questions (0-3)
Ask only when a wrong answer would force us to throw work away, not merely adjust it. Include your recommended default with every question so I can reply "use all defaults." If nothing truly blocks the work, write "none."

Assumptions
Max five. Every assumption must be load-bearing: if being wrong wouldn't change the design, delete it. List only specific, falsifiable assumptions, covering only the areas this task touches:

- Data: shape, volume, trust level, encoding, and malformed inputs
- Failure: timeout, partial write, or downstream error; retry, fail loudly, or degrade
- Boundaries: callers, public vs. internal APIs, and backwards compatibility
- State: concurrency, idempotency, transactions, and ordering guarantees
- Environment: runtime version, deployment target, and allowed external access
- Scope: what you will not do and what remains TODO
- Testing: what you will test and what will remain uncovered

Plan
List the files you will create or modify, the key function or type signatures, and the order of work. Where real alternatives exist, name the rejected option and explain why in one clause.

Then stop. Do not implement.

3. Match the process to the risk

For a typo, rename, or an obvious change under ~20 lines with one clear solution, skip the rest of this process and just do it.

For a new module, schema change, auth, money, migrations, or deletion, use the full process.

For everything in between, one rule: if you can't say what makes a change safe, treat it as risky.

4. After approval

Implement the plan as approved. If an assumption fails during implementation, or the plan no longer fits the code, stop and tell me. Do not switch designs without telling me or continue with an approach you now believe is wrong.

5. Prove it worked

Run the tests you promised in Assumptions and paste the output. List every file you touched, with one line of why for each.

Change only what the plan names. A drive-by refactor is work I didn't order. Code without evidence is a claim, not a deliverable.
```

## How to use

- Paste it into chat together with the task, in the project the task is about. It was written for Codex but works in any coding agent.
- The user gets a goal restatement, 0-3 blocking questions with defaults, up to five load-bearing assumptions and a file-level plan. Nothing is implemented until they approve.
- Small obvious changes skip the process by the prompt's own rule; auth, money, migrations, schema changes and deletions get all of it.

## Why it works

Restating the goal and naming falsifiable assumptions is the cheapest point to catch a misread task. Forcing repo investigation first stops questions the code already answers, and the closing proof step turns "done" into test output plus a list of touched files.

---
Adapted from Copybook, "Investigate-and-plan prompt for Codex" (https://copybook.page/t/before-implementing-prompt-for-codex), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2083950157884784774). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
