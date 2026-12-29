---
name: {{name}}
description: "{{description}}"
---

# {{name}}

<!--
Skill-writing rules (from anthropics/skill-creator):
- The description above is the ONLY thing Claude sees before deciding to load this skill.
  Say what it does AND the situations/phrases that should trigger it. Be a little pushy.
- Keep this file under ~500 lines. Put long reference material in references/ and say when to read it.
- Explain WHY, not just WHAT. Prefer reasons over ALL-CAPS MUSTs.
- Put deterministic, repeated work in scripts/ and tell Claude to run them.
- Keep links inside this folder, one level deep. A skill must work when it is installed on its own.
- Test it (https://agentskills.io/skill-creation/evaluating-skills):
  - evals/evals.json: 2-3 realistic test cases, each with prompt, expected_output and optional files.
    Add assertions only after you have seen the first outputs.
  - evals/eval_queries.json: about 20 queries with should_trigger true/false, half of each. The best
    false ones are near-misses that share words with the skill but need something else.
  - Ask Claude "use skill-creator to eval this skill": it runs each case with and without the skill,
    grades, and writes results to a <name>-workspace/ folder next to this one (gitignored).
  - `eos eval-triggers <name>` runs the trigger queries against the installed skill.
  - `eos validate` fails until both files hold real cases.
-->

## When this applies

## Workflow

1.
2.
3.

## Output

## Verify before calling it done
