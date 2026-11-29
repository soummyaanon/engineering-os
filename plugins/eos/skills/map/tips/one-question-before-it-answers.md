# One question before it answers

Use this when a question is ambiguous enough that a wrong assumption would waste the answer.

## Prompt

```text
Do not answer my question yet.
Before answering:
1. List the assumptions I haven’t stated but you’re about to make.
2. Tell me what key information is missing and how it could change your answer.
3. Name the most common mistake people make with this kind of task.
4. Ask me one question only: the one whose answer is most likely to change your overall approach.
Wait for my reply before continuing.
My question: [paste your question]
```

## How to use

- Put the user's question at the end and send it in chat.
- The user gets the agent's hidden assumptions, the missing information, the usual mistake, and a single question; the agent waits for the reply before answering.

## Why it works

Ten clarifying questions at once tend to get skipped; one question usually gets answered right away. Forcing the assumptions into the open first makes that one question the one that matters.

---
Adapted from Copybook, "One question before it answers" (https://copybook.page/t/make-the-agent-ask-one-question-before-answering), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2088327172725592142). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes.
