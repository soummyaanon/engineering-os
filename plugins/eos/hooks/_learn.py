"""eos learn: which technologies a prompt names, whether an installed skill covers them, and what the project
already decided. Stdlib only, Python 3.8+. Used by learn_nudge.py (UserPromptSubmit) and session_brief.py.
"""
import glob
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
    ("Material UI", "frontend", ["material ui", "material-ui", "mui"], False, []),
    ("Chakra UI", "frontend", ["chakra ui", "chakra-ui"], False, []),
    ("Framer Motion", "frontend", ["framer motion", "framer-motion"], False, ["animation-vocabulary"]),
    ("GSAP", "frontend", ["gsap"], False, []),
    ("three.js", "frontend", ["three.js", "threejs"], False, []),
    ("D3", "frontend", ["d3.js", "d3js"], False, ["dataviz"]),
    ("Storybook", "frontend", ["storybook"], False, []),
    ("TanStack Query", "frontend", ["tanstack query", "react query", "react-query"], False, []),
    ("TanStack Router", "frontend", ["tanstack router", "tanstack start"], False, []),
    ("Zustand", "frontend", ["zustand"], False, []),
    ("Redux", "frontend", ["redux"], False, []),
    ("Pinia", "frontend", ["pinia"], False, []),
    ("Vite", "frontend", ["Vite", "vitejs"], True, []),
    ("Webpack", "frontend", ["webpack"], False, []),
    ("Vitest", "frontend", ["vitest"], False, []),
    ("Jest", "frontend", ["Jest"], True, []),
    ("Playwright", "frontend", ["playwright"], False, []),
    ("Cypress", "frontend", ["cypress"], False, []),
    ("Electron", "frontend", ["electron"], False, []),
    ("Tauri", "frontend", ["tauri"], False, []),
    ("Chrome extension", "frontend", ["chrome extension", "browser extension"], False, []),
    ("Shopify", "frontend", ["shopify", "liquid theme"], False, ["shopify-liquid-themes"]),
    ("WordPress", "frontend", ["wordpress"], False, []),
    # mobile
    ("React Native", "mobile", ["react native", "react-native"], False, []),
    ("Expo", "mobile", ["Expo"], True, []),
    ("SwiftUI", "mobile", ["swiftui"], False, []),
    ("Swift", "mobile", ["Swift"], True, []),
    ("Kotlin", "mobile", ["kotlin"], False, []),
    ("Jetpack Compose", "mobile", ["jetpack compose"], False, []),
    ("Flutter", "mobile", ["flutter"], False, []),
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
    ("Celery", "backend", ["celery"], False, []),
    ("Go", "backend", ["golang", "go modules", "go module"], False, []),
    ("Gin", "backend", ["gin-gonic", "gin framework"], False, []),
    ("Rust", "backend", ["Rust"], True, []),
    ("Axum", "backend", ["axum"], False, []),
    ("Actix", "backend", ["actix"], False, []),
    ("Tokio", "backend", ["tokio"], False, []),
    ("Ruby on Rails", "backend", ["rails", "ruby on rails"], False, []),
    ("Laravel", "backend", ["laravel"], False, []),
    ("PHP", "backend", ["PHP"], True, []),
    ("Spring Boot", "backend", ["spring boot", "springboot"], False, []),
    ("Java", "backend", ["Java"], True, []),
    (".NET", "backend", [".NET", "ASP.NET", "C#"], True, []),
    ("Elixir", "backend", ["elixir", "phoenix framework"], False, []),
    # backend: data
    ("Postgres", "backend", ["postgres", "postgresql"], False, []),
    ("MySQL", "backend", ["mysql"], False, []),
    ("SQLite", "backend", ["sqlite"], False, []),
    ("MongoDB", "backend", ["mongodb", "mongoose"], False, []),
    ("Redis", "backend", ["redis"], False, []),
    ("Prisma", "backend", ["prisma"], False, []),
    ("Drizzle", "backend", ["drizzle", "drizzle-orm"], False, []),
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
    ("Stripe", "backend", ["stripe"], False, []),
    ("Clerk", "backend", ["Clerk"], True, []),
    ("Auth0", "backend", ["auth0"], False, []),
    ("Better Auth", "backend", ["better auth", "better-auth"], False, []),
    ("NextAuth", "backend", ["nextauth", "auth.js"], False, []),
    ("Resend", "backend", ["Resend"], True, []),
    ("Twilio", "backend", ["twilio"], False, []),
    ("Sentry", "backend", ["sentry"], False, []),
    ("PostHog", "backend", ["posthog"], False, []),
    ("OpenTelemetry", "backend", ["opentelemetry", "otel"], False, []),
    ("Datadog", "backend", ["datadog"], False, []),
    ("Grafana", "backend", ["grafana", "prometheus"], False, []),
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
    ("Cloudflare", "deploy", ["cloudflare", "wrangler"], False, []),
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
    ("Pandas", "data", ["pandas"], False, []),
    ("Jupyter", "data", ["jupyter"], False, []),
    ("dbt", "data", ["dbt"], False, []),
    ("Airflow", "data", ["airflow"], False, []),
    ("Remotion", "gtm", ["remotion"], False, []),
]

CATALOG = [{"name": n, "domain": d, "aliases": a, "cs": cs, "covered_by": cb} for n, d, a, cs, cb in _RAW]
_BY_NAME = {e["name"]: e for e in CATALOG}
_FENCE = re.compile(r"```.*?(```|\Z)", re.S)


def _pattern(alias, cs):
    return re.compile(r"(?<![\w])" + re.escape(alias) + r"(?![\w])", 0 if cs else re.I)


for _e in CATALOG:
    _e["_re"] = [_pattern(a, _e["cs"]) for a in _e["aliases"]]


def by_name(name):
    return _BY_NAME[name]


def mentioned(prompt):
    """Catalog names the prompt mentions, in order of first appearance. Fenced code (pasted logs) is ignored."""
    text = _FENCE.sub(" ", (prompt or "")[:8000])
    hits = []
    for e in CATALOG:
        pos = [m.start() for r in e["_re"] for m in [r.search(text)] if m]
        if pos:
            hits.append((min(pos), e["name"]))
    return [n for _, n in sorted(hits)]


def _norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def _windows(skill):
    """Every run of 1-3 consecutive name segments, normalised: 'vercel-react-native-skills' -> 'reactnative', …"""
    parts = [_norm(p) for p in re.split(r"[-_.]", skill) if p]
    return {"".join(parts[i:j]) for i in range(len(parts)) for j in range(i + 1, min(i + 3, len(parts)) + 1)}


def _claude_home():
    return os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")


def _dirs(pattern):
    return {os.path.basename(p) for p in glob.glob(pattern) if os.path.isdir(p)}


def installed_skill_names(project_root):
    home = _claude_home()
    names = _dirs(os.path.join(home, "skills", "*"))
    names |= _dirs(os.path.join(home, "plugins", "cache", "*", "*", "*", "skills", "*"))
    if project_root:
        names |= _dirs(os.path.join(project_root, ".claude", "skills", "*"))
    return names


def covered(name, skills):
    e = _BY_NAME[name]
    if any(s in skills for s in e["covered_by"]):
        return True
    wanted = {_norm(a) for a in e["aliases"] + [name]} - {""}
    return any(wanted & _windows(s) for s in skills)


def _learnings_section(project_root):
    if not project_root:
        return ""
    try:
        with open(os.path.join(project_root, "CLAUDE.md"), errors="ignore") as f:
            text = f.read(200_000)
    except Exception:
        return ""
    m = re.search(r"^##\s+eos learnings\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S | re.I)
    return m.group(1) if m else ""


def recorded(project_root):
    """Technologies with a decision line (`- <Tech> → …`) in the project's `## eos learnings` section."""
    lines = [ln for ln in _learnings_section(project_root).splitlines() if "→" in ln or "->" in ln]
    head = " ".join(re.split(r"→|->", ln, 1)[0] for ln in lines)
    return {e["name"] for e in CATALOG
            if re.search(r"(?<![\w])" + re.escape(e["name"]) + r"(?![\w])", head, re.I)}
