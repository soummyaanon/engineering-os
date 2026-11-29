# Outdated CLAUDE.md and AGENTS.md review

Use this when a project's CLAUDE.md or AGENTS.md may no longer match the code and agents keep following the stale instructions.

## Prompt

### Review prompt

```text
Read this paper and review my project's CLAUDE.md and AGENTS.md against the existing code. Identify instructions the code no longer follows.

For each issue, quote the original instruction, explain its potential impact, and suggest the smallest change needed. List any proposals involving safety, permission boundaries, or reduced verification separately for me to decide. Show me the recommendations first. Don't modify anything yet.
```

### Global CLAUDE.md rule

```text
When a repository's documentation and its existing code disagree, follow the conventions used in the existing code, and in your final reply point out each inconsistency you found between the documentation and the code.
```

## How to use

- Send the review prompt in the project with the paper's link (https://arxiv.org/abs/2610.30571, as given in the original post). The user gets each outdated instruction quoted with its impact and the smallest fix, before any edit.
- Add the one-sentence rule to the user's global CLAUDE.md (or the global AGENTS.md for other agents).
- Show the user the text before adding it to their CLAUDE.md or AGENTS.md.

## Why it works

Per the original post, the paper found agents followed a stale CLAUDE.md over the code in 79 of 80 runs, 73.8% of AI config files in 441 company repos were committed once and never touched again, and the one-sentence rule raised code-following from 4.2% to 91.4%.

---
Adapted from Copybook, "Outdated CLAUDE.md and AGENTS.md review" (https://copybook.page/t/review-outdated-claude-md-rules-against-your-code), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2124880659889938848). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
