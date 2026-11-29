# DESIGN.md from sites you like

Use this when the user's pages keep looking AI-made and they can point to 3-5 sites whose design they like.

## Prompt

```text
These are screenshots of sites I like. Don't touch any code yet:
1. For each one, tell me what it does well: layout, typography, color, spacing, white space.
2. List what they have in common, ask me which parts I want, and wait for my answer before going on.
3. Write a DESIGN.md in the project root based on what I pick, with real values: font sizes, weights, color codes, spacing, corner radius. Mark anything you can't tell from the screenshots as an estimate. Don't make it up. Keep it short, one screen at most.
4. Import DESIGN.md into the root CLAUDE.md with an @ line, not inside backticks. Then add a rule: after every page you finish, run /impeccable polish.
```

## How to use
- Paste it into the chat together with 3 to 5 screenshots of sites the user likes (galleries such as Godly, Refero or One Page Love are good sources).
- Step 4 assumes the `impeccable` skill is installed (it is in the Engineering OS registry; `design-taste-frontend` pairs well while building). If it is not installed, ask the user whether to install it or skip that rule.
- Show the user the text before adding it to their CLAUDE.md or AGENTS.md.
- The user gets a short DESIGN.md with real values in the project root, imported into CLAUDE.md so every later page follows it.

## Why it works
The model can produce strong design once it has seen the kind of design the user likes; without examples it falls back to generic defaults. Writing the chosen traits down as concrete values makes them stick across every later page.

---
Adapted from Copybook, "DESIGN.md from sites you like" (https://copybook.page/t/show-opus-5-5-sites-you-like-before-it-designs), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2106474370860548341). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text and the third-party install commands, condensed the background, added usage notes.
