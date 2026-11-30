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
- where it runs from: all three resolve the project root from their own path, so
  each is also run from an unrelated directory. session-start.sh read the current
  directory until 2026-11-30, which broke when SessionStart fired on compact,
  clear or resume after the session had changed directory;
- stop-doc-check.sh counts unpushed commits against the current branch's own
  upstream, never origin/master (fixed 2026-11-30; a pushed feature branch was
  reported as unpushed with the advice to push to master).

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

        # session-start.sh also fires mid-session (source "compact", "clear" or
        # "resume"), by which time the session may have changed directory. Added
        # 2026-11-30: before the fix it read whatever directory it was started
        # from and reported "Not in a git repository" here.
        code, out = run("session-start.sh", root, payload("SessionStart", source="compact"), elsewhere)
        check("session-start exits 0 from another directory", code == 0)
        check("session-start counts analysis docs from another directory",
              "Content: 1 analysis documents" in out)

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

        # stop-doc-check.sh, unpushed commits on a feature branch. Added
        # 2026-11-30: the hook compared HEAD with origin/master whatever branch was
        # checked out, so a feature branch already pushed to its own upstream was
        # reported as unpushed, with the advice "git push origin master".
        git(root, "checkout", "-q", "--", ".")
        with tempfile.TemporaryDirectory() as remote:
            git(Path(remote), "init", "-q", "--bare")
            git(root, "remote", "add", "origin", remote)
            git(root, "push", "-q", "origin", "master")
            git(root, "checkout", "-q", "-b", "feature")
            (root / "analysis" / "c.md").write_text("# C\n")
            git(root, "add", "-A")
            git(root, "commit", "-q", "-m", "feature work")
            git(root, "push", "-q", "-u", "origin", "feature")
            code, out = run("stop-doc-check.sh", root, payload("Stop", stop_hook_active=False), root)
            check("stop-doc-check exits 0 on a pushed feature branch", code == 0)
            check("stop-doc-check is silent about a feature branch its upstream already has",
                  "unpushed" not in out)
            (root / "analysis" / "d.md").write_text("# D\n")
            git(root, "add", "-A")
            git(root, "commit", "-q", "-m", "more feature work")
            code, out = run("stop-doc-check.sh", root, payload("Stop", stop_hook_active=False), root)
            check("stop-doc-check counts commits ahead of the branch's own upstream",
                  "1 unpushed commit" in out)
            check("stop-doc-check never advises pushing a feature branch to master",
                  "origin master" not in out)

    if failures:
        for f in failures:
            print(f"FAIL: {f}")
        return 1
    print(f"All {checks} hook checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
