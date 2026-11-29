"""eos learn: which technologies a prompt names, whether an installed skill covers them, and what the project
already decided. Stdlib only, Python 3.8+. Used by learn_nudge.py (UserPromptSubmit) and session_brief.py.
"""
import glob
import json
import os
import re

# (name, domain, aliases, case_sensitive, covered_by)
# Case-sensitive entries are words that are also everyday English ("react to", "express concern", "swift reply"):
# they only count when capitalised the way the technology is written.
_RAW = [
    # frontend
    ("React", "frontend", ["React", "ReactJS", "React.js"], True, []),
    ("Next.js", "frontend", ["next.js", "nextjs"], False, []),
    ("Vue", "frontend", ["Vue", "Vue.js", "VueJS", "Vue 3"], True, []),
    ("Nuxt", "frontend", ["nuxt", "nuxt.js"], False, []),
    ("Svelte", "frontend", ["svelte"], False, []),
    ("SvelteKit", "frontend", ["sveltekit", "svelte kit"], False, ["svelte-core-bestpractices", "svelte-code-writer"]),
    ("Angular", "frontend", ["Angular", "AngularJS"], True, []),
    ("Solid", "frontend", ["solidjs", "solid.js", "solidstart"], False, []),
    ("Astro", "frontend", ["Astro"], True, []),
    ("Remix", "frontend", ["Remix"], True, []),
    ("React Router", "frontend", ["react router", "react-router"], False, []),
    ("Qwik", "frontend", ["qwik"], False, []),
    ("htmx", "frontend", ["htmx"], False, []),
    ("Alpine.js", "frontend", ["alpine.js", "alpinejs"], False, []),
    ("Tailwind", "frontend", ["tailwind", "tailwindcss"], False, []),
    ("shadcn/ui", "frontend", ["shadcn"], False, []),
    ("Radix", "frontend", ["radix ui", "radix-ui"], False, []),
    ("Material UI", "frontend", ["material ui", "material-ui", ("MUI", True)], False, []),
    ("Chakra UI", "frontend", ["chakra ui", "chakra-ui"], False, []),
    ("Framer Motion", "frontend", ["framer motion", "framer-motion"], False, ["animation-vocabulary"]),
    ("GSAP", "frontend", ["gsap"], False, []),
    ("three.js", "frontend", ["three.js", "threejs"], False, []),
    ("D3", "frontend", ["d3.js", "d3js"], False, ["dataviz"]),
    ("Storybook", "frontend", ["storybook"], False, []),
    ("TanStack Query", "frontend", ["tanstack query", "react query", "react-query"], False, []),
    ("TanStack Router", "frontend", ["tanstack router", "tanstack start"], False, []),
    ("Zustand", "frontend", ["zustand"], False, []),
    ("Redux", "frontend", [("Redux", True), "redux toolkit"], False, []),
    ("Pinia", "frontend", ["pinia"], False, []),
    ("Vite", "frontend", ["Vite", "vitejs"], True, []),
    ("Webpack", "frontend", ["webpack"], False, []),
    ("Vitest", "frontend", ["vitest"], False, []),
    ("Jest", "frontend", ["Jest"], True, []),
    ("Playwright", "frontend", ["playwright"], False, []),
    ("Cypress", "frontend", [("Cypress", True)], False, []),
    ("Electron", "frontend", [("Electron", True), "electron.js", "electronjs"], False, []),
    ("Tauri", "frontend", ["tauri"], False, []),
    ("Chrome extension", "frontend", ["chrome extension", "chrome extensions"], False, []),
    ("Shopify", "frontend", ["shopify", "liquid theme"], False, ["shopify-liquid-themes"]),
    ("WordPress", "frontend", ["wordpress"], False, []),
    # mobile
    ("React Native", "mobile", ["react native", "react-native"], False, []),
    ("Expo", "mobile", ["Expo"], True, []),
    ("SwiftUI", "mobile", ["swiftui"], False, []),
    ("Swift", "mobile", ["Swift"], True, []),
    ("Kotlin", "mobile", ["kotlin"], False, []),
    ("Jetpack Compose", "mobile", ["jetpack compose"], False, []),
    ("Flutter", "mobile", [("Flutter", True)], False, []),
    ("Ionic", "mobile", ["Ionic", "capacitorjs"], True, []),
    # backend: languages and frameworks
    ("Node.js", "backend", ["node.js", "nodejs"], False, []),
    ("Bun", "backend", ["Bun"], True, []),
    ("Deno", "backend", ["deno"], False, []),
    ("Express", "backend", ["Express", "express.js", "expressjs"], True, []),
    ("Fastify", "backend", ["fastify"], False, []),
    ("Hono", "backend", ["hono"], False, []),
    ("NestJS", "backend", ["nestjs", "nest.js"], False, []),
    ("tRPC", "backend", ["trpc"], False, []),
    ("GraphQL", "backend", ["graphql"], False, []),
    ("Apollo", "backend", ["apollo server", "apollo client", "apollographql"], False, []),
    ("FastAPI", "backend", ["fastapi"], False, []),
    ("Django", "backend", ["django"], False, []),
    ("Flask", "backend", ["Flask"], True, []),
    ("Pydantic", "backend", ["pydantic"], False, []),
    ("Celery", "backend", [("Celery", True)], False, []),
    ("Go", "backend", ["golang", "go modules", "go module"], False, []),
    ("Gin", "backend", ["gin-gonic", "gin framework"], False, []),
    ("Rust", "backend", ["Rust"], True, []),
    ("Axum", "backend", ["axum"], False, []),
    ("Actix", "backend", ["actix"], False, []),
    ("Tokio", "backend", ["tokio"], False, []),
    ("Ruby on Rails", "backend", [("Rails", True), "ruby on rails"], False, []),
    ("Laravel", "backend", ["laravel"], False, []),
    ("PHP", "backend", ["PHP"], True, []),
    ("Spring Boot", "backend", ["spring boot", "springboot"], False, []),
    ("Java", "backend", ["Java"], True, []),
    (".NET", "backend", [".NET", "ASP.NET", "C#"], True, []),
    ("Elixir", "backend", [("Elixir", True), "phoenix framework"], False, []),
    # backend: data
    ("Postgres", "backend", ["postgres", "postgresql"], False, []),
    ("MySQL", "backend", ["mysql"], False, []),
    ("SQLite", "backend", ["sqlite"], False, []),
    ("MongoDB", "backend", ["mongodb", "mongoose"], False, []),
    ("Redis", "backend", ["redis"], False, []),
    ("Prisma", "backend", ["prisma"], False, []),
    ("Drizzle", "backend", [("Drizzle", True), "drizzle-orm", "drizzle orm"], False, []),
    ("SQLAlchemy", "backend", ["sqlalchemy"], False, []),
    ("TypeORM", "backend", ["typeorm"], False, []),
    ("Supabase", "backend", ["supabase"], False, []),
    ("Firebase", "backend", ["firebase", "firestore"], False, []),
    ("Convex", "backend", ["Convex"], True, []),
    ("Neon", "backend", ["neon postgres", "neon database", "neondb"], False, []),
    ("PlanetScale", "backend", ["planetscale"], False, []),
    ("Turso", "backend", ["turso", "libsql"], False, []),
    ("DynamoDB", "backend", ["dynamodb"], False, []),
    ("Elasticsearch", "backend", ["elasticsearch", "opensearch"], False, []),
    ("ClickHouse", "backend", ["clickhouse"], False, []),
    ("Kafka", "backend", ["kafka"], False, []),
    ("RabbitMQ", "backend", ["rabbitmq"], False, []),
    ("BullMQ", "backend", ["bullmq"], False, []),
    ("Upstash", "backend", ["upstash"], False, []),
    # backend: services
    ("Stripe", "backend", [("Stripe", True), "stripe api", "stripe checkout", "stripe webhook", "stripe webhooks"], False, []),
    ("Clerk", "backend", ["Clerk"], True, []),
    ("Auth0", "backend", ["auth0"], False, []),
    ("Better Auth", "backend", [("Better Auth", True), "better-auth"], False, []),
    ("NextAuth", "backend", ["nextauth", "auth.js"], False, []),
    ("Resend", "backend", ["Resend"], True, []),
    ("Twilio", "backend", ["twilio"], False, []),
    ("Sentry", "backend", [("Sentry", True), "sentry sdk"], False, []),
    ("PostHog", "backend", ["posthog"], False, []),
    ("OpenTelemetry", "backend", ["opentelemetry", ("OTel", True)], False, []),
    ("Datadog", "backend", ["datadog"], False, []),
    ("Grafana", "backend", ["grafana", ("Prometheus", True)], False, []),
    ("Sanity", "backend", ["Sanity", "sanity.io"], True, []),
    ("Contentful", "backend", ["contentful"], False, []),
    ("Strapi", "backend", ["strapi"], False, []),
    ("Algolia", "backend", ["algolia"], False, []),
    ("Mapbox", "backend", ["mapbox"], False, []),
    # deploy / infra
    ("Docker", "deploy", ["docker", "dockerfile"], False, ["multi-stage-dockerfile"]),
    ("Kubernetes", "deploy", ["kubernetes", "k8s", "helm chart"], False, []),
    ("Terraform", "deploy", ["terraform"], False, []),
    ("Pulumi", "deploy", ["pulumi"], False, []),
    ("AWS", "deploy", ["AWS", "aws lambda", "amazon web services"], True, []),
    ("Azure", "deploy", ["Azure"], True, []),
    ("Google Cloud", "deploy", ["google cloud", "gcp", "cloud run"], False, []),
    ("Cloudflare", "deploy", ["cloudflare", "wrangler.toml", "wrangler cli"], False, []),
    ("Vercel", "deploy", ["vercel"], False, []),
    ("Netlify", "deploy", ["netlify"], False, []),
    ("Fly.io", "deploy", ["fly.io", "flyctl"], False, []),
    ("Render", "deploy", ["render.com"], False, []),
    ("Railway", "deploy", ["Railway"], True, []),
    ("GitHub Actions", "deploy", ["github actions"], False, []),
    ("Nginx", "deploy", ["nginx"], False, []),
    # ai
    ("LangChain", "ai", ["langchain"], False, []),
    ("LangGraph", "ai", ["langgraph"], False, []),
    ("LlamaIndex", "ai", ["llamaindex", "llama index", "llama-index"], False, []),
    ("Mastra", "ai", ["mastra"], False, []),
    ("OpenAI API", "ai", ["openai api", "openai sdk", "openai agents sdk"], False, []),
    ("Gemini API", "ai", ["gemini api", "gemini sdk", "google genai"], False, []),
    ("Claude API", "ai", ["anthropic sdk", "claude api", "claude agent sdk"], False, ["claude-api"]),
    ("Vercel AI SDK", "ai", ["ai sdk", "vercel ai"], False, ["ai-sdk"]),
    ("MCP", "ai", ["MCP", "model context protocol"], True, ["mcp-builder"]),
    ("Hugging Face", "ai", ["hugging face", "huggingface", "transformers library"], False, []),
    ("PyTorch", "ai", ["pytorch"], False, []),
    ("Ollama", "ai", ["ollama"], False, []),
    ("pgvector", "ai", ["pgvector"], False, []),
    ("Pinecone", "ai", ["pinecone"], False, []),
    ("Qdrant", "ai", ["qdrant"], False, []),
    ("ElevenLabs", "ai", ["elevenlabs"], False, []),
    ("Langfuse", "ai", ["langfuse"], False, []),
    # data / docs
    ("Pandas", "data", [("Pandas", True), "pandas dataframe"], False, []),
    ("Jupyter", "data", ["jupyter"], False, []),
    ("dbt", "data", ["dbt"], False, []),
    ("Airflow", "data", [("Airflow", True)], False, []),
    ("Remotion", "gtm", ["remotion"], False, []),
]

def _alias(a, cs):
    return a if isinstance(a, tuple) else (a, cs)


CATALOG = [{"name": n, "domain": d, "aliases": [_alias(a, cs)[0] for a in al], "cs": cs, "covered_by": cb,
            "_aliases": [_alias(a, cs) for a in al]} for n, d, al, cs, cb in _RAW]
_BY_NAME = {e["name"]: e for e in CATALOG}

# Pasted code is not a mention: fenced blocks (``` or ~~~), inline code spans, indented lines (stack traces).
_CODE = [re.compile(r"```.*?(```|\Z)", re.S), re.compile(r"~~~.*?(~~~|\Z)", re.S),
         re.compile(r"`[^`\n]*`"), re.compile(r"^(?: {4,}|\t).*$", re.M)]
# A mention is a word on its own: not part of a path, module, identifier or package name.
_BEFORE, _AFTER = r"(?<![\w./\\@-])", r"(?![\w/\\@-]|\.[\w/])"
_SENTENCE_START = re.compile(r"(^|[.!?:;\n]|^\s*[-*>#]+)\s*[\"'(\[]*$")


def _pattern(alias, cs):
    return re.compile(_BEFORE + re.escape(alias) + _AFTER, 0 if cs else re.I)


for _e in CATALOG:
    # Case-sensitive bare words ("React", "Swift", "Express") are ordinary English at the start of a sentence;
    # only count them there when the alias itself carries a signal (React.js, .NET, Vue 3).
    _e["_re"] = [(_pattern(a, cs), cs and a.isalpha()) for a, cs in _e["_aliases"]]


def by_name(name):
    return _BY_NAME[name]


def _strip_code(prompt):
    text = (prompt or "")[:8000]
    for r in _CODE:
        text = r.sub(" ", text)
    return text


def mentioned(prompt):
    """Catalog names the prompt mentions, in order of first appearance. Pasted code is ignored."""
    text = _strip_code(prompt)
    hits = []
    for e in CATALOG:
        pos = []
        for r, weak_at_start in e["_re"]:
            for m in r.finditer(text):
                if weak_at_start and _SENTENCE_START.search(text[:m.start()]):
                    continue
                pos.append(m.start())
                break
        if pos:
            hits.append((min(pos), e["name"]))
    return [n for _, n in sorted(hits)]


def _norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def _windows(skill):
    """Runs of 1-3 name segments starting at the first or second segment (after a vendor prefix), normalised:
    'vercel-react-native-skills' -> {'vercel', 'vercelreact', …, 'react', 'reactnative', …}."""
    parts = [_norm(p) for p in re.split(r"[-_.]", skill) if p]
    return {"".join(parts[i:j]) for i in range(min(2, len(parts))) for j in range(i + 1, min(i + 3, len(parts)) + 1)}


def _claude_home():
    return os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")


def _dirs(pattern):
    return {os.path.basename(p) for p in glob.glob(pattern) if os.path.isdir(p)}


def _plugin_roots(home):
    """Install paths of the plugins Claude Code actually has installed (not stale cached versions)."""
    try:
        with open(os.path.join(home, "plugins", "installed_plugins.json"), encoding="utf-8") as f:
            data = json.load(f)
        entries = data.get("plugins", data) if isinstance(data, dict) else {}
        return [i["installPath"] for v in entries.values() for i in (v if isinstance(v, list) else [v])
                if isinstance(i, dict) and i.get("installPath")]
    except Exception:
        return glob.glob(os.path.join(home, "plugins", "cache", "*", "*", "*"))


def _plugin_skills(root):
    """Skill names under <plugin>/skills, one or two levels deep (skills/<name>/ or skills/<group>/<name>/)."""
    found = {os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(root, "skills", "*", "SKILL.md"))}
    found |= {os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(root, "skills", "*", "*", "SKILL.md"))}
    return found or _dirs(os.path.join(root, "skills", "*"))


def installed_skill_names(project_root):
    home = _claude_home()
    names = _dirs(os.path.join(home, "skills", "*"))
    for root in _plugin_roots(home):
        names |= _plugin_skills(root)
    if project_root:
        names |= _dirs(os.path.join(project_root, ".claude", "skills", "*"))
    return names


def covered(name, skills):
    e = _BY_NAME[name]
    if any(s in skills for s in e["covered_by"]):
        return True
    wanted = {w for w in (_norm(a) for a in e["aliases"]) if len(w) >= 3}
    # migrating-<x>-to-<y> skills are about leaving x, not using it
    return any(wanted & _windows(s) for s in skills if not s.startswith("migrating-"))


def _learnings_section(project_root):
    """The `## eos learnings` section of <project>/CLAUDE.md and <project>/.claude/CLAUDE.md (UTF-8, any locale)."""
    if not project_root:
        return ""
    sections = []
    for rel in ("CLAUDE.md", os.path.join(".claude", "CLAUDE.md")):
        try:
            with open(os.path.join(project_root, rel), encoding="utf-8", errors="ignore") as f:
                text = f.read(200_000)
        except Exception:
            continue
        m = re.search(r"^##\s+eos learnings\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S | re.I)
        if m:
            sections.append(m.group(1))
    return "\n".join(sections)


_HEADS = {}
for _e in CATALOG:
    for _k in [_e["name"]] + _e["aliases"]:
        _HEADS.setdefault(" ".join(_k.lower().split()), _e["name"])


def recorded(project_root):
    """Technologies with a decision line (`- <Tech> → …`) in the project's `## eos learnings` section.
    The whole text before the arrow must be the technology's name or an alias; `lesson:` lines never count."""
    done = set()
    for ln in _learnings_section(project_root).splitlines():
        parts = re.split(r"→|->", ln, 1)
        if len(parts) < 2 or "lesson:" in ln.lower():
            continue
        head = " ".join(parts[0].strip().lstrip("-*").strip().strip("`*").lower().split())
        if head in _HEADS:
            done.add(_HEADS[head])
    return done


# ---------- per-session state shared by the prompt hook and the session brief ----------

MAX_SESSIONS = 50


def state_path():
    return os.path.join(_claude_home(), "eos-learn-state.json")


def load_state():
    try:
        with open(state_path(), encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def mark_seen(session, techs):
    """Remember techs already raised in this session. Best effort: a failed save only means one repeat nudge."""
    if not session or not techs:
        return
    try:
        state = load_state()
        seen = set(state.pop(str(session), []))
        state[str(session)] = sorted(seen | set(techs))
        keep = dict(list(state.items())[-MAX_SESSIONS:])
        tmp = "%s.%d.tmp" % (state_path(), os.getpid())
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(keep, f)
        os.replace(tmp, state_path())
    except Exception:
        pass
