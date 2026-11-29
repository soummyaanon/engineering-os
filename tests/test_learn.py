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
