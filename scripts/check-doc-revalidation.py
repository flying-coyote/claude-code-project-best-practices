#!/usr/bin/env python3
"""Report analysis docs whose frontmatter `revalidate-by` date has passed.

Report mode only: exits 0 unless --strict is given. Prints file, date and days
overdue, oldest first. It never prints source fields or body text, so the
output is safe to put in a public issue body.
"""
import argparse
import datetime as dt
import re
import sys
from pathlib import Path

FIELD = re.compile(r'^revalidate-by:\s*["\']?([^"\'\s#]+)', re.M)


def frontmatter(text):
    if not text.startswith("---"):
        return ""
    end = text.find("\n---", 3)
    return text[: end if end != -1 else 0]


def scan(directory, today):
    overdue, missing, unreadable = [], [], []
    files = sorted(Path(directory).glob("*.md"))
    for path in files:
        match = FIELD.search(frontmatter(path.read_text(encoding="utf-8")))
        if not match:
            missing.append(path.name)
            continue
        try:
            due = dt.date.fromisoformat(match.group(1))
        except ValueError:
            unreadable.append((path.name, match.group(1)))
            continue
        if due < today:
            overdue.append((due, (today - due).days, path.name))
    return files, sorted(overdue), missing, unreadable


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", default="analysis")
    ap.add_argument("--today", help="YYYY-MM-DD, for tests")
    ap.add_argument("--strict", action="store_true", help="exit 1 when anything is overdue")
    args = ap.parse_args()
    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    files, overdue, missing, unreadable = scan(args.dir, today)
    if not files:
        print(f"ERROR: no .md files under {args.dir}; refusing to report clean on nothing")
        return 2
    print("<!-- doc-revalidation-report -->")
    print(f"Scanned {len(files)} files under {args.dir} on {today}: "
          f"{len(overdue)} overdue, {len(missing)} with no revalidate-by, "
          f"{len(unreadable)} with an unreadable date.")
    if overdue:
        print("\n| Doc | revalidate-by | Days overdue |\n|---|---|---|")
        for due, days, name in overdue:
            print(f"| {name} | {due} | {days} |")
    for name in missing:
        print(f"- no revalidate-by: {name}")
    for name, raw in unreadable:
        print(f"- unreadable date in {name}: {raw!r}")
    if unreadable:
        return 2
    return 1 if (overdue and args.strict) else 0


if __name__ == "__main__":
    sys.exit(main())
