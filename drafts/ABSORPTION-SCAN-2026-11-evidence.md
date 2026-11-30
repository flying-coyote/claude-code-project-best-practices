# Absorption sweep inputs, 2026-11

Evidence gathered during the 2026-11-27 source round that bears on an advance trigger in
`ABSORPTION-MAP.md`. This file rules on nothing. The Phase F sweep reads it, opens the
sources marked unread, and records its own rulings in the map.

Read marks: **read** means the page was opened at its publisher on the date given and the
quoted words were found there. **abstract** means only the abstract was read. **unread**
means nobody in this round opened it.

| Map row | Evidence | Source and tier | Read mark | Question for the sweep |
|---|---|---|---|---|
| `model-migration-anti-patterns.md` (retire-toward) | The Fable 5.2 prompting guide has a section "Review prompts and harnesses designed for earlier models" listing seven practices to reconsider | Anthropic prompting guide, Tier A | read 2026-11-29 | Does the first-party guide now carry the remediation half, so the doc can keep only its matrix and measured probe rows? |
| `model-migration-anti-patterns.md` | Alias changes in v2.1.332: `sonnet` on Agent Platform and Foundry means Sonnet 5.5, Foundry's `opus` means Opus 5.5, `sonnet` on Bedrock stays Sonnet 4.5, and on Bedrock Mantle it means Sonnet 5 | Claude Code changelog, Tier A | read 2026-11-29 | Is a per-provider alias note in scope for the retained matrix? |
| `ai-tool-vetting.md` (none found as a whole) | `/status` lists "broken agent, skill, command and output style files, keybinding errors, an unavailable sandbox, ignored permission settings and hook matchers that never match" (v2.1.327); a "Marketplace auto-update" row (v2.1.329); `PreSkillShellCommand` hook event (v2.1.332) | Claude Code changelog, Tier A | read 2026-11-29 | Three more first-party components. Does the count of first-party parts change the "none found as a whole" reading? |
| `ai-tool-vetting.md` | Vendor security advisory list for Claude Code, 36 advisories on 2026-11-29 | GitHub advisory API, Tier A | list read 2026-11-29; descriptions of three advisories read through the API | Should the list be a tracked source with its own cadence row? (A weekly row was added 2026-11-29; see PLAN.md Review Cadence) |
| `plugins-and-extensions.md` | Skills delivered by MCP servers (beta), shown as `server:skill` (v2.1.332) | Claude Code changelog, Tier A | read 2026-11-29 | Does this move the skills-against-MCP comparison the doc keeps? |
| `safety-and-sandboxing.md` (none found) | OWASP "Secure Coding with AI Cheat Sheet", 14 sections, including Agent Runtime Sandboxing, Rules Files and Persistent Steering, and CI/CD Agents and Confused Deputy Risk | OWASP, Tier A | section list and Sections 10, 11 and 13 read 2026-11-29 | Is a standards-body cheat sheet the "community security hub" the trigger names, or a source the doc cites? |
| `secure-code-generation.md` | Same cheat sheet, Sections 1, 2, 8 and 10 by title | OWASP, Tier A | titles only | Overlap with the upstream the row already names |
| `harness-engineering.md` (follow) | One controlled result: 178 acceptance tests, 10 paired runs per model, harness on and off. The stronger model was accepted 10 of 10 either way; the cheaper model 3 of 10 without the harness and 10 of 10 with it | Jain, martinfowler.com, 2026-10-13, Tier B | read 2026-11-29, figures confirmed | Evidence for the row's delta, not for a lane change. Both models are non-Anthropic |
| `orchestration-comparison.md` (none found) | Controlled study of parallel subagents on and off, 354 tasks, three agents | Li et al., arXiv:2610.10263, Tier B | Tables 1, 3 and 4 and Section 6.2 read 2026-11-29 | A preprint is not an absorber. Does it change "measured overhead" from a kept delta to a cited one? |
| `claude-md-progressive-disclosure.md` (follow) | Controlled result that context files did not generally raise task success and raised cost | Gloaguen et al., arXiv:2602.11988v3, Tier B | abstract, re-read 2026-11-29 | Full read before the sweep leans on it |
| `agent-evaluation.md` (follow) | The Claude Code team's account of its verification practice | Osmani, claude.dev, 2026-11-16, Tier B for practice | read 2026-11-29; the page's metadata names Anthropic as publisher | Does a first-party blog on claude.dev count as a canon post for this row, and should practice described there be graded A under Decision 15? |
| `behavioral-insights.md` (follow) | Fable 5.2 prompting guide states behaviours that touch three of the doc's quantified rows | Anthropic prompting guide, Tier A and C | read 2026-11-29 | Pointer rows added to the doc 2026-11-29; the canon-liveness check for this row is unread |

**Not opened in this round, so the sweep starts them cold:** liveness of the seven
followed canons named in the docs' `follows:` fields; releases of the community projects
the map lists as advance-trigger or verified-negative absorbers; the standalone watched
entity below the map's table; the Fable 5.2 and Opus 5.5 system cards.

The map's row Verified dates are 2026-07-16 for 14 rows, with the rest re-dated
individually between 2026-08-13 and 2026-11-03 (counted 2026-11-29); the last full
sweep is the 2026-07-16 one.
