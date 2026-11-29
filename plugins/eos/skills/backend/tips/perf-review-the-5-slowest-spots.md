# Perf review: the 5 slowest spots

Use this when the user wants code to be faster, to get a profile-backed plan instead of a reflexive cache.

## Prompt

```text
Do a performance review of this project:
1. Run a profile first. Find the 5 slowest spots and how much time each one takes.
2. Check each spot against the cases below and only apply the one that matches:
- It uses a cache: caching is cope for a slow design. Don't add more caches. See if it can be redesigned to be fast on its own. List the existing caches and flag which ones are hiding a slow design.
- A hot loop keeps hitting hash tables: can you replace those hash tables with a flat array? Can we make the pointers an index into the array? Can we pack the most commonly used data into upper bits of the index?
- Lots of objects, but each pass only reads one or two fields: should this be a structure of arrays instead of an array of structures (AoS → SoA)?
- Independent awaits running one after another: run them in parallel.
- Nothing matches: how do we rewrite this to better leverage data-oriented design principles?
3. For each spot, write down how much time it takes now, which case it matched, which file and lines to change, and the expected speedup.
Give me the report first. Don't change anything.
```

## How to use
- Paste it into the chat in the project; it needs a realistic workload to profile, so ask the user for one if none exists.
- The user gets a report on the 5 slowest spots, each with its measured time, matched case, file and lines, and expected speedup; nothing is changed.
- Implement fixes one at a time afterwards and re-profile to confirm each speedup.

## Why it works
"Make it faster" usually gets a cache. Measuring first and naming the exact structural change (flat arrays, struct-of-arrays, parallel awaits) points the agent at the design problem instead; four of the five cases are adapted from a Jarred Sumner post, per the original.

---
Adapted from Copybook, "Perf review: the 5 slowest spots" (https://copybook.page/t/profile-the-5-slowest-spots-instead-of-adding-a-cache), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2117342228767281487). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
