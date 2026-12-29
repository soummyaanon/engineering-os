# Skill score with yes/no questions

Use this when the user wants to know whether a skill (or prompt) edit actually helped, and to improve it only with changes that raise a measured score.

## Prompt

```text
Run an eval on [skill name], then improve it:
1. Pick 10 real tasks that used it from the session history in ~/.claude/projects, and save the inputs as-is in evals/. If you can't find enough, ask me for more.
2. Write 8 yes/no questions, each checking one thing: 1 if it's done, 0 if it isn't. Show them to me first, and only start after I've edited them.
3. Give each task a fresh subagent with only the skill and that one input. For steps that would post or spend money, write down what they'd do without running them.
4. Use a separate subagent as the judge. It sees only the input and the output, and isn't told which version it's grading. I'll grade all 10 outputs first, and you continue only once the judge agrees with me 90% of the time.
5. Take the question with the lowest pass rate, write two fixes and run each. Keep the higher-scoring one only if that question passes on at least 2 more tasks and no other question drops.
6. Save the new version as a new file. At the end, give me the before-and-after scores and the lines you changed.
```

## How to use
- Fill in `[skill name]` from what the user said, or ask.
- Step 1 reads the user's private session history in `~/.claude/projects`; tell the user which paths will be read and get their OK first. Review the saved inputs in `evals/` for secrets or personal data before committing them.
- For a skill, keep to the standard layout so other tools can read the result: the saved inputs become cases in the skill's `evals/evals.json`, the yes/no questions become each case's `assertions`, and the runs and grades go in `<skill>-workspace/iteration-N/` beside the skill.
- The user grades the 10 outputs themselves before the judge takes over; do not skip that check.
- The user gets before-and-after scores, the improved skill saved as a new file, and the lines that changed.

## Why it works
Binary yes/no questions are easier to grade consistently than scales, and calibrating a blind judge against the user's own grades (90% agreement) makes the automated score trustworthy. Rerunning the same tasks after each change shows whether an edit really helped. The method is credited to Mike Taylor, per the original post.

---
Adapted from Copybook, "Skill score with yes/no questions" (https://copybook.page/t/score-a-skill-with-yes-no-questions-and-improve-it), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2110354944482046278). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes, including where the results go for a skill.
