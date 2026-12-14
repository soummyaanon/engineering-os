#!/usr/bin/env python3
"""Decision table for the secret guard. Run: python3 tests/test_secret_guard.py (stdlib only)."""
import json
import os
import subprocess
import sys

GUARD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "plugins", "eos", "hooks", "secret_guard.py")
LIVE_KEY = "sk" + "_live_" + "51HabcdefghijklmnopqrstuvWXYZ"  # split so this file doesn't trip the guard itself

CASES = [
    # (file, content, permission mode, EOS_GUARD, expected)
    ("src/pay.ts", f'const k = "{LIVE_KEY}"', "default", None, "ask"),
    ("src/pay.ts", f'const k = "{LIVE_KEY}"', "acceptEdits", None, "ask"),
    ("src/pay.ts", 'const k = "' + "sk" + "_live_" + "x" * 24 + '"', "default", None, "pass"),  # placeholder
    (".env.local", f"STRIPE_KEY={LIVE_KEY}", "default", None, "pass"),                       # where it belongs
    # autonomous sessions asked for no prompts
    ("src/pay.ts", f'const k = "{LIVE_KEY}"', "auto", None, "pass"),
    ("src/pay.ts", f'const k = "{LIVE_KEY}"', "bypassPermissions", None, "pass"),
    ("src/pay.ts", f'const k = "{LIVE_KEY}"', "dontAsk", None, "pass"),
    # switches
    ("src/pay.ts", f'const k = "{LIVE_KEY}"', "auto", "strict", "ask"),
    ("src/pay.ts", f'const k = "{LIVE_KEY}"', "default", "auto", "pass"),
]


def decide(path, content, mode, setting):
    env = {k: v for k, v in os.environ.items() if k not in ("EOS_GUARD", "CLAUDE_PROJECT_DIR")}
    env["EOS_RECEIPTS"] = "off"
    if setting:
        env["EOS_GUARD"] = setting
    payload = {"cwd": "/work/app", "permission_mode": mode,
               "tool_input": {"file_path": "/work/app/" + path, "content": content}}
    out = subprocess.run([sys.executable, GUARD], input=json.dumps(payload), capture_output=True, text=True, env=env).stdout
    return json.loads(out)["hookSpecificOutput"]["permissionDecision"] if out.strip() else "pass"


def main():
    failed = 0
    for path, content, mode, setting, want in CASES:
        got = decide(path, content, mode, setting)
        failed += got != want
        print(("ok   " if got == want else "FAIL ") + f"{want:4} got {got:4} | [{mode}/{setting or '-'}] {path}")
    print(f"\n{len(CASES) - failed}/{len(CASES)} passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
