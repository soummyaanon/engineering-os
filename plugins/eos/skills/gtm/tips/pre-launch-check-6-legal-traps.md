# Pre-launch check: 6 legal traps

Use before launching a product that collects personal data, loads third-party fonts, records sessions, sends marketing email, sells subscriptions or accepts uploads.

## Prompt

### Checklist

```text
Claude Code tip: a vibe-coded app can get you sued with zero sales. Before you ship, send out 6 subagents to check these 6 legal traps, then fix them all in one pass:

No under-13 check at signup
→ Collecting personal info from kids under 13 without parental consent breaks COPPA: up to $53K per violation
→ Add an age check at signup. Under 13 needs verifiable parental consent, and if you can't get it, don't let them sign up

Fonts loaded from Google's servers
→ The moment an EU visitor opens a page, their IP goes to Google without their consent. In 2022, a Munich court ordered a site to pay one visitor €100 under GDPR
→ Download the fonts and host them on your own server

Session replay on by default
→ Recording what visitors type and click can get you sued for wiretapping in California (CIPA): $5,000 in damages per violation
→ Turn it off, or ask for consent first and mask what people type into inputs

Marketing emails missing an unsubscribe link or a mailing address
→ That breaks CAN-SPAM: up to $53K per email
→ Put an unsubscribe link and a valid mailing address in every marketing email

No renewal terms next to the subscribe button
→ In California, if you auto-renew without the user's clear consent, the renewal may count as a free gift to them
→ Next to the button, say how often you charge, how much, and how to cancel, and have users tick a box to agree

User uploads, but no registered DMCA agent
→ If a user uploads infringing content, you may not get safe harbor protection. Registering costs $6 and lasts 3 years, then you renew
→ Register on the US Copyright Office website

Most of these amounts are counted per instance: each child, each recording and each email can count as one, even with zero sales. This follows US and EU rules and isn't legal advice. If you're not sure, ask a lawyer.
```

### Line to add at the end

```text
Send one subagent per item to check it without editing anything, and note which file or which dashboard each issue is in. Then fix everything yourself from their lists, so no two agents edit the same file. For things I have to do myself, like registering a DMCA agent or changing my email service's settings, just give me the steps. For things only I know, like my mailing address or prices, ask me first and don't make them up. Show me the list of issues first, flag anything you're not sure applies to me, don't change anything until I confirm, and when you're done, tell me what you changed.
```

## How to use

- Send the checklist with the closing line in the project. First establish where the product operates and which of the six features it has; skip traps that don't apply.
- For each trap, cite the file or service checked and mark missing evidence. Report findings before changing anything.
- Check current official sources before quoting a penalty or suggesting a change: not every general-audience service needs an age check, and DMCA agent registration is one condition for safe harbor, not a guarantee. See the FTC's COPPA FAQ (https://www.ftc.gov/business-guidance/resources/complying-coppa-frequently-asked-questions) and the Copyright Office's section 512 guide (https://www.copyright.gov/512/).
- This is not legal advice; say so and suggest a lawyer when unsure.

## Why it works

Each trap is a cheap code or settings fix that is easy to miss when building fast. Per the original post, penalties are counted per instance (per child, recording or email), so exposure can exist with zero sales.

---
Adapted from Copybook, "Pre-launch check: 6 legal traps" (https://copybook.page/t/check-6-legal-traps-with-6-subagents-before-shipping), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2107901270719603185). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes; made the prompt model-neutral and removed the post's sharing line.
