# Clickable repo map with words vs names

Use when the words the team uses for parts of a repo may not match the names in the code, and you want a clickable map that flags each mismatch before someone edits the wrong module.

## Prompt

```text
Analyze the current codebase. Do not modify product code. Only create or update files under docs/codemap/.

Ignore vendor, build, dist, cache, and other generated directories.

If docs/codemap/ already exists, first compare the existing codemap.lock with the current repo and list the modules that changed. Then regenerate these three files together:

1. docs/codemap/codemap.html

Build a fully self-contained interactive code map that opens directly in a browser. Include:

- major modules, services, databases, queues, and external dependencies
- no more than 20 primary nodes; group low-level files under their parent module
- calls and data flows between modules
- the 3-5 most important end-to-end flows
- a clear dark theme by default
- system boundaries and the most important data flows visible on the first screen
- color-coded module types with a simple legend
- automatic layout that minimizes crossing edges
- clicking any module highlights its upstream callers, downstream dependencies, related tests, and the flows it belongs to, and shows the words we use for it
- selecting a flow highlights its complete path
- search, filtering, zoom, and drag controls
- next to every module, the words we use for it; mark in red any word that doesn't match the module's name in the code
- a "Words vs names" panel: our words on the left, the code's names and paths on the right, the ones most likely to cause a wrong edit first

At the top, show the repo name, generation time, and the commit it was generated from.

2. docs/codemap/codemap.json

Use this structure:

{
  "generated_at": "",
  "generated_from_commit": "",
  "scope": [],
  "nodes": [],
  "edges": [],
  "flows": [],
  "mismatches": []
}

Each node must include:

- id
- path
- role
- entrypoints
- tests
- constraints
- evidence
- aliases: what people call this module, each with its source (README, docs, UI text, routes, issue and commit titles)

Each edge must include:

- from
- to
- type
- evidence

type may only be:

- imports
- calls
- reads
- writes
- publishes
- subscribes

Each flow must include:

- trigger
- steps
- outcome

Every step must reference an existing node id.

Each mismatch must include:

- word: what we call it
- code_name
- path
- change: which side to change, the code's name or our word

Only list mismatches. Change neither the code nor the docs.

Attach the matching source path and symbol to every node and edge. Mark any relationship without source evidence as unknown. Do not guess.

3. docs/codemap/codemap.lock

Use parseable JSON to record:

- the current commit
- whether the working tree has uncommitted changes
- generation time
- scanned scope
- excluded directories
- the fingerprint algorithm
- a deterministic fingerprint for each top-level module, calculated from its tracked file paths and current file contents

If no existing codemap.lock is found, treat every module as new and generate the full map.

When finished, verify that:

- codemap.json parses successfully
- every node path exists and every evidence symbol can be found in the source
- every edge and flow step references an existing node
- codemap.html and codemap.json use the same nodes, edges, and flows
- codemap.lock matches the current commit, working tree state, and module fingerprints
- every relationship without source evidence is marked unknown
- every alias can be found in its source; mark any alias you can't find as unknown. Do not make them up

These three files must always be generated together from the current repo. Never edit only one of them manually.

Finally, show:

- files created or modified
- stale modules
- remaining unknowns
- the mismatches, most confusing first
- validation results
- the complete diff
```

## How to use

- Run it as-is in the project (or as a subagent brief). It only writes to docs/codemap/ and must not touch product code.
- The user gets codemap.html (open it in a browser), codemap.json and codemap.lock, plus a "Words vs names" list with the most confusing mismatches first.
- Treat the mismatch list as a report. Renaming code or docs is a separate change the user decides on.
- If the user only wants the map without the alias layer, use clickable-repo-map instead.

## Why it works

Wrong edits often start with a word that means one thing to people and points at a different module in code. Requiring source evidence for every alias, node and edge, and marking anything unproven as unknown, stops the map from inventing structure.

---
Adapted from Copybook, "Clickable repo map with words vs names" (https://copybook.page/t/clickable-repo-map-with-words-vs-names), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2118418074508710296). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
