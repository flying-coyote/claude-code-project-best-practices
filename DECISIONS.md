---
convergence: single-source
---

# Design Decisions

This document explains the reasoning behind key design choices and alternatives that were considered.

## Decision 1: Prompt-Based Setup vs. Template Repository

### Alternatives Considered

| Approach | Pros | Cons |
|----------|------|------|
| **Template repo** (`gh repo create --template`) | Version-controlled, one command | Rigid structure, hard to customize, requires GitHub |
| **Shell script** (bash bootstrap) | Automated, consistent | Not interactive, can't adapt to project context |
| **Copy-paste files** | Simple, portable | Manual, error-prone, no guidance |
| **AI-guided prompt** | Interactive, adaptive, explains choices | Requires Claude Code, slightly longer |

### Decision: AI-Guided Prompt

**Why**: The prompt approach lets Claude:
1. Assess your project's characteristics before setup
2. Ask relevant questions about your needs
3. Explain what each component does as it creates them
4. Adapt to edge cases (existing files, unusual structures)

**Trade-off accepted**: Requires Claude Code to run. But if you're setting up Claude Code infrastructure, you already have Claude Code.

---

## Decision 2: Four Presets vs. Single Template

### Alternatives Considered

| Approach | Pros | Cons |
|----------|------|------|
| **Single template** | Simple, one-size-fits-all | Doesn't fit diverse project types |
| **Many presets** (10+) | Very specific configurations | Overwhelming choice, maintenance burden |
| **No presets** (fully custom) | Maximum flexibility | Requires too many decisions upfront |
| **Four presets** | Covers major categories, manageable | Some projects don't fit cleanly |

### Decision: Four Presets (coding, writing, research, hybrid)

**Why**: These four categories cover the vast majority of projects:
- **coding**: Software development, libraries, tools
- **writing**: Books, blogs, documentation
- **research**: Analysis, literature reviews, studies
- **hybrid**: Mixed-purpose (most real projects)

**Trade-off accepted**: Some projects don't fit neatly. That's what `hybrid` is for, and users can always customize after setup.

---

## Decision 3: What to Include by Default

### Components Evaluated

| Component | Included by Default? | Reasoning |
|-----------|---------------------|-----------|
| **CLAUDE.md** | Yes (always) | Core value - project context |
| **Session hook** | Optional (asked) | Useful but adds complexity |
| **Post-tool hook** | No | Only useful for specific workflows |
| **Stop hook** | No | Rarely needed |
| **Slash commands** | No | Project-specific, add later |
| **Custom skills** | No | Advanced feature, add later |

### Decision: Minimal by Default

**Why**: Start with just what's needed:
1. **CLAUDE.md** - Always created (the core value)
2. **Session hook** - Asked about (useful context display)
3. Everything else - Add later if needed

**Philosophy**: It's easier to add components than remove them. Over-engineering at setup leads to unused complexity.

---

## Decision 4: Hook Complexity

### Alternatives Considered

| Approach | What it shows | Complexity |
|----------|--------------|------------|
| **No hooks** | Nothing | None |
| **Simple hook** | Branch + uncommitted count | Low |
| **Medium hook** | + Recent commits + phase | Medium |
| **Complex hook** | + In-progress tasks + cross-repo status | High |

### Decision: Medium Complexity Hook (Opt-in)

**Why**: The session-start hook shows:
- Current branch
- Uncommitted changes count
- Recent commits (last 3)
- Current phase (if ARCHITECTURE.md exists)

This implements Anthropic's "verify before work" pattern without requiring additional tracking files.

**Not included**: Cross-repo progress tracking, JSON task files. These are powerful but add maintenance overhead.

---

## Decision 5: Quality Standards by Preset

### How Standards Differ

| Preset | Primary Standards |
|--------|------------------|
| **coding** | Clean code, TDD, conventional commits, no over-engineering |
| **writing** | Evidence-based, balanced perspective, voice consistency |
| **research** | Evidence tiers, hypothesis tracking, source attribution |
| **hybrid** | Combined subset of all three |

### Decision: Preset-Specific Standards

**Why**: Different project types have different quality concerns:
- A library doesn't need citation standards
- A book doesn't need TDD enforcement
- Research needs rigorous evidence tracking

**Trade-off**: The `hybrid` preset has broader standards, which means more to follow. This is intentional for mixed-purpose projects.

---

## Decision 6: Audit vs. Bootstrap Separation

### Alternatives Considered

| Approach | Behavior |
|----------|----------|
| **Single prompt** | Detects state, either bootstraps or audits |
| **Two prompts** | Separate prompts for new vs. existing |

### Decision: Two Separate Prompts

**Why**: Different mental models and workflows:
- **Bootstrap**: "I'm starting fresh, set me up"
- **Audit**: "I have something, how can I improve it?"

Combining them adds complexity and makes each less focused.

---

## Decision 7: Where to Store This Repository

### Alternatives Considered

| Location | Pros | Cons |
|----------|------|------|
| **GitHub Gist** | Simple, single file | Can't have directory structure |
| **Personal repo** | Full control | Less discoverable |
| **Organization repo** | Team access | Requires org setup |
| **Public repo** | Maximum reach, community | Maintenance responsibility |

### Decision: Public GitHub Repository

**Why**: The goal is to share these patterns widely. A public repo:
- Is easily referenced in prompts via raw URLs
- Can accept community contributions
- Establishes credibility through transparency
- Allows versioning and improvement over time

---

## Anti-Patterns Avoided

### 1. Over-Specification
**Avoided**: Detailed templates for every possible project type.
**Why**: Creates maintenance burden and decision paralysis.

### 2. Mandatory Components
**Avoided**: Forcing all hooks and features on every project.
**Why**: Not every project needs automation. Start minimal.

### 3. External Dependencies
**Avoided**: Requiring specific tools beyond Claude Code.
**Why**: Maximum portability and simplicity.

### 4. Complex Scripting
**Avoided**: Bash scripts with many options and flags.
**Why**: AI-guided setup is more flexible and self-documenting.

---

## Future Considerations

These were considered but deferred (written for v1; the four bullets below are
preserved verbatim as the original record):

1. **MCP Server Integration**: Could provide tools for project management. Deferred until clearer use case emerges.

2. **Cross-Project Sync**: Keeping multiple projects' patterns in sync. Complex coordination problem.

3. **Version Migration**: Updating projects when best practices change. Need real usage patterns first.

4. **Team Features**: Shared conventions across team members. Scope creep for v1.

> **Re-checked 2026-08-29.** Unrevisited since the file entered git. Three of the
> four did not stay deferred — they happened, and in two cases were then
> superseded — so the section read as a live statement of open scope while
> describing work that had already been done and undone. The bullets are kept
> above; the correction is here.

| Deferral | What actually happened |
|---|---|
| 1. MCP Server Integration | **Built, then decommissioned.** Full source at [`archive/mcp-server-v1/`](archive/mcp-server-v1/), including the project-management surface the bullet says was never designed (`tools/validate_patterns.py`, `tools/sync_documentation.py`, the pattern and source registries). Live [`.mcp.json`](.mcp.json) is `{"mcpServers": {}}`; the 73 MB working copy was deleted in Reduction Phase 0 (`4875ed5`, 2026-07-10). Not awaiting a use case — tried, and the answer came back. Same row, same verdict, in [`ARCHIVE.md`](ARCHIVE.md) § Deferred Items. |
| 2. Cross-Project Sync | **Analysed and shipped as analysis**, not as tooling: [`analysis/cross-project-synchronization.md`](analysis/cross-project-synchronization.md), `status: PRODUCTION`. It was itself collapsed on 2026-07-10 because the multi-session mechanics went first-party (agent teams v2 + worktrees). The *sync tooling* is what stayed deferred — and that narrower reading is the one ARCHIVE.md records. |
| 3. Version Migration | **Covered four ways**, none of which existed when the bullet was written: the [`analysis-version-updater`](.claude/skills/pattern-version-updater/SKILL.md) skill, [`model-migration-anti-patterns.md`](analysis/model-migration-anti-patterns.md), [`evidence-based-revalidation.md`](analysis/evidence-based-revalidation.md), and the `revalidate-by` frontmatter that [`scripts/check-measurement-expiry.py`](scripts/check-measurement-expiry.py) enforces over `analysis/`. "Need real usage patterns first" was satisfied and the bullet never noticed. |
| 4. Team Features | **Genuinely never built** — the only one of the four still accurate as a statement of fact, though not as a statement of scope: the v1 product it was scoped against no longer exists (presets, prompts and templates are all under [`archive/`](archive/)). Deferred against a thing that is gone. |

Kept rather than deleted, for the same reason the struck-through PLAN row is:
this is the cheapest available instance of the failure mode the repo audits
other projects for — confident, well-formed prose about the present that stopped
being true and had no reader to notice.

---

## Decision 8: Adopting Spec-Driven Development as Foundational Methodology

### Context

Spec-driven development (SDD) has emerged as an industry standard for AI-assisted development in 2025:
- GitHub Spec Kit: 59K+ stars, tool-agnostic 4-phase workflow
- Kiro (AWS): IDE with specs built-in
- BMAD Method: Multi-agent lifecycle management
- Agent Skills: Now an open standard (agentskills.io), adopted by OpenAI

The question: Should this project remain narrowly "Claude Code-specific" or align with industry best practices?

### Alternatives Considered

| Approach | Pros | Cons |
|----------|------|------|
| **Stay Claude Code-specific** | Deep expertise, clear scope | May age poorly, fights standardization |
| **Become tool-agnostic SDD resource** | Broader audience | Loses depth, duplicates Spec Kit |
| **Adopt SDD methodology, Claude Code implementation** | Industry-aligned, maintains depth | Requires reframing existing content |

### Decision: Adopt SDD as Methodology, Claude Code as Primary Implementation

**This repository documents AI-driven development best practices**, using Claude Code as the primary implementation context. We adopt industry-standard SDD principles rather than treating them as external.

### Core Methodology (Aligned with Spec Kit)

The 4-phase model applies to all significant work:

| Phase | Purpose | Claude Code Implementation |
|-------|---------|---------------------------|
| **Specify** | Define what to build | CLAUDE.md, requirements in specs/ |
| **Plan** | Technical design | Architecture docs, design decisions |
| **Tasks** | Break down work | Structured task lists, TodoWrite |
| **Implement** | Execute with context | Skills, hooks, one feature at a time |

### What This Means for Content

**Reframe existing patterns as SDD implementations:**
- `long-running-agent.md` → SDD's external artifacts pattern in Claude Code
- `context-engineering.md` → How specs become deterministic context
- `memory-architecture.md` → Living documentation pattern
- `documentation-maintenance.md` → ARCH/PLAN/INDEX as spec artifacts

**Elevate Spec Kit, BMAD, Kiro from "sources to monitor" to "aligned standards":**
- GitHub Spec Kit: Reference implementation of 4-phase model
- BMAD: Reference for multi-agent patterns
- Kiro: Reference for IDE-integrated specs

### Evidence Tier Alignment

| Source | Previous Tier | New Tier | Rationale |
|--------|---------------|----------|-----------|
| GitHub Spec Kit | B (secondary) | A (standard) | 59K stars, industry adoption |
| Kiro (AWS) | B (secondary) | B (major vendor) | AWS official, emerging |
| BMAD Method | C (community) | B (validated) | Production use, MIT licensed |
| agentskills.io | - | A (specification) | Open standard, multi-vendor |

### Staying Current: Review Cadence

| Source Type | Frequency | Action |
|-------------|-----------|--------|
| Anthropic Engineering Blog | Weekly | Incorporate immediately |
| Spec Kit / agentskills.io | Weekly | Align with spec changes |
| SDD frameworks (BMAD, Kiro) | Monthly | Adopt proven patterns |
| Community resources | Monthly | Validate and incorporate |

### Trade-offs Accepted

1. **Broader scope** requires more maintenance, but aligns with industry direction
2. **Less Claude Code-specific** but patterns still use Claude Code as primary example
3. **Adopting external methodology** rather than inventing our own, but standing on proven foundations

### Migration Path

Existing patterns remain valid—they implement SDD principles. New content should:
1. Reference the phase it supports (Specify/Plan/Tasks/Implement)
2. Show Claude Code implementation of cross-platform patterns
3. Acknowledge when patterns work across tools

---

## Decision: Rename SETUP-PROJECT.md → MAKE-PROJECT-RECOMMENDATIONS.md (2026-03)

### Context

The file's purpose is to analyze a project and recommend appropriate infrastructure tier, not just "set up" a project.

### Decision

Rename to MAKE-PROJECT-RECOMMENDATIONS.md to better reflect its role:
- Analyzes project characteristics
- Recommends tier based on needs
- Guides through setup (but recommendation is the value)

### Alternatives Considered

| Name | Pros | Cons |
|------|------|------|
| RECOMMEND-INFRASTRUCTURE.md | Accurate | Too narrow, doesn't convey setup guidance |
| GUIDED-SETUP.md | Conveys interactivity | Doesn't convey the recommendation aspect |
| SETUP-WIZARD.md | Playful, clear | Too informal for professional context |
| **MAKE-PROJECT-RECOMMENDATIONS.md** | Accurately describes AI's role | Slightly longer name |

### Why This Name

"Make recommendations" accurately describes what the AI does: it analyzes, recommends, and then guides implementation. The emphasis is on intelligent recommendation, not just mechanical setup.

---

## Decision: Reframe Tier 2 as Recommended Baseline (2026-03)

### Context

Users were confused by Tier 1 being called "Baseline", thinking it was the standard starting point. This led to projects missing CLAUDE.md context management, causing:
- Context loss across sessions
- Repeated explanations of project structure
- Inconsistent behavior

### Decision

Reframe tier language to set correct expectations:
- **Tier 1: Minimal** (not "Baseline") - Optional lightweight fallback
- **Tier 2: Active (Recommended Baseline)** - Starting point for most projects
- **Tier 3: Team** - Collaborative projects

### Data Supporting This

| Source | Evidence |
|--------|----------|
| Boris Cherny (Claude Code creator) | Uses CLAUDE.md in all active projects |
| Anthropic official docs | Recommends CLAUDE.md ~60 lines as standard |
| User feedback | Projects without CLAUDE.md lose context across sessions |
| Pattern analysis | 28 of 34 patterns reference CLAUDE.md as foundation |

### Why This Framing

Sets correct expectations: Tier 2 should be default, Tier 1 is the exception. The language now matches the actual recommended practice rather than implying all projects should start minimal.

### Trade-offs Accepted

Some projects may still choose Tier 1 for minimal overhead, but they'll do so with clear understanding of what they're giving up (context management).

---

## Decision: Simplify from Tiers to Single Recommended Setup (2026-03-06)

### Context
After implementing "Tier 2 as Recommended Baseline" decision, realized the tier numbering system itself creates unnecessary complexity and decision fatigue.

### Problem with Tiers

**Decision paralysis**: "Which tier do I need?" question creates friction
- Users hesitate to adopt because they're unsure which tier is "right"
- False hierarchy: Numbers imply "higher = better"
- Mismatch with reality: 95% of projects need same setup (what was Tier 2)

**Ambiguity**: "Tier" used for 4 different systems
- Infrastructure tiers (1-4): Project setup components
- Evidence tiers (A-D): Source quality classification
- Confidence tiers (1-5): Pattern certainty scoring
- Skill tiers (1-3): Skill complexity levels

### Alternatives Considered

| Approach | Pros | Cons |
|----------|------|------|
| **Keep 4 tiers** | Granular choice, familiar | Decision fatigue, false hierarchy |
| **3 tiers** (combine 1+2) | Simpler than 4 | Still numbered, still tiered |
| **2 options** (basic/advanced) | Clear dichotomy | Loses nuance for teams/docs |
| **Single setup + options** | No decision paralysis | Less granular (but most projects don't need granularity) |

### Decision: Single Recommended Setup + Optional Advanced Features

**New model**:
```
Standard Setup (15-30 min) - ALL PROJECTS
  ├─ CLAUDE.md (~60 lines)
  ├─ Stop hook (prevent lost work)
  ├─ SessionStart hook (show git status)
  └─ Permission rules (pre-approve safe commands)

Advanced (optional):
  ├─ GitHub Actions (if team)
  └─ Version tracking (if docs project)
```

**Why this works**:
- Removes "which tier?" decision - there's one recommended path
- Matches actual usage - 95% of projects install Tier 2 anyway
- Advanced features presented AFTER standard setup, not as choice upfront
- Eliminates confusion between infrastructure tiers and evidence/confidence tiers

### Implementation

**Changed files**:
- README.md Quick Start → Single "Recommended Setup" section
- patterns/project-infrastructure.md → "Recommended Setup" + "Advanced Patterns"
- QUICKSTART.md → One setup path, advanced features at bottom
- prompts/MAKE-PROJECT-RECOMMENDATIONS.md → Install standard, then ask about advanced

**Preserved**:
- Evidence tiers (A-D) still used for source classification
- Confidence scoring (1-5) still used for pattern certainty (this 1-5 axis was later RETIRED by owner ruling 2026-07-12; A-D remains the only tier system)
- Skill tiers (1-3) still used for complexity levels

### Data Supporting This

| Observation | Evidence |
|-------------|----------|
| Most projects need same setup | User feedback: "I thought Tier 1 was standard, missed CLAUDE.md benefits" |
| Decision fatigue | Support questions: "Should I use Tier 1 or 2?" (answer: 2) |
| Boris Cherny uses in all projects | Creator of Claude Code uses CLAUDE.md + hooks in all active projects |
| Tier numbering confusing | Multiple tier systems (infrastructure, evidence, confidence) cause ambiguity |

### Trade-offs Accepted

**Drawback**: Some users want minimal overhead (just Stop hook)
**Mitigation**: FAQ addresses this - recommended setup IS minimal (~60 lines in CLAUDE.md, 15-30 min setup)

**Drawback**: External links may reference "Tier 2"
**Mitigation**: Add note to DEPRECATIONS.md explaining tier language removed

### Impact

- Simpler mental model: one clear path for 95% of projects
- Reduced friction: no decision about which tier
- Less ambiguity: "tier" now only for evidence/confidence systems
- Better matches reality: most projects need CLAUDE.md + hooks

---

## Decision: Remove Infrastructure Tier Language (2026-03-06)

### Context
The Tier 1/2/3/4 infrastructure system created false hierarchy and decision paralysis. 95% of projects need the same setup (what was Tier 2).

### Decision
Replace numbered tiers with single recommended setup (CLAUDE.md + hooks + permissions) + optional advanced features (GitHub Actions, Version Tracking).

### Impact
- Simpler mental model, reduced decision fatigue
- Clearer that one path works for most projects
- Files changed: README.md, patterns/project-infrastructure.md, QUICKSTART.md, prompts/MAKE-PROJECT-RECOMMENDATIONS.md, cross-references

### Note
Evidence tiers (A-D), confidence scoring (1-5), and skill tiers (1-3) still use tier language — only infrastructure tiers were removed. The 1-5 confidence axis was subsequently RETIRED (owner ruling 2026-07-12, it was never ratified); A-D remains the only tier system.

---

## Decision: Reposition as Analytical Layer — v2.0 (2026-03)

### Context

By March 2026, the repo had grown to 36 patterns that increasingly overlapped with everything-claude-code (110K+ stars, 125+ skills) and superpowers (disciplined methodology). Maintaining differentiation through more patterns was unsustainable.

### Alternatives Considered

| Approach | Pros | Cons |
|----------|------|------|
| **Continue adding patterns** | Familiar, incremental | Duplication with ECC, maintenance burden |
| **Merge into ECC** | Larger audience | Loses evidence-based analytical focus |
| **Reposition as analytical layer** | Unique niche, sustainable | Requires archiving 24 patterns |

### Decision: Reposition as Evidence-Based Analytical Layer

Archive 24 v1 patterns to `archive/patterns-v1/` and focus on 14 analysis documents that provide insights absent from ECC and superpowers:

- Evidence tier classification system (A-D + 1-5; the 1-5 axis was RETIRED by owner ruling 2026-07-12, and A-D remains the only tier system)
- Quantified behavioral insights (~80% CLAUDE.md adherence, 60% context threshold)
- Comparative analysis (MCP vs Skills economics, orchestration approaches)
- Security analysis with OWASP mapping

### Three-Project Ecosystem

| Project | Role |
|---------|------|
| **everything-claude-code** | Batteries-included tooling |
| **superpowers** | Disciplined methodology |
| **This project** | Evidence-based analysis |

### Trade-offs Accepted

- 24 patterns archived (preserved, not deleted)
- Narrower scope, but defensible differentiation
- Requires ongoing source monitoring to stay current

---

## Decision: Expand to 26 Analysis Documents — v2.1 (2026-04)

### Context

After v2.0 repositioning, 10 gap areas were identified where real production evidence from a 7-repo portfolio (research-hub, review-pipeline, sensor-health, lakehouse-demo, service-framework, siem-benchmark, mcp-server-b) could fill analytical gaps not covered by any existing resource.

### Alternatives Considered

| Approach | Pros | Cons |
|----------|------|------|
| **Stay at 14 docs** | Minimal maintenance | Misses unique portfolio evidence |
| **Add 2-3 high-priority docs** | Focused expansion | Leaves 7 gaps undocumented |
| **Document all 10 gaps** | Complete coverage of available evidence | Larger maintenance surface |

### Decision: Document All 10 Gap Areas (14 → 26 documents)

Each gap had Tier A evidence from direct production observation that was unavailable elsewhere. The 12 new documents:

| Document | Unique Evidence |
|----------|----------------|
| harness-engineering.md | Harness diagnostic framework + infrastructure patterns |
| domain-knowledge-architecture.md | Domain knowledge encoding for LLM-assisted development |
| agent-driven-development.md | 7-repo portfolio: 10-100% co-authoring, infrastructure maturity model |
| local-cloud-llm-orchestration.md | Hybrid MLX+Claude: tokenization boundary, 7 hallucination scrubbers |
| mcp-client-integration.md | Two MCP architectures: structured tools vs orchestrated playbooks |
| federated-query-architecture.md | 15/15 benchmarks, 86-99% cost savings vs Splunk |
| automated-config-assessment.md | Baseline-deviation-remediation, 3,816+ sensors, 100% detection |
| claude-md-progressive-disclosure.md | 3-tier CLAUDE.md evolution, ~150 instruction budget |
| memory-system-patterns.md | Auto-memory sizing by project type across 5 projects |
| evidence-based-revalidation.md | Hypothesis confidence tracking with remaining gaps |
| security-data-pipeline.md | Zeek → OCSF → Parquet → Iceberg, 30K records/sec |
| cross-project-synchronization.md | 4-phase enrichment cascade, dynamic importlib, cron monitoring |

### Data Supporting This

- All 12 documents grounded in real code with specific file paths, function signatures, and measured values
- 100% source attribution with revalidation dates
- Cross-referenced bidirectionally with existing analysis docs
- No overlap with ECC or superpowers content

### Trade-offs Accepted

- Larger maintenance surface (26 vs 14 docs)
- All measurement claims require revalidation every 6 months
- Some documents are domain-specific (security data pipeline, config assessment) — acceptable because they demonstrate Claude Code patterns, not just domain knowledge

---

## Decision: Memory-Systems Archetype Split + Empirical Pass-2 Testbed (2026-04-28)

### Context

The original `memory-systems-archetype-recommendations.md` was a single ~600-line doc spanning all 7 archetypes (curated KB, code monorepo, second brain, cross-project portfolio, work-state tracker, session archive, team-shared memory). Two problems:

1. The repo's "one pattern per file" convention meant the omnibus doc was structurally inconsistent with everything else in `analysis/`.
2. The audit's routing layer could only fetch the omnibus or none of it; per-archetype routing was impossible.

In parallel, the recommendations themselves cited two LLM-driven graph builders (graphify, Lum1104 understand-anything) as primary stack components without an empirical run. The recommendations were Tier-C synthesis with no verification.

### Alternatives Considered

| Approach | Pros | Cons |
|----------|------|------|
| **Keep omnibus doc** | Minimal churn | Routing layer can't address per-archetype guidance; pattern inconsistency persists |
| **Split per-archetype + recommend by synthesis only** | Routable, consistent | Recommendations remain unverified; Tier C reads as Tier B |
| **Split + run empirical testbed on this repo** | Routable, recommendations grounded in observed behavior, surfaces hallucination gap | Higher session cost; empirical findings may invalidate prior synthesis |

### Decision

Split into 7 per-archetype docs + recommendations index + methodology + comparison doc. Run both candidate tools (graphify Pass 1+2, understand-anything `/understand-anything:understand`) on this repo as a testbed. Fold empirical findings back into the recommendations.

### Data Supporting This

- Split: 1 omnibus → 7 archetype docs + 3 supporting docs (recommendations index, methodology, comparison). All addressable by the audit's signal vocabulary.
- Empirical Pass 1: 243 nodes / 427 edges, all from code; 0 of 38 prose docs received nodes (Tree-sitter is code-only).
- Empirical Pass 2: 1187 nodes / 1651 edges / 67 communities / 88% EXTRACTED on a corpus the recommendations were calibrated to.
- Hallucination spot-check (n=8 random EXTRACTED cross-file prose edges): ~25% hallucinated, ~12% mistagged-as-EXTRACTED-when-INFERRED, ~38% verified, ~25% indeterminate. Indicative not definitive at n=8.
- Understand-Anything `/understand-knowledge` Karpathy-gate verified against plugin v2.3.2 source — requires lowercase `index.md` + `raw/` + `log.md`; falls back to `/understand-anything:understand` otherwise. **Re-verified 2026-08-29 and superseded** (this is the 2026-08-28 stale-flag's re-verification, performed rather than left standing). The plugin is at v2.9.4, moved to [`Egonex-AI/Understand-Anything`](https://github.com/Egonex-AI/Understand-Anything), and the gate is now `has_index and md_count >= 3` **only** — `index.md` resolves case-insensitively, and `raw/`, `log.md` and the root schema are collected as signals but not gated on. So the `+ raw/ + log.md` half of this row does not hold against v2.9.4, and neither does the lowercase requirement. Executed against this repo — uppercase `INDEX.md`, no `raw/`, no `log.md` — v2.9.4 returns `detected: true, format: karpathy`. The v2.3.2 reading stands as a dated record only: its source is not retrievable (the tag 404s on raw.githubusercontent, and the GitHub API is outside this session's repo scope), so whether it was right at the time cannot be decided from here.

### Trade-offs Accepted

- 38-doc surface (was 28); larger routing-vocabulary maintenance surface.
- Recommendations now carry empirical caveats that complicate the surface (Pass-2-or-no-graphify decision, sample-verification discipline) rather than offering a clean prescription.
- The hallucination finding applies to *both* tools' LLM-driven extraction; means any project adopting these stacks needs verification discipline as a primary design choice, not an afterthought. This is correct guidance but raises the bar for adoption.

### Impact

- AUDIT-CONTEXT.md gains 7 new generic signals (`md-corpus-*`, `vault-obsidian`, `vault-karpathy`, `corpus-sensitive`); all keyed off observable repo facts, not project-specific markers.
- `applies-to-signals` frontmatter on 7 memory-systems docs declares the new vocabulary; signal vocabulary stays in sync per the AUDIT-CONTEXT invariant.
- Helper scripts (`graphify_footer_inject.py`, `graphify_contradiction_lint.py`) committed as documented patterns for downstream consumers, schema-tolerant for graphify v0.5.x's `confidence` (string) + `confidence_score` (numeric) format.

---

## Decision 9: Curate-references pass — point to living sources instead of mirroring them

**Date**: 2026-06-06.

### The principle

A best-practices artifact that *restates* upstream content (a feature list, a settings table, a
slash-command enumeration) is a decaying snapshot that forces the weekly chase-to-stay-current. One that
*points to* the living authoritative source is current by construction and cheaper to keep honest. So the
rule is: keep the durable synthesis (the audit method, the evidence-tier framing, the one-liner-works tests,
the comparative analysis, the opinions about what matters); convert the dated upstream mirror (feature / hook
/ slash-command / settings enumerations, "as of version X" behavior) to a pointer at the official Claude Code
docs + changelog + Agent SDK/API docs, framed "consult current at use time." This complements, rather than
replaces, the existing date-revalidation cadence: the parts that become pure pointers drop out of the
revalidation burden entirely, leaving the cadence to carry only the synthesis and the measurement-claims,
which is what actually deserves periodic re-checking.

### The honest finding (this is the decision)

Auditing the five review-first docs (the ones carrying `version-requirements` and the heaviest
feature-enumeration lean — `tool-ecosystem`, `plugins-and-extensions`, `mcp-daily-essentials`,
`mcp-client-integration`, `session-quality-tools`), the conclusion is that **a wholesale reshaping is not
warranted**, because these docs are already substantially citation-based rather than upstream mirrors. They
cite Tier-A Anthropic sources inline (the hooks reference, the Claude Code docs, the Agent SDK docs) and
state the durable judgment around them, so the genuinely convertible material is a small number of *hard
enumerations* per doc, not the bulk of the prose. The right scope is a **light pointer-pass on those few
enumerations**, plus leaving the dated model/version specifics (Opus 4.x, Ollama v0.19, exact star counts) on
the existing `revalidate-by` cadence where they already live. Over-converting well-built analysis into bare
pointers would lose the synthesis that is the repo's whole value.

### What was changed in this pass

- **`tool-ecosystem.md`** — the "Claude Code Deployment Options" form-factor table now carries a
  consult-current pointer to the official docs/changelog and is explicitly framed as illustrative of the
  categories (the durable *best-for* column kept) rather than a maintained inventory.
- **`plugins-and-extensions.md`** — the "Hook Events" table now points to the official hooks documentation
  as the authoritative current list, and states the durable point (which kind of work belongs at which hook)
  while keeping the common events as an illustration.

### Per-doc disposition (for extension)

- `tool-ecosystem`, `plugins-and-extensions` — converted (above); both are otherwise durable synthesis +
  inline Tier-A citations, so no further conversion needed.
- `mcp-daily-essentials` — already citation-based (cites the valgard analysis) with `revalidate` dates on its
  measurement-claims; the specific-server/version details are snapshot-by-design and handled by the cadence.
  No conversion applied; none needed beyond the cadence.
- `mcp-client-integration`, `session-quality-tools` — same shape (synthesis + citations); if any hard
  feature/settings enumeration is found on the next `source-update` pass, apply the same pointer treatment.

The bigger structural reshaping is therefore **not recommended** — the docs are in good shape, and the
honest curate-references move here is the light touch above plus this recorded conclusion.

---

## Decision 10: Loop engineering enters as an EMERGING companion doc, not a new paradigm (2026-06-15)

### Context

In June 2026 the term "loop engineering" spread fast after Boris Cherny (Claude Code creator) said at the WorkOS-hosted *Acquired Unplugged* event (2026-06-02) that he no longer prompts Claude directly — "My job is to write loops." A two-week press cloud (The New Stack, Addy Osmani, Data Science Dojo, MindStudio, Verloy/Rubrik, Louis Bouchard) framed it as a third paradigm after prompt and context engineering. Separately, Claude Code had shipped first-class looping/scheduling primitives the audit could not detect (`/loop`, `/goal`, cloud Routines, Desktop scheduled tasks, dynamic workflows), and a pre-existing routing-invariant violation left six memory-archetype docs unreachable by their declared signals.

### Alternatives Considered

1. **New standalone "loop-engineering.md" paradigm doc.** Rejected: stripped of the press cloud, the term reduces to one Cherny quote plus a productized command surface. Anthropic's own published progression stops at prompt → context engineering; this repo already owns the third rung as *harness engineering* with stronger research backing (Meta-Harness, NLH). A paradigm doc would duplicate `harness-engineering.md` and violate the no-redundancy / planned-obsolescence posture.
2. **Fold everything into harness-engineering.md.** Rejected as the sole move: the genuinely-new scheduling/looping *product surface* and its operational risk are distinct enough to warrant a routable, EMERGING doc, and folding it all in would bloat the harness doc.
3. **Targeted fold-in + one EMERGING doc + clustered audit signals (chosen).**

### Decision

Created `analysis/scheduled-and-looping-primitives.md` (status: EMERGING) for the new product surface; folded a short "loop engineering is the orchestration face of harness engineering" framing into `harness-engineering.md`, attributing the term to Osmani and the practice to Cherny; and added a clustered **Unattended / Long-Running Execution** signal group to the audit. Honored the repo's own tier convention (Anthropic engineering-blog/docs = Tier A) rather than importing a peer-reviewed-only rubric. Fixed the pre-existing routing-invariant violation by documenting the two-level memory-index sub-route rather than minting 22 top-level signal keys.

### Trade-offs Accepted

- "Loop engineering" enters as an attributed, EMERGING workflow framing — not the repo asserting a paradigm in its own voice. If production evidence accumulates, the doc can graduate to PRODUCTION; if first-party tooling absorbs the audit value, it follows the retirement lane.
- Seven new signals risk proliferation. Mitigated by clustering (they dedupe to ≤4 docs) and the `cron-disabled` negative guard, keeping within the anti-bloat budget.
- The doc carries volatile facts (version numbers, the suspended Fable 5 / Mythos 5 tier) with explicit revalidate dates and "volatile" flags.

### Impact

Doc count 41 → 42 routable. The audit gains an unattended-execution detection surface it was blind to; six archetype docs are no longer orphan-signal docs; the footer's bidirectional invariant now describes the two-level routing honestly.

---

## Decision 11: The 2026-07 reduction — run the retirement lane at scale (2026-07-09/10)

### Context

The Fable-era gap scan (`drafts/REDUCTION-PROPOSAL-2026-07.md`, produced 2026-07-09 on `claude-fable-5`) found that Anthropic had shipped, natively, a large slice of what this repo maintained by hand: the rewritten official best-practices page, bundled skills (`security-review`, `claude-api`, `update-config`, `fewer-permission-prompts`), dynamic workflows, agent teams v2, nested subagents, MCP tool search with deferred definitions, documented memory limits, cloud Routines, and native `claude doctor` (v2.1.205). CONTRIBUTING.md's "temporary analytical layer" charter and the RETIRING lane anticipated exactly this. The owner approved Phases 0–3 as mechanical units and, on 2026-07-10, authorized Phases 4–6 to execute on reasonable assumptions rather than per-fork rulings.

### Alternatives Considered

1. **Keep maintaining full mechanism documentation in parallel with the official docs.** Rejected: the parallel-infrastructure habit is the exact failure the repo's charter warns against, and staleness-per-byte was already the corpus's dominant defect.
2. **Delete wholesale.** Rejected: the corpus's unique value — measured portfolio evidence, evidence-tier discipline, the RETHINK/intent layer, the OWASP mappings, the routing audit — has no first-party equivalent.
3. **Collapse-to-delta (chosen).** Each doc keeps the delta the official docs don't carry (measurements, evaluations, failure framings) behind a banner naming its first-party replacement; mechanism walkthroughs go.

### Decision

Executed Phases 0–6: husk removal; currency fixes; five routing-safe deletes; the memory-cluster fold (12 docs → 5); fifteen collapse-to-delta rewrites (the five core routed docs plus ten smaller); mcp-daily-essentials absorbed into mcp-patterns; three spoke-content docs evicted to archive/ with the `project-type-data-pipeline` and `project-type-hybrid-llm` rows dropped (cross-repo boundary); templates/ deleted after its credential-boundary material folded into safety-and-sandboxing; the RSS/source-monitoring watcher pair deleted after verifying their GitHub issues sat unread (hundreds open, zero triage — a loop with no bite); research/ root notes archived; SOURCES.md pruned and refreshed per the proposal's §3; model-migration-anti-patterns refreshed with the Fable-era delta; behavioral-insights flagged for Fable re-measure. Pre-tool-search token-economics numbers were kept but flagged stale-pending-remeasure rather than deleted.

### Trade-offs Accepted

- Reasonable-assumption execution means some collapse-depth calls were made without a per-doc owner ruling; the archive/ copies and git history preserve every cut byte, so any call can be reversed cheaply.
- Routed-surface shrinkage (37 → ~24 routed docs) trades coverage breadth for currency; the official docs now carry the breadth.
- The corpus keeps stale-flagged measurements (Tenzir economics, MCP context budgets) as evidence-with-caveat rather than silently losing the record.

### Impact

Analysis corpus 44 → 27 files; every fleet-audit signal key remains answerable; the raw-URL regression stayed green after each pushed phase. The repo's structure now matches its charter: an evidence layer over first-party documentation, not a parallel copy of it.

---

## Decision 12: The absorption instrument + first third-party sweep (2026-07-16)

### Context

Decision 11 collapsed the corpus to its delta against Anthropic **first-party** coverage, and the owner then posed the extension as a standing question: which **third-party** open-source projects or thought leaders answer parts of this project's best-practices definitions well enough to adapt and follow — even where they're not all the way there — so the custom load keeps shrinking? A mid-2026 landscape survey (GitHub-API-verified 2026-07-16) found the ecosystem had split into distinguishable lanes — superpowers under daily development as the methodology absorber, ECC (renamed from everything-claude-code) as the tooling reference, AGENTS.md under Linux Foundation stewardship, ClaudeLog occupying a mechanics-documentation lane, CoSAI CodeGuard shipping its own Claude Code marketplace plugin — while HumanLayer's canon froze (12-factor-agents inactive since 2025-09), the one community security hub died the day it was created, and multi-project portfolio management remained the one topic with no mature absorber anywhere. The owner ruled: full wave (Decision-11-style reasonable-assumption execution) and seven-lane README repositioning.

### Alternatives Considered

1. **Answer the question once as a report.** Rejected: a point-in-time answer rots exactly the way the RSS watchers did; the question needs an instrument, not an essay.
2. **A new maturity scale for absorbers.** Rejected: the 1–5-axis retirement (ruling B-F7) is the standing precedent against parallel scales — the existing robustness bar and convergence field already carry the semantics.
3. **A standing watcher/feed.** Rejected: the Phase-6 RSS deletion (hundreds of unread issues, zero triage) is the anti-precedent; the map has no automated inflow — it is written only by owner-gated sweeps and consistency-checked by mechanical weekly greps.
4. **Chosen: a derived ledger + a follow lane + sweep cadence.** ABSORPTION-MAP.md (one row per routable doc: absorber, lane, robustness-bar state with the covers-substance cell made explicit, retained delta, advance trigger; `none found` a first-class value; canonical state stays in per-doc frontmatter), a `follows:` frontmatter field for blog-form canons that structurally fail the Supported bar (the doc keeps its delta and stops growing; converts to `replacement-by:` when the trigger fires), and three cadences — weekly mechanical greps (weekly-review 5b + extended self-test), quarterly judgment sweeps (emerging-pattern-monitor v2.2.0 Phase F), and scan-artifact waves (`drafts/ABSORPTION-SCAN-*.md`, sibling of the REDUCTION-PROPOSAL).

### Decision

Executed the first sweep as `drafts/ABSORPTION-SCAN-2026-07.md`: four criterion-3 substance checks (star counts never discharge covers-substance) — `/usage` PARTIAL (an observational monitor cannot produce a controlled same-workflow A/B), first-party features-overview PARTIAL (decision framework fully native; residual staged), CodeGuard PARTIAL (upstream marketplace plugin absorbs two of three import options), superpowers ✗ on all three checked docs (a compared object, not a comparator). Verdicts: 15 KEEP-SOLE, 5 FOLLOW-CANON (agent-evaluation → Husain/Shankar + internal collapse 344→128 with convergence→emerging recorded in-doc; behavioral-insights → ClaudeLog; harness-engineering → Willison/Ronacher/Osmani; memory-systems-archetype-a → Karpathy; scheduled-and-looping-primitives → Osmani/Ronacher/Ng, held EMERGING after its promotion check cleared 1 of 3 criteria), 1 RETIRE (mcp-vs-skills-economics RETIRING toward `/usage`, CLI+Skill pattern relocated to mcp-patterns, Tenzir figures marked historical — resolving the lapsed 2026-07-15 revalidation honestly), 2 INTERNAL MERGES (framework-selection → orchestration-comparison, ~60% overlap, CRISPY/HumanLayer marked frozen-upstream; confidence-scoring → evidence-tiers, which was also pruned net −24 lines despite absorbing the framework), 1 COLLAPSE-ROUND-2 (secure-code-generation Options B/C → upstream pointer, mandatory-triad drift corrected). Repositioned README from the three-project framing to the seven-lane map; fixed the .claude/CLAUDE.md 42-doc self-model drift; added the `repo-has-agents-md` audit signal; restored intent-alignment-audit.md to the README table it was missing from.

### Trade-offs Accepted

- Two plan deviations, both evidence-forced and logged in the scan: RETIRING-in-place instead of straight-to-archive (the substance check the plan itself gated on returned PARTIAL), and `follows:` permitted on EMERGING docs (two of the five follow-lane docs are EMERGING; the anti-shadow-status intent survives via the RETIRING/RETIRED exclusion and mutual-exclusion rule).
- The follow lane freezes growth on canon-covered slices, which trades our coverage breadth for tracking obligations — accepted because the canons out-publish us on commentary and our deltas are measurements they don't produce.
- Four items deliberately staged for owner rulings rather than executed (model-migration convergence upgrade, config-assessment candidate-emerging, best_practices_reviewer.py wire-or-retire, plugins final retirement).
- **Addendum (ruled same-day, 2026-07-16):** all staged items ruled — model-migration convergence upgrade approved (emerging, both exemplars recorded in-doc, Vertrees provenance-only); config-assessment candidate-emerging declined (install-health tooling is not assessment substance; stays single-source); best_practices_reviewer.py ruled retire (executes project1-side); plugins retirement approved as staged for 2026-09-30; the PLAN-staged methodology fold-in approved and batched to the same September session. Details: scan §4 + PLAN.md § Owner rulings.

### Impact

Analysis corpus 27 → 25 files (24 routable + template); routing bloat down one fetch on `project-type-research` (the confidence framework now rides the Always-Fetch doc); fleet-audit raw-URL regression green after each pushed phase; the weekly self-test now asserts absorption-map consistency (its dry-run caught its own first bug — the template's schema block producing a phantom lane-conflict). The owner's question now has a standing, mechanically-checked answer surface instead of a one-time report.

---

## Decision 13: Where provenance lives, and how corrections are kept (2026-11-05)

### Context

`analysis/evidence-tiers.md` recorded two open questions on 2026-11-03, both raised by the maintainer's long-running, multi-session project (Tier B, single practitioner). The first was how much provenance belongs inside the sentence: the citation format and much of the corpus put source, tier and verification date beside every claim, which a reader of one paragraph can weigh without leaving the page but which reads badly and drifts when the same provenance is restated in several places. The second was whether corrections stay inline (struck rows, `Prior:` chains) or are fixed in place with git holding the history. PR #1013 made the cost concrete the next day: re-checking arXiv:2603.25723 against its v2 put the same v1/v2 provenance note in eight places in `harness-engineering.md`, and left a recommendation that v2 had reversed sitting under warning banners rather than re-argued.

### Alternatives Considered

1. **Keep the status quo (inline provenance and inline history everywhere).** Rejected: it is the arrangement that produced the five-way restatement, and correction layers on guidance prose bury the current advice, the failure `prose-corpus-discoverability.md` measures.
2. **Fix everything in place and let git hold all history.** Rejected for measurements: a reader auditing a figure should not need git to see that the number changed, when, and against which source version.
3. **Provenance in a per-doc notes section or log.** Rejected because `measurement-claims` frontmatter already exists, is machine-read by `scripts/check-measurement-expiry.py`, and carries `date` / `revalidate`; a second home would recreate the drift.
4. **Chosen: the split below.**

### Decision

Ruled by the repository owner, 2026-11-05.

- **A. Provenance.** The `measurement-claims` frontmatter is the single home for provenance. Body prose carries the claim plus a short tier/date marker pointing to it. Claims with no frontmatter entry keep their inline citation.
- **B. Corrections.** Measurement claims a reader needs to audit keep inline history (struck rows, `Prior:` chains, dated prior blocks). Guidance prose is fixed in place and git holds the history, with a one-line note added only when the old version was circulated.

`evidence-tiers.md` now states both as convention. First application: `harness-engineering.md` (NLH ablation re-argued on v2, practical implication #3 rewritten, same PR).

### Trade-offs Accepted

- A reader of one paragraph now follows a pointer to the frontmatter to see the full source; the tier/date marker is meant to be enough to weigh the claim on the page.
- Older docs, PLAN.md and ABSORPTION-MAP.md included, are converted when next edited rather than in a sweep, so the corpus is mixed for a while.
- "Circulated" is a judgment call; the default is no note unless the old version was published or relied on.

### Impact

One place to update when a source revises, which is the case the expiry checker exists to catch, and recommendations that read as current advice rather than as a stack of corrections.

---

## Decision 14: Model pinning is a host concern, not a per-repo one (2026-11-08)

### Context

The 2026-07-27 fleet audit (Tier B, single practitioner, the maintainer's own nine repos) found that no repo in the fleet pins a model in `.claude/settings.json` or `settings.local.json`, and that three things move independently underneath them: the host `~/.claude/settings.json` pin, the CLI default (Sonnet 5 since v2.1.197) and the `claude-code-action` default in CI. It also found the fleet is not blind to which model produced what, because each commit carries the model in its `Co-Authored-By` trailer. The open question was whether every repo should carry its own pin.

### Alternatives Considered

1. **Pin a model in every repo's settings.** Rejected: nine copies of one value drift apart on the next model release, and a repo-level pin does not travel with an artifact that leaves the repo.
2. **Leave everything unpinned, host included.** Rejected: a session that inherits no pin gets whatever the CLI default became, which is the silent change the audit was asked about.
3. **Chosen: the host pin is enough** for interactive and locally scheduled sessions, with the trailer as the per-commit record.

### Decision

Ruled by the repository owner, 2026-11-08 (hub backlog triage R18: "record 'host pin is enough' for model pinning").

- The host `~/.claude/settings.json` `model` key is the one pin for sessions run on the maintainer's machine. Repos stay unpinned by design and inherit it.
- The revalidation trigger for anything model-sensitive in a repo reads "the host pin or the CLI default changed", since those are the two movers a local session sees.
- CI that runs `claude-code-action` does not inherit the host pin. A repo whose CI job writes to the repo is the case where a pin in the workflow file is still worth adding; that is a per-workflow call, not a fleet rule.

### Trade-offs Accepted

- A clone on another machine runs on that machine's default, not the maintainer's pin; acceptable while the fleet is single-operator.
- An artifact exported from a repo (a benchmark result, a monthly report) does not carry the pin; stamping the resolved model into such an artifact remains the cheaper fix where it matters.

### Impact

One value to change on a model upgrade instead of nine, and audits stop flagging "no model pin" as a per-repo finding in this fleet.

---

## Decision 15: Grade sources by claim type; re-set the harness falsifiability test (2026-11-09)

### Context

The 2026-11-09 evidence-and-method pass (PR #1016) found two problems a reader comparing methods would hit. The A-D ladder in `analysis/evidence-tiers.md` ranked vendor and first-party self-report above peer review for performance claims, listed vendor documentation in two tiers, and disagreed with the maintainer's literature-review ladder ([drafts/tier-ladder-reconciliation-2026-11-09.md](drafts/tier-ladder-reconciliation-2026-11-09.md)). Separately, the falsifiability test for "the harness is the multiplier" in `analysis/harness-engineering.md` compared a model swap against the maximum harness row, so the thesis could pass without being tested on typical spreads.

### Alternatives Considered

1. **Keep the ladder and publish a mapping.** Rejected: leaves self-report above peer review for performance claims.
2. **Chosen: split by claim type.** Vendor and first-party sources stay Tier A for what a feature does; performance and comparison claims are graded by how they were measured, with vendor self-measurement at Tier C and its bias flagged.
3. **Adopt the literature-review ladder outright.** Rejected: moves first-party mechanism documentation to B, which reads oddly in a repo about one vendor's product.

For the falsifiability test, the alternative was to keep the 6x-maximum test; the re-set compares typical harness and model spreads on one task set, with intervals.

### Decision

- `analysis/evidence-tiers.md` carries the claim-type split at the head of Source Quality Tiers.
- Re-tiered now, A to C with vendor bias flagged: the Vercel tool-reduction rows (`harness-engineering.md`), the ~80% CLAUDE.md adherence row and the auto-mode row (`behavioral-insights.md`). The fourth row the proposal named, the 50% skills-vs-MCP figure, lives in an archived doc and is left as archived.
- Other Tier A performance rows are re-tiered when their doc is next revalidated, since a single sweep would touch most of `analysis/`. To find them: `grep -rn "Tier A" analysis/ | grep -iE "faster|accuracy|%|x "`.
- The harness falsifiability test is the re-set one. On the Harness Leaderboard v0.1.2 the general claim fails it (model spread about 4.1x, harness spread 2-5 points), and that result is recorded in the doc. The verdict text and its Medium-High confidence were left for a separate ruling (applied the same day as Decision 16).

### Consequences

Confidence on the three re-tiered rows drops from High to Medium-Low per the canonical mapping. The harness doc now carries a verdict that its own test currently fails, which Decision 16 resolved the same day.

---

## Decision 16: Harness verdict narrowed; confidence Medium (2026-11-09)

### Context

Decision 15 adopted a falsifiability test for `analysis/harness-engineering.md` that compares typical harness and model spreads on one task set, and on the Harness Leaderboard v0.1.2 the general verdict, "the harness is the multiplier", failed it (model spread about 4.1x on a fixed Claude Code harness, 2-5 points among the five best harnesses on any one model). That left the doc carrying a verdict its own test failed.

### Alternatives Considered

1. **Keep the verdict and its Medium-High confidence with a scope note.** Rejected: the doc would contradict its own test.
2. **Chosen: narrow the verdict to "avoid a bad harness, and configure the one you have for the model you run" and lower confidence to Medium.**
3. **Retire the thesis.** Rejected: the misconfiguration evidence (6x scaffold gaps, the Leaderboard's harness-defaults changelog) still supports the narrower reading.

### Decision

The Verdict and the Consolidated Claim in `analysis/harness-engineering.md` carry the narrower reading at Medium confidence; the 2026-11-09 scope note is folded into the verdict, and the prior wording stays struck with its date. Re-check at the board's next measurement-claim revalidation (2027-02-08), or sooner if a board with frontier models reports both spreads.

---

## Owner Exceptions

The register the `convergence`-gate clause points at. AUDIT-CONTEXT.md § Recommendation
Format states the binding rule — *adoption requires converged status for the practice or
an explicit owner exception* — and 15 analysis docs repeat it. Until 2026-08-29 there was
nowhere for the exception to land, so this section exists as the destination.

| Date | Recommendation | Doc + tier | `convergence:` at the time | Ruling | Reasoning |
|---|---|---|---|---|---|
| 2026-11-03 | Adopt eleven `tool-*` audit signals (AUDIT-CONTEXT.md § Fetch on Tool Configuration) with their collection commands, each weighted PROBLEM / REVIEW / INVENTORY; drop the twelfth proposed key, `tool-unpinned-instructions`, as too fuzzy (deferred in PLAN.md) | `analysis/ai-tool-vetting.md`, evidence-tier Mixed, `status: EMERGING` | `single-source` (each component practice has first-party backing; the integrated lifecycle and the repo-file signals are this repo's synthesis) | **Granted** by the repository owner. Ruling text: "get Claude code best practices repo updated as much as possible including advice on researched best practices around validating ai tools." Same-day follow-up ruling set the weights, narrowed the hidden-Unicode check to zero-width, bidi-control and Tag characters, and required host-level state to be reported as "not checked", never "clean" | The cost of adopting before convergence is bounded: the commands are read-only greps over committed files and were fixture-tested (positive and clean-negative cases); the cluster adds about one fetch to an audit because its extra docs are already fetched by `harness-*` rows; and only PROBLEM-weight signals produce recommendations, so a practice that fails to converge costs review time, not a wrong change in a consuming repo. What would prove this wrong: audits where the PROBLEM signals mostly flag configurations the operator meant and could defend, which would argue for demoting them to REVIEW. |
| 2026-11-07 | Adopt `agents-md-shadowed` (PROBLEM: AGENTS.md present beside a CLAUDE.md with no working `@` import, so AGENTS.md never loads) and `claude-md-bytes` (CLAUDE.md over 12,000 bytes) in AUDIT-CONTEXT.md § Fetch on CLAUDE.md Signal, with collection commands; `SHADOWED-BY-PERSONAL` next (test on project1 first, its `~/.claude/skills/` symlinks would trip it) and `script-headless-agent` lower priority, neither adopted now | `analysis/claude-md-progressive-disclosure.md`, evidence-tier A | `converged` for the doc; the 12KB byte threshold itself is Tier D (a working heuristic) | **Granted** by the repository owner (2026-11-07 rulings, item 3), following the 2026-11-03 `tool-*` precedent | `agents-md-shadowed` is a confirmed false negative: project1's `.claude/CLAUDE.md` had no import, so its AGENTS.md vault conventions loaded in no session. The command was fixture-tested (no import, backticked literal, wrong-path `@AGENTS.md` from `.claude/`, and the three correct import forms). The byte row is logged here because its threshold is Tier D; the row tells the auditor to phrase it as a review prompt, not a breached boundary |
| 2026-11-15 (recorded 2026-11-29) | Adopt `tool-guardrails-local-only` (REVIEW) in AUDIT-CONTEXT.md § Fetch on Tool Configuration with Signal Collection cmd 17: committed hooks, `permissions.deny` or `ask` rules, or `.mcp.json` that a project relies on, with no note saying they do not reach cloud threads | `analysis/ai-tool-vetting.md` + `analysis/safety-and-sandboxing.md`, evidence-tier Mixed | `single-source` | Owner go, 2026-11-15, as recorded in the routing row ("Added 2026-11-15 (owner go, same day)"); the ruling's own words were not written down and are left for the owner to add | The behaviour is first-party documented (Projects docs, "What threads pick up from your repositories"); the signal is this repo's synthesis. Recorded late: the routing row said "owner go" and this register had no entry for two weeks. Scope corrected 2026-11-29: Projects cloud threads do load a repository's skills, agents and commands, so the signal is about hooks, permission rules, `env` and `.mcp.json` |

An entry is added when the owner grants **or refuses** one — refusals are the more useful
half of the record, since they are what tells a later reader the bar has teeth. Ratified
convergence *upgrades* are not exceptions and do not belong here; those ride the
weekly-review function table and the doc's own frontmatter.

---

*Last updated: 2026-11-29 (Owner Exceptions: the 2026-11-15 adoption of `tool-guardrails-local-only` recorded late, with its 2026-11-29 scope correction; private repository names in Decision context replaced with generic labels).* *Prior: 2026-11-09 (Decision 16: harness verdict narrowed, confidence Medium; Decision 15: grade sources by claim type; harness falsifiability test re-set).* *Prior: 2026-11-08 (Decision 14: the host model pin is enough; repos stay unpinned); 2026-11-07 (Owner Exceptions: second entry, `agents-md-shadowed` and `claude-md-bytes`); 2026-11-05 (Decision 13: provenance in `measurement-claims` frontmatter; inline history for audited measurements, fix-in-place for guidance prose).* *Prior: 2026-11-03 (first Owner Exceptions entry: the `tool-*` audit signals on `analysis/ai-tool-vetting.md`).* *Prior: 2026-08-29 (was 2026-07-16 — the file's only currency marker, and it was not touched by the substantive 2026-08-28 edit at Decision §565 that it sits below. A currency marker that a content edit does not update is worse than none: it certifies the staleness it is hiding.)*
