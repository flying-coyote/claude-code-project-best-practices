---
evidence-tier: Mixed
convergence: single-source
applies-to-signals: [harness-custom-agents, harness-background-tasks, harness-dynamic-workflows, project-type-framework-selection, harness-comprehensive, tool-agent-inherits-all]
last-verified: 2026-08-13
revalidate-by: 2026-12-15
status: PRODUCTION
measurement-claims:
  - claim: "Claude Code with dynamic concurrency on against off (Li et al., Table 3): SWE-bench Verified task pass 59.0% against 83.0%, 27.8 against 17.5 minutes; RepoZero 26.7% against 42.7%; NL2Repo 65.4% against 57.7% (26 tasks); ProgramBench 0.0% against 0.0%; LoopsBench 21.4% against 7.1% (28 tasks). Across the three agents studied, mean token use with concurrency was 1.41 to 3.31 times sequential."
    source: "Li, Li, Jiang, Lou, 'When Sub-Agents Work in Parallel', arXiv:2610.10263v1, Tables 1, 3 and 4, Section 6.2 (taxonomy) and the implications-for-practitioners paragraph, read 2026-11-29 at arxiv.org/html/2610.10263v1. Preprint, one study, 354 tasks, 2,124 executions."
    date: "2026-11-29"
    revalidate: "2027-05-29"
---

# Orchestration Approaches: Comparative Analysis

> **Merged 2026-07-16 (Absorption Scan 2026-07 §1).** framework-selection-guide.md folded in here — one external-framework doc instead of two (~60% overlap). Selection function verified un-absorbed (superpowers is a compared object, not a comparator).

<!-- separate banner -->

> **Collapsed 2026-07-10 (Reduction Phase 4).** The native-orchestration half is now first-party (workflows/`ultracode` v2.1.154, agent teams v2 v2.1.178, nested subagents v2.1.172, background-by-default v2.1.198 — see the official docs). Kept delta: the external-framework comparison (now including cross-model-family review), when-NOT-to-orchestrate, and the portfolio's measured evidence.

**Evidence Tier**: Mixed (A-B) — Vendor documentation + production-validated community patterns

## Purpose

This document provides an **evidence-based comparison** of agent orchestration approaches for Claude Code. Instead of documenting how each works (covered extensively in [everything-claude-code](https://github.com/affaan-m/everything-claude-code)), this focuses on *when to choose which approach and why*.

---

## When Not to Orchestrate

Most work should start with the main agent and escalate only when needed — premature orchestration adds complexity without benefit (Boris Cherny, March 2026).

```
Single task, single session?
  -> NO orchestration needed. Use the main agent directly.

Task needs parallel research?
  -> Native subagents for read-only fan-out. Nothing to install, but not free:
     test the task class first and keep writes in one agent
     (see Measured Orchestration Overhead and the official sub-agents docs).

Multi-session project with state continuity?
  -> GSD pattern (STATE.md externalization).

Agents need to talk to each other or coordinate on a shared task list?
  -> Agent teams — see the official agent-teams docs.

Building reusable multi-agent system?
  -> CAII cognitive agents or custom .claude/agents/.

60+ agents, enterprise scale?
  -> External tools (Claude-Flow, Auto-Claude).
```

Adoption note: the external frameworks compared below carry single-source adoption evidence (this doc's convergence tag), and the standing rule is that adopting any of them as fleet infrastructure requires converged status or an explicit owner exception — the native-first branches above are vendor-native and unaffected.

**A dissenting practitioner observation (added 2026-11-03).** The maintainer's own long-running, multi-session project ran the opposite default: hand off to subagents for anything that reads or edits more than one file or needs more than two tool calls, and keep the main agent solo only for one-file answers and one-line edits (Tier B, single practitioner, not independently corroborated). The reasoning was that the main session drifts back to doing the work itself mid-turn, so the project wrote a hand-off trigger into its instructions (stop at the second tool call or the third file read and delegate), and even then it was a behavioral rule that needed restating rather than something the harness enforced. This conflicts with the Cherny-sourced rule above and is recorded as a counter-view, not a replacement; which default is cheaper probably depends on how often a project's tasks span several files, and nothing here measures that.

### Currency (2026-08-13) — Opus 5 shifts the orchestration cost calculus

Two changes landed on 2026-07-24 that move the decision boundary above, both Tier A:

**1. Opus 5 delegates more readily — so cap it explicitly.** Per [What's new — Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5) (`claude-opus-5`, released 2026-07-24, $5/$25 per Mtok), "In multi-agent frameworks, it delegates to subagents more readily." Anthropic's own [Opus 5 prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) recommends **capping subagent delegation explicitly** in the prompt. This is first-party corroboration of the when-NOT-to-orchestrate stance above, arriving from the opposite direction: the earlier concern was that users over-orchestrated by choice, whereas on Opus 5 the *model* reaches for subagents on its own and the prompt has to hold it back. Practical effect: the "no orchestration needed" branch of the tree above is no longer self-enforcing on Opus 5 — state the cap.

**2. Nested subagents now default to depth 3 (was 1).** Claude Code v2.1.219 (2026-07-24 changelog): "Subagents can now spawn nested subagents up to depth 3 by default (was 1)." This is a structural change, not a tunable most people will notice — a delegation tree that previously terminated one level down can now fan out three levels by default. Combined with (1), the realistic worst case is a readier delegator running under a deeper default ceiling. Audit actual tree depth before assuming the token profile of a workflow measured pre-2026-07-24 still holds; the [Measured Orchestration Overhead](#measured-orchestration-overhead) numbers below all predate both changes.

**3. Self-verification may make scripted verification sub-agents redundant.** Opus 5 "verifies its own work without being told to," and carried-over verification instructions "cause over-verification" (verbatim, What's new — Opus 5). Two implications for the architectures compared below: a dedicated Validation/verification agent (CAII's Validation function, GSD's XML task specs with embedded verification, any hand-rolled verifier subagent) may now be **duplicating work the model already does unprompted**, and the prompt text that drives it is itself an over-verification trigger. Do not rip out verification agents on this basis alone — fail-closed checkpoints exist for auditability as much as for correctness — but re-measure whether the verification pass is still buying anything on Opus 5 before paying for it.

Scope note: these are model- and version-scoped observations about Opus 5 and Claude Code v2.1.219, not re-measurements of any framework comparison below. Nothing in this doc's measured evidence has been re-run on a Claude 5-family model.

---

## External Framework Comparison

The patterns below are external to Claude Code and keep independent value now that the native mechanism half — subagents, agent teams, workflows — is documented first-party in the official docs. Quick mapping: multi-session continuity favors GSD (STATE.md survives session boundaries); a scalable agent architecture that doesn't grow with domain count favors CAII (fixed 7 agents regardless of scope); domain-deep specialization favors custom agents under `.claude/agents/` (dedicated prompts, tools, and model per role); complex research synthesis favors Self-Evolution's diversity sampling (multiple perspectives, iterative refinement).

### Approach Comparison Matrix

| Factor | GSD | CAII | Domain-Specific |
|--------|-----|------|-----------------|
| **Agent count** | ~5 workflow | 7 fixed cognitive | N (grows with scope) |
| **Context strategy** | Fresh per executor | On-the-fly injection | Specialized |
| **State management** | STATE.md + .planning/ | Task-specific memories | Varies |
| **Orchestration** | Human checkpoints | Deterministic state machine | Varies |
| **Setup cost** | Low (directory structure) | Medium (Python orchestration) | High |
| **Maintenance** | Low | Low (7 constant agents) | High (grows) |
| **Evidence tier** | B (community) | B (community) | C (varies) |

### GSD: Multi-Session State Continuity

**Source**: glittercowboy/get-shit-done (Tier B)

GSD's unique contribution is **state externalization** — all project state persists in files, not conversation memory.

**Core principles**:
1. Fresh context per executor (200K tokens purely for implementation)
2. Thin orchestrator (coordinates but doesn't execute)
3. State in STATE.md (survives context resets and session boundaries)
4. One task = one atomic commit

**When GSD adds value over native subagents**:
- Project spans multiple sessions
- Multiple people/agents contribute to same project
- Need audit trail of decisions (STATE.md history)
- Complex workflow with human checkpoints (discuss/verify phases)
- Sessions where output quality visibly degrades as context accumulates

Key artifacts: `STATE.md` (position, decisions, blockers), `.planning/` (research, plans, summaries), and XML task specs with embedded verification.

**Resuming a stopped run (practitioner note, added 2026-11-03)**: when a multi-phase run stops partway, the maintainer's project found it safer to skip a finished phase whole on resume and re-run an unfinished one from its start than to edit the middle of a phase, and to keep each phase's structured return small, preferring short markdown the orchestrator parses over a large JSON schema (Tier B, single practitioner, not independently corroborated). The reasoning is that a partial phase has no clean boundary to restart from, and a large return schema is one more thing that can come back malformed after an interruption.

**When GSD is overkill**:
- Single-session tasks
- Quick fixes
- Exploratory work (structure premature)

### CAII: Cognitive Function Architecture

**Source**: torchy55/caii, formerly skribblez2718/caii (Tier B)

CAII's unique insight: organize agents by *how they think*, not *what they work on*. Seven fixed cognitive agents handle any domain:

| Agent | Cognitive Function | Maps To |
|-------|-------------------|---------|
| Clarification | Ambiguity → specs | Johari Window / SAAE protocol |
| Research | Knowledge gathering | Explore subagent |
| Analysis | Problem decomposition | Plan subagent |
| Synthesis | Finding integration | general-purpose subagent |
| Generation | Artifact creation (TDD) | general-purpose subagent |
| Validation | Quality verification | Explore subagent |
| Memory | Progress monitoring | Hooks + external files |

**When CAII adds value**:
- Building reusable agent systems across multiple domains
- Agent count growing uncontrollably with each new project type
- Need deterministic orchestration (Python state machine, not prompt-based)
- Want system that improves over time via memory capture

**When CAII is overkill**:
- Well-defined single tasks
- Time-critical work (multi-phase adds latency)
- Already have working domain agents

### CRISPY: Structured Phase Decomposition (RPI Evolution)

**Source**: Dexter Horthy / HumanLayer (Tier B, Authority 4/5; conference talk March 2026, validated across "thousands of engineers") — **upstream frozen: 12-factor-agents no activity since 2025-09, ACE since 2025-12; treat as historical reference (verified 2026-07-16)**

CRISPY is the evolution of Research-Plan-Implement (RPI). Where RPI used 3 phases with 85+ instruction mega-prompts, CRISPY splits into 7 phases with each phase under 40 instructions.

**The 7 Phases**:
1. **Questions** — Surface unknowns before committing to a direction
2. **Research** — Gather codebase context and domain knowledge
3. **Design** — Produce a 200-line design doc (the key alignment artifact)
4. **Structure** — Define component boundaries and interfaces
5. **Plan** — Generate implementation steps (vertical slices, not horizontal layers)
6. **Work** — Execute implementation
7. **Implement + PR** — Finalize and submit

**Key principles**:
- "Don't use prompts for control flow; use control flow for control flow" — each phase is a discrete step, not a section within a mega-prompt
- Design doc (200 lines) replaces plan review (1000 lines) as the human-agent alignment artifact — Horthy calls it "brain surgery on the agent before you proceed downstream": align on a 200-line doc (target state, patterns, resolved decisions, open questions) instead of reviewing a 1000-line plan and then the code that diverges from it; this targets long plans only
- Vertical planning enforced: models default to horizontal (all DB, then all services, then all API), which produces untestable 1200+ line plans; vertical slicing creates testable checkpoints

**Relationship to other patterns**:
- Replaces RPI's monolithic approach with discrete, manageable phases
- Compatible with any orchestration layer (native subagents, GSD, CAII)
- The design doc pattern is independently useful regardless of phase adoption

### Self-Evolution: Quality Through Diversity

**Source**: Google TTD-DR Paper + OptILLM (Tier B)

Not a full orchestration framework, but a pattern applicable within any framework. Spawns multiple candidates with different analytical approaches, then synthesizes the best elements.

| Step | What Happens | Token Cost |
|------|-------------|------------|
| Multi-candidate init | 3 parallel subagents (conservative/balanced/creative) | 3x |
| Refinement loop | Each candidate iterated 3x with judge feedback | ~9x |
| Crossover synthesis | Best elements merged | ~13x total |

**When worth the cost**:
- High-stakes decisions (architecture, security)
- Complex research synthesis
- When single-pass quality is insufficient
- Quality-critical output where 13x tokens is justified

**When not worth it**:
- Simple factual lookups
- Time-critical responses
- Token-constrained environments

### dsh: Claude Code as Worker Under a Non-Anthropic Orchestrator

**Source** (added 2026-08-19): [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness), `packages/subagent/subagent-claude-code/README.md` (Tier A for its own docs/code); settings resolution per the [Agent SDK docs](https://code.claude.com/docs/en/agent-sdk/claude-code-features) (Tier A).

Every approach above puts Claude Code at the top of the stack, but DeepSeek Harness v0.1 (dsh, released 2026-08-13) ships the topology this comparison had no row for: a non-Anthropic orchestrator driving Claude Code as the worker. Its `subagent-claude-code` provider is opt-in and off by default ("Production dsh does not install or mount this optional provider"), and a run is strictly one-shot through the official `@anthropic-ai/claude-agent-sdk@0.3.220` `query()` against the host's native `claude` install, with `persistSession: false`, no resume, no wall-clock timeout, no side-effect rollback, and AskUserQuestion disabled, while nothing transfers from the parent conversation beyond the cwd and credential-shaped ambient env vars are scrubbed before the explicit env overlay (all Tier A, provider README).

What matters for this comparison is who governs that spawn: because the provider omits `settingSources`, the SDK loads user, project, and local settings plus CLAUDE.md relative to cwd exactly as the CLI would (Tier A, [Agent SDK docs](https://code.claude.com/docs/en/agent-sdk/claude-code-features)), so the child is governed by the target project's own `.claude/settings.json` and CLAUDE.md rather than by the foreign orchestrator. Config discipline written for interactive sessions therefore silently extends to these headless runs, and an over-broad allowlist becomes drivable capacity for any outer harness that shells into the project, since the provider supplies no `canUseTool` callback and the allowlist is the only permission surface in that spawn path. Nothing here recommends adopting dsh (a v0.1 developer preview that itself warns of compatibility-breaking changes); the entry exists because the topology now ships, and a second runtime standing next to `.claude/` is what the audit's new `second-runtime-present` signal (added 2026-08-19) watches for.

### Cross-Model-Family Review (Errorta / Jon Wiggins)

**Source**: Jon Wiggins, Medium (~2026-07; reviewed 2026-07-10) + errorta.app (⚠️ Stale: domain no longer resolves as of 2026-11-30; project repository [wiggins-j/errorta_app](https://github.com/wiggins-j/errorta_app)) — Tier C, author-promotes-own-tool bias flagged; Errorta itself is a macOS-only alpha, not adoptable on this fleet (full entry: [SOURCES.md](../SOURCES.md)).

Wiggins' loop-engineering harness restates several practices already anchored elsewhere in this comparison — fresh context per role, deterministic verification, fail-closed checkpoints — but it adds one dimension the corpus didn't carry as a named practice: **cross-model-family review** — "shared weights share failure modes," so the reviewing checkpoint should run a different model family than the drafting one, on the reasoning that a reviewer built on the same weights as the writer inherits the writer's blind spots along with its competence. This fleet already practices it in both directions: Gemini Deep Research drafts are verified by Claude locally, and a 2026-06 D-audit found roughly 60% of a Gemini-drafted analysis's claims failed verification against primary sources — a cross-family check catching same-family blind spots, running the opposite direction from Wiggins' own example (Gemini drafts checked by Claude, not the reverse). The addition here is the name, not the mechanism: the practice was already running and already verified before the article gave it a label.

As of 2026-08-19 the recommendation also has its first shipped concrete stack: DeepSeek Harness with a DeepSeek model as the orchestrator delegating to a Claude Code worker through the opt-in provider in the previous section (Tier A, `packages/subagent/subagent-claude-code/README.md`). The inverse pairing is in the wild as well, because a SANS "Find Evil!" hackathon finalist, Protocol SIFT++ ([tupils1/protocol-siftpp](https://github.com/tupils1/protocol-siftpp), Tier A, Devpost listing + repo), runs a DeepSeek model through the Anthropic-compatible Messages API inside a Claude Code-shaped harness, so both directions of Wiggins' cross-family split now exist as running software beyond this fleet's own review workflow.

### Advisor / Executor: Tier-Split Orchestration (added 2026-08-13)

**Source**: Addy Osmani, ["Notes on Anthropic's Fable 5"](https://addyosmani.com/notes/fable-5/) (2026-07-06, fetch-verified 2026-08-13) — Tier B, relaying Anthropic's own guidance rather than an independent measurement.

Where the Wiggins pattern above splits roles across model *families* for blind-spot coverage, this one splits them across price *tiers* for cost. Verbatim from Osmani: "Use Fable 5 as an 'advisor.' An executor (Sonnet 5) calls Fable 5 for guidance. Most tokens bill at [the] lower rate."

The economics are the whole point. At the 2026-08-13 lineup — Fable 5 at $10/$50 per Mtok versus Sonnet 5 at $2/$10 — the executor carries the token volume (file reads, edits, tool traffic) at the cheap rate while the expensive tier is consulted only at decision points. This is the same shape as the advisor-strategy benchmark claims already recorded under Production Evidence below (2% higher multilingual SWE-bench, 11% lower cost vs. non-advisor baselines), now with a concrete current-lineup instantiation.

Osmani also relays a capability data point for why the top tier is worth consulting at all: Fable "landed a WebRTC bug that Opus 4.8 and GPT-5.5 had both missed." Single anecdote, no methodology — treat as illustrative, not as evidence of a capability gap.

**When it applies**: high-token-volume work with a low density of hard decisions (large refactors, migrations, broad test authoring). **When it does not**: work that is mostly judgment and little mechanical execution, where the tier split just adds a hop.

**Caveat on the cost math**: Sonnet 5's tokenizer emits roughly 30% more tokens than Sonnet 4.6 for the same input text (Tier A — see [`behavioral-insights.md`](behavioral-insights.md)), so a per-Mtok price comparison understates Sonnet 5's real cost per unit of work. The advisor split still wins on price, but not by the ratio the sticker prices suggest.

### Keep Judgment in the Main Loop (added 2026-08-13)

**Source**: Simon Willison, ["Judgement"](https://simonwillison.net/2026/Jul/3/judgement/) (2026-07-03) — Tier B, practitioner authority.

The complementary rule for both splits above: **delegate mechanical subagent work to cheaper tiers, keep judgment in the main loop.** The partition is by *kind of work*, not by size — mechanical, verifiable, bounded work (search, collation, bulk edits, running checks) is what delegates safely; judgment calls delegate badly because the main loop loses the reasoning that produced them and can only see the conclusion.

This sharpens the advisor/executor pattern into a placement rule: the executor tier should not be the tier making architecture or tradeoff decisions, and it also explains the over-delegation anti-pattern already in the table below. It is a useful counterweight to Opus 5's readier delegation (see the currency section above) — the model's default is to hand work off, and the discipline is to hand off the mechanical half only.

---

### Per-Subagent Model, Effort and Scope Are First-Party Now (added 2026-11-03)

The advisor/executor and keep-judgment splits above used to be prompt conventions. Since late August they are configuration, all Tier A from the Claude Code changelog and the [sub-agents](https://code.claude.com/docs/en/sub-agents) and [model-config](https://code.claude.com/docs/en/model-config) docs:

- **Model per subagent.** A definition's `model:` and a per-spawn model now take precedence over `CLAUDE_CODE_SUBAGENT_MODEL`, which v2.1.251 changed to "set the default subagent model rather than override everything" (`CLAUDE_CODE_SUBAGENT_MODEL_FORCE`, v2.1.257, restores the old behavior). A subagent that inherits the session model follows a mid-session `/model` switch, so a cheap-tier finder needs its `model` set in its definition to stay cheap.
- **Effort per subagent.** The Agent tool gained an `effort` parameter in v2.1.292 ("so Claude runs a sub-agent at the effort level you ask for"), subagent frontmatter takes `effort`, and v2.1.316 added `CLAUDE_CODE_SUBAGENT_EFFORT` for the default. So the split can now run a low-effort finder and a high-effort checker inside one session, which was not expressible from the Agent tool before. Opus 5.5, Sonnet 5.5 and Haiku 5.5 default to `medium` effort, so an unset subagent on those models runs at `medium`, not `high`.
- **Scope per subagent.** `tools` / `disallowedTools` restrict what a subagent can call, and `omitClaudeMd` (v2.1.271) runs a subagent without the user, project and local CLAUDE.md files. In auto mode a subagent's hand-back to its caller is reviewed by the safety classifier (v2.1.271), and since v2.1.277 subagent results arrive "under a header marking them as subagent output... so text in a subagent's result cannot pass as the session's own instructions." Tool scoping is the enforcement layer here; a prompt line restricting what a subagent may do is advisory in the same way CLAUDE.md is.
- **What the configuration is for, in one practitioner's runs.** The maintainer's long-running project used these settings in a specific pattern (Tier B, single practitioner, not independently corroborated): set the model on every spawn so a fan-out never inherits an expensive parent model by default, run the agent whose job is to break a claim at high effort because that pass is where unsupported claims get caught or get through, and keep finder agents on a read-only agent type. The last point came from experience, because an unscoped subagent does not know what is main-session business and will commit to git, message another session or stop a process because it seemed helpful, and a "read-only" line in its prompt can lose to an instruction elsewhere in its context. Prompt-level prohibitions (no commits, no messages to other sessions, write only the named output file, stop and report on a denied command) still help as a second layer.
- **Fork subagents.** `subagent_type: "fork"` (default-on since v2.1.232 interactively, v2.1.302 in `claude -p` and the Agent SDK) inherits the full conversation and prompt cache, which is cheaper to start but also hands the child everything the parent has read.

**Concurrent sessions on one checkout.** [anthropics/claude-code#90943](https://github.com/anthropics/claude-code/issues/90943) (opened 2026-08-31, open, labelled `data-loss`, user-filed with a repro, Tier C) documents a failure that parallel sessions invite. Its mechanism, in the reporter's words: "`.git/index` belongs to the repository, not to the session. A commit's tree is built entirely from the index, never from a diff against HEAD," so a session committing from an index that predates another session's commit "can delete and revert work another session has already committed and pushed, with no conflict, no prompt, and no warning." The reporter found that a per-session `GIT_INDEX_FILE` turns a visible collision into that silent loss, that `git commit -- <paths>` (which [git-commit](https://git-scm.com/docs/git-commit) documents as committing only the named paths) "protects only the session that uses it," and that a worktree is immune because "it has its own HEAD as well as its own index." Claude Code's own answer is the same one: `claude --worktree <name>`, documented "so concurrent edits don't collide" in [common workflows § Run parallel sessions with worktrees](https://code.claude.com/docs/en/common-workflows#run-parallel-sessions-with-worktrees) (Tier A). The `harness-background-tasks` signal already detects worktree use; it cannot detect two sessions sharing a tree, which is a runtime fact, not a file.

The same failure shows up in single-practitioner evidence. The maintainer's long-running project hit it as a bare `git commit` in one session sweeping up files another session had staged, and settled on explicit pathspecs for both `git add -- <paths>` and `git commit -- <paths>`, plus reading `git log` before trusting any session's description of a file's current state, its own included (Tier B, single practitioner, not independently corroborated). Read against #90943, pathspecs protect the committing session but not its neighbors, so worktrees stay the stronger fix where the workflow allows them. Two related habits from the same project, both unsupported by any public source found so far: write these rules before opening the second concurrent session rather than after the first collision, and give each shared log (a backlog, a decisions log) a single writer, so many sessions may propose entries but one orchestrating session writes them and allocates IDs, which removes ID collisions and merge conflicts and leaves one place to run a consistency check.

### Briefing a Session That Shares None of Your Context (added 2026-11-03)

A prompt written for a fresh session, a subagent, or any agent that cannot see your conversation is a handoff to a reader with none of your context. Anthropic's write-up of its research system states the structural half: "Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries," because "without detailed task descriptions, agents duplicate work, leave gaps, or fail to find necessary information" (["How we built our multi-agent research system"](https://www.anthropic.com/research/multi-agent-research-system), Tier A, quotes re-fetched 2026-11-03).

The maintainer's long-running project adds habits for briefs that carry claims to be checked (Tier B, single practitioner, not independently corroborated):

- Date what you know ("as of" plus the release each figure came from), so the receiver can tell whether something newer changed it.
- Number each claim and give its source, so each can be checked on its own rather than the list being accepted or rejected whole.
- Ask for a check, not a confirmation ("check every number against the primary source; flag anything the sources contradict"), because an agent handed a list of claims tends to hand them back confirmed.
- Mark your own readings and your own counts as yours, with a fallback (cite it as the author's figure or drop it), so they get tested instead of repeated as fact.
- Attach what the receiver cannot otherwise see, and give a stop rule if an attachment is missing.
- Give each deliverable a reader and a rough length.
- Say what to do when a source will not load: report it and leave the cell empty rather than fill it from memory.

The first source covers the brief's structure; the check-not-confirm and own-reading items have no public source this repo has found, and they overlap with the verifier and successor-naming findings in [`model-migration-anti-patterns.md`](model-migration-anti-patterns.md) and [CONTRIBUTING.md](../CONTRIBUTING.md).

## Framework Selection (merged 2026-07-16)

Folded in from `framework-selection-guide.md` (archived snapshot: [`archive/framework-selection-guide.md`](../archive/framework-selection-guide.md)): the selection-specific material the comparison sections above did not already carry — the five-framework selection table, the two frameworks without sections above (Claude-Flow, RLM), the universally useful patterns, the selection anti-patterns, and the selection summary. Convergence note carried over: this guidance is single-source, so adopting any of these frameworks as standing infrastructure requires converged adoption evidence or an explicit owner exception.

### Framework Selection Table

**Sources per row** (full citations in [SOURCES.md](../SOURCES.md)):

| Framework | Agent Model | Context Strategy | State Management | Evidence | Primary source |
|-----------|-------------|------------------|------------------|----------|---|
| **GSD** | ~5 workflow agents | Fresh per subagent | STATE.md + .planning/ | Tier B | glittercowboy/get-shit-done |
| **CAII** | 7 cognitive agents | On-the-fly injection | Task-specific memories | Tier B | skribblez2718/caii |
| **CRISPY** | Single agent, 7 phases | Phase-scoped | Design doc + vertical plans | Tier B | Dexter Horthy conference talk, March 2026 (upstream frozen — see the CRISPY section flag; verified 2026-07-16) |
| **Claude-Flow** | 60+ specialized | Vector retrieval | ReasoningBank | Tier B (docs only) | ruvnet/claude-flow (enterprise-focused docs) |
| **RLM** | Model-managed | REPL variable + recursive | Sub-call outputs | Tier B (emerging) | Zhang/Kraska/Khattab (arXiv:2512.24601) |

GSD, CAII, and CRISPY are compared in depth in the sections above; the two rows without sections above follow.

### Claude-Flow (Reference Only)

Claude-Flow is reference-only — almost never implement directly. 60+ agents is extreme complexity, the 250% extension claim is unverified, vector memory and swarm topologies assume infrastructure most projects lack, and there's no production validation data. Reference it for enterprise-scale design ideas, advanced orchestration patterns, and swarm topology options. Documentation: [SOURCES.md](../SOURCES.md) (no dedicated pattern file — intentionally).

### RLM — Recursive Language Models (Emerging)

RLM is emerging: monitor for future adoption, apply its principles now through prompting, treat it as unvalidated for Claude. Innovation: the model manages context through REPL variable access — peek, grep, partition, and recurse into sub-calls instead of a single pass over the full context (context rot). Offered as a theoretical explanation for why GSD's fresh-context approach works; the paper reports CodeQA accuracy improving 24% → 62%. Limitations: needs RL training unavailable for Claude, published results use GPT-5/GPT-5-mini only, REPL adds implementation complexity. Short of full RLM, the technique still transfers: recursive exploration prompts, explicit context partitioning, programmatic filtering. Documentation: [Recursive Context Management](./behavioral-insights.md).

### Universally Useful Patterns

Some patterns extracted from these frameworks work with ANY orchestration:

| Pattern | Origin | Universal Value |
|---------|--------|-----------------|
| [Johari Window](./behavioral-insights.md) | CAII | Surface unknowns before implementation |
| STATE.md | GSD | Cross-session memory (even without full GSD) |
| Design Doc (CRISPY section above) | CRISPY (upstream frozen, verified 2026-07-16) | 200-line alignment artifact before plan generation |
| Vertical Planning (CRISPY section above) | CRISPY (upstream frozen, verified 2026-07-16) | Testable slices vs. untestable horizontal layers |
| Atomic Commits | GSD | One task = one commit (good practice anyway) |

### Selection Anti-Patterns

- **Mixing frameworks without architecture**: combining CAII's 7 agents inside GSD's workflow phases fails — the two carry incompatible assumptions (CAII deterministic, GSD stateless executors) and no hybrid pattern is validated. Borrow specific patterns (Johari Window, STATE.md) rather than running one framework's agents as another's executors.
- **Implementing Claude-Flow directly**: 60 specialized agents assumes 100+ simultaneous users and a vendor-reported $500K+/year compute cost; reference the principles and implement CAII's 7 agents instead.
- **Choosing based on novelty**: RLM requires RL training unavailable for Claude and all published results are GPT-5/GPT-5-mini; use RLM-inspired prompting now, adopt directly once it's Claude-validated.

### Selection Summary

1. **GSD for session continuity** — STATE.md when projects span sessions.
2. **CAII for agent architecture** — building reusable agent systems.
3. **CRISPY for complex planning** — design doc alignment, vertical slicing (RPI successor). (Upstream frozen — 12-factor-agents no activity since 2025-09, ACE since 2025-12; treat as historical reference, verified 2026-07-16.)
4. **Claude-Flow for reference only** — enterprise patterns, don't implement directly.
5. **RLM is emerging** — monitor for adoption; apply the principles now through prompting.

**When in doubt**: start with Claude Code's native mechanisms (official features overview, "Match features to your goal"). Reach for an external framework only once you hit specific friction — multi-session continuity, reusable agent architecture, or 1000+ line plans.

---

## Measured Orchestration Overhead

**Source**: Chase AI (Tier C, Authority 2/5)

Measured token and time costs for a **simple greenfield web app task** across three approaches:

| Approach | Tokens | Time | Notes |
|----------|--------|------|-------|
| GSD | 1.2M | 105 min | Full orchestrator + executor workflow |
| Superpowers | 250K | 60 min | Prompt-based orchestration layer |
| Vanilla Claude Code | 200K | 20 min | No orchestration framework |

**Heavy caveats**: This data covers one task type only — a simple greenfield web app. It does NOT test:
- Complex brownfield codebases (where context management matters most)
- Multi-session projects (where GSD's state persistence pays off)
- Team handoff scenarios (where STATE.md provides continuity)
- Tasks requiring parallel execution

The overhead numbers are real, but the scenarios where orchestration tools claim differentiation were not tested. Do not use this data to dismiss orchestration for complex work.

### Controlled study: parallel subagents on and off (added 2026-11-29)

Li et al. ran three coding agents with their native dynamic concurrency enabled and
disabled on 354 tasks from one bounded benchmark and four long-horizon ones (Tier B;
preprint, one study; provenance in frontmatter). The Claude Code columns:

| Benchmark (tasks) | Task pass, sequential | Task pass, concurrent | Time, sequential to concurrent (min) | Tokens, sequential to concurrent (M) |
|---|---|---|---|---|
| SWE-bench Verified (100), bounded | 83.0% | 59.0% | 17.5 to 27.8 | 1.02 to 2.14 |
| RepoZero (150), long-horizon | 42.7% | 26.7% | 29.0 to 39.3 | 2.42 to 4.03 |
| NL2Repo (26), long-horizon | 57.7% | 65.4% | 34.3 to 39.0 | 6.53 to 8.55 |
| ProgramBench (50), long-horizon | 0.0% | 0.0% | 38.7 to 38.9 | 6.18 to 6.02 |
| LoopsBench (28), sustained repository evolution | 7.1% | 21.4% | 74.8 to 91.5 | 15.52 to 21.73 |

How to read it. Concurrency lowered Claude Code's pass rate on the bounded benchmark and
on the largest long-horizon set, and raised it on the two smallest sets, where the
LoopsBench gain is six tasks against two. Time rose on all five benchmarks, though only
from 38.7 to 38.9 minutes on ProgramBench, and tokens rose on the other four. The authors' own conclusion is that dynamic concurrency
"should be enabled selectively rather than by default".

The failure analysis is the part a team can act on. In 650 reviewed concurrent
trajectories the authors counted 804 failure-pattern instances: shared state and merge
problems 33.2%, execution governance 29.0%, task orchestration 28.5%, global context
management 9.3%. Concurrent writes alone were 26.5% of all instances. That supports one
rule ahead of any other: fan out reads, and keep writes to shared files in one agent.

**Limits.** One preprint. The agents ran their vendor's dynamic workflow feature at the
versions the paper names, on benchmark tasks, and the two sets where concurrency helped
Claude Code have 26 and 28 tasks. Nothing here was re-run for this doc.

**Fable 5.2 note (Tier A for the behaviour, C for the measured effect).** The Fable 5.2
prompting guide says how much the model delegates "depends on your harness and tasks":
with a minimal subagent tool on short tasks it "rarely started a subagent", and in an
agentic coding product whose prompts invite delegation "it delegated readily". At `xhigh`
and `max` effort Anthropic saw it use subagents to review its own work. The guide's
advice is to check which model subagents use by default, because "subagents can account
for a large part of what a session costs", and to change the subagent tool's description
only if the model delegates more than the tasks need; in Anthropic's testing at `high`
effort a longer description about cost "roughly halved the number of subagents".

---

## Production Evidence (7-Repo Portfolio)

The orchestration-choice guidance here is corroborated by the 7-repo portfolio evidence aggregated in [`agent-driven-development.md`](agent-driven-development.md) and the cross-repo coordination patterns documented in [`cross-project-synchronization.md`](cross-project-synchronization.md). Notable signals:

- **Native subagents (Explore, Plan, general-purpose) handled the dominant share** of orchestration across all 7 portfolio repos; no repo adopted GSD, CAII, Claude-Flow, or RLM as a primary orchestrator. This supports the "Native is the default" recommendation.
- **Cross-session continuity** — the scenario where GSD's STATE.md and CAII's Memory agent claim differentiation — was solved in the portfolio via dedicated memory files + CLAUDE.md routing (see [`memory-systems-genealogy-baseline.md`](../archive/memory-systems-genealogy-baseline.md), archived 2026-07-10), not via orchestrator-managed state. The need appeared most clearly in the genealogy portfolio's 3-project subset, where memory-system patterns — not orchestrator state — carried the load.
- **CRISPY-style phase decomposition** maps to the agent-driven workflow lifecycle phases observed in the portfolio (planning → research → implementation → verification); the portfolio evidence is consistent with the "split mega-prompts into <40-instruction phases" prescription. (CRISPY upstream frozen — see the CRISPY section flag; verified 2026-07-16.)
- **Agent Teams and Routines** (the two newer Anthropic-hosted patterns) had not yet been adopted in the portfolio as of the April 2026 audit; absence here is a coverage gap, not a verdict.

Limitation: this is single-practitioner direct-observation evidence (Tier A by observation type, not Tier A by statistical scale). Do not generalize to "no team has ever needed GSD" — only to "GSD's claimed differentiation was not load-bearing in this portfolio."

Two data points survive from the now-superseded native-mechanism sections for scale calibration: agent teams' own case study (16 parallel agents, ~2,000 sessions, a 100K-line C compiler compiling the Linux kernel, ~$20,000 API cost) and the advisor pattern's benchmark claims (2% higher multilingual SWE-bench, 11% lower cost vs. non-advisor baselines). Both Tier A by source, neither independently reproduced.

---

## Anti-Patterns Across All Approaches

| Anti-Pattern | Applies To | Instead |
|-------------|-----------|---------|
| Orchestrator does implementation | GSD, CAII | Orchestrator coordinates only |
| Accumulated context across tasks | All | Fresh context per executor |
| Parallel write operations | All | Only parallelize reads; sequence writes |
| Domain agent proliferation | Domain-specific | Use CAII cognitive functions or native subagents |
| Skipping state externalization | GSD | Always update STATE.md after significant actions |
| Over-delegation | All | Reserve orchestration for 30+ second tasks |

---

## Sources

**Tier A (Vendor)**:
- [Claude Code Sub-agents Documentation](https://code.claude.com/docs/en/sub-agents)
- [Agent Teams Documentation](https://code.claude.com/docs/en/agent-teams)
- [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system) (2025-06-13; quotes re-fetched 2026-11-03) — each subagent needs "an objective, an output format, guidance on the tools and sources to use, and clear task boundaries"
- [Building a C Compiler with Parallel Claudes](https://www.anthropic.com/research/building-c-compiler)
- Boris Cherny: premature-orchestration principle (March 2026)
- Anthropic: Advisor strategy benchmark claims (April 2026)
- [What's new — Claude Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5) (released 2026-07-24, `claude-opus-5`, $5/$25; fetched 2026-08-13) — "In multi-agent frameworks, it delegates to subagents more readily"; "verifies its own work without being told to"; carried-over verification instructions "cause over-verification."
- [Prompting Claude Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) (fetched 2026-08-13) — recommends capping subagent delegation explicitly
- [Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2), "Set expectations for subagents" (read 2026-11-29): Tier A for the delegation behaviour described, Tier C with vendor bias flagged for Anthropic's own measured effect (the halved subagent count).
- Claude Code changelog v2.1.219 (2026-07-24) — "Subagents can now spawn nested subagents up to depth 3 by default (was 1)."
- [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) — `subagent-claude-code` opt-in provider (`packages/subagent/subagent-claude-code/README.md`); Tier A for its own docs/code (added 2026-08-19)
- [Agent SDK: Claude Code features](https://code.claude.com/docs/en/agent-sdk/claude-code-features) — omitting `settingSources` loads user + project + local settings and CLAUDE.md relative to cwd (added 2026-08-19)
- [tupils1/protocol-siftpp](https://github.com/tupils1/protocol-siftpp) — Protocol SIFT++, SANS "Find Evil!" finalist; DeepSeek model behind the Anthropic-compatible Messages API in a Claude Code-shaped harness (added 2026-08-19)

**Tier B (Validated)**:
- Li, Li, Jiang and Lou, ["When Sub-Agents Work in Parallel: The Promises and Pitfalls of Dynamic Concurrency in Long-Horizon Coding Tasks"](https://arxiv.org/abs/2610.10263), arXiv:2610.10263v1 (preprint, one study; Tables 1, 3 and 4, Section 6.2 and the implications-for-practitioners paragraph read 2026-11-29): controlled concurrency on/off comparison across three agents
- [glittercowboy/get-shit-done](https://github.com/glittercowboy/get-shit-done) — GSD orchestration. STATE.md for cross-session memory, fresh context per executor, .planning/ directory structure. README advises "overkill for simple tasks."
- [torchy55/caii](https://github.com/torchy55/caii) — CAII cognitive agents (moved from `skribblez2718/caii`, same commit author; old URL 404 as of 2026-11-30)
- Google TTD-DR Paper — Self-Evolution Algorithm
- Dexter Horthy / HumanLayer: CRISPY methodology, design doc pattern, vertical planning, "don't use prompts for control flow" principle (Authority 4/5; conference talk March 2026, validated across "thousands of engineers"). Upstream frozen — 12-factor-agents no activity since 2025-09, ACE since 2025-12; treat as historical reference (verified 2026-07-16).
- [ruvnet/claude-flow](https://github.com/ruvnet/claude-flow) — 60+ specialized agents, vector memory, swarm topologies, ReasoningBank. Enterprise-focused docs only; no production validation data referenced.
- Zhang / Kraska / Khattab: [arXiv:2512.24601](https://arxiv.org/abs/2512.24601) — Recursive Language Models. CodeQA accuracy 24% → 62% improvement. Status: emerging; all published results use GPT-5/GPT-5-mini, not Claude.
- Addy Osmani: ["Notes on Anthropic's Fable 5"](https://addyosmani.com/notes/fable-5/) (2026-07-06, fetch-verified 2026-08-13) — advisor/executor tier split, relaying Anthropic guidance ("Use Fable 5 as an 'advisor.' An executor (Sonnet 5) calls Fable 5 for guidance. Most tokens bill at [the] lower rate."). Also the Fable-landed-a-WebRTC-bug anecdote (illustrative only, no methodology). Practitioner relay of a first-party pattern — not an independent benchmark.
- Simon Willison: ["Judgement"](https://simonwillison.net/2026/Jul/3/judgement/) (2026-07-03) — delegate mechanical subagent work to cheaper tiers, keep judgment in the main loop. Practitioner authority; observational, not measured.
- Maintainer's own long-running, multi-session Claude Code project (direct observation, recorded 2026-11-03) — the dissenting delegation default, per-spawn model/effort and read-only finder scoping, pathspec commits and single-writer logs, phase-whole resume, and the claim-carrying brief habits. **One practitioner, one project, not independently corroborated.**

**Tier C (Low Confidence)**:
- Chase AI: Measured orchestration overhead benchmarks (Authority 2/5, single task type only)
- Jon Wiggins — Loop-engineering harness / Errorta (author-promotes-own-tool bias flagged; macOS-only alpha, not adoptable on this fleet; full entry in [SOURCES.md](../SOURCES.md))
- Claude-Flow cost estimate: $500K+/year compute. **Vendor-reported — not independently benchmarked.**

## Related Analysis

- [Harness Engineering](./harness-engineering.md) — Orchestration is one layer of the broader harness stack; see the 6-layer model and diagnostic framework
- [Agent-Driven Development](./agent-driven-development.md) — Parallel agent strategies and specialized agent design (finding-reviewer case study) from production repos
- [Scheduled & Looping Primitives](./scheduled-and-looping-primitives.md) — the unattended/scheduled face: `/loop`, `/goal`, Routines, Desktop scheduled tasks, and the audit signals for each
- [Behavioral Insights](./behavioral-insights.md) — Context strategies (recursive context management, Johari Window) applicable with any framework
- [Spec-Driven Development](../archive/patterns-v1/spec-driven-development.md) — The foundational methodology underlying all of these (v1 archive)

---

*Last updated: 2026-11-29 (controlled study of parallel subagents on and off, Li et al. arXiv:2610.10263, Table 3 read at arXiv; Fable 5.2 delegation note from the prompting guide; the "Zero setup" branch of the decision tree rewritten to say setup is free and cost is not). Prior: 2026-11-03 (new subsection: per-subagent model, effort and scope as first-party configuration — v2.1.251/257/271/277/292/302/316 — plus concurrent sessions on one checkout, git's per-worktree index, and pathspec commits; then single-practitioner observations from the maintainer's long-running project: a dissenting delegation default, phase-whole resume, per-spawn model/effort and read-only finders, single-writer logs, and a new subsection on briefing a session that shares none of your context). Prior: 2026-08-19 (delta additions only, SOURCE-REFRESH-2026-08-19-deepseek-harness.md: dsh subsection — Claude Code as worker under a non-Anthropic orchestrator, with the settingSources governance envelope; cross-model-family review gains its first shipped stacks in both directions. The `second-runtime-present` signal routes to harness-engineering + safety-and-sandboxing, not here — this doc cross-references it in prose only, keeping frontmatter in sync with the AUDIT-CONTEXT routing row. Frontmatter last-verified unchanged — no full-doc reverification.) Prior: 2026-08-13 (currency section — Opus 5 delegates more readily and Anthropic's prompting guide says cap it; nested-subagent default depth 1→3 in Claude Code v2.1.219; Opus 5 self-verification may make scripted verification sub-agents redundant. Added two cross-model-family orchestration patterns alongside the Wiggins row: advisor/executor tier split (Osmani relay of Anthropic guidance, Tier B) and Willison's keep-judgment-in-the-main-loop rule (Tier B). Sources updated; `last-verified` → 2026-08-13. No `model-version-*` signal added — this doc's applies-to-signals carry no model-version keys.). Prior: 2026-07-16 (Absorption Scan 2026-07 §1 — framework-selection-guide.md merged in: five-framework selection table, Claude-Flow and RLM sections, universally useful patterns, selection anti-patterns and summary; CRISPY/Horthy content flagged upstream-frozen; ECC URL corrected to affaan-m). Prior: 2026-07-10 (Reduction Phase 4 — native-mechanism half collapsed to the official docs; added the Errorta/Jon Wiggins cross-model-family-review paragraph; measured numbers and portfolio evidence preserved). Prior: 2026-06-15 (dynamic workflows; subagent 5-levels-deep recursion; `harness-dynamic-workflows`/`harness-background-tasks` signals). Prior: April 2026.*
<!-- graphify-footer:start -->

## Related (from graph)

- [`analysis/harness-engineering.md`](harness-engineering.md) [EXTRACTED (1.00) ×2] — references
- [`analysis/agent-driven-development.md`](agent-driven-development.md) [EXTRACTED (1.00)] — references
- [`analysis/memory-systems-archetype-a-curated-kb.md`](memory-systems-archetype-a-curated-kb.md) [INFERRED (0.60)] — semantically_similar_to

<!-- graphify-footer:end -->
