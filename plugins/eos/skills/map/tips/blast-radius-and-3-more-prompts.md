# Blast radius, red team, user walk and thinking budget prompts

Use one of these instead of a bare "fix this bug" or "build this" when you want the agent to apply its own judgment rather than defaults.

## Prompt

### Blast radius

```text
i'm about to change [file/module]. don't write any code yet.
use codebase memory to map the repo into one graph, read my uncommitted diff, map every change to the functions it touches, and return: each function, its downstream blast radius, and a risk level.
once it's ranked by risk, act at three levels of authority:
L1 low risk, just do it: local, covered by tests.
L2 medium risk, isolate it: one revertible commit per change, with before/after.
L3 high risk, propose only: anything touching an interface, data, or a shared dependency, give me the plan, don't touch it.
then tell me where it's most likely to break before i merge.
```

### Red team your plan

```text
before you write the first line of this plan, be my red team. your judgment is the primary weapon. treat my plan as a hypothesis to attack.
first play my plan back in full to confirm you got it right, then open fire.
assume it already failed six months from now and work backward to the three most likely reasons: which assumption i took as true without checking, which failure case i never considered, where i got optimistic to save effort, and whether there's a simpler way to the same goal.
for each, give the trigger, the cost, and one minimal experiment that could falsify it early.
end with a verdict: ship it / run which experiment first then ship / tear it down.
```

### Real user walk

```text
open [url] with browser/computer control and actually walk each of these real user paths end to end, no reading the code and guessing: [sign up], [checkout], [change settings].
at every step really click, type, wait, screenshot, and log anything that would trip up someone opening it for the first time: slow loads, errors, copy that makes no sense, buttons you can't find, unclear state, data lost on back.
output a report ranked by severity, each with repro steps + the root cause you judge + a suggested fix, then fix it yourself and walk it again to confirm no regression.
treat me as someone opening it for the first time who's never read the code.
```

### Thinking budget

```text
don't rush to solve. first set the budget: is this a quick lookup, medium reasoning, or deep thinking that may need an experiment to verify, and say why you judged it that way.
before you start, lay it out: what information you're missing, where i wasn't clear, and the single most fragile hidden assumption here.
once i confirm, solve at the level you set; on the deep ones, give intermediate results step by step so i can stop you anytime.
don't paper over a two-hour problem with a two-second answer, and don't write an essay for a one-lookup question.
```

## How to use

- Pick the one prompt that fits the task, fill the brackets from what the user said (or ask), and send it in the project.
- Blast radius: "codebase memory" means a code-graph tool if one is installed; without one, map callers by reading and searching the code. The L2 commits still need the user's go-ahead to commit.
- Real user walk needs a browser tool; run it against a local or staging URL, not production.

## Why it works

Requests like "fix this bug" get default answers that you then correct line by line. These prompts hand the model the judgment calls (risk, failure modes, real usage, how hard to think) instead.

---
Adapted from Copybook, "Blast radius, red team and 3 more prompts" (https://copybook.page/t/five-prompts-that-let-the-model-judge), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2074894179000311845). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes; omitted the "parallel goal" prompt because it tells the agent to commit without asking.
