#!/usr/bin/env python3
"""UserPromptSubmit: when the prompt names a technology no installed skill covers, tell the agent to run
/eos:learn before the domain work. Silent otherwise. Never blocks or fails the prompt.

Once per technology per session; never again once the project's CLAUDE.md records a decision under
`## eos learnings`. Off: EOS_LEARN=off, or {"learn": "off"} in <project>/.claude/eos.json.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MAX_TECHS = 2
MAX_SESSIONS = 50


def state_path():
    return os.path.join(os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude"),
                        "eos-learn-state.json")


def load_state():
    try:
        with open(state_path()) as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save_state(state):
    keep = dict(list(state.items())[-MAX_SESSIONS:])
    tmp = state_path() + ".tmp"
    with open(tmp, "w") as f:
        json.dump(keep, f)
    os.replace(tmp, state_path())


def message(techs):
    names = " and ".join(techs)
    pronoun = "it" if len(techs) == 1 else "them"
    return (f"[Engineering OS] No installed skill covers {names}. Before the domain work, run /eos:learn {techs[0]} "
            f"(find, vet, ask the user once, record the choice in CLAUDE.md). "
            f"Skip it if the user only mentioned {pronoun} in passing.")


def main():
    from _eos import project_config, read_input
    from _learn import covered, installed_skill_names, mentioned, recorded

    if os.environ.get("EOS_LEARN", "").lower() == "off":
        return
    data = read_input()
    cwd = data.get("cwd") or os.getcwd()
    root = os.environ.get("CLAUDE_PROJECT_DIR") or cwd
    if str(project_config(cwd).get("learn", "")).lower() == "off":
        return
    techs = mentioned(data.get("prompt", ""))
    if not techs:
        return
    root = root if os.path.isdir(root) else None
    skills = installed_skill_names(root)
    done = recorded(root)
    state = load_state()
    session = str(data.get("session_id") or "")
    seen = set(state.get(session, []))
    fresh = [t for t in techs if t not in seen and t not in done and not covered(t, skills)][:MAX_TECHS]
    if not fresh:
        return
    state.pop(session, None)
    state[session] = sorted(seen | set(fresh))
    save_state(state)
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": message(fresh)}}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
