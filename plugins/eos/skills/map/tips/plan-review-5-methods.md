# Plan review: 5 methods in one message

Use this when a plan is written but no code exists yet, to pressure-test the plan before building it.

## Prompt

```text
Re-analyze this from first principles and run an adversarial review of the current plan. Core mechanisms must be validated with ablation tests. Follow Occam's razor in the design, and keep the code highly cohesive and loosely coupled.
```

## How to use

- Send it as the very next message after the agent writes its plan, before it touches any code.
- The user gets the plan re-checked from first principles, with counterexamples to its core assumptions, ablation tests for the key mechanisms, and cuts to anything unnecessary.

## Why it works

Each phrase names one well-known method (first principles, adversarial review, ablation, Occam's razor, cohesion/coupling), and models have seen enough papers and code on each that naming it is often enough. For example, an ablation test can show that one index, not three stacked optimizations, made an endpoint fast.

---
Adapted from Copybook, "Plan review: 5 methods in one message" (https://copybook.page/t/five-thinking-shortcuts-to-send-after-the-plan), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2110324749557784946). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
