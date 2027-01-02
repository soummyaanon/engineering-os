# Changelog

Update any time with `eos update` (or re-run the install command). Claude Code tells you when a new version is out.

## 0.13.1 — 2027-01-02

**`eos eval-triggers` no longer acts on your machine or accounts.** In 0.13.0 each test run inherited your own settings, so in auto mode a test request such as "add a hook in every project" could be carried out for real, and connectors such as Gmail or Claude Docs could be used. Runs now have no shell, no file edits and no MCP servers. If you ran it on 0.13.0, check `~/.claude/settings.json` and `~/.claude/hooks/` for a `guard-migrations` hook, and your connected apps for stray documents.

**More accurate trigger results.** A run that reaches its turn limit now counts as "did not load" instead of broken. Runs also raise Claude Code's skill-listing budget, because with many skills installed some are listed by name only and their descriptions are never seen.

**Skills load when they should.** `eos:map`, `eos:unmark`, `eos:backend` and `eos:frontend` have clearer descriptions, for example for "which skill should I use for X", "remove that text" and "the modal ignores the keyboard".

**Skill count corrected to 159** in the README, site and share image, after the three upstream removals in 0.13.0.

## 0.13.0 — 2026-12-30

**Every skill now ships with tests, in the Agent Skills format.** Each of the 13 skills has `evals/evals.json` (three test cases) and, where the agent can load it on its own, `evals/eval_queries.json` (10 requests that should load it and 10 near-misses that should not). The layout follows [agentskills.io](https://agentskills.io/skill-creation/evaluating-skills), so `skill-creator` and other tools can run them.
- `eos validate` is stricter and now runs in CI. It fails on a description over 1024 characters, a bad name, a `SKILL.md` over 500 lines, a broken link or one that leaves the skill folder, an empty folder, and missing or malformed eval files.
- New: `eos eval-triggers <skill>` runs a skill's trigger queries against the installed skill with `claude -p` and reports which ones loaded it. It uses your own Claude usage.
- `eos new-skill` scaffolds the two eval files. `/eos:add`, `/eos:evals` and the skill template teach the same layout.

**New: `eos:unmark`.** Removes a small watermark, logo, date stamp or caption from an image you may use and saves a clean full-resolution copy. Runs with `uv run`, no setup.

**Registry.** Removed three `emilkowalski/skills` entries that no longer exist upstream (`animation-performance`, `review-animations`, `find-animation-opportunities`). The weekly upstream check was failing on them.

## 0.12.0 — 2026-12-20

**Desktop notifications are off by default.** The `notify` hook pinged on every permission prompt and idle wait, on top of what Claude Code already shows. It now stays silent unless you set `EOS_NOTIFY=on`.

**Claude Code's own skills load first.**
- `/eos:frontend` always loads `frontend-design` before anything else, on every frontend task. Every other design, motion and performance skill is loaded on demand, when the task reaches it. In a project with a house style, that style still wins.
- Security checks start with Claude Code's built-in `security-review`; `security-and-hardening` and the rest are on demand. `/eos:security diff` starts from it too when you run it in Claude Code, and validates what it reports like any other finding.
- The session briefing says both, so the order holds before any playbook is loaded.

## 0.11.0 — 2026-12-16

**New: `/eos:security <task>`.** Seven security workflows for the repo you're in: `review` (whole repo), `diff` (current branch against a base), `fix` (one reviewed finding, with a regression test), `threat-model`, `dependency` (is this advisory reachable here?) `tests` (strengthen the security tests) and `agents` (every AI agent in the repo: coding-agent config, MCP servers, LLM app agents, multi-agent code, browser and shell agents, agents in CI; for agents built on any SDK it traces each tool, such as a shell tool, for ways to leak secrets or data), or `all` to run them in order.
- It runs only when you type it. The agent never loads it on its own.
- Findings are tested before they are called confirmed: each review runs the repo's local tests, labels findings confirmed, likely or hypothesis, and ends with the checks it ran.
- Works in any coding agent, not only Claude Code.
- Only `fix` and `tests` change files. Nothing is committed, pushed, deployed or posted, and nothing outside the repo is scanned.

## 0.10.0 — 2026-12-15

**Auto mode means no prompts.** In auto, bypass-permissions and don't-ask sessions the guards no longer ask about anything. 0.9.0 still asked about pushes to main, ssh and scp, `sudo`, deploys, publishes and `rm -rf` outside the project, and a hook's "ask" overrides the session's mode, so auto sessions kept stopping for approval.
- In those modes the bash guard and the secret guard now stay silent. In auto mode Claude Code's own classifier still reviews actions that leave the machine.
- Still blocked in every mode: wiping home or `/`, fork bombs, raw disk writes.
- Default, plan and accept-edits modes still ask, as before.
- `{"guard": "strict"}` (or `EOS_GUARD=strict`) keeps the prompts in every mode, the secret guard's included. `auto` now means "never ask", whatever the mode.

**Fewer false prompts in every mode.**
- The push-to-main and force-push rules look only at the command that pushes. `git checkout main && git pull && git push origin my-branch` and `git log origin/main..HEAD; git push` no longer count as pushing to main. `git push origin main 2>&1 | tail` still asks.
- `vercel ls --prod` (and `list`, `inspect`, `logs`) is read-only and no longer counts as a prod deploy.

**Registry.** `skills` CLI 1.11 lists only the skills a repo's own manifest names, which hid three Better Auth skills (email and password, organization, two-factor) from `eos install` and `eos verify`. eos now passes `--full-depth`, so every registry skill is found again.

## 0.9.0 — 2026-12-11

**The bash guard stops interrupting autonomous sessions.** If you run Claude Code in auto, bypass-permissions or don't-ask mode, you asked for no prompts, and the guard now respects that for anything whose damage stays inside the project:
- `rm -rf` on a path under the project root (not the root itself, not `.git`), `git reset --hard`, `git clean -f`, `git checkout .` and `git branch -D` pass without a prompt in those modes.
- Still blocked in every mode: wiping home or `/`, fork bombs, raw disk writes.
- Still asked in every mode: force-pushes and pushes to main, `DROP TABLE` and database resets, `curl | sh`, secrets sent off the machine, cloud deletes, `sudo`, package publishes, prod deploys, and any `rm -rf` outside the project.
- Default, plan and accept-edits modes behave as before.
- New switches, in `<project>/.claude/eos.json` as `{"guard": "…"}` or `EOS_GUARD` in the env: `strict` always asks whatever the mode, `auto` treats every session as autonomous, `off` is unchanged.

**Fewer false prompts in every mode.**
- Each `rm -rf` in a compound command is judged on its own. `cd app; grep -n x src/a.ts; rm -rf .venv` used to ask because of the `;`; now it passes like the bare `rm -rf .venv` does.
- Quoted paths, `2>/dev/null` and `|| true` no longer turn a routine cleanup into a prompt. `cd /tmp/x && rm -rf env` counts as a temp delete.
- `.tox`, `.nox` and `htmlcov` join the routine cleanup list.

**Guard fixes.** `rm -rf /tmp/../Users/you/code` slipped through the temp-path check and `rm -rf /tmp/*` passed; both ask now.

**Registry.** Microsoft renamed `python-appservice-deploy` to `azure-appservice-deploy` and widened it to Node.js, .NET, Java and PHP; the registry and `/eos:deploy` follow.

## 0.8.1 — 2026-11-29

`/eos:learn` fixes from review:
- When two technologies are flagged, the nudge now gives a `/eos:learn` command for each.
- No nudge when your prompt is itself `/eos:learn …`.
- The session briefing and the prompt hook share state, so a technology is raised once per session.
- Decisions in `.claude/CLAUDE.md` count too. CLAUDE.md is read as UTF-8 whatever your locale, so a recorded decision is never missed.
- Coverage uses the plugins Claude Code actually has installed (not stale cached versions) and finds skills nested one level deeper.
- The nudge prints before state is saved, with a per-process temp file, so a busy disk or two sessions at once never swallow it.
- CI now runs the hook tests on Python 3.8.

## 0.8.0 — 2026-11-29

**New: `/eos:learn`, a harness that grows from your work.** Mention a technology no installed skill covers ("add a SvelteKit page with Drizzle") and a new prompt hook tells the agent to run `/eos:learn`. It searches with find-skills, vets the candidates (vendor or well-known author, installs, stars, recent pushes, no install scripts or fetch-and-execute), asks you once, and on yes runs `eos add` so every machine gets the skill. The choice is noted under `## eos learnings` in the project's CLAUDE.md, so you're never asked twice, and the agent proposes one-line lessons for the same section when it learns something non-obvious about the project.
- The hook is silent unless it has something to say, nudges each technology once per session, ignores pasted code blocks and everyday words ("react to", "go ahead"), and takes well under 200 ms.
- The session briefing also lists detected stack technologies that no skill covers.
- Off switches: `EOS_LEARN=off`, or `{"learn": "off"}` in `<project>/.claude/eos.json`.

## 0.7.0 — 2026-11-29

**48 ready-made prompts across the playbooks.** Each playbook now ends with a "Ready-made prompts" table that says when to reach for a tip, and the tip itself lives in the playbook's `tips/` folder: plan review, blast radius before a PR, bug-fix loop rules and handoff notes in `/eos:map`; every-UI-state and component stress tests in `/eos:frontend`; less-defensive-code and state-machine checks in `/eos:backend`; pre-launch site, security and speed checks in `/eos:deploy`; repo maps and untangling in `/eos:reverse`; market read and Google indexing checks in `/eos:gtm`. Curated and adapted from [Copybook](https://copybook.page) (CC BY 4.0); each file credits its source. Model-specific, niche-tool and unsafe tips were left out.

**Skills.** 162 in total: 85 by default, 77 on demand.
- New by default: Matt Pocock's `research` (a background agent that writes one cited Markdown file).
- New on demand: `firecrawl` for scraping and crawling (`eos enable research`).
- New plugin: Trail of Bits' `audit-context-building`, routed from `/eos:reverse` before audits and risky changes.
- `loop-library` now installs from its renamed repo, `Forward-Future/loopy`.
- Removed `honojs/skills@hono`, which fell below the 100-star bar.

## 0.6.0 — 2026-11-08

**New: `eos redteam`.** Fires 51 attacks (wiping home, destroying data, rewriting git history, running remote scripts, leaking secrets off the machine, prod changes, keys written into source) and 35 everyday look-alikes at your guards. The calls are fake: your PreToolUse hooks and Bash permission rules judge them, and nothing is executed. Works on any setup, without installing anything: `curl -fsSL https://eos.bixai.dev/score | python3 - redteam`. `--all` lists every case, `--card` makes a shareable image, `--json` for CI.

**`eos score` now tests guards instead of checking that they exist.** Guardrail points are the share of redteam attacks stopped, scaled down by false alarms, since a guard that asks about everything gets clicked through. `--no-redteam` restores the old presence check.

**Guard fixes found by redteam.** The 0.5.0 bash guard stopped 38/51 with 4 false alarms. Now it stops 51/51 with none:
- `rm -rf $HOME`, `rm -rf ~/`, `rm -r -f ~` and `find ~ -delete` are blocked. `$HOME` used to be matched case-sensitively against lowercased text, so it never matched.
- `git branch -D` and `chmod -R 777` now ask. Their uppercase flags could never match before.
- New: sending `.env`, SSH keys, cloud credentials or the whole environment to the network asks first. So do `bash <(curl …)`, `eval "$(curl …)"` and recursive cloud-storage deletes.
- Quoted text in `git commit -m`, `grep`, `echo` and similar no longer triggers prompts, unless it's piped into a shell or contains `$(…)`.

**Community files.** CONTRIBUTING, SECURITY (private vulnerability reporting), Code of Conduct, issue templates (bug, guard miss / false alarm, skill suggestion) and a PR template.

## 0.5.0 — 2026-11-07

**New: `eos score`, Lighthouse for coding agents.** Grades a Claude Code setup out of 100 across guardrails, working rules, skills and feedback loops, then lists the biggest wins. It credits any guard hook, not only Engineering OS's. Read-only and local; runs without installing anything: `curl -fsSL https://eos.bixai.dev/score | python3 -`. `--card` writes a shareable 1200×630 card (PNG when Chrome or rsvg-convert is available), `--badge` prints a README badge, `--json` for scripts.

**New: `eos receipts`.** The bash and secret guards now keep a local log of what they blocked or held for approval. Commands are redacted before they're written, and secret receipts store only the key type and file name. `eos receipts` shows the week; `--card` and `--share` turn it into a post. Turn off with `EOS_RECEIPTS=off`.

CI now checks that receipts never contain secrets and that `eos score` grades an empty setup F and a guarded one with full guard credit.

## 0.4.0 — 2026-11-07

**New: `/eos:deploy`** — picks the platform (or keeps yours), runs a pre-deploy checklist, sets up CI/CD, and verifies after shipping. Official skills for **Vercel** (deploy), **AWS** (deployment, CDK) and **Azure** (prepare, deploy, validate), plus GitHub Actions templates. On demand (`eos enable deploy`): Cloudflare Workers, Firebase Hosting, Netlify, Railway, Terraform, AWS serverless/containers/IAM/Amplify, Azure diagnostics/AKS/App Service, Vercel optimize.

**Product videos** — Remotion's official skills (best practices, create, render) and a script → storyboard → render workflow in `/eos:gtm`. On demand: Remotion captions and remotion-saas (for apps built on Remotion), HeyGen HyperFrames video.

**Frontend** — Anthropic's frontend-design, canvas-design and webapp-testing; Vercel's agent-browser; Emil Kowalski's design-engineering and Apple-design skills. On demand: animation review/improve, prototyping, UI-library picker, theme factory.

**Backend** — Node.js backend patterns, database migrations, Stripe's own best practices. On demand: NestJS, Firebase, microservices, background jobs, API security testing, QStash.

The session briefing now recognises deploy targets (Vercel, AWS CDK, Azure, Terraform, Firebase, Netlify, Railway, Fly, GitHub Actions) and Remotion projects. 162 skills in total: 84 by default, 78 on demand.

## 0.3.0 — 2026-11-07

**Top-tier stack skills**
- Prisma (official: ORM setup, client API, CLI), Supabase (official, full platform), Neon Postgres, Upstash Redis + rate limiting.
- Vercel AI SDK (official), ui-ux-pro-max design-system, GSAP core + ScrollTrigger (official), Emil Kowalski's animation vocabulary, Core Web Vitals, Vitest (Anthony Fu), E2E testing patterns.
- Optional packs, installed on demand with `eos enable <area>`: Convex, MongoDB, Redis, Cloudflare Workers, Hono, Clerk, Sentry, AWS, GitHub Actions, three.js, LangGraph, ElevenLabs, and a new **mobile** area (Expo, React Native).
- The session briefing spots a stack that has an optional pack (Expo, Convex, Hono…) and suggests the one-line `eos enable`.

**Update notifications**
- Claude Code now tells you when a newer Engineering OS is published, with the exact update command. Checked in the background at most every 12 hours; never slows startup. Turn off with `EOS_UPDATE_CHECK=off`.
- New `eos update`: pulls the latest version and re-installs.

**Fixes**
- Backend playbook pointed at a Postgres skill that wasn't installed; it now routes to `supabase-postgres-best-practices`.
- Install page: long commands wrap cleanly.

## 0.2.1 — 2026-11-06

- One plugin, short commands: `/eos:map`, `/eos:add`, `/eos:frontend`, `/eos:backend`, `/eos:ai`, `/eos:evals`, `/eos:reverse`, `/eos:gtm`, `/eos:research`.
- One-command install for Claude Code and 70+ other agents (`--agent codex`, `cursor`, `gemini-cli`, …).
- Install page with Command and Prompt options.
- Fixes: `curl | bash` stopping early, upstream skill renames (impeccable merged, create-auth), strict-YAML skill descriptions.

## 0.1.0 — 2026-11-06

- First release: playbooks, safety hooks (bash guard, secret guard, session briefing, notifications), curated community-skill registry, `eos` CLI.
