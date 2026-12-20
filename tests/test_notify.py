#!/usr/bin/env python3
"""notify hook: silent unless EOS_NOTIFY=on (and only ever on macOS).

Run: python3 tests/test_notify.py
"""
import json
import os
import stat
import subprocess
import sys
import tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
NOTIFY = os.path.join(ROOT, "plugins", "eos", "hooks", "notify.py")


def run(env_value):
    """Run the hook with a fake `osascript` first on PATH; return True if the hook called it."""
    bindir = tempfile.mkdtemp(prefix="eos-notify-")
    marker = os.path.join(bindir, "called")
    fake = os.path.join(bindir, "osascript")
    with open(fake, "w") as f:
        f.write('#!/bin/sh\necho called > "%s"\n' % marker)
    os.chmod(fake, os.stat(fake).st_mode | stat.S_IEXEC)
    env = {k: v for k, v in os.environ.items() if k != "EOS_NOTIFY"}
    env["PATH"] = bindir + os.pathsep + env.get("PATH", "")
    if env_value is not None:
        env["EOS_NOTIFY"] = env_value
    r = subprocess.run([sys.executable, NOTIFY], input=json.dumps({"message": "hi", "cwd": "/tmp/app"}),
                       capture_output=True, text=True, env=env, timeout=10)
    assert r.returncode == 0, r.stderr
    return os.path.exists(marker)


def test_silent_by_default():
    assert run(None) is False


def test_silent_when_off():
    assert run("off") is False


def test_on_notifies_on_macos_only():
    assert run("on") is (sys.platform == "darwin")


TESTS = [v for k, v in sorted(globals().items()) if k.startswith("test_")]

if __name__ == "__main__":
    for t in TESTS:
        t()
    print(f"notify: all checks passed ({len(TESTS)})")
