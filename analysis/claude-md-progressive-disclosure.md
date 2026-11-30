---
version-requirements:
  claude-code: "v2.1.0+"
version-last-verified: "2026-04-06"
measurement-claims:
  - claim: "CLAUDE.md sizes range from 42-209 lines across 6 repos, correlating with project complexity and domain sensitivity"
    source: "Direct analysis — 6 repository CLAUDE.md files. Frozen 2026-11-04: the two endpoints still on disk reproduce at their 2026-04-06 commits (service-framework 42 lines, research-hub 57), but review-pipeline (166) and sensor-health (112) are unreachable, so the range cannot be re-run in full. Dated snapshot; cite with its date."
    date: "2026-04-06"
    revalidate: never   # unrepeatable — 2 of 6 source repos unreachable
  - claim: "~150 instruction cap for CLAUDE.md is a practitioner heuristic from Boris Cherny, not a measured threshold; past it, he reports adherence falling below the ~80% baseline"
    source: "Boris Cherny interviews (March 2026) + behavioral-insights.md. Caveat added 2026-08-29: the doc this cites carries a standing re-measure flag on this exact threshold (behavioral-insights.md — Opus-era measurement, and an open Gap saying the cap for realistic prose instructions is still unlocated after two Fable ablation rounds that both hit ceiling). Asserting it here as 'validated' without that flag let a reader routed to this doc get the confident half of a claim the source doc hedges. Left expired 2026-11-04: the interview source cannot be re-checked cheaply and behavioral-insights.md still carries the re-measure flag. Disposed 2026-11-29: reworded from 'validated' to 'practitioner heuristic' and frozen, because an interview statement cannot be re-run; the open question is tracked as 'Gap: ~150 instruction cap' in behavioral-insights.md, and a measurement there would be a new claim."
    date: "2026-04-06"
    revalidate: never   # an interview statement cannot be re-run; see behavioral-insights.md Gaps
status: PRODUCTION
follows: "Claude Code first-party memory docs (https://code.claude.com/docs/en/memory, Tier A, verified 2026-11-03) plus the /doctor setup checks (https://code.claude.com/docs/en/skills#check-your-setup-with-/doctor) — cover the CLAUDE.md prescription: what to include, the under-200-lines target, imports, path-scoped rules, and an always-loaded to on-demand migration check. Bar status: passes Supported, GA and Citeable; held in follow rather than retire-toward because covers-substance is partial (first-party publishes the prescription, not measured sizing data). Delta kept here: the measured 42-209-line 6-repo dataset, the three-tier sizing rationale, the ~150-instruction boundary evidence (carrying its re-measure flag), and the path-scoped-rule load-condition note. Advance trigger: first-party or the AGENTS.md ecosystem publishing measured sizing or adherence data for instruction files."
last-verified: "2026-08-13"
evidence-tier: A
convergence: converged
applies-to-signals: [claude-md-size, claude-md-references, claude-md-missing, claude-md-vague-descriptors, session-edit-thrashing, session-repeated-instructions, repo-has-agents-md, agents-md-shadowed, claude-md-bytes]
revalidate-by: 2026-10-22
---

# CLAUDE.md Progressive Disclosure: How Project Context Scales

> **Following the first-party memory docs since 2026-11-03.** New coverage effort on CLAUDE.md sizing and disclosure prescription goes to tracking [the memory docs](https://code.claude.com/docs/en/memory) and `/doctor`, not growing this doc. Delta kept: the measured 42–209-line 6-repo dataset, the three-tier rationale, the ~150-instruction boundary evidence and the path-scoped-rule load condition.
>
> **Collapsed 2026-07-10 (Reduction Phase 4).** The prescription is now first-party (official CLAUDE.md guidance: include/exclude table, imports, child files, "prune ruthlessly"; /init). Kept delta: the portfolio's measured 42–209-line data and the ~150-line boundary evidence.

**Evidence Tier**: Mixed (A-B) — Direct observation across 6 repos (Tier A), the ~150-instruction cap as Boris Cherny's practitioner heuristic (Tier B, observed, not measured)

## Purpose

This document tracks how CLAUDE.md size scales with project complexity, based on direct observation across 6 repositories. What remains here is the measured portfolio: the 42-209 line size range across six repos, and the ~150-instruction adherence boundary reported by Boris Cherny.

---

## Three Maturity Tiers

### Tier 1: Minimal (42-57 lines)

**Examples**: lakehouse-demo (55 lines), service-framework (42 lines), research-hub (57 lines)

**Sections**: Project overview, quick reference commands, key files, git workflow

**When appropriate**: Demos, reference implementations, lightweight services, knowledge management. The project has clear boundaries and the agent doesn't need extensive guardrails.

**Typical structure**:

```markdown
# Project Name
One-paragraph description.

## Commands
- `npm run build` — Build project
- `pytest tests/` — Run tests

## Key Files
- `src/main.py` — Entry point
- `config/settings.yaml` — Configuration

## Git Workflow
Commit prefixes: feat:, fix:, docs:
```

### Tier 2: Resource Map (99-112 lines)

**Examples**: sensor-health (112 lines)

**Sections**: Commands, critical query parameters, resource map (organized by directory: scripts/, lib/, config/, data/, tests/, docs/), environment variables, known gotchas, workflow

**When appropriate**: Data pipelines, monitoring systems, projects with multiple entry points and domain-specific conventions. The agent needs to know where things are and what conventions to follow, but doesn't handle sensitive data.

**Key addition over Tier 1**: The **resource map** — a structured directory of what's where, organized by function rather than alphabetically. This prevents the agent from spending tokens exploring the filesystem.

### Tier 3: Rules + Security (166-209 lines)

**Examples**: review-pipeline (166 lines), siem-benchmark (209 lines)

**Sections**: Security boundaries (FIRST), architecture (pipeline steps, intake workflow, escalation triggers), key paths (extensive file list), relationship to other repos, rules, tests inventory

**When appropriate**: Production pipelines with sensitive data, complex multi-step architectures, projects with compliance requirements. The agent needs both domain context and hard constraints.

**Critical pattern**: review-pipeline opens with **"Security Boundaries — READ THIS FIRST"** before any other content. This front-loading ensures the agent encounters data isolation rules before it encounters any instructions that might tempt it to read raw customer data.

---

## Comparison Across 6 Repos

| Repository | Lines | Tier | First Section | Rules | Commands | Agents |
|-----------|-------|------|---------------|-------|----------|--------|
| service-framework | 42 | 1 | Status + service framework | 0 | 1 | 0 |
| lakehouse-demo | 55 | 1 | Project overview + OCSF pipeline | 0 | 4 | 0 |
| research-hub | 57 | 1 | Knowledge management lifecycle | 5 | 0 | 0 |
| sensor-health | 112 | 2 | Commands + critical parameters | 4 | 0 | 0 |
| review-pipeline | 166 | 3 | **Security Boundaries** | 4 | 0 | 1 |
| siem-benchmark | 209 | 3 | Purpose + architecture | 0 | 4 | 0 |

### Disclosure Hierarchy Within Each File

Regardless of tier, a consistent ordering emerges:

1. **Lines 1-10**: Project identity + immediate action items (or security boundaries for sensitive projects)
2. **Lines 10-30**: Quick reference commands and critical parameters
3. **Lines 30-60**: Resource map (file organization, key modules)
4. **Lines 60+**: Specialized concerns (architecture detail, tests, integrations, gotchas)

---

## The ~150-Instruction Boundary

Boris Cherny's guidance (March 2026): Keep CLAUDE.md under ~150 instructions. Beyond this, adherence drops below the already-imperfect ~80% baseline.

---

## AGENTS.md Interop

AGENTS.md (agents.md) is the emerging cross-tool agent-config standard, stewarded by the Agentic AI Foundation under the Linux Foundation as of 2026, adopted across tens of thousands of repos and read by 20+ agents; Claude Code reads it only when no CLAUDE.md exists or when a CLAUDE.md imports it, with CLAUDE.md remaining the richer native format (Tier B, verified 2026-07-16). This doc's sizing/disclosure evidence applies to either file. Trigger to watch: the AGENTS.md ecosystem publishing data-backed sizing guidance would flip this doc's absorption row.

Update (2026-11-07, owner ruling): the shadowing case now has its own signal, `agents-md-shadowed`. With both files present Claude Code loads the CLAUDE.md files only (first-party memory docs, Tier A), so a project that keeps binding conventions in AGENTS.md and never imports it has those conventions silently absent from every session; project1 was in that state, with an 80-line, ~13KB `.claude/CLAUDE.md` claiming AGENTS.md "still binds" note edits. The import path resolves relative to the importing file, so the fix from `.claude/CLAUDE.md` is `@../AGENTS.md`, and `@AGENTS.md` there loads nothing without any error. The same pass added `claude-md-bytes` (over 12,000 bytes, a Tier D working threshold) because a line count alone passes long-line files.

Update (2026-08-19): the split-brain audit this doc's `repo-has-agents-md` signal feeds now covers files consumed by two runtimes in fact, because DeepSeek Harness (dsh v0.1, released 2026-08-13) natively discovers both AGENTS.md and CLAUDE.md, plus their `.local.md` overlays, from home and root-to-cwd, injecting them under a maxBytes budget that drops whole broader files before truncating the single most-specific one (Tier A, `packages/context/agent-instructions/README.md` in [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness), verified 2026-08-19). That budget mechanic is a second independent data point that instruction-file loading is budget-bounded, beside Claude Code's own memory-loading budget, and it is a reason split-brain drift between the two files now carries cross-runtime consequences, since a divergent pair is consumed by two harnesses rather than one.

---

## Currency (2026-08-13) — First-Party Adopts "Progressive Disclosure" by Name

Anthropic's ["The new rules of context engineering for Claude 5 generation models"](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models) (2026-07-24, Thariq Shihipar, Claude Code team) is a **first-party endorsement of this doc's core thesis**. Progressive disclosure is now a named, recommended shift in official guidance rather than an observed portfolio pattern.

**Source caveat — read the tier carefully.** This is a Tier A source (first-party, Anthropic-authored) but it is **mirror-verified 2026-08-13; direct fetch blocked** (claude.com/blog serves a login-wall redirect to our fetcher, so content was verified through an independent mirror rather than the primary URL). Quoted text below is verbatim via that mirror. Re-verify against the primary URL when it becomes fetchable before citing the quotes as settled.

**The headline claim**: "We removed over 80% of Claude Code's system prompt" for Opus 5 and Fable 5 "with no measurable loss on coding evals." Note the scope — that is Anthropic pruning *its own* system prompt for the Claude 5 generation, not a measured claim about user-authored CLAUDE.md files. It is directionally consistent with the ~150-instruction boundary above (less instruction text, no adherence penalty) but it does not re-measure it, and it does not license deleting 80% of a CLAUDE.md.

**The six named shifts** (paraphrased from the post):

| Shift | From | To |
|---|---|---|
| 1 | Rules | Judgment |
| 2 | Examples | Interface design |
| 3 | Upfront context | **Progressive disclosure** |
| 4 | Repetition | Single source of truth |
| 5 | Manual CLAUDE.md | Auto-memory |
| 6 | Simple specs | Rich references |

The post also recommends **`/doctor`** to audit and rightsize agent context — a first-party instrument for the sizing question this doc answers with measurement.

**Absorption reading (partial-absorption signal — flagged, not acted on).** Per this project's absorption discipline, first-party guidance that names and recommends the concept is exactly the trigger shape for a lane change: the *concept* half of this doc (why progressive disclosure, and shifts 3/4/6 in particular) is now carried first-party. What remains as this doc's delta is the part first-party does not carry: the **measured 42–209-line 6-repo dataset**, the three-tier sizing rationale derived from it, and the ~150-instruction adherence boundary. **Flagged for the next absorption sweep** — status, `follows:`, and lane frontmatter are deliberately left unchanged here; that call belongs to the sweep, not to a currency note.

### Model-side interaction — the reference-enforcement warning gains a counterpoint

Shifts 3 and 5 (progressive disclosure, auto-memory) presuppose a model that **follows references reliably** — a CLAUDE.md that points at `rules/data-isolation.md` is only progressive disclosure if the pointer actually gets followed. That assumption is in direct tension with the Opus 4.7-era "references without read-enforcement" failure mode (Tier A, Anthropic migration guide — the row that cites this doc in [`model-migration-anti-patterns.md`](model-migration-anti-patterns.md)), where referenced files were frequently not read and mechanical enforcement was the remediation. Opus 4.8 softened it ("less likely to skip a tool call the task required") without eliminating it.

**Keep the mechanical-enforcement remediation** (PreToolUse hook or an explicit Read step) for any 100%-adherence requirement until re-measured on a Claude 5-family model. The strongest evidence in the other direction is still weak: the Fable-era probe found the reference-only arm read the fixture **4/4 without enforcement**, but that is recorded as **descriptive only** — the explicit-Read control was also 4/4 (saturated pair, zero within-study contrast), and it measures Fable, not Opus 5 or the Sonnet 5 default. Nothing in the Claude 5-generation guidance is a measurement of reference-following. Treat the first-party shift as a design direction, not as permission to drop enforcement on sensitive rules.

---

## Currency (2026-11-03) — First-Party Carries the Sizing Prescription and the Checks

Three first-party changes since the 2026-08-13 section above, all Tier A:

- **A size target.** The memory docs now say "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence," and that `@path` imports "help you organize a long file but don't reduce its context cost" ([memory docs § Write effective instructions](https://code.claude.com/docs/en/memory#write-effective-instructions)). That is a first-party number in the same range as this doc's measured Tier 3 band (166–209 lines), arrived at independently.
- **A check that does the migration.** `/doctor` now flags "checked-in CLAUDE.md content Claude could derive from the codebase" and offers to move always-loaded guidance "into skills and nested CLAUDE.md files that load on demand" ([skills docs § Check your setup with /doctor](https://code.claude.com/docs/en/skills#check-your-setup-with-/doctor)); v2.1.281 made the large-CLAUDE.md startup notice "count instruction files together, so many mid-sized files and @-imports are caught" (changelog). `/doctor prompt-audit` (v2.1.283) adds stale-path and contradiction checks across the same files.
- **AGENTS.md as a fallback.** Since v2.1.277, "in a project with no CLAUDE.md, Claude Code reads AGENTS.md instead" (changelog), which narrows the split-brain case in § AGENTS.md Interop to projects that carry both files.

### When a path-scoped rule does not load

Moving partial-scope instructions into `.claude/rules/` with a `paths:` filter is the first-party remedy for an oversized CLAUDE.md, and it has a load condition worth knowing before you rely on it: "A path-scoped rule loads when Claude uses the Read, Write, or Edit tool on a matching file," or views one with a Bash read such as `cat` ([memory docs § Path-specific rules](https://code.claude.com/docs/en/memory#path-specific-rules)). So a turn that never touches a matching file never sees the rule, which is fine for a style rule about `src/api/` and wrong for anything that must hold in every turn. `paths` is also the only frontmatter field Claude Code reads from a rule, and frontmatter that fails to parse makes the rule load unconditionally rather than not at all. Path scoping is therefore a context-cost tool, not an adherence tool. Where adherence has to be guaranteed, this doc's existing answer still applies: hooks, not instructions, are the 100% layer (Cherny's ~80%-vs-hooks figure and the PostCompact re-injection pattern in [SOURCES.md](../SOURCES.md) § Boris Cherny), and the [hooks docs](https://code.claude.com/docs/en/hooks) note that `SessionStart` and `UserPromptSubmit` hooks can add context through `additionalContext`. The maintainer's long-running project ran into the load condition directly, with writing rules scoped to markdown that did not apply in a chat turn that had not yet read a markdown file, and moved a compact version of its must-hold rules into a hook that re-injects them at session start and on each prompt (Tier B, single practitioner, not independently corroborated). The audit has no signal for this today; a candidate is a `paths:` rule whose body uses MUST/NEVER language, which is the shape where the load condition bites.

**Absorption reading (updated).** The 2026-08-13 flag said first-party carried the *concept*; it now also carries a size target and a checker that performs the progressive-disclosure migration. What first-party still does not publish is the measured 42–209-line 6-repo dataset and the three-tier rationale. I think this row is ready to move from `none` to `follow` (first-party memory docs as the followed canon, the dataset as the kept delta) recommended in [`SOURCE-REFRESH-2026-11-03.md`](../SOURCE-REFRESH-2026-11-03.md) and applied by owner ruling the same day (`follows:` frontmatter, banner at the top).

## Counter-Evidence / What This Does Not Mean

A context file is not shown to make an agent better at its task. The one controlled study
this doc cites on the question found the opposite on the tasks it measured: across
SWE-bench tasks with LLM-generated context files and a new set of issues from
repositories with developer-committed ones, "providing context files does not generally
improve task success rates, while increasing inference cost by over 20% on average". The
authors report that the result "holds across different LLMs, coding agents, and for both
LLM-generated and developer-committed context files", that instructions in the files "are
well followed", and that "repository overviews, although popular and recommended by model
providers, are not helpful" (Tier B, Gloaguen et al., arXiv:2602.11988v3, abstract read
2026-11-29; the full paper was not read for this doc, so nothing beyond the abstract is
claimed).

The limits matter as much as the result. It is a preprint, the tasks are issue-resolution
tasks, and what it measures is task success and inference cost. It does not measure
whether a rule about safety, data handling or a house convention was obeyed, which is
what the Tier 3 files in this doc are for. The abstract's own conclusion draws the same
line: context files "are useful for specifying non-standard coding practices".

**Implication.** Read the sizing advice in this doc as cost control, not as a performance
recipe. What earns a place in the file is what the agent cannot work out from the
repository: commands that are not the obvious ones, conventions that differ from the
ecosystem default, and boundaries. A repository overview is the first thing to cut. The
reading that a shorter file improves adherence is this doc's inference (Tier D) and is
untested here; one practitioner's experience (Tier B, single source) is that a trimmed
always-loaded file grows back unless dated history and provenance have somewhere else to
live. Any claim that a change to the file improved outcomes needs the with-and-without
comparison described in `agent-evaluation.md`.

## Sources

### Tier A (Direct Production Observation)

- 6-repository CLAUDE.md comparison (April 2026) — Line counts, section structures, tier classification across lakehouse-demo, research-hub, review-pipeline, sensor-health, service-framework, siem-benchmark (the repositories are private and appear under generic labels since 2026-11-29)
- Anthropic / Thariq Shihipar (Claude Code team), ["The new rules of context engineering for Claude 5 generation models"](https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models) (2026-07-24) — first-party guidance naming progressive disclosure as a recommended shift; the "removed over 80% of Claude Code's system prompt … with no measurable loss on coding evals" claim; six shifts; `/doctor` for context rightsizing. **Tier A source, mirror-verified 2026-08-13 (direct fetch blocked — claude.com/blog login-wall redirect).** Re-verify quotes against the primary URL when fetchable.

### Tier B (Validated / Expert Practitioner)

- Gloaguen, Mündler-Sasahara, Müller, Raychev and Vechev, ["Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?"](https://arxiv.org/abs/2602.11988), arXiv:2602.11988v3 (preprint; abstract read 2026-11-29, full text not read): Counter-Evidence section
- Boris Cherny (March 2026) — ~150 instruction cap, CLAUDE.md as advisory (~80% adherence), hooks for enforcement
- Maintainer's own long-running, multi-session Claude Code project (direct observation, recorded 2026-11-03) — path-scoped rules missing turns that never read a matching file; must-hold rules moved to a re-injecting hook. One practitioner, one project, not independently corroborated.

### Related Analysis

- [Behavioral Insights](./behavioral-insights.md) — ~80% CLAUDE.md adherence rate, 60% context degradation threshold, ~150 instruction cap

---

*Last updated: 2026-11-29 (Counter-Evidence section added from the Gloaguen et al. abstract, arXiv:2602.11988v3, read 2026-11-29; the expired ~150-instruction claim reworded to a practitioner heuristic and frozen). Prior: 2026-11-07 (owner ruling: `agents-md-shadowed` and `claude-md-bytes` added to applies-to-signals with an interop update; the "Claude Code reads it" claim corrected to the no-CLAUDE.md-or-imported condition). Prior: 2026-11-04 (measurement-claims expiry sweep: 42-209 dataset frozen, 2 of 6 repos unreachable; ~150 cap left expired). Prior: 2026-11-03 (owner ruling: moved to the follow lane, `follows:` frontmatter and banner added, first-party memory docs as the canon). Prior same-day: 2026-11-03 (Currency section: first-party 200-line target, `/doctor` derivable-content and on-demand migration checks, v2.1.277 AGENTS.md fallback, path-scoped-rule load condition; lane change to `follow` recommended, not applied; the load condition corroborated by a single-practitioner observation). Prior: 2026-08-19 (AGENTS.md interop extended — DeepSeek Harness reads both files natively with a maxBytes budget, a second budget-bounded-loading data point). Prior: 2026-08-13 (currency section on Anthropic's Claude 5-generation context-engineering post — first-party adoption of "progressive disclosure" by name, the 80%-system-prompt-reduction claim, the six shifts, `/doctor`; mirror-verified with direct-fetch-blocked caveat; partial-absorption signal flagged for the next sweep without touching status/lane frontmatter; model-side counterpoint on reference-following enforcement; `last-verified` → 2026-08-13). Prior: 2026-07-16 (added AGENTS.md interop note; `repo-has-agents-md` added to applies-to-signals). Prior: July 2026.*
<!-- graphify-footer:start -->

## Related (from graph)

- [`analysis/model-migration-anti-patterns.md`](model-migration-anti-patterns.md) [EXTRACTED (1.00)] — references

<!-- graphify-footer:end -->
