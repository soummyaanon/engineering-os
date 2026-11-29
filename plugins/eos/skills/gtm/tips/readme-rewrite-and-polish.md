# README rewrite for first-time readers

Use only when the user explicitly asks to rewrite the whole README for people who have never seen the project.

## Prompt

```text
Rewrite README.md for someone who has never seen this project.
First sentence: what it is and who it's for.
Then list what it can do in short bullets.
End with the install steps, and put the requirements in a table.
Move all version history into CHANGELOG.md.
```

## How to use

- Paste it into chat in the repo. Keep useful facts from the old README.
- Drop the last line (moving history into CHANGELOG.md) unless the user asked to reorganize the changelog.
- For a single section, a typo or the install steps alone, don't use this; edit only the requested part.

## Why it works

READMEs edited by agents over time drift into changelogs. Leading with what the project is and who it's for, then capabilities, then install, matches the order a newcomer reads in.

---
Adapted from Copybook, "README rewrite prompt and Impeccable polish" (https://copybook.page/t/readme-rewrite-prompt-and-impeccable-polish), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2116183356496830536). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes; kept only the rewrite prompt and dropped the third-party tool install and its commands.
