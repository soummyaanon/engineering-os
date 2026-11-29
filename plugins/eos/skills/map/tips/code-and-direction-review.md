# Code and direction review prompts

Use this when code has grown too complicated, or when someone has been busy a long time without a clear sense of direction.

## Prompt

### Code review

```text
Goal: [the problem this project or feature needs to solve]
Review scope: [directory, module, or current changes]

Review this implementation from first principles. Start with the goal and the constraints it must satisfy. Don’t assume the existing design is correct.

Which parts are unnecessarily complex? Which decisions rely on untested assumptions? What can be removed without losing required behavior, and what could be simplified afterward?

List up to 5 changes worth making. For each, include the code location, supporting evidence, what we would lose by changing or removing it, and how to verify the change. If you’re unsure whether anything still depends on it, flag that for confirmation.

First decide whether something needs to stay, then consider simplifying it. Discuss optimization only where there is an actual performance problem. Don’t invent changes just to fill a report.

For now, return the list only. Do not edit files. After I choose the items to proceed with, make only those changes in a separate worktree. Preserve security and compatibility requirements, verify the relevant tests and key user flows, and report anything still unverified. If nothing is worth changing, say so.
```

### Direction review

```text
My current situation: [work, active projects, main goals, and limits on time and resources]

Using this conversation, any past context you can actually access, and the material I provide, help me reassess my direction for the next 3–5 years.

Identify the 3–5 bottlenecks, risks, or opportunities that matter most to my progress, ranked by importance. Review what I’m spending time on: what is worth continuing, what should be paused, and what needs a small experiment first?

Support each judgment with specific evidence and separate facts from inferences. Don’t treat a one-off complaint as a lasting trait or pretend you’ve read conversations you cannot access.

Account for existing responsibilities, practical constraints, and opportunity costs. Explain what to do, what I would have to give up, and what results should make me reconsider.

Give me a first step for the next 30 days, the progress I should look for within 90 days, and criteria for judging whether the direction is working after a year.

Finish by choosing the single change most worth making now.

If you’re missing information that would materially change your advice, ask me only the most important question first. Wait for my answer before continuing.
```

## How to use

- Code review: fill in the goal and scope, run it in the project, and get back at most 5 evidence-backed changes. Nothing is edited until the user picks items.
- Direction review: use it in a conversation that already holds the user's background; fill in the situation first. It returns ranked priorities plus 30-day, 90-day and 1-year checks.

## Why it works

Both start from one question: "If you were starting over today with the same goal, what would you still need to keep?" That shifts the review from polishing what exists to deciding what needs to exist at all.

---
Adapted from Copybook, "Code and direction review prompts" (https://copybook.page/t/recheck-your-code-and-direction-from-first-principles), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2096282210148266004). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
