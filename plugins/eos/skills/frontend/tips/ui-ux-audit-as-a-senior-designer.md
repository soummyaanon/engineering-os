# UI/UX audit as a senior designer

Use this when the user wants a full UI/UX review of an app, with correctness issues fixed and larger design changes ranked and proposed.

## Prompt

```text
act as a senior product designer with real authority over this codebase: you can redesign and restructure, not just patch. your own design judgment is the primary tool.

derive a taste baseline before touching anything:
1. infer product intent in 3 lines: who uses this, for what, what character (tool? editorial? playful? premium?)
2. read the existing design docs, tokens and components as hypotheses to test, not law
3. from 1+2, derive what this product should feel like at its best. judge everything against that, not against trends. gradients, glassmorphism, emoji, decorative motion only if the product's character earns them

walk the core user paths in a real browser at desktop, tablet and phone widths. evaluate on two levels:

A. correctness floor, fix unconditionally: overlap, overflow, clipping, horizontal scroll, contrast, 200% text zoom, keyboard nav, visible focus, modal focus trap and return, labels and roles, touch target size, missing loading/empty/error/disabled states, layout shift

B. design ceiling, use taste to find what works but feels cheap: no focal point, elements fighting for the same weight, copy that explains the system instead of helping the user act, border+shadow+background stacked on one element, drifting type scale, broken spacing rhythm, inconsistent radii, lifeless interactions

three levels of authority:
L1 just do: spacing, type, color token fixes, copy trims, micro-interactions, deleting redundancy
L2 do but isolate: section-level restructures, component merges, one revertible commit each with before/after screenshots
L3 propose only: navigation model changes, removing features, changing the design language itself

if the audit shows the documented design system is itself the problem, revise the docs too, citing the specific page that triggered each change.

deliver a report ranked by impact: the taste baseline you derived, what you improved and why, L2 evidence, L3 proposals, and a correctness table (page, viewport, issue, severity, status).
```

## How to use
- Paste it into the chat in the project to be audited; it needs a browser tool to walk the core paths.
- The prompt asks for one commit per L2 change; confirm the user wants commits made (and on a branch) before starting.
- The user gets a ranked report: the taste baseline, what was improved and why, L2 before/after evidence, L3 proposals and a correctness table.

## Why it works
It derives a taste baseline from the product's own intent before judging anything, fixes the correctness floor unconditionally, and scales its authority to the size of the change, so big redesigns are proposed rather than imposed.

---
Adapted from Copybook, "UI/UX audit as a senior designer" (https://copybook.page/t/ui-ux-audit-with-a-senior-designer-prompt), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2074129576272310695). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
