#!/usr/bin/env python3
"""Tests for check-measurement-expiry.py output safety (added 2026-11-29).

The scheduled CI run prints the script's issue-body preview into a public
Actions log. A claim's `source` field is written for a maintainer and can name
local paths or private repositories, so by default the script must not print
it. These checks plant a marker in the source fields of an expired, an
expiring and a frozen claim and assert:

1. a default run never prints the marker, and still exits 1 on the expired claim;
2. a --verbose run does print it, so the check can tell the flag works;
3. a default run still prints the claim text and the file name, so the report
   stays usable;
4. a file whose frontmatter does not parse is reported without quoting the
   broken line, since a YAML error message carries a snippet of it.

Run: python3 scripts/test-check-measurement-expiry.py
"""
import datetime as dt
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "check-measurement-expiry.py"
MARKER = "PLANTED-SOURCE-MARKER-7f3a"


def run(directory, *extra):
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--patterns-dir", str(directory), *extra],
        capture_output=True, text=True,
    )
    return proc.returncode, proc.stdout + proc.stderr


def main():
    today = dt.date.today()
    expired = (today - dt.timedelta(days=5)).isoformat()
    soon = (today + dt.timedelta(days=5)).isoformat()
    failures = []
    with tempfile.TemporaryDirectory() as tmp:
        doc = Path(tmp) / "planted.md"
        doc.write_text(
            "---\n"
            "measurement-claims:\n"
            f'  - claim: "Expired planted claim"\n'
            f'    source: "{MARKER} expired"\n'
            f'    date: "2020-01-01"\n'
            f'    revalidate: "{expired}"\n'
            f'  - claim: "Expiring planted claim"\n'
            f'    source: "{MARKER} expiring"\n'
            f'    date: "2020-01-01"\n'
            f'    revalidate: "{soon}"\n'
            f'  - claim: "Frozen planted claim"\n'
            f'    source: "{MARKER} frozen"\n'
            f'    date: "2020-01-01"\n'
            f"    revalidate: never\n"
            "---\n\nBody.\n",
            encoding="utf-8",
        )

        code, out = run(tmp)
        if MARKER in out:
            failures.append("default run printed a source field")
        if code != 1:
            failures.append(f"default run exited {code}, expected 1 on an expired claim")
        for needed in ("Expired planted claim", "Frozen planted claim", "planted"):
            if needed not in out:
                failures.append(f"default run lost {needed!r} from its report")

        code, out = run(tmp, "--changed-files")
        if MARKER in out:
            failures.append("report-only run (the scheduled CI path) printed a source field")
        if code != 0:
            failures.append(f"report-only run exited {code}, expected 0")

        code, out = run(tmp, "--verbose")
        if out.count(MARKER) < 3:
            failures.append("--verbose did not print all three source fields")

    with tempfile.TemporaryDirectory() as tmp:
        broken = Path(tmp) / "broken.md"
        broken.write_text(
            "---\n"
            "measurement-claims:\n"
            '  - claim: "Broken planted claim"\n'
            f'    source: "closed early" {MARKER} breaks the YAML here\n'
            f'    revalidate: "{expired}"\n'
            "---\n\nBody.\n",
            encoding="utf-8",
        )
        code, out = run(tmp)
        if MARKER in out:
            failures.append("a YAML error message printed part of a source field")
        if code != 1 or "broken.md" not in out:
            failures.append(f"unreadable frontmatter was not reported as an error (exit {code})")

    if failures:
        for f in failures:
            print(f"FAIL: {f}")
        return 1
    print("All 4 output-safety checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
