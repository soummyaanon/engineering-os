#!/usr/bin/env python3
"""eos learn: stack catalog, coverage checks, the prompt hook and the session brief line.

Run: python3 tests/test_learn.py
"""
import os
import sys
import tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
HOOKS = os.path.join(ROOT, "plugins", "eos", "hooks")
sys.path.insert(0, HOOKS)

from _learn import covered, installed_skill_names, mentioned, recorded  # noqa: E402


def tmpdir():
    return tempfile.mkdtemp(prefix="eos-learn-")


def write(path, text=""):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)


# ---------- Task 1: catalog, mentions, coverage, recorded decisions ----------

def test_mentions_in_order():
    assert mentioned("add a SvelteKit page with Drizzle") == ["SvelteKit", "Drizzle"], mentioned("add a SvelteKit page with Drizzle")


def test_everyday_words_are_not_tech():
    assert mentioned("please react to the review and go ahead") == []
    assert mentioned("express concern, then give a swift reply") == []
    assert mentioned("build it in React") == ["React"]


def test_fenced_code_is_ignored():
    assert mentioned("why?\n```\nat node_modules/next/dist/x.js (Drizzle)\n```") == []


def test_covered_by_installed_skill_name():
    home = tmpdir()
    os.makedirs(os.path.join(home, "skills", "svelte-core-bestpractices"))
    os.environ["CLAUDE_CONFIG_DIR"] = home
    names = installed_skill_names(None)
    assert "svelte-core-bestpractices" in names
    assert covered("Svelte", names) is True
    assert covered("Drizzle", names) is False


def test_project_and_plugin_skills_count():
    home, proj = tmpdir(), tmpdir()
    os.makedirs(os.path.join(home, "plugins", "cache", "mk", "plug", "1.0.0", "skills", "drizzle-orm-patterns"))
    os.makedirs(os.path.join(proj, ".claude", "skills", "bun-runtime"))
    os.environ["CLAUDE_CONFIG_DIR"] = home
    names = installed_skill_names(proj)
    assert covered("Drizzle", names) and covered("Bun", names), names


def test_recorded_reads_only_the_learnings_section():
    proj = tmpdir()
    write(os.path.join(proj, "CLAUDE.md"),
          "# App\n\n## eos learnings\n- Bun → declined (2026-11-29)\n\n## Other\n- Drizzle is great\n")
    assert recorded(proj) == {"Bun"}, recorded(proj)


def test_recorded_without_claude_md():
    assert recorded(None) == set()
    assert recorded(tmpdir()) == set()
    assert recorded("/definitely/not/here") == set()


# ---------- Final review fixes: false positives, recorded() and covered() ----------

ORDINARY = [
    "React to this comment please", "Express your concern in the PR", "Swift reply needed.", "Resend the email",
    "Sanity check this function", "Remix this paragraph", "Convex hull of the points", "Angular momentum is conserved",
    "Railway station is closed", "Flask of water", "Clerk at the store", "Azure sky in the hero image",
    "stripe the table rows", "we're off the rails here", "celery sticks", "sentry duty tonight",
    "an electron microscope image", "drizzle outside, ship later", "a better auth flow is needed",
    "make a browser extension icon", "cypress tree illustration", "the flutter of wings",
    "an elixir of life", "Prometheus stole fire", "the wrangler hat", "Fine. Java is installed? no idea",
    "Rust never sleeps. ok", "Go ahead and refactor", "Next, rename the file",
]


def test_ordinary_sentences_do_not_nudge():
    bad = {s: mentioned(s) for s in ORDINARY if mentioned(s)}
    assert not bad, bad


def test_paths_identifiers_and_inline_code_do_not_nudge():
    for s in ["see src/stripe/webhook.ts", "from node_modules/redux/index.js", "redis.exceptions.ConnectionError",
              "the `stripe` var is undefined", "~~~\nimport stripe\n~~~", "Traceback:\n    File app.py, in sentry_sdk\n"]:
        assert mentioned(s) == [], (s, mentioned(s))


def test_real_mentions_still_match():
    assert mentioned("add Stripe checkout to the Rails app") == ["Stripe", "Ruby on Rails"], mentioned("add Stripe checkout to the Rails app")
    assert mentioned("We use Express. Add an endpoint") == ["Express"]
    assert mentioned("set up drizzle-orm with Postgres") == ["Drizzle", "Postgres"]
    assert mentioned("Swift: why does this SwiftUI view leak?") == ["SwiftUI"]
    assert mentioned("move the site to Next.js.") == ["Next.js"]


def test_recorded_ignores_lessons_and_partial_names():
    proj = tmpdir()
    write(os.path.join(proj, "CLAUDE.md"), "## eos learnings\n"
          "- lesson: Stripe webhooks need the raw body -> use express.raw\n"
          "- React Native → declined (2026-11-29)\n- Rails → declined (2026-11-29)\n"
          "- Vercel AI SDK -> vercel/ai@ai-sdk (added 2026-11-29)\n")
    assert recorded(proj) == {"React Native", "Ruby on Rails", "Vercel AI SDK"}, recorded(proj)


def test_covered_ignores_migration_skills_and_short_names():
    names = {"migrating-langchain-to-pydantic-ai", "remotion-render", "go-to-market", "c-review"}
    for tech in ["LangChain", "Render", "Go", ".NET"]:
        assert covered(tech, names) is False, tech
    assert covered("React", {"vercel-react-best-practices"}) is True
    assert covered("Postgres", {"supabase-postgres-best-practices"}) is True


# ---------- Task 2: UserPromptSubmit hook ----------

import json  # noqa: E402
import subprocess  # noqa: E402
import time  # noqa: E402

NUDGE = os.path.join(HOOKS, "learn_nudge.py")


def nudge(prompt, session="s1", cwd=None, home=None, env=None):
    """Run the hook like Claude Code does; return its additionalContext ('' when silent)."""
    e = {**os.environ, "CLAUDE_CONFIG_DIR": home or os.environ["CLAUDE_CONFIG_DIR"], **(env or {})}
    e.pop("CLAUDE_PROJECT_DIR", None)
    data = json.dumps({"session_id": session, "prompt": prompt, "cwd": cwd or tmpdir(),
                       "hook_event_name": "UserPromptSubmit"})
    r = subprocess.run([sys.executable, NUDGE], input=data, capture_output=True, text=True, env=e, timeout=10)
    assert r.returncode == 0, r.stderr
    assert r.stderr == "", r.stderr
    if not r.stdout.strip():
        return ""
    out = json.loads(r.stdout)
    assert out["hookSpecificOutput"]["hookEventName"] == "UserPromptSubmit"
    return out["hookSpecificOutput"]["additionalContext"]


def test_hook_nudges_once_per_session():
    home, proj = tmpdir(), tmpdir()
    first = nudge("build the dashboard in SvelteKit", cwd=proj, home=home)
    assert "/eos:learn SvelteKit" in first, first
    assert nudge("build the dashboard in SvelteKit", cwd=proj, home=home) == ""
    assert "/eos:learn SvelteKit" in nudge("SvelteKit again", session="s2", cwd=proj, home=home)


def test_hook_respects_recorded_decisions():
    home, proj = tmpdir(), tmpdir()
    write(os.path.join(proj, "CLAUDE.md"), "## eos learnings\n- SvelteKit → declined (2026-11-29)\n")
    assert nudge("build the dashboard in SvelteKit", cwd=proj, home=home) == ""


def test_hook_off_switches():
    home, proj = tmpdir(), tmpdir()
    assert nudge("use SvelteKit", cwd=proj, home=home, env={"EOS_LEARN": "off"}) == ""
    write(os.path.join(proj, ".claude", "eos.json"), json.dumps({"learn": "off"}))
    assert nudge("use SvelteKit", cwd=proj, home=home) == ""


def test_hook_names_at_most_two():
    home = tmpdir()
    ctx = nudge("SvelteKit with Drizzle on Fly.io", home=home)
    assert "SvelteKit and Drizzle" in ctx and "Fly.io" not in ctx, ctx


def test_hook_silent_when_covered():
    home = tmpdir()
    os.makedirs(os.path.join(home, "skills", "drizzle-orm-patterns"))
    assert nudge("add a Drizzle migration", home=home) == ""


def test_hook_goes_quiet_once_skill_is_added():
    home = tmpdir()
    assert "/eos:learn Drizzle" in nudge("add a Drizzle migration", session="a", home=home)
    os.makedirs(os.path.join(home, "skills", "drizzle-orm-patterns"))
    assert nudge("add a Drizzle migration", session="b", home=home) == ""


def test_hook_survives_corrupt_state():
    home = tmpdir()
    write(os.path.join(home, "eos-learn-state.json"), "{not json")
    assert "/eos:learn Drizzle" in nudge("add a Drizzle migration", home=home)
    with open(os.path.join(home, "eos-learn-state.json")) as f:
        assert json.load(f)["s1"] == ["Drizzle"]


def test_hook_survives_missing_cwd():
    assert "/eos:learn Drizzle" in nudge("use Drizzle please", cwd="/definitely/not/here", home=tmpdir())


def test_hook_is_fast():
    home = tmpdir()
    t0 = time.time()
    for i in range(20):
        nudge("add a Drizzle migration and a React page", session=f"p{i}", home=home)
    assert (time.time() - t0) / 20 < 0.2, (time.time() - t0) / 20


# ---------- Task 3: SessionStart brief ----------

BRIEF = os.path.join(HOOKS, "session_brief.py")


def brief(proj, home, env=None):
    e = {**os.environ, "CLAUDE_CONFIG_DIR": home, "CLAUDE_PROJECT_DIR": proj, "EOS_UPDATE_CHECK": "off", **(env or {})}
    r = subprocess.run([sys.executable, BRIEF], input=json.dumps({"cwd": proj}), capture_output=True, text=True,
                       env=e, timeout=10)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)["hookSpecificOutput"]["additionalContext"]


def test_brief_lists_uncovered_stack():
    proj, home = tmpdir(), tmpdir()
    write(os.path.join(proj, "package.json"), json.dumps({"dependencies": {"drizzle-orm": "1"}}))
    ctx = brief(proj, home)
    assert "Stack technologies with no installed skill: Drizzle." in ctx and "/eos:learn" in ctx, ctx


def test_brief_skips_recorded_and_off():
    proj, home = tmpdir(), tmpdir()
    write(os.path.join(proj, "package.json"), json.dumps({"dependencies": {"drizzle-orm": "1"}}))
    assert "/eos:learn" not in brief(proj, home, env={"EOS_LEARN": "off"})
    write(os.path.join(proj, "CLAUDE.md"), "## eos learnings\n- Drizzle → no vetted skill (2026-11-29)\n")
    assert "/eos:learn" not in brief(proj, home)


def test_brief_puts_claude_codes_own_skills_first():
    proj, home = tmpdir(), tmpdir()
    assert "`security-review` first" in brief(proj, home)
    assert "frontend-design" not in brief(proj, home)
    write(os.path.join(proj, "package.json"), json.dumps({"dependencies": {"react": "19"}}))
    assert "load `frontend-design` first" in brief(proj, home), brief(proj, home)


# ---------- Deferred minors from the final review ----------

def test_hook_names_every_command():
    ctx = nudge("a SvelteKit page with Drizzle", home=tmpdir())
    assert "/eos:learn SvelteKit" in ctx and "/eos:learn Drizzle" in ctx, ctx


def test_hook_silent_when_prompt_is_learn_command():
    assert nudge("/eos:learn Drizzle", home=tmpdir()) == ""


def test_hook_prints_even_if_state_cannot_be_saved():
    home = tmpdir()
    os.makedirs(os.path.join(home, "eos-learn-state.json.%d.tmp" % 0), exist_ok=True)
    os.makedirs(os.path.join(home, "eos-learn-state.json"))  # a directory: loading and saving both fail
    assert "/eos:learn Drizzle" in nudge("add a Drizzle migration", home=home)


def test_recorded_reads_dot_claude_claude_md():
    proj = tmpdir()
    write(os.path.join(proj, ".claude", "CLAUDE.md"), "## eos learnings\n- Drizzle → declined (2026-11-29)\n")
    assert recorded(proj) == {"Drizzle"}, recorded(proj)


def test_recorded_survives_non_utf8_locale():
    home, proj = tmpdir(), tmpdir()
    write(os.path.join(proj, "CLAUDE.md"), "## eos learnings\n- Drizzle → declined (2026-11-29)\n")
    env = {"LC_ALL": "C", "LANG": "C", "PYTHONUTF8": "0", "PYTHONCOERCECLOCALE": "0"}
    assert nudge("add a Drizzle migration", cwd=proj, home=home, env=env) == ""


def test_plugin_skills_come_from_installed_plugins_only():
    home = tmpdir()
    live = os.path.join(home, "plugins", "cache", "mk", "orm", "2.0.0")
    os.makedirs(os.path.join(live, "skills", "databases", "drizzle-kit"))  # nested one level deeper
    write(os.path.join(live, "skills", "databases", "drizzle-kit", "SKILL.md"), "---\nname: drizzle-kit\n---\n")
    os.makedirs(os.path.join(home, "plugins", "cache", "mk", "old", "0.1.0", "skills", "svelte-old"))  # stale
    write(os.path.join(home, "plugins", "installed_plugins.json"),
          json.dumps({"version": 2, "plugins": {"orm@mk": [{"scope": "user", "installPath": live}]}}))
    os.environ["CLAUDE_CONFIG_DIR"] = home
    names = installed_skill_names(None)
    assert covered("Drizzle", names) and not covered("Svelte", names), names


def test_brief_and_hook_share_session_state():
    proj, home = tmpdir(), tmpdir()
    write(os.path.join(proj, "package.json"), json.dumps({"dependencies": {"drizzle-orm": "1"}}))
    e = {**os.environ, "CLAUDE_CONFIG_DIR": home, "CLAUDE_PROJECT_DIR": proj, "EOS_UPDATE_CHECK": "off"}
    r = subprocess.run([sys.executable, BRIEF], input=json.dumps({"cwd": proj, "session_id": "same"}),
                       capture_output=True, text=True, env=e, timeout=10)
    assert "/eos:learn" in r.stdout, r.stdout
    assert nudge("add a Drizzle migration", session="same", cwd=proj, home=home) == ""


TESTS = [v for k, v in sorted(globals().items()) if k.startswith("test_")]

if __name__ == "__main__":
    saved = os.environ.get("CLAUDE_CONFIG_DIR")
    for t in TESTS:
        t()
        if saved is None:
            os.environ.pop("CLAUDE_CONFIG_DIR", None)
        else:
            os.environ["CLAUDE_CONFIG_DIR"] = saved
    print(f"learn: all checks passed ({len(TESTS)})")
