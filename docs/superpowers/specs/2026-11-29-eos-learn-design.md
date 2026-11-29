# eos learn — self-learning stack skills (design)

Approved 2026-11-29.

## Intent

When the user mentions a technology that no installed skill covers (or the project's stack includes one), Engineering OS should make the agent find, vet and — with one yes from the user — add the best community skill for it, and remember the outcome in the project's CLAUDE.md so it never asks twice. The harness grows itself from real work instead of waiting for someone to run `/eos:add`.

## Goals

- A hook (not a hint) notices uncovered technologies in the user's prompts and in the detected stack.
- One playbook, `/eos:learn <tech>`, does search → vet → ask once → `eos add` → record.
- Project memory lives in a capped `## eos learnings` section of the project's CLAUDE.md: skill decisions and short non-obvious lessons.

## Non-goals / anti-goals

- No silent installs. Third-party skill text reaches the agent only after the user says yes (chosen: "find, vet, ask once").
- No nagging: a technology is raised at most once per session, and never again once a decision is recorded.
- No slow prompts: the prompt hook must stay well under 200 ms and print nothing when there is nothing to say.
- No unbounded CLAUDE.md growth: the section stays ≤ 30 lines.

## Approaches considered

1. **Rule only** (a line in CLAUDE.md / the map skill): cheapest, but advice gets skipped. Rejected: the user asked for "force".
2. **Hook + playbook + CLAUDE.md memory** (chosen): a UserPromptSubmit hook and the SessionStart brief detect uncovered tech and tell the agent to run `/eos:learn`; the playbook does the vetted install; decisions persist in the project CLAUDE.md.
3. **Fully automatic install from the hook**: fastest, but runs unreviewed third-party instructions. Rejected by the user.

## Design

- `plugins/eos/hooks/_learn.py`: tech catalog (name, aliases, case-sensitive flag for ambiguous words like React/Express/Swift, optional `covered_by` overrides), `mentioned(prompt)`, `installed_skill_names()` (user, project and plugin skill dirs), `covered(tech, names)` (normalized alias contained in a skill name, or an override present), `recorded(project_root)` (techs already in `## eos learnings`).
- `plugins/eos/hooks/learn_nudge.py` (UserPromptSubmit): mentioned − covered − recorded − already nudged this session → one line of additionalContext telling the agent to run `/eos:learn <tech>` before the task's domain work. Session state in `~/.claude/eos-learn-state.json` (session id → techs). Off switches: `EOS_LEARN=off`, `{"learn":"off"}` in `<project>/.claude/eos.json`.
- `session_brief.py`: same check over the detected stack, one extra line.
- `plugins/eos/skills/learn/SKILL.md` (`/eos:learn`): confirm not already covered → `npx skills find` with 2–3 phrasings → vet against the registry bar + "3 checks before installing a skill" → present the best pick with evidence and ask once (the question says the choice will be noted in CLAUDE.md) → on yes `eos add … --domain <d> --optional` → record the line either way; no candidate → record "no vetted skill" and offer `/eos:add` Path B.
- Lessons: global working rules + map skill tell the agent to propose one line under `## eos learnings` when it learns a non-obvious project fact.
- Docs and counts: 11 playbooks, CHANGELOG 0.8.0.

## Left to the builder

Catalog contents (~120 entries), exact wording of the nudge and playbook, test fixtures.
