# Scripts

Written 2026-08-29. Until then there was **no marker anywhere** saying which of
these run automatically and which are operator-invoked — a 2026-06 self-audit
asked for one and it was never added. The gap matters in both directions: a
reader can assume a script is guarding something when nothing calls it, or
assume it is inert when its output is committed content.

| Script | Runs automatically? | Output |
|---|---|---|
| [`measure-link-reachability.py`](measure-link-reachability.py) | **Yes**: `check-internal-links` job, every PR that changes Markdown, a workflow or a script (the job's `scope` step; since 2026-11-29 the job reports on every PR and skips the work otherwise) | stdout only; the job gates on the `dangling` count. Its own job since 2026-08-29 — it used to sit behind a 7–15 min external scan inside `check-links` |
| [`test-measure-link-reachability.py`](test-measure-link-reachability.py) | **Yes** — `test-instruments` job | 11 checks, ~2m20s |
| [`test-close-superseded-workflow.js`](test-close-superseded-workflow.js) | **Yes** — `test-instruments` job | prints its own total (44 at time of writing), instant |
| [`check-measurement-expiry.py`](check-measurement-expiry.py) | **Yes** — `test-instruments` job, since 2026-08-29 (manual-only before that) | exits 1 on expired claims, 0 otherwise; expiring-soon is printed, not failed. `--create-issue` writes a gitignored file nothing reads. Prints claim, file, dates and days only; source fields only with `--verbose` (2026-11-29), because the scheduled run's output is a public log |
| [`test-check-measurement-expiry.py`](test-check-measurement-expiry.py) | **Yes**: `test-instruments` job, since 2026-11-29 | 4 checks: a planted source-field marker must not appear in a default or report-only run or in a YAML error message, and must appear with `--verbose` |
| [`test-hooks.py`](test-hooks.py) | **Yes**: `test-instruments` job, since 2026-11-29 | 17 checks on `session-start.sh`, `post-tool-use.sh` and `stop-doc-check.sh` in a throwaway repo (documented multi-line payload with no trailing newline; exit 0; the line each hook exists to print; all three also run from another directory; unpushed commits counted against a feature branch's own upstream through a throwaway bare remote). First run 2026-11-29: all 11 passed, and a copy of `stop-doc-check.sh` with its `cd "$PROJECT_ROOT"` removed failed the other-directory check, so the test can fail. The six added 2026-11-30 failed four times against the hooks as they stood and found two defects, both fixed the same day: `session-start.sh` read the current directory, so on a compact, clear or resume after a `cd` it reported no repository, and `stop-doc-check.sh` compared every branch with `origin/master` and advised `git push origin master` from a feature branch. `credential-scan.sh` is not covered here: it is the control hook, and its `onFailure: "block"` and path change are pending an owner edit of `.claude/settings.json` |
| [`check-doc-revalidation.py`](check-doc-revalidation.py) | **Report only**: weekly review. The `test-instruments` job runs only its planted-defect test, never a corpus report, so no doc date can block a PR. A scheduled job that keeps one standing issue (found by the `<!-- doc-revalidation-report -->` marker) is not written yet | file, date and days overdue; exits 0 unless `--strict`; exits 2 on an empty scan or an unreadable date |
| [`graphify_footer_inject.py`](graphify_footer_inject.py) | **No** — operator-run generator | **Committed content.** Emits the `<!-- graphify-footer:start -->` blocks in **20 of 26** `analysis/` docs |
| [`graphify_contradiction_lint.py`](graphify_contradiction_lint.py) | **No** — advisory, operator-run | stdout only; no committed output anywhere |
| [`list-declared-gaps.py`](list-declared-gaps.py) | **No** — weekly review step 5d, operator-run | stdout or `--json`; enumerates the `**Needs**:` gap declarations in `analysis/` |
| [`../automation/generate_index.py`](../automation/generate_index.py) | **Yes** — `.claude/hooks/post-tool-use.sh` on structure change | Rewrites `INDEX.md` |

## The two that look alike and are not

The 2026-06 self-audit grouped `graphify_footer_inject.py` and
`graphify_contradiction_lint.py` together and proposed marking both *"reference
pattern, not run in CI"*. **That would have been wrong for the first one.**

`graphify_footer_inject.py` is not a reference pattern. Its output is live,
committed corpus content, and it was bug-fixed at source on 2026-08-28
(`6b62c7e`) precisely because the links it emitted were not resolving — it had
rendered repo-root-relative targets into files under `analysis/`, so
`analysis/foo.md` inside an `analysis/` doc resolved to `analysis/analysis/foo.md`.
That single defect accounted for 54 of the corpus's root-relative links. Telling
a reader to ignore it would point them away from a script that actively produces
a fifth of the pointer graph.

`graphify_contradiction_lint.py` is the one that fits the description: nothing
calls it, nothing commits its output, and it is advisory by design.

Both require `graphify-out/graph.json`, which is **not** in the repo — running
`graphify` is an egress decision (see
[`analysis/memory-systems-archetype-recommendations.md`](../analysis/memory-systems-archetype-recommendations.md)
§ Archetype C-EC). Without that file the lint now skips cleanly; it used to
print *"Skipping (no-op)"* and then scan anyway against an empty ground truth,
emitting 32 confident findings built from nothing.

## Before you assume a script guards something

Check whether a workflow actually **runs** it, not whether a workflow
**mentions** it. Until 2026-11-29 several of these appeared in `link-checker.yml`
only inside the `paths:` trigger list, meaning a change to them started CI, not
that CI executed them. The list is gone (the path test is now a step inside each
job), but the check below still applies to any workflow:

```bash
grep -rn "<script-name>" .github/workflows/*.yml    # mentions
grep -rn "python3 scripts/\|node scripts/" .github/workflows/*.yml    # invocations
```

That distinction is the whole reason this file exists.
