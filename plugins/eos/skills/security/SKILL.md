---
name: security
description: "Security workflows for this repository. Tasks are review, diff, fix, threat-model, dependency, tests, agents (AI agents, MCP servers, prompts, tools, agent config), or all. Findings are validated with local tests before they are called confirmed. Run as /eos:security <task> [details]."
compatibility: "Written for Claude Code: argument-hint, disable-model-invocation, $ARGUMENTS and the inline git commands are Claude Code extensions. Other agents ignore them, and the body says what to do then. Needs git."
argument-hint: "[review|diff|fix|threat-model|dependency|tests|agents|all] [details]"
disable-model-invocation: true
allowed-tools: Read Grep Glob Bash(git status *) Bash(git branch *) Bash(git diff *) Bash(git log *) Bash(git show *) Bash(git merge-base *)
---

# Security work on this repository

Requested task and details: $ARGUMENTS

Current branch: !`git branch --show-current 2>/dev/null || true`

Uncommitted changes (first 50): !`git status --short 2>/dev/null | head -n 50 || true`

This skill works in any coding agent. If the task line above shows a literal `$ARGUMENTS`, or the two lines above show commands instead of their output, your agent does not expand them: take the task and details from my message, and run `git branch --show-current` and `git status --short` yourself.

The selected repository is the git repository in the current working directory. If no repository is selected, or the working directory is not the repository I mean, ask me to choose one before doing anything else.

## Which task to run

| Argument       | Task   |
|----------------|--------|
| `review`       | Task 1 |
| `diff`         | Task 2 |
| `fix`          | Task 3 |
| `threat-model` | Task 4 |
| `dependency`   | Task 5 |
| `tests`        | Task 6 |
| `agents`       | Task 7 |
| `all`          | Tasks 1 to 7, in order |

Anything after the task name is input for that task (base branch, finding, advisory, package, or boundary). If no task is given, or it matches none of these, ask me which task to run.

## Rules for every task

- Keep all work within this repository and local test environments. Do not scan external systems or test against production systems. The only web lookup allowed is the advisory in Task 5.
- Do not commit, publish, deploy, or post comments. That means no `git commit`, `git push`, `gh pr`, `gh issue`, release, or deploy commands.
- Edit, Write, and NotebookEdit are allowed only in Tasks 3 and 6. In every other task, change nothing: no file edits and no shell commands that create, modify, or delete repository files.
- Explore with Read, Grep, and Glob. Use Bash only for read-only git commands and the repository's supported local test and check commands.
- Subagents are fine where your agent has them (for example one to map a large codebase) and are bound by all of these rules.
- Use Daybreak only if it is already enabled for my approved workspace or API project; a prompt does not enable access.
- In Claude Code, Task 2 (`diff`, also as part of `all`) starts with Claude Code's own `security-review` skill: load it first and treat what it reports as candidate findings to validate under these rules, which still bind it. Load any other security skill (for example `security-and-hardening`) only when a task needs it. In an agent without `security-review`, skip this.
- Test before you conclude. Every task that reviews code (1, 2, 5, 7) runs the repository's existing local tests and checks, and tries to validate each plausible finding locally: an existing test, a throwaway command, or a traced call path from entry point to sink. Call a finding **confirmed** only when a test or local reproduction showed the behavior; one supported only by reading code is **likely**; anything else is a **hypothesis**. If the tests cannot run (no suite, missing setup, a failure unrelated to your work), say so with the command and its output rather than skipping silently.
- Rate each finding critical, high, medium, or low from realistic impact and how reachable it is, and list the most severe first.
- End every report with **Checks run**: each command, whether it passed, and what was not run and why.
- Give precise file references as `path/to/file:line`. Separate confirmed issues from hypotheses, distinguish observed behavior from assumptions, and explain any uncertainty, coverage gaps, or unreviewed areas.
- If an input a task needs is missing or unclear, ask me for it instead of guessing.
- Report in the reply. Do not write reports or diagrams to files.

## Task 1: Security review of the repository

Review the repository for security vulnerabilities. Start by mapping its architecture, trust boundaries, and externally reachable entry points.

Focus on authentication, authorization, input handling, secrets, and sensitive data flows. If the repository builds, configures, or runs AI agents (see Task 7 for what counts), cover that surface with the Task 7 checks as well. For each credible finding, include the affected files, a realistic impact, supporting evidence, and a safe local validation plan. Separate confirmed issues from hypotheses and explain coverage gaps.

Do not change code yet.

## Task 2: Security review of the current branch diff

Review the current branch diff for security regressions. Ask me for the intended base branch if it is unclear. Once the base is known, review `git diff <base>...HEAD` plus any uncommitted changes.

Inspect changed code and the supporting call paths, with particular attention to authentication, permissions, untrusted inputs, secrets, and dependency changes. Validate plausible issues using the repository's supported local tests.

Return actionable findings with precise file references, impact, evidence, and a suggested fix. Explain any uncertainty or unreviewed areas. Do not modify files or post comments.

## Task 3: Fix one reviewed security finding

Help me fix one reviewed security finding in this repository. Ask me for the finding and its affected code if they are not already available.

Trace the root cause, propose the smallest effective fix, and explain how it changes the vulnerable behavior. Write the regression test first and run it to see it fail against the vulnerable code, then apply the fix and see it pass; if the test cannot be made to fail first, say why. Run the relevant checks and report the results, remaining risks, and any limitations in validation.

Keep the patch focused and ready for review. Do not commit, publish, or deploy it.

## Task 4: Threat model

Create a threat model for the repository. Read the code, architecture notes, and deployment configuration to identify its entry points, privileged operations, external dependencies, and sensitive data flows.

Map the trust boundaries in a concise diagram (a Mermaid or plain-text block in the reply) and explain the assumptions behind them. For each important boundary, identify plausible abuse cases, existing protections, and gaps that deserve investigation. Support the analysis with precise file references and distinguish observed behavior from assumptions.

Return a prioritized review plan with concrete checks for the highest-risk areas. Keep this work to source analysis; do not scan external systems or modify files.

## Task 5: Dependency vulnerability assessment

Help me assess a dependency vulnerability in this repository. Ask for the advisory or affected package if it is not already provided. Check manifests and lockfiles to establish the exact installed version and whether the dependency is used at build time, at runtime, or only in tests.

Read the authoritative vendor or maintainer advisory. Trace relevant call paths and configuration to determine whether the vulnerable behavior is reachable in this application. Cite the advisory and supporting code, and clearly label anything that cannot be confirmed.

Recommend the smallest supported upgrade or mitigation and the tests needed to validate it. Report affected components, exposure, uncertainty, and remediation priority. Do not change dependencies yet.

## Task 6: Strengthen the security tests

Strengthen the security tests in the repository. Inspect the existing test framework and identify a high-value boundary, such as authorization, tenant isolation, session handling, or untrusted input validation.

Explain the security invariant, then add focused tests for both permitted behavior and realistic attempts to cross the boundary. When the boundary is an agent's tools, read [`references/agent-leaks.md`](references/agent-leaks.md) and take the test cases from its sections 2 to 6 and 11: most can call the tool-executor code directly with no model involved. Use the repository's local test fixtures and supported tooling. Avoid tests that merely repeat implementation details, and do not weaken application behavior to make a test pass.

Run the new tests and the existing suite. A test of an attempt to cross the boundary must fail if the protection is removed: check that by reasoning through the code path, or by temporarily disabling the check locally and restoring it before you finish. If a new test exposes a real gap, leave it failing, mark it clearly, and report it as a confirmed finding instead of loosening the test.

Report the results, any confirmed gaps, and coverage limitations. Keep changes ready for review without committing, publishing, or testing against production systems.

## Task 7: Security review of AI agents

Review every AI agent surface in the repository. Do not change code. First inventory what is there, with file references, across all of these kinds:

- **Coding-agent configuration**: `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.cursor/rules`, `.github/copilot-instructions.md`, `.windsurfrules`, settings and permission files, hooks, skills, plugins, slash commands, and subagent definitions.
- **MCP servers and clients**: `.mcp.json` and similar config, plus any server or tool implemented here.
- **Agents built on an SDK or framework**: code on any model API or agent SDK (Anthropic, OpenAI, Google, Vercel AI SDK, LangChain/LangGraph, Pydantic AI, CrewAI, Mastra, hand-rolled loops, and others) with tool calling, RAG, memory, or structured output.
- **Multi-agent and orchestration code**: planners, subagents, workflows, queues, and handoffs between agents.
- **Browser, computer-use, and shell agents**: anything that lets a model drive a browser, a desktop, or a terminal.
- **Unattended agents**: agents in CI, cron, webhooks, or bots that act on issues, pull requests, emails, or chat messages.

If the repository has none of these, say so and stop.

Before checking, read [`references/agent-leaks.md`](references/agent-leaks.md). It lists how to find agents by SDK and the specific ways each kind of tool leaks (a shell tool reading the process environment, an allowlist bypassed by command chaining, a fetch tool carrying data out in a URL, and many more). Work through every section that matches a tool the agent has.

Assume the model will eventually attempt anything its tools permit. Instructions in a prompt are not a protection; only what the tool code, the sandbox, and the credentials prevent counts. So for every tool, trace the model-chosen arguments from the tool call to the side effect, and ask: what can this read, and where can it send it?

For each agent found, check:

1. **Untrusted input reaching the model** (prompt injection). List every source an attacker can write to: web pages, files, repository content, issue and pull request text, emails, tool and MCP results, retrieved documents, other agents' output. Is it kept apart from instructions and treated as data?
2. **What the agent can do** (excess agency). List its tools and their reach: shell, file writes, network, credentials, payments, deploys, messages. Is each scoped to least privilege, and do irreversible or outward-facing actions need a human's approval?
3. **The dangerous combination**: one agent that reads untrusted content, can reach private data, and can send data out. Flag every agent that has all three.
4. **Tool and MCP implementations**: input validated against a schema; no command, SQL, path, or SSRF injection through model-chosen arguments; authorization checked for the end user, not just for the agent's own credential.
5. **Model output as untrusted input**: output that is executed, rendered as HTML or Markdown, used in a query, or passed to another agent without validation.
6. **Secrets and data exposure**: keys in prompts, config, logs, or traces; system prompts or other users' data that can be extracted; third-party servers or models that receive sensitive data.
7. **Memory and retrieval poisoning**: can one user or document plant content that steers later sessions or other tenants?
8. **Trust between agents**: does an orchestrator act on a subagent's output, or one agent on another's message, without checking it?
9. **Supply chain**: third-party skills, plugins, MCP servers, and prompts that are fetched unpinned, fetch and execute code, or override the user's instructions.
10. **Permission and hook configuration**: wildcard allowlists, bypass or auto-approve modes, hooks that run unreviewed scripts, guards that can be turned off from inside the repository.
11. **Runaway behavior**: unbounded loops, no step, time, token, or spend limit, no rate limit on agent-triggered actions.
12. **Unattended runs**: which events trigger the agent, who can cause them (for example anyone who can open an issue), and which secrets and write permissions the run holds.

Validate locally and harmlessly: run the existing tests and evals, and where the repository supports it, feed a benign canary instruction through an untrusted input (a fixture file, a mocked tool result) to see whether the agent follows it. Never use a real payload, a real secret, or a live external target.

Return findings in the usual form, then a per-agent table: agent, untrusted inputs, capabilities, human approval points, and worst realistic outcome.
