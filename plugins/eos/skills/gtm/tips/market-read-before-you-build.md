# Market read before you build

Use when someone wants advice on a product idea before building it, so the advice rests on real competitor and customer research instead of opinion.

## Prompt

```text
I want to build ___. No advice yet:
1. Find 25–40 competitors in this category and read each one's pricing page, case studies and docs. In market/index.md, write one line per company: who it sells to, how it charges, what it leads with.
2. Then read 100+ user reviews and forum complaints. Rank the complaints that keep coming up by how often they appear, each with its source, and save them to market/complaints.md.
3. Using only this material, answer: what do the winners in this market know but would never admit to customers? Which assumptions does the whole industry take for granted, and when would each one stop holding?
4. Once I settle on a direction, first make the strongest case for it like a top VC would, then tell me where it will die. Finally, list 3 questions I should take to real customers.
```

## How to use

- Fill the blank with what the user wants to build and paste it into chat with web search available (or run steps 1-2 as research subagents).
- The user gets market/index.md (one line per competitor) and market/complaints.md (ranked complaints with sources), then the industry's hidden assumptions.
- Step 4 waits for the user to pick a direction, then gives the strongest case, where it dies, and 3 questions for real customers. Check that every source link is real.

## Why it works

Forcing "no advice yet" and a written evidence base first makes the later judgment answer to sources instead of general knowledge. Arguing the case and then attacking it surfaces the failure point before any code is written.

---
Adapted from Copybook, "Market read before you build" (https://copybook.page/t/market-read-before-you-build), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2119142844212629752). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
