#!/usr/bin/env python3
"""eos validate: one skill folder checked against the Agent Skills spec and its eval files.

Run: python3 tests/test_validate.py
"""
import importlib.machinery
import importlib.util
import json
import os
import tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
_loader = importlib.machinery.SourceFileLoader("eos_cli", os.path.join(ROOT, "bin", "eos"))
_spec = importlib.util.spec_from_loader("eos_cli", _loader)
eos = importlib.util.module_from_spec(_spec)
_loader.exec_module(eos)

QUERIES = [{"query": "q%d" % i, "should_trigger": i % 2 == 0} for i in range(16)]
CASES = [{"id": 1, "prompt": "do a thing with data/in.csv", "expected_output": "a chart"},
         {"id": 2, "prompt": "do it with no file", "expected_output": "asks for the file"}]


def make(name="demo", fm=None, body="# demo\n", cases=CASES, queries=QUERIES, files=None):
    """Write a skill folder and return its path. `cases` / `queries` set to None leave that file out."""
    sdir = os.path.join(tempfile.mkdtemp(prefix="eos-validate-"), name)
    os.makedirs(os.path.join(sdir, "evals"))
    with open(os.path.join(sdir, "SKILL.md"), "w") as f:
        f.write("---\n%s\n---\n\n%s" % (fm or 'name: %s\ndescription: "Does a thing. Use when asked."' % name, body))
    if cases is not None:
        with open(os.path.join(sdir, "evals", "evals.json"), "w") as f:
            json.dump({"skill_name": name, "evals": cases}, f)
    if queries is not None:
        with open(os.path.join(sdir, "evals", "eval_queries.json"), "w") as f:
            json.dump(queries, f)
    for rel, text in (files or {}).items():
        os.makedirs(os.path.dirname(os.path.join(sdir, rel)), exist_ok=True)
        with open(os.path.join(sdir, rel), "w") as f:
            f.write(text)
    return sdir


def errors(sdir):
    return eos.check_skill(sdir, os.path.basename(sdir))[0]


def has(errs, text):
    assert any(text in e for e in errs), "expected an error containing %r, got %r" % (text, errs)


def test_good_skill_passes():
    sdir = make(body="# demo\n\nRead [`references/api.md`](references/api.md) when the API errors.\n",
                files={"references/api.md": "# api\n"})
    assert errors(sdir) == [], errors(sdir)


def test_name_must_match_directory_and_spec():
    has(errors(make(fm='name: other\ndescription: "x. Use when y."')), "!= directory")
    has(errors(make(name="pdf--tools")), "single hyphens")
    has(errors(make(name="Demo")), "single hyphens")


def test_description_limit_is_an_error():
    has(errors(make(fm='name: demo\ndescription: "%s"' % ("x" * 1025))), "limit is 1024")
    assert errors(make(fm='name: demo\ndescription: "%s"' % ("x" * 1024))) == []


def test_skill_md_line_limit():
    has(errors(make(body="line\n" * 500)), "limit is 500")


def test_links_must_exist_and_stay_inside_the_skill():
    has(errors(make(body="See [tip](tips/missing.md).\n")), "missing file: tips/missing.md")
    has(errors(make(body="See [tip](../other/tips/x.md).\n")), "outside the skill folder")
    # web links, anchors and links shown inside code samples are not file references
    ok_body = "[site](https://example.com) [top](#demo)\n\n```\n- claim [source](url)\n```\n"
    assert errors(make(body=ok_body)) == []


def test_empty_directory_is_an_error():
    sdir = make()
    os.makedirs(os.path.join(sdir, "references"))
    has(errors(sdir), "references/ is an empty directory")


def test_eval_files_are_required():
    has(errors(make(cases=None)), "evals/evals.json missing")
    has(errors(make(queries=None)), "evals/eval_queries.json missing")
    has(errors(make(cases=[])), "need at least 2")
    has(errors(make(queries=[])), "need at least 8 of each")


def test_eval_case_shape():
    has(errors(make(cases=[CASES[0], dict(CASES[0])])), "id missing or repeated")
    has(errors(make(cases=[CASES[0], {"id": 2, "prompt": "p", "expected_output": ""}])), "expected_output must be")
    has(errors(make(cases=[CASES[0], dict(CASES[1], files=["evals/files/in.csv"])])), "input file")
    has(errors(make(cases=[CASES[0], dict(CASES[1], assertions=["ok", ""])])), "assertions must be")
    with_file = make(cases=[CASES[0], dict(CASES[1], files=["evals/files/in.csv"], assertions=["has 3 rows"])],
                     files={"evals/files/in.csv": "a,b\n"})
    assert errors(with_file) == [], errors(with_file)


def test_trigger_queries_shape_and_balance():
    has(errors(make(queries=QUERIES[:8] + [{"query": "x"}])), "should_trigger")
    has(errors(make(queries=QUERIES + [QUERIES[0]])), "repeated query")
    lopsided = [{"query": "q%d" % i, "should_trigger": i < 14} for i in range(16)]
    has(errors(make(queries=lopsided)), "need at least 8 of each")


def test_user_invoked_skill_needs_no_trigger_queries():
    fm = 'name: demo\ndescription: "x. Run as /demo."\ndisable-model-invocation: true'
    assert errors(make(fm=fm, queries=None)) == []


def test_trigger_runs_cannot_act_and_read_the_verdict():
    """A fake `claude` records its arguments and prints one event, so no model is called."""
    bindir = tempfile.mkdtemp(prefix="eos-fake-claude-")
    log = os.path.join(bindir, "args.json")
    fake = os.path.join(bindir, "claude")
    with open(fake, "w") as f:
        f.write("#!/usr/bin/env python3\nimport json, os, sys\n"
                "json.dump(sys.argv[1:], open(%r, 'w'))\nprint(os.environ['FAKE_EVENT'])\n" % log)
    os.chmod(fake, 0o755)

    def verdict(event):
        os.environ["FAKE_EVENT"] = json.dumps(event)
        return eos.skill_triggered("q", {"demo", "eos:demo"}, timeout=20)

    def loads(skill):
        return {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Skill", "input": {"skill": skill}}]}}

    old = os.environ["PATH"]
    os.environ["PATH"] = bindir + os.pathsep + old
    try:
        assert verdict(loads("eos:demo")) is True
        assert verdict({"type": "result", "subtype": "success"}) is False
        assert verdict({"type": "result", "subtype": "error_max_turns", "is_error": True}) is False
        assert verdict({"type": "result", "subtype": "success", "is_error": True}) is None
    finally:
        os.environ["PATH"] = old
        del os.environ["FAKE_EVENT"]
    with open(log) as f:
        args = json.load(f)
    assert "--strict-mcp-config" in args, args
    assert args[args.index("--permission-mode") + 1] == "dontAsk", args
    assert args[args.index("--disallowedTools") + 1] == "Bash,Write,Edit,NotebookEdit", args


def test_shipped_skills_pass():
    sroot = os.path.join(ROOT, "plugins", "eos", "skills")
    for s in sorted(os.listdir(sroot)):
        sdir = os.path.join(sroot, s)
        if os.path.isdir(sdir) and not s.endswith("-workspace"):
            errs, _ = eos.check_skill(sdir, s)
            assert errs == [], (s, errs)


TESTS = [v for k, v in sorted(globals().items()) if k.startswith("test_")]

if __name__ == "__main__":
    for t in TESTS:
        t()
    print(f"validate: all checks passed ({len(TESTS)})")
