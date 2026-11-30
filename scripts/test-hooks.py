#!/usr/bin/env python3
"""Tests for the repo's three non-credential hooks (added 2026-11-29).

session-start.sh, post-tool-use.sh and stop-doc-check.sh are conveniences, not
controls, so none of them should ever block a session. These checks run each one
against a throwaway git repository, fed a payload built from the documented hook
input fields (`hook_event_name`, `tool_name`, `tool_input`), and assert what the
checklist in analysis/safety-and-sandboxing.md ("Testing a hook that acts as a
control") asks of any hook:

- effect, not presence: each hook exits 0 and prints the line it exists to print;
- real payload shape and whole input: the payload is pretty-printed over several
  lines with no trailing newline, and the hook must still finish (a hook that
  reads one line, or waits on stdin, fails here by timing out);
- where it runs from: post-tool-use.sh and stop-doc-check.sh resolve the project
  root from their own path, so they are also run from an unrelated directory.
  session-start.sh reads the current directory, so it is run from the project
  root only, which is where Claude Code starts a session.

The throwaway repository carries a stub automation/generate_index.py, so the
real INDEX.md is never touched.

Run: python3 scripts/test-hooks.py
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HOOKS = Path(__file__).resolve().parent.parent / ".claude" / "hooks"
NAMES = ("session-start.sh", "post-tool-use.sh", "stop-doc-check.sh")
STUB_INDEX = '''from pathlib import Path
Path("INDEX.md").write_text("# Index\\n- analysis/a.md\\n")
'''


def payload(event, **extra):
    body = {"session_id": "test", "cwd": "/tmp", "hook_event_name": event, **extra}
    return json.dumps(body, indent=2)  # several lines, no trailing newline


def run(hook, root, stdin, cwd):
    proc = subprocess.run(
        ["bash", str(root / ".claude" / "hooks" / hook)],
        input=stdin, capture_output=True, text=True, cwd=cwd, timeout=20,
    )
    return proc.returncode, proc.stdout + proc.stderr


def git(root, *args):
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid",
               GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.invalid")
    subprocess.run(["git", *args], cwd=root, env=env, check=True, capture_output=True)


def main():
    failures = []
    checks = 0
    with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as elsewhere:
        root = Path(tmp)
        (root / ".claude" / "hooks").mkdir(parents=True)
        for name in NAMES:
            shutil.copy(HOOKS / name, root / ".claude" / "hooks" / name)
        (root / "analysis").mkdir()
        (root / "analysis" / "a.md").write_text("# A\n")
        (root / "automation").mkdir()
        (root / "automation" / "generate_index.py").write_text(STUB_INDEX)
        git(root, "init", "-q", "-b", "master")
        git(root, "add", "-A")
        git(root, "commit", "-q", "-m", "seed")

        def check(label, ok):
            nonlocal checks
            checks += 1
            if not ok:
                failures.append(label)

        # session-start.sh, from the project root
        code, out = run("session-start.sh", root, payload("SessionStart", source="startup"), root)
        check("session-start exits 0", code == 0)
        check("session-start prints the branch", "Branch: master" in out)
        check("session-start counts analysis docs", "Content: 1 analysis documents" in out)

        # post-tool-use.sh: first run regenerates, second run is a no-op
        pt = payload("PostToolUse", tool_name="Write",
                     tool_input={"file_path": str(root / "analysis" / "b.md"), "content": "x\ny"})
        code, out = run("post-tool-use.sh", root, pt, root)
        check("post-tool-use exits 0", code == 0)
        check("post-tool-use reports a regeneration", "INDEX.md automatically regenerated" in out)
        code, out = run("post-tool-use.sh", root, pt, elsewhere)
        check("post-tool-use exits 0 from another directory", code == 0)
        check("post-tool-use is silent when INDEX.md is unchanged", "regenerated" not in out)

        # stop-doc-check.sh: reports an uncommitted change, from another directory too
        (root / "analysis" / "a.md").write_text("# A changed\n")
        for where, label in ((root, "project root"), (Path(elsewhere), "other directory")):
            code, out = run("stop-doc-check.sh", root, payload("Stop", stop_hook_active=False), where)
            check(f"stop-doc-check exits 0 from the {label}", code == 0)
            check(f"stop-doc-check reports the uncommitted change from the {label}",
                  "uncommitted change" in out)

    if failures:
        for f in failures:
            print(f"FAIL: {f}")
        return 1
    print(f"All {checks} hook checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
