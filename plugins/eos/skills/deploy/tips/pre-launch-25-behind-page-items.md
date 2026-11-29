# Pre-launch check: 25 behind-the-page items

Use right before launching a site with logins, payments or paid APIs, to check secrets, access control, abuse limits, payments, monitoring and launch-day settings.

## Prompt

```text
Before you ship a vibe-coded site, send out 5 subagents to check these 25 things behind the pages, then fix them all in one pass:

Keys and access
- Keep secret keys like your OpenAI key and Stripe secret key on the server only. Search your frontend files and git history, and replace any that show up
- Check login and permissions on the server for every endpoint, and validate what users submit there too
- Turn on RLS or write proper security rules for your database, so users can only read and write their own data
- Keep the bucket that holds user uploads private, and share files through links that expire
- Set HttpOnly and Secure on your login cookies
- Keep passwords, tokens and API keys out of your logs

Don't let anyone run up your bill
- Set spending caps or alerts on pay-per-use services like AI, SMS and email
- Rate-limit sign-up, login and verification-code endpoints, and cap AI calls per user per day
- Limit upload size and file types
- Add a CAPTCHA to sign-up, and hold free credits until the email is verified

Where the money comes in
- Verify the signature on every payment webhook
- If the same payment webhook arrives twice, record it once
- Only trust amounts your server calculates
- In test mode, run through a refund, a canceled subscription and a failed charge, and make sure the statuses line up
- When a trial ends or a subscription lapses, remove access on time

When something breaks
- Hook up error monitoring so you're the first to know when something fails
- Back up the database daily, and restore a backup into a fresh database once to test it
- Get notified when a scheduled job fails, before users notice stale data
- Add an external uptime monitor that alerts you the moment the site goes down
- Make sure you can ban an account that's hammering your API with one click from your admin panel

Launch day
- Turn off debug mode and delete test accounts and test data
- Switch payments from test to live, and set up the live keys and webhook signing secret again
- Turn on two-factor auth for Stripe, your hosting platform and your database dashboard
- Turn on auto-renew for your domain and your HTTPS certificate
- Run a security check on your dependencies (like npm audit) and upgrade anything with known vulnerabilities

For effort, follow Anthropic's cost guide. The default medium is enough for well-scoped checks like these. The keys and payments groups are expensive to get wrong, so raise those to high. Thariq tested it: turning effort up mostly buys more verification and edge-case testing.

Then:
"Send one subagent per group to check it without editing anything, and note which file or dashboard each issue is in. Run the keys and payments subagents at high effort. When you find a secret, report only where it is and never paste its value. Then fix everything yourself from their lists, so no two agents edit the same file. For things I have to do in a dashboard, like rotating keys, turning on two-factor auth or setting spending caps, give me the steps and I'll do them. For things only I know, like what the caps should be or how many AI calls per day to allow, ask me first and don't make them up. Don't rewrite git history, don't touch the production database, and only test payments in test mode. Show me the list of issues first, don't change anything until I confirm, and when you're done, tell me what you changed and what's left for me to do."
```

## How to use

- Paste the whole block into chat in the site's project, including the quoted line at the end. That line is what makes it safe: report a secret's location, never its value; no git history rewrites; no production database changes; payments in test mode only; an issue list to approve first.
- Dashboard work (rotating keys, switching to live payment keys, 2FA, spending caps, domain renewal) comes back as steps for the user. The agent must not handle live keys itself.
- Limits only the user can set, such as caps and per-user AI quotas, are asked, not invented. The model named in the first line is the author's choice; any capable model works.

## Why it works

Fast-built sites often look done but leak keys, skip server-side auth or accept forged payment webhooks. Read-only checkers per group plus one fixer keeps edits safe, and per the original post the keys and payments groups deserve higher effort because mistakes there are expensive.

---
Adapted from Copybook, "Pre-launch check: 25 behind-the-page items" (https://copybook.page/t/check-25-things-behind-the-scenes-before-shipping), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2109328172273606771). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes; made the prompt model-neutral and removed the post's sharing line.
