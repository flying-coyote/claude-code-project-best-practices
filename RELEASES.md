# Releases

Each row freezes the audit content (`AUDIT-CONTEXT.md` and `analysis/`) at one commit.
The pinned prompt in `ONE-LINE-PROMPT.md` and `README.md` fetches from the content commit
of the newest row. The prompt commit is the next commit, which is why the prompt text is
one commit newer than the content it reads.

| Release | Date | Content commit (full SHA) | Prompt commit | Notes |
|---|---|---|---|---|
| 2026.11 | 2026-11-30 | `40a20a8e076438b228048716bb29c56b8371b292` | the commit that adds this row | First pinned release: #1022, #1023 and #1024 merged |

To cut a release: (1) commit the content, (2) copy that commit's full SHA into a new row
here and into both pinned prompt copies, (3) commit those three files together. Check
with `git cat-file -t <sha>` that the SHA names a commit on the default branch.
