# Scaling check: cache, queue, load balancer

Use when someone asks whether their app needs a cache, queue, load balancer, read replicas, CDN or retries yet, and wants the answer from their code.

## Prompt

```text
Check this repo against these six common scaling fixes:
- a cache for slow reads
- a queue for slow background jobs
- a load balancer for heavy traffic
- read replicas for a busy database
- object storage + CDN for files
- retries, timeouts and logs for failures

Start from the code, and only ask me what it can't tell you, like our traffic numbers or which host we're on. For each one, tell me whether we need it today and show the file or query that proves it. If our host already handles one of these, say so and skip it. For the ones we need, give the smallest fix and a rough monthly cost on our current host. Rank them by which part of the app would break first if traffic spiked. For the ones we don't need yet, one line is enough. Don't change any code.
```

## How to use

- Paste it into chat in the project; it changes no code.
- The agent asks only what the code can't tell it (traffic, host). The user gets each of the six fixes marked needed or not, the file or query that proves it, the smallest fix and a rough monthly cost, ranked by what breaks first.
- Treat the cost figures as estimates and check them against the host's current pricing.

## Why it works

It replaces generic scaling advice with evidence from the repo and skips anything the host already provides. Ranking by "what breaks first under a spike" puts effort where it matters.

---
Adapted from Copybook, "Scaling check: cache, queue, load balancer" (https://copybook.page/t/check-whether-your-app-needs-a-cache-queue-or-load-balancer), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2114386505603137620). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
