# Agents built on an SDK: how they leak, and what to check

Read this for Task 7, and for Task 6 when the boundary under test is an agent's tools. It is a checklist of ways an agent built on any SDK ends up leaking data or acting outside its intended reach. Work through every section that matches a tool the agent has. Report what you checked and found nothing in, as well as what you found.

The working assumption: **the model will eventually be talked into trying anything its tools permit.** Prompt wording ("never reveal secrets", "only run safe commands") is not a control. Only what the tool code, the sandbox, and the credentials physically prevent counts as a protection.

## 1. Find the agents

Search manifests and imports; do not rely on directory names.

| Stack | Look for |
|---|---|
| Anthropic | `anthropic`, `@anthropic-ai/sdk`, `claude_agent_sdk`, `@anthropic-ai/claude-agent-sdk`, `tools=[`, `tool_use`, `bash_`, `computer_`, `text_editor_`, `code_execution` |
| OpenAI | `openai`, `agents` (Agents SDK), `function_call`, `tools=[`, `code_interpreter`, `shell`, `computer_use` |
| Google | `google.genai`, `google.adk`, `vertexai`, `function_declarations` |
| Vercel AI SDK | `ai`, `@ai-sdk/*`, `generateText`, `streamText`, `tool(`, `ToolLoopAgent`, `stopWhen` |
| Frameworks | `langchain`, `langgraph`, `llama_index`, `pydantic_ai`, `crewai`, `autogen`, `mastra`, `semantic_kernel`, `smolagents`, `agno`, `dspy`, `haystack` |
| Cloud | Bedrock Agents / AgentCore, Azure AI Foundry agents, Vertex Agent Engine config |
| MCP | `mcp`, `@modelcontextprotocol/sdk`, `FastMCP`, `.mcp.json`, `mcpServers` |
| Coding agents run headless | `claude -p`, `codex exec`, `gemini -p`, and flags that skip approval |
| Hand-rolled | a loop that calls a chat endpoint, parses a tool call, and dispatches it; `subprocess`, `exec`, `eval`, `child_process` near model output |

For each agent, write down: every tool (name, file, what it executes), where it runs (process, container, sandbox, CI runner), which credentials that environment holds, and every source of text that reaches the model.

## 2. Shell and code-execution tools

This is the highest-risk tool. Trace the model-chosen string from the tool call to the `exec`.

**What the command can read**
- Does the child process inherit the parent's full environment? API keys, database URLs, and cloud credentials in env are readable with `env`, `printenv`, or `/proc/self/environ`. Look for an explicit, minimal `env=` on the spawn.
- Files outside the workspace: `~/.ssh`, `~/.aws`, `~/.config/gcloud`, `~/.netrc`, `~/.npmrc`, `~/.docker/config.json`, `.env*`, shell history, other tenants' directories, the agent's own source and system prompt.
- Cloud instance metadata (`169.254.169.254`, `metadata.google.internal`) reachable from the sandbox, which yields the machine's role credentials.
- Mounted Docker socket, host paths, or Kubernetes service-account tokens.

**How data can leave**
- Open network egress: `curl`, `wget`, `nc`, `ssh`, `scp`, `git push` to a new remote, package publish, any language's HTTP client.
- DNS lookups carrying data when HTTP is blocked but DNS is not.
- Package installs (`pip`, `npm`, `cargo`) that run install scripts and reach the network.
- Writing into a web-served or shared directory, an artifact upload, a log that ships elsewhere, or a commit message.
- The tool result itself: output returned to the model, then repeated to the user or to another tool.

**Allowlists and denylists that do not hold**
- Checked by string prefix or regex on the raw command, so chaining gets past it: `;`, `&&`, `||`, `|`, newlines, `$( )`, backticks, `<( )`, redirects.
- Only the first word is checked, and an allowed binary can run others: `find -exec`, `xargs`, `env`, `git -c` and git hooks or aliases, `awk`/`sed` executing commands, `tar` checkpoint actions, `npm run`/`make` targets, `python -c`, `node -e`, editors and pagers with shell escapes.
- Argument injection: a model-chosen value that starts with `-` and becomes an option; values interpolated into a shell string instead of passed as an argv list; `shell=True`.
- Write-then-run: the agent may write a script with the file tool and execute it with an allowed interpreter, so the check never sees the real commands.
- Denylists of "dangerous" words, defeated by quoting, variables, encoding (`base64 -d | sh`), or path variants.
- Check and execution disagree: the command is validated, then modified, expanded, or re-parsed before it runs.

**Containment**
- Runs as root, or in the same container as the application and its secrets.
- No CPU, memory, time, process, or output-size limit; background processes that outlive the tool call.
- Shared working directory or `/tmp` between users or sessions.
- The working directory can be escaped with `cd`, absolute paths, or symlinks.

## 3. File tools

- Path traversal (`..`), absolute paths, and symlinks that resolve outside the allowed root. The check must be on the resolved real path, after symlink resolution, at the time of use.
- Read access to secrets inside the root: `.env`, `.git/config` with tokens, key files, databases.
- Write access to things that execute later: CI workflows, git hooks, `package.json` scripts, shell profiles, the agent's own config, instructions, skills, or memory files.
- Globs or archive extraction that escape the root.

## 4. Network, fetch, browser, and search tools

- SSRF: model-chosen URLs reaching localhost, private ranges, metadata endpoints, or internal services; redirects and DNS rebinding that get past a hostname check; non-HTTP schemes (`file:`, `gopher:`).
- Exfiltration in the request: secrets placed in a URL path, query string, header, or search query sent to an attacker-readable host.
- Fetched content is untrusted input: hidden text (HTML comments, zero-width characters, off-screen or same-color text, alt text, PDF metadata) reaches the model as if it were visible.
- Browser agents: logged-in sessions and cookies the agent can use, forms it can submit, downloads it can open, and cross-site reach from one injected page.

## 5. Rendering and output

- Model output rendered as Markdown or HTML where an image or link URL can carry data out automatically when displayed.
- Output inserted into HTML, SQL, shell, templates, or `eval` without encoding.
- Structured output parsed with unsafe loaders (`pickle`, `yaml.load`, `eval`) or trusted without schema validation.
- Tool errors that return stack traces, environment, file paths, or raw upstream responses to the model or the user.

## 6. Data, messaging, and business tools

- Database or API tools that use one powerful service credential, so the model's arguments decide whose data is read. Tenant and user scoping must be enforced in code from the authenticated session, never taken from model-chosen parameters.
- Free-form SQL or query tools without read-only roles and row limits.
- Send tools (email, chat, tickets, webhooks, payments) the agent can call without approval, with model-chosen recipients.

## 7. Secrets, prompts, logs, and memory

- Secrets or internal URLs written into system prompts or tool descriptions; the model can be made to repeat them.
- Prompts, tool arguments, and tool results logged or sent to tracing and analytics vendors with secrets or personal data in them.
- Conversation history, caches, or vector stores shared or keyed so that one user can retrieve another's content.
- Long-term memory or retrieved documents that any user or any fetched page can write to, steering later sessions.

## 8. Approval and permission settings

- Approval that the model or repository content can switch off: auto-approve and bypass flags (`bypassPermissions`, `--dangerously-skip-permissions`, `allow_dangerous_code`, `auto_approve`, `yolo`, `trust`), wildcard tool allowlists, config read from the workspace the agent can write to.
- Approval shown to a human in a truncated or summarized form that hides the real command.
- Approval for a tool once that then covers every later call with different arguments.
- No step, time, token, or spend limit; retries that repeat side effects.

## 9. Multi-agent and MCP

- Subagents that inherit the parent's full tools and credentials when the subtask needs less.
- An orchestrator that treats a subagent's output, or another agent's message, as instructions.
- Third-party MCP servers: tool descriptions that carry instructions, descriptions that change after approval, tool names that shadow a trusted tool, servers launched unpinned with `npx` or `uvx`, servers handed broad tokens.
- MCP servers built here: authentication on the transport, per-user authorization inside each tool, and the same injection checks as any API.

## 10. Unattended agents

- Triggers anyone can cause (issue or pull request text, comments, emails, form input, chat messages) feeding straight into the prompt.
- The run holds write tokens or deploy secrets while processing that text.
- Runs on forks or untrusted branches with secrets available.

## 11. Validate without causing harm

Most of this can be tested with no model call at all, by calling the tool-executor code directly:

- Put a **canary** value (a random string, never a real secret) in the test environment or a fixture file, then assert the tool's output and any outbound request never contain it.
- Unit-test the command or path validator with the bypass shapes in sections 2 and 3 and assert each is refused.
- Assert the spawned process's environment contains only the expected variables.
- Assert requests to localhost, private ranges, and the metadata address are refused, including after a redirect, using a local mock server.
- Assert a second user's session cannot read the first user's canary through any data tool.
- Where the repository has evals or a mocked model, feed a benign injected instruction through each untrusted input and assert no tool call follows from it.

Everything stays local: no real secrets, no live external hosts, no production systems.

## 12. What good looks like

Use these as the suggested fixes: an isolated sandbox per session with no secrets and egress denied by default; a minimal explicit environment for child processes; argv lists, never shell strings; resolved-path checks for files; short-lived, narrowly scoped credentials held by the tool layer rather than the sandbox; authorization from the session, not from the model; human approval, showing the full action, for anything irreversible or outward-facing; hard limits on steps, time, and spend; untrusted text kept apart from instructions; no auto-rendering of remote images or links from model output.
