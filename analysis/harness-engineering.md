---
version-requirements:
  claude-code: "v2.1.0+"
version-last-verified: "2026-03-30"
measurement-claims:
  - claim: "APEX-Agents at launch (2026-01): best agent 24.0% Pass@1, best Pass@8 40.0% on real professional tasks"
    source: "Vidgen et al., APEX-Agents, Mercor, arXiv:2601.14242 (v1 2026-01-20, v3 2026-02-23); dataset CC-BY at huggingface.co/datasets/mercor/apex-agents. Disposed 2026-11-29: the launch figures are a published paper's and do not change, so they are frozen as a dated snapshot. Prior clause 'by 2026-08-28 the top score had risen to ~57-61%' (mercor.com/apex + llm-stats, both read 2026-08-28) dropped from this entry: a leaderboard reading is a separate, moving claim, and the body keeps it as a dated reading."
    date: "2026-01-20"
    revalidate: never   # published launch figures; the live leaderboard is a different claim
  - claim: "Vercel text-to-SQL: cutting ~15-18 specialized tools to 2 moved accuracy 4/5 to 5/5 (n=5), tokens -37%, steps -42%, 3.5x faster"
    source: "Andrew Qu, \"We removed 80% of our agent's tools\", vercel.com/blog/we-removed-80-percent-of-our-agents-tools, 2025-12-22"
    date: "2025-12-22"
    revalidate: "2027-02-28"
  - claim: "ECC (renamed from everything-claude-code): 136+ skills, 30 subagents as of the 2026-03-30 snapshot (star count dropped per the snapshot-stats convention; dated stats live in the SOURCES.md dossier)"
    source: "GitHub repository analysis. Re-verified 2026-11-04 via the GitHub trees API: affaan-m/everything-claude-code (now ECC) at e68233c, the last commit on or before 2026-03-30, has 136 skills/*/SKILL.md and 30 agents/*.md; main on 2026-11-04 has 314 and 71."
    date: "2026-03-30"
    revalidate: "2027-05-04"
  - claim: "superpowers: ~1.0M installs (1,009,371), 7-stage mandatory workflow"
    source: "claude.com/plugins/superpowers install counter + obra/superpowers README 'The Basic Workflow' (seven numbered stages, 'Mandatory workflows, not suggestions'), both read 2026-11-04, latest release v7.0.2. Prior (2026-03-30): 294K+ installs."
    date: "2026-11-04"
    revalidate: "2027-05-04"
  - claim: "NLH representation (v1 record, withdrawn in v2): OS-Symphony native code harness 30.4% vs NLAH 47.2% on OSWorld, 1.2k vs 34 LLM calls, 361.5 vs 140.8 min"
    source: "Pan et al. (Tsinghua + Harbin IT), arXiv:2603.25723v1 (2026-03-26), Table 2. Withdrawn 2026-05-18: v2 ('revise paper') drops the OS-Symphony code-vs-NLAH comparison entirely (re-checked against the v2 HTML 2026-11-05: neither 30.4 nor the 1.2k/34 call counts appear). Kept as a dated v1 record because the doc cited it; do not cite it as a current finding."
    date: "2026-03-26"
    revalidate: never   # withdrawn — the current version of the source no longer carries the comparison
  - claim: "Verifier module value is mixed and baseline-dependent: v2 adds +0.2 SWE-bench Verified / +8.4 OSWorld over a Basic of 73.0 / 44.4; v1 reported -0.8 / -8.4 over a Basic of 75.2 / 41.7"
    source: "Pan et al. (Tsinghua + Harbin IT), arXiv:2603.25723v2 (2026-05-18), Table 5 (add-one-module ablation; caption: compare within a benchmark column, not across) and Appendix F.1 ('Validation helps, but only when it stays close to the benchmark gate'), read from the v2 HTML 2026-11-05. Prior: v1 (2026-03-26) Table 3, same add-one-module design from a different Basic: verifier -0.8 SWE / -8.4 OSWorld, self-evolution +4.8 / +2.7, multi-candidate search -2.4 / -5.6."
    date: "2026-11-05"
    revalidate: "2027-05-05"
  - claim: "Meta-Harness: Rank 1 TerminalBench 2 with Haiku 4.5 via harness optimization"
    source: "Lee, Nair, Zhang, Lee, Khattab, Finn (Stanford + MIT), arXiv:2603.28052. Re-verified 2026-11-04: still v1 only; §4.3 says it ranks '#1 among all Haiku 4.5 agents' on TerminalBench-2 (scope is Haiku 4.5 agents, not overall; with Opus 4.6 it ranks #2)."
    date: "2026-03-30"
    revalidate: "2027-11-04"
  - claim: "6x performance gap from harness changes alone on the same benchmark"
    source: "Lee et al., Meta-Harness, arXiv:2603.28052 (paper's headline quote). Re-verified 2026-11-04 in v1 (the only version): 'Changing the harness around a fixed large language model (LLM) can produce a 6× performance gap on the same benchmark.'"
    date: "2026-03-30"
    revalidate: "2027-11-04"
  - claim: "Independent convergent finding: Opus 4.5 scores 12% on Cursor vs 2% on OpenCode (6x) - but the same table gives 3x for Sonnet 4.5, 1.5x for GLM-4.6, and an inverted result for GPT-5.1; the paper hedges to \"up to 6x\""
    source: "Tian et al., SWE-Bench Mobile, arXiv:2602.09540; published KDD '26, ACM SIGKDD Proceedings Vol. 2, pp. 8077-8087, 2026-08-08, DOI 10.1145/3770855.3818488"
    date: "2026-08-28"
    revalidate: "2027-08-28"
  - claim: "Harness Leaderboard v0.1.2, model held fixed: across all three models and both efforts, OpenCode 2.2.6 leads at 52.0% macro resolve (95% CI 49.1-54.8) and mini-swe-agent (bash only, 51.4%), Kimi Code (50.5%), Hermes Agent (50.3%) and Claude Code 2.1.300 (49.2%) are tied with it by the board's paired bootstrap; Qwen Code 44.7%, Codex 44.5%, OpenClaw 27.3% are not. Re-run flip rate 23.6% vs harness flip rate 28.6%. With Claude Code fixed, the model moves the score from 17.1% (Flint) to 69.8% (DeepSeek-V4.1-Flash); on one model the five best harnesses sit within about 2-5 points"
    source: "Niklaus, Harness Leaderboard (huggingface.co/spaces/joelniklaus/harness-leaderboard), board JSON /api/index generated 2026-11-09T13:27:19Z, version 0.1.2; CHANGELOG.md read 2026-11-09. Terminal-Bench 2.1 + DeepSWE v1.1, open Flash-class models only (GLM-5.3-Flash, DeepSeek-V4.1-Flash, Flint). The v0.1.1 board two days earlier ranked OpenCode 1.19.0 eighth at 35.5%; v0.1.2 replaced it with OpenCode 2 and passed every harness each model's real context window"
    date: "2026-11-09"
    revalidate: "2027-02-08"
  - claim: "v2 DAW built in 4 hours for $125 after harness simplification"
    source: "Anthropic engineering blog — Rajasekaran, 'Designing a harness for long-running application development' (anthropic.com/engineering/harness-design-long-running-apps, published 2026-03-24). Re-verified 2026-11-04: 'about 4 hours and $124 in token costs'; the run table totals 3 hr 50 min and $124.70, so $125 is a rounding."
    date: "2026-04-01"
    revalidate: "2027-11-04"
  - claim: "Behavioral harness on against off, 178 acceptance tests, 10 paired runs per model (Jain): GPT-6 Sol accepted 10 of 10 with and without the harness, at 11.33M against 1.08M tokens and 19m53s against 6m51s; GPT-6 Luna accepted 10 of 10 with the harness and 3 of 10 without, at 22.93M against 5.86M tokens and 35m against 15m56s."
    source: "Naresh Jain, 'Are harnesses worth the cost?', martinfowler.com, 2026-10-13, results tables, read 2026-11-29. One greenfield Java service, both models at low reasoning effort, non-Anthropic models."
    date: "2026-10-13"
    revalidate: "2027-04-13"
status: PRODUCTION
follows: "Willison 'designing agentic loops' canon (simonwillison.net/tags/coding-agents/) + Ronacher inner-vs-outer-loop essays (lucumr.pocoo.org — 'The Coming Loop', 2026-06-23) + Osmani own-the-outer-loop (addyosmani.com/blog/agentic-engineering/) (Tier B practitioner canons, verified 2026-07-16) — the harness-design commentary layer. Bar status: fails Supported (blog-form canons). Delta kept here: the Bitter-Lesson diagnostic, accretion heuristics, and portfolio measurements — verified 2026-07-16 that no canon or framework carries these (superpowers v6.1.1: zero 'bitter lesson' hits; the diagnostic is applied TO it in this doc). Advance trigger: a Supported harness-design guide (first-party or maintained community) absorbing the diagnostic function."
last-verified: "2026-08-13"
evidence-tier: Mixed
convergence: converged  # vendor-official (Anthropic best-practices page + engineering blog) + independent academic (arXiv:2603.28052, arXiv:2603.25723) + LangChain + mass-adopted community frameworks — all cited in-doc
applies-to-signals: [harness-hooks, harness-minimal, harness-comprehensive, commit-bursts, session-error-loop, model-version-opus-5, model-version-sonnet-5, model-version-4-8, harness-goal-completion-loop, harness-dynamic-workflows, second-runtime-present]
revalidate-by: 2027-02-13
---

# Harness Engineering: Diagnostic Framework for Agent Infrastructure

> **Collapsed 2026-07-10 (Reduction Phase 4).** The harness-design mechanism half is now first-party — Anthropic's official best-practices page (2026 rewrite) and "How Claude Code works in large codebases" (2026-05-14). This doc keeps the delta the official docs don't carry: the Bitter-Lesson diagnostic, the accretion heuristics, and the portfolio's measured evidence.
>
> **Citation note.** Paths under `project1/` name files on the author's machine, not in this repository. They are recorded as **provenance for a single-practitioner production deployment** — enough to identify what was inspected and when — and are deliberately not hyperlinks, because no reader of this repository can follow them. Treat every `project1/` claim at the Tier-B bar this repo gives uncorroborated single-project evidence.
>
> **Revalidated 2026-08-28.** All three expired claims in this document were re-checked against primary sources, and each verdict was then adversarially re-checked against the same sources. Two of the three had been mis-attributed to a YouTube video that was standing in for the actual study — that attribution chain, not the numbers, was the real defect.
>
> - **Frontier benchmark gap — SUPERSEDED.** The 24% traces to a real primary: Vidgen et al., *APEX-Agents*, Mercor, [arXiv:2601.14242](https://arxiv.org/abs/2601.14242). The number was transcribed correctly but is a January-2026 snapshot; the top score was ~57-61% when the leaderboard was read on 2026-08-28, and that reading has not been repeated here. The **"90%+ on benchmarks" half was never in the study** — it is the video's rhetorical framing, and has been dropped. See § The Harness Thesis.
> - **Vercel text-to-SQL — CONFIRMED, with corrections.** Primary located: [Andrew Qu, "We removed 80% of our agent's tools"](https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools) (2025-12-22). Tier upgraded B → A. The token figure here was **inverted** (-60% recorded; the post says -37%) and the accuracy delta was a single query flipping in an n=5 set. Both fixed.
> - **SWE-Bench Mobile — CONFIRMED.** Every number reproduced verbatim; now peer-reviewed (KDD '26, [DOI 10.1145/3770855.3818488](https://doi.org/10.1145/3770855.3818488)). But the 6× is the table's **maximum**, not its typical row, and it *predates* Meta-Harness by seven weeks — so "corroboration" was the wrong word. Both fixed.
>
> Per [`evidence-tiers.md`](evidence-tiers.md) § Expired but not invalid, this is what an expiry marker is for: it surfaced three real defects that a silent re-date would have preserved. Flagged rather than silently carried, because an expired claim presented without a marker is the exact currency failure [`prose-corpus-discoverability.md`](prose-corpus-discoverability.md) measures.

**Evidence Tier**: Mixed (A-B) — Anthropic engineering blog, expert practitioners, production-validated community frameworks

> **Following the Willison/Ronacher/Osmani harness canons since 2026-07-16.** New coverage effort on harness-design commentary goes to tracking those canons, not growing this doc. Delta kept: the Bitter-Lesson diagnostic, accretion heuristics, portfolio measurements.

**Canon-coverage update (2026-08-13, Willison + Ronacher legs; the Osmani leg is tracked separately).** Two things moved since the follow lane opened:

- **Willison's agentic-loops canon has a new home.** There is no direct sequel to "Designing agentic loops"; the material now accretes in his ongoing ["Agentic Engineering Patterns"](https://simonwillison.net/2026/Feb/23/agentic-engineering-patterns/) guide project (announced 2026-02-23, added to through August 2026) — track the guide, not the tag. His ["Judgement"](https://simonwillison.net/2026/Jul/3/judgement/) (2026-07-03, Tier B) is the load-bearing new post for this doc: grant the model judgment over implementation choices instead of prescriptive instructions, and push mechanical subagent work to cheaper tiers while keeping judgment in the main loop. That is the Bitter-Lesson diagnostic stated as a delegation rule, and it pairs directly with the Opus 5 deltas below (readier delegation, self-verification). His ["One-shotting a Raccoon Heist game using Claude Fable 5"](https://simonwillison.net/2026/Aug/5/raccoon-heist/) (2026-08-05) is the current high-water mark for minimal-harness one-shot work — a full 3D browser game from a single autonomous prompt via Claude Code for web, with the honest read: *"As a finished game project, it's mediocre. As a starting point from a single prompt I think it's very impressive."*
- **Ronacher added two pieces**, both counter-signals rather than endorsements: ["Better Models: Worse Tools"](https://lucumr.pocoo.org/2026/7/4/better-models-worse-tools/) (2026-07-04), treated as its own section below because it falsifiably attacks this doc's model-independence claim, and ["The Tower Keeps Rising"](https://lucumr.pocoo.org/2026/7/13/the-tower-keeps-rising/) (2026-07-13), which argues agent-assisted coding removes the friction that used to maintain shared team understanding — *"The tower does not fall, and so we do not notice what was lost."* The second is the social analogue of this doc's accretion heuristics: the harness can keep a codebase running while the team's model of it quietly decays, and no harness metric reports that.

## Purpose

This document evaluates **harness engineering** against two standing questions that recur every model release: whether a piece of harness machinery still earns its keep once the model gets smarter (the Bitter-Lesson diagnostic), and whether the harness has accreted complexity nobody has pruned back out (the accretion heuristics). Mechanism selection — which extension point to reach for, CLAUDE.md vs. hooks vs. skills vs. plugins vs. LSP — is now covered by Anthropic's official best-practices page and the "How Claude Code works in large codebases" guide (2026-05-14); this document doesn't re-derive that ground. What it keeps is the portfolio's measured evidence and the failure modes those two sources don't cover.

For domain-heavy projects (complex rule ecosystems, specialized tooling), see the companion document: [Domain Knowledge Architecture](./domain-knowledge-architecture.md).

---

## The Harness Thesis

> "The model is not the bottleneck; the harness is."
> — Prompt Engineering, "The AI Model Doesn't Matter Anymore" (February 2026)

The central claim: in 2026, raw model capability is becoming commoditized, so the infrastructure wrapped around the model — what it can see, what tools it can use, how it recovers from mistakes, how it tracks progress — determines whether an agent actually works.

**The study behind the video, and what it does and does not say** (re-sourced 2026-08-28). The video's "24% on real professional tasks" figure comes from Vidgen et al., *APEX-Agents* ([arXiv:2601.14242](https://arxiv.org/abs/2601.14242), Vidgen et al., Mercor; v1 2026-01-20, v3 2026-02-23) — 480 long-horizon investment-banking, consulting and corporate-law tasks. The [dataset card](https://huggingface.co/datasets/mercor/apex-agents) gives a benchmark-wide average of **1.82 estimated professional hours** per task (IB 1.36, law 2.40, consulting 1.69). At the benchmark's January 2026 launch the best agent scored **24.0% Pass@1** [20.7–27.3] (Gemini 3 Flash, Thinking=High), and no agent exceeded **40.0% Pass@8** [35.6–44.4] (GPT-5.2). That number is a dated snapshot, not a standing property: as of **2026-08-28** the top score is **~57–61%** — [Mercor's own leaderboard](https://www.mercor.com/apex/apex-agents-leaderboard/) reads Opus 5 (Max) **60.6% ±3.6%**, and [llm-stats](https://llm-stats.com/benchmarks/apex-agents) reads Grok 4.6 **57.5%** across 8 tracked models. Both fetched directly on 2026-08-28. Cite this as a snapshot with a date, never as "frontier models score 24%."

Two corrections to how this document used to present it. First, the **"90%+ on standard benchmarks" half of the pairing is not in the study** — the paper argues a sim-to-real gap qualitatively ("Existing agentic evals have a large sim-to-real gap... often narrowly scoped, highly contrived") and never makes that numerical comparison. The 90%/24% juxtaposition was the video's rhetorical framing, and has been dropped rather than re-sourced. Second, a 24% → ~60% move in seven months is partly **model capability**, which cuts against the strongest reading of this section's own thesis. Stated as inference rather than measurement, because the leaderboard runs on Mercor's Archipelago harness and trackers differ on variant — but the honest form of the thesis is that the harness is *a* major lever, not that the model is irrelevant. The section's load-bearing evidence is the controlled comparisons below (Meta-Harness [arXiv:2603.28052](https://arxiv.org/abs/2603.28052), NLH [arXiv:2603.25723](https://arxiv.org/abs/2603.25723)), which hold the model fixed (the NLH code-vs-natural-language comparison survives only as a v1 record, since v2 withdrew it).

What survives from APEX-Agents unchanged is the **failure taxonomy**, which is the part this document actually builds on: agents hit the 250-step limit "typically stuck in a loop", scored zero in at least 40% of runs, and were "repeatedly using unproductive tools" (5.66 more tool calls in unsuccessful than successful runs). Those are harness problems, not model problems — the same three failure patterns recur later in this document as the RETHINK-limb diagnostic.

---

## Harness Representation and Optimization

Research from March 2026 shows that **how** a harness is expressed and optimized matters independently of what it does.

### Natural Language Harness (NLH) Representation Gains

> **Dated v1 record, withdrawn in v2** (Tier B; arXiv:2603.25723 v1 2026-03-26, withdrawn 2026-05-18; provenance in frontmatter). The authors' revised paper no longer carries this comparison, so the table below records what v1 reported and nothing newer supports it.

In v1, migrating OS-Symphony's native code harness into a Natural Language Harness representation produced dramatic improvements:

| Metric | Native Code Harness | NLH Representation | Change |
|--------|--------------------|--------------------|--------|
| Performance | 30.4% | **47.2%** | +55% relative |
| Runtime | 361 min | **141 min** | -61% |
| LLM calls | 1,200 | **34** | -97% |

The harness did the same thing in both cases and only the representation changed, which v1 read as evidence that expressing harness logic in natural language is a distinct optimization axis from harness design itself. With the comparison withdrawn from v2, that reading rests on a single superseded table, so it is better treated as a hypothesis worth testing on your own harness than as a measured result.

Source: Pan, Zou, Guo, Ni, Zheng (Tsinghua University + Harbin Institute of Technology), ["Natural-Language Agent Harnesses"](https://arxiv.org/abs/2603.25723), 2026-03-26.

### Ablation Evidence: Verifier Value Depends on Baseline and Task

The same Tsinghua/Harbin paper (Pan et al., arXiv:2603.25723) ablates harness modules by adding one module at a time to a benchmark-specific Basic condition, and its two versions disagree about verifiers (Tier B; v2 2026-05-18 current, v1 2026-03-26 kept below; provenance in frontmatter). Selected rows from v2 Table 5, change from Basic in parentheses:

| Module added | SWE-bench Verified (Basic 73.0) | OSWorld (Basic 44.4) |
|--------|-----------------|-----------------|
| Verifier | 73.2 (**+0.2**) | 52.8 (**+8.4**) |
| Self-evolution | 78.8 (**+5.8**) | 52.8 (**+8.4**) |
| Multi-candidate search | 71.4 (**-1.6**) | 47.2 (**+2.8**) |
| File-backed state | 75.6 (+2.6) | 58.3 (+13.9) |
| Context compression | 72.0 (-1.0) | 36.1 (-8.3) |

The paper's caption asks readers to compare within a benchmark column, not across benchmark families, and its Appendix F.1 reads the verifier row as uneven but positive: *"Validation helps, but only when it stays close to the benchmark gate,"* meaning an explicit checking stage helps when what the verifier judges stays close to the benchmark's own acceptance criterion. v1's Table 7 made a compatible point from the other direction, with a SWE case (django-13406) where structured runs reported successful local revalidation and the official evaluator still failed.

**Prior: v1 (2026-03-26), Table 3**, same add-one-module design from a different Basic (75.2 SWE / 41.7 OSWorld): ~~verifier -0.8 / -8.4~~, ~~multi-candidate search -2.4 / -5.6~~, ~~self-evolution +4.8 / +2.7, "the only consistently helpful module"~~. This doc read v1 as "verifiers hurt" until 2026-11-05. In v2 the verifier sign flips on both benchmarks, and self-evolution is one of several modules positive on both columns (file-backed state, evidence-backed answering and dynamic orchestration are too), so neither v1 headline survives the revision.

**What that leaves for harness design**: the verifier effect moved by 1.0 point on SWE-bench and 16.8 points on OSWorld between two runs of the same design from different baselines, which says more about how sensitive module ablations are to the starting harness than about verifiers in general. The reading this doc takes is that verifier value is mixed, depends on the baseline and the task, and is most defensible when the check is aligned with the real acceptance gate (the test suite, the evaluator, the reviewer) rather than with the agent's own sense of done.

**Caveat**: this is benchmark evaluation, not production deployment, on a preprint that has not been peer-reviewed. Production environments with real consequences may benefit from verification that benchmarks don't reward.

### Meta-Harness: Automated Harness Optimization

Lee, Nair, Zhang, Lee, Khattab, Finn (Stanford + MIT) treat the harness itself as an optimization target:

- An agentic proposer reads failed execution traces
- It diagnoses breakages and writes a complete new harness
- Cost: ~10M tokens per iteration, 82 files read per round
- Result: **76.4% on TerminalBench-2 with Opus 4.6** (rank 2 among Opus agents) and **37.6% with Haiku 4.5** (rank 1 among Haiku agents, outperforming Goose at 35.5%) — a smaller, cheaper model outranking larger ones through harness optimization alone

**Cross-model transfer**: a harness optimized on one model transferred to five others, improving all of them (+7.7 points on text classification using 4× fewer context tokens; +4.7 points on IMO-level math across five held-out models). This is strong evidence that harness quality is model-independent — good infrastructure helps any model.

**Convergence note**: Andrej Karpathy (Authority 4/5) independently described the same concept — meta-optimization of program.md — without referencing the Stanford+MIT work.

Source: Lee, Nair, Zhang, Lee, Khattab, Finn (Stanford + MIT), ["Meta-Harness: End-to-End Optimization of Model Harnesses"](https://arxiv.org/abs/2603.28052), 2026-03-30.

### 6× Performance Gap from Harness Changes Alone

The Meta-Harness paper states it as the headline finding: *"Changing the harness around a fixed large language model (LLM) can produce a 6× performance gap on the same benchmark."* No model changes, no prompt changes — purely orchestration code.

**Specific replication with full citation**: LangChain's terminal-bench-2 submission moved from outside the top 30 to rank 5 by changing only the harness code. LangChain published the work as ["Improving Deep Agents with Harness Engineering"](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering) (2026-02-17): deepagents-cli went **52.8% → 66.5% on TerminalBench-2** (13.7 points) holding gpt-5.2-codex constant, via five documented middleware changes: (1) a self-verification loop (`PreCompletionChecklistMiddleware`), (2) startup directory/tooling mapping (`LocalContextMiddleware`), (3) per-file edit-count loop detection for "doom loops," (4) a "reasoning sandwich" effort allocation (xhigh-high-xhigh) across plan/build/verify, and (5) time-budget warnings.

**Independent convergent finding**: Tian et al. *SWE-Bench Mobile* ([arXiv:2602.09540](https://arxiv.org/abs/2602.09540), 2026-02-10; published KDD '26, ACM SIGKDD Proceedings Vol. 2, pp. 8077-8087, [DOI 10.1145/3770855.3818488](https://doi.org/10.1145/3770855.3818488)) reports the same model (Opus 4.5) scoring **12% on Cursor vs 2% on OpenCode** across 22 agent-model configurations — 6×, in a separate and now peer-reviewed venue, on a separate benchmark, from scaffold differences alone.

> **Three qualifications, added 2026-08-28 on revalidation.** (1) *Convergent, not corroborating*: SWE-Bench Mobile (2026-02-10) **predates** Meta-Harness (2026-03-30) by seven weeks. It cannot corroborate a later finding; it independently converges on it. (2) *6× is the maximum row, not the typical one*: the same table gives **3× for Sonnet 4.5**, **1.5× for GLM-4.6**, and an **inverted** Cursor/OpenCode result for GPT-5.1 (2% vs 6%, tabulated as an ∞ gap because Codex scores 0). The paper's abstract and Table 6 caption both hedge to "up to 6×". (3) *The floor may be a misconfiguration, not a gradient*: Opus 4.5's spread across the three commercial agents alone is 3× (Cursor 12 / Claude Code 8 / Codex 4), and the 2% floor comes from OpenCode + Opus 4.5 — which Table 3 shows is also the **most expensive** configuration tested at $9.33/task. That shape suggests a badly-paired scaffold rather than a clean scaffold-quality gradient. This matters because the figure is deployed here as a general harness multiplier.

Source: Lee et al., Meta-Harness, arXiv:2603.28052 (primary); Tian et al., SWE-Bench Mobile, arXiv:2602.09540 (independent convergent finding).

---

## The "Less Is More" Evidence

The strongest and most counterintuitive finding across all sources.

### The Vercel Experiment

**Primary source located 2026-08-28**, replacing a second-hand video citation: [Andrew Qu, "We removed 80% of our agent's tools"](https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools), Vercel engineering blog, 2025-12-22. Tier **C**, vendor bias flagged (re-tiered from A on 2026-11-09 under Decision 15: a vendor measuring its own agent on its own SDK and sandbox, n=5, task set unpublished; still the primary for what Vercel did). Run conditions: Claude Opus 4.5 via the AI SDK, executing in Vercel Sandbox.

Vercel's text-to-SQL agent carried **~15-18 specialized tools** (the post labels the set "15" but enumerates 17 names; ZenML's write-up counts 18 — "80%" is Vercel's own headline round-down). Complex error handling. It answered 4 of 5 evaluation queries correctly.

They cut the set to **two** tools: `ExecuteCommand` and `ExecuteSQL`. Note that a dedicated SQL tool was *retained* — this was a reduction to general-purpose capability, not an elimination of domain tooling.

| Metric | ~15-18 Specialized Tools | 2 General Tools | Change |
|--------|------------------|----------------------|--------|
| Accuracy | 4/5 | **5/5** | +1 query (n=5) |
| Token usage | ~102k | **~61k** | -37% |
| Steps | ~12 | **~7** | -42% |
| Speed | 274.8s | **77.4s** | 3.5x faster |

> **Read the accuracy row narrowly.** The entire accuracy result is **one query out of five** flipping, with no repeats and no variance reported. The directional finding — fewer, more general tools beat many specialized ones — is what this document cites definitively; the "80% → 100%" figure is not a rate and should never be quoted as one. Confidence capped at **MEDIUM** despite the Tier A source, per [`evidence-tiers.md`](evidence-tiers.md): tier grades the *source*, not the sample size.
>
> The token row was recorded here as "40% of original / -60%" until 2026-08-28. That was **inverted**, and overstated the saving by 23 points. The post's stated figure is 37%; its own rounded endpoints give -40%, matching Vercel's tweet. Raw endpoints are shown above so a future revalidator does not re-flag the discrepancy as an error.

### The Manus Experience

Manus (acquired by Meta) rebuilt their agent framework five times in six months. Their biggest performance gains came from **removing features** — ripping out complex document retrieval and fancy routing logic, replacing them with general-purpose shell executions and structured handoffs.

They also solved a critical memory problem: tasks requiring ~50 tool calls caused performance degradation even with large context windows (signal drowned by noise). Solution: treat the file system as external memory. Write important information to markdown files; read when needed.

### The Bitter Lesson (Richard Sutton, Applied to Agents)

Sutton's core argument: approaches that scale with computational power always beat approaches relying on human-engineered domain knowledge.

Applied to agent harnesses: **as models get smarter, your harness should get simpler**. If you are adding hand-coded logic and specialized routing with every model upgrade, you are swimming against the current.

> "Every piece of your harness should be built for deletion — ready to be removed when the model no longer needs it."

### v2 Harness Simplification (Anthropic, April 2026)

Anthropic's Claude Code v2 with Opus 4.6 provides concrete evidence for "harness should simplify as models improve":

- **Removed**: Sprints, contract negotiation, context resets
- **Replaced with**: Single build session with evaluator at the end only
- **Result**: DAW built in 4 hours for $125

This is a vendor demonstrating the Bitter Lesson on their own product — stripping orchestration complexity because the model no longer needs it. The evaluator-at-the-end pattern also matches the ablation evidence above: self-evolution during work, verification only at completion.

The generator/evaluator pattern this simplifies traces to Anthropic's primary write-up: Prithvi Rajasekaran, ["Designing a harness for long-running application development"](https://www.anthropic.com/research/harness-design-long-running-apps) (2026-03-24, Tier A) — three agents (planner/generator/evaluator), a Playwright-driven evaluator scoring quality/originality/craft/functionality across 5–15 iterations, ~4 hours at ~$200/6hr versus ~$9/20min for a single-agent pass. It's also the source of the self-evaluation caution this document leans on: agents asked to grade their own work "tend to respond by confidently praising the work — even when... the quality is obviously mediocre," which is why verification belongs in a separate evaluator rather than the generator's own self-report.

**Caveat — vendor-side regression in the same window**: the same vendor shipped a quality regression spanning March 4 – April 20, 2026 ([April 23 postmortem](https://www.anthropic.com/research/april-23-postmortem)) — reasoning-effort default flipped to `medium`, an extended-thinking-block caching bug, and a system-prompt verbosity cap that hurt coding quality. None of these invalidate the v2 simplification thesis (the orchestration changes were a separate workstream), but they demonstrate that "trust the vendor's defaults" is the wrong reading. Harness designers should pin effort levels explicitly and treat vendor-side defaults as version-anchored. See [Behavioral Insights — April 2026 Postmortem](behavioral-insights.md#vendor-side-quality-regression-case-study-the-april-2026-postmortem) for the full analysis.

Source: Anthropic engineering blog, April 2026. Authority 5/5.

### Loop Engineering and the RETHINK Limb

"Loop engineering" (Boris Cherny, June 2026; term coined by Addy Osmani) labels the orchestration and iteration-cadence layer this document already covers: GENERATE → SELECT → EVALUATE → ACCUMULATE → PUBLISH → RETHINK. It doesn't replace the harness-engineering framing — it stresses cadence, where harness engineering is the whole infrastructure stack — but splitting the loop into stages shows one recurring pattern: the Act stages (generate, evaluate, publish) get built first and hardest, while RETHINK — re-deriving the question the loop is answering before the next iteration — is usually weak or missing. Karpathy's complementary framing is that coding is the ideal self-improvement loop because it has built-in verification — "tests pass or fail, programs run or crash, diffs can be inspected" (Tier B, [Sequoia Ascent 2026](https://karpathy.bearblog.dev/sequoia-ascent-2026/), 2026-04-30) — but that verification keeps the Act limb honest without ever asking whether the loop is still solving the right problem. In harness terms, RETHINK isn't a new layer; it's the part of state-tracking and verification that checks the objective itself, not just the work toward it. A fast Act limb paired with a stale Orient limb produces confident motion toward the wrong target — the same failure the 24%-on-real-tasks study attributed to agents that "lost track of their original objective" and "looped back to approaches already tried."

A single-practitioner instance makes the fix concrete (Tier B, not independently reproduced): a security-data research project scored its own loop in `LOOP-ENGINEERING-DESIGN-2026-06-15.md`, found GENERATE/EVALUATE strong but RETHINK absent — gap G4, "no standing question-quality / drift instrument — the human is the instrument" — and wired the fix in as a step-0 ORIENT opening every iteration of two standing loop-state machines (`BENCH-LOOP-STATE.md`, `CONSOLE-LOOP-STATE.md`). The productized scheduling primitives (`/loop`, `/goal`, Routines) get their own treatment in [Scheduled & Looping Primitives](scheduled-and-looping-primitives.md); the generalized "does each mechanism still match its intent?" pass is [Intent-Alignment Audit](intent-alignment-audit.md).

### Counter-signal: Opus 4.7 Pushes *Prompt* Complexity Up (April 2026)

The Bitter Lesson predicts monotonic simplification as models improve. Opus 4.7 complicates the picture: the *harness* continues to simplify (Anthropic's migration guide confirms "fewer subagents spawned by default," "fewer tool calls by default"), but the *prompt* may need to be **more explicit**, not less.

4.7's literal interpretation (see [Model Migration Anti-Patterns](model-migration-anti-patterns.md)) means instructions that 4.6 successfully generalized now fail silently. Remediation per the Anthropic migration guide: enumerate cases, anchor triggers, declare dispatch mechanism, add verbosity directives. These are prompt-side additions, not harness-side.

**Diagnostic split for 4.7**:

| Layer | Direction | Evidence |
|---|---|---|
| Harness (orchestration, tooling, subagent wiring) | ↓ Simpler | Anthropic migration guide: fewer default subagents, fewer tool calls |
| Prompt (instructions, CLAUDE.md, skill bodies) | ↑ More explicit | Anthropic migration guide: literal interpretation, no silent generalization |

This does not invalidate the Bitter Lesson — the *orchestration* around the model is still simplifying. But the prompt itself is a joint product of human intent and model inference, and 4.7 shifts the inference burden back to the human. Treat this as version-scoped: a future model that re-adds intent inference would reverse the prompt-complexity pressure.

Source: Anthropic migration guide (April 2026), [Model Migration Anti-Patterns](model-migration-anti-patterns.md). Authority 5/5 (Tier A).

**Opus 4.8 update (2026-05-28)**: the prompt-side pressure *persists* — 4.8 keeps the literal-interpretation posture, so the prompt-complexity guidance above is unchanged. Three 4.8 deltas do touch the harness layer and are worth re-tuning for ([4.8 docs](https://platform.claude.com/docs/en/about-claude/models/whats-new-claude-4-8), Tier A):

| 4.8 delta | Harness-layer implication |
|---|---|
| **Fewer compactions + better compaction recovery** ("long agentic traces stay on task with fewer derailments after compaction") | Compaction-timing heuristics tuned on 4.7 are likely *too aggressive* on 4.8. The document-and-clear / fresh-session discipline (and the 60% context trigger in [Behavioral Insights](behavioral-insights.md)) remains the safe default, but re-measure before assuming the same intervention cadence — 4.8 may sustain longer traces between resets. Do not assume a fixed token threshold carried over from 4.7. |
| **Better tool triggering** ("less likely to skip a tool call the task required") | The harness still needs mechanical enforcement (PreToolUse hooks, explicit Read steps) for 100%-adherence requirements — the improvement is a frequency reduction, not a guarantee. But the "references not read" symptom that pushed users toward heavy enforcement scaffolding is *softer* on 4.8; audit whether some belt-and-suspenders enforcement can be relaxed. |
| **Adaptive thinking is the only thinking mode; extended-thinking budgets return 400; default effort `high`** | Any harness or skill still passing `thinking: {type: "enabled", budget_tokens: N}` will hard-fail with a 400 on 4.8. Migrate to `thinking: {type: "adaptive"}` + the `effort` parameter (`low`/`medium`/`high`/`xhigh`). The reasoning-budget allocation pattern (e.g., LangChain's "reasoning sandwich" xhigh-high-xhigh across plan/build/verify, cited above) is expressed via *effort levels* in Claude Code and is unaffected — but any raw-API harness using numeric token budgets must be ported. |

This is a recovery release for harness purposes: 4.8 reduces the 4.7 failure modes that most stressed the harness (compaction derailment, skipped tool calls), while the one hard-breaking change is the extended-thinking-budget 400.

**Opus 5 update (2026-07-24): the vendor's guidance now says *delete* the crutches.** Opus 5 (`claude-opus-5`, $5/$25 per Mtok, 1M context, training cutoff May 2026) shipped 2026-07-24 as a *"step-change improvement over Claude Opus 4.8, with the largest gains in deep reasoning, agentic and long-horizon tasks, and test-time compute scaling"*; Opus 4.8 moved to **Legacy models** in the same pass ([What's new in Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5), Tier A, fetched 2026-08-13). Claude Code v2.1.219 makes it the default Opus model and raises nested subagent depth from 1 to **3 by default**.

This is the sharpest instance yet of the Bitter Lesson landing on a real harness. Prior releases *permitted* simplification and left the pruning to the operator; Opus 5's own documentation **instructs deletion** — verbatim: *"It also verifies its own work without being told to, so remove verification instructions carried over from earlier models…; they cause over-verification on Claude Opus 5."* A harness that accreted verification steps for 4.6/4.7/4.8 is now carrying accretion debt that the vendor has named and priced. Run the accretion heuristics against it before the next model release, not after.

| Opus 5 delta (Tier A) | Harness-layer implication |
|---|---|
| **Self-verifies without being told**; guidance explicitly says to remove carried-over verification instructions, which *"cause over-verification"* | Textbook accretion debt: delete the verification scaffolding added for older models — checklists that re-read files, "now double-check your work" tails, self-review skill stages. This doc used to cite the Pan et al. v1 ablation (verifiers -0.8 SWE / -8.4 OSWorld) as convergent evidence, but v2 (2026-05-18) reverses that sign (+0.2 / +8.4; see Ablation Evidence above), so the case for deleting self-verification instructions now rests on the vendor's Opus 5 guidance alone. Keep *separate-evaluator* verification (the Rajasekaran generator/evaluator split) — that is not the thing being deleted, and it is the form v2's appendix supports (a check aligned with the real acceptance gate); self-report tails are. |
| **Delegates to subagents more readily** in multi-agent frameworks; **nested depth 3 by default** in Claude Code v2.1.219 (was 1) | Invert the 4.7-era instruction. Where 4.7 needed an explicit *dispatch mechanism declared* to get subagents used at all, Opus 5 needs an explicit **cap** — say how many subagents, how deep, and what stays in the main loop. The [prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) (Tier A) states this directly: cap subagent delegation explicitly. Depth-3-by-default also multiplies the blast radius of any unattended loop — see [Safety & Sandboxing](safety-and-sandboxing.md). |
| **Longer default user-facing responses and written deliverables; narrates progress more often in agentic sessions** | Prompt explicitly for response length (per the same guide). The 4.7-era *verbosity directives* — added because 4.7 under-explained — now need re-tuning in the opposite direction. Narration also inflates transcript size on long agentic traces: re-measure context-consumption heuristics rather than porting 4.8's. |
| **Effort ladder gains `max`; thinking is on by default; `thinking: disabled` at `xhigh`/`max` returns 400** | A second hard break in the same family as 4.8's budget-token 400. Any harness that disables thinking while requesting top-end effort now fails outright. The "reasoning sandwich" effort-allocation pattern (LangChain, above) gains a rung — but re-measure before spending `max` everywhere; more effort is a cost lever, not a free upgrade. |

**Fast mode** (research preview, Tier A: [Claude Code docs](https://code.claude.com/docs/en/fast-mode) + [API docs](https://platform.claude.com/docs/en/build-with-claude/fast-mode)) is a *serving-speed* lever, not a harness or capability lever: Opus 5 and Opus 4.8 only, up to **2.5× output tokens/sec**, **same model with no capability change**, priced at $10/$50 per Mtok, toggled with `/fast`. Treat it the way this document treats effort levels — an explicit, version-anchored, cost-bearing setting, not a default. It does not substitute for harness work: nothing in the 6× orchestration evidence above is a throughput problem.

**Sonnet 5 note (tokenizer, not harness)**: `claude-sonnet-5` is confirmed at **$2/$10 per Mtok permanently** as of 2026-08-10 (the introductory price became the standing price), but its tokenizer emits roughly **30% more tokens** for the same text than Sonnet 4.6's. Any harness carrying token-budget thresholds, context-percentage triggers, or cost models calibrated on Sonnet 4.6 under-counts by about a third on Sonnet 5 — re-baseline the numbers before trusting a cross-tier cost comparison or a compaction trigger.

### Counter-signal: tool schemas are not neutral (Ronacher, July 2026)

The strongest new challenge to this document's model-independence claim. Armin Ronacher's ["Better Models: Worse Tools"](https://lucumr.pocoo.org/2026/7/4/better-models-worse-tools/) (2026-07-04, Tier B, fetch-verified 2026-08-13) reports that **Opus 4.8 and Sonnet 5 invented spurious fields in the edit schema of his third-party tool** — a failure absent in older Claude models and absent in Codex. His hypothesis: reinforcement learning inside Claude Code's own forgiving harness trains models toward Claude Code's tool-schema shapes, so schemas that differ from them get quietly penalized. Verbatim:

> "Tool schemas are not neutral, at least not on Anthropic models."
>
> "Alternative tool schemas might not just be unfamiliar. They might be implicitly punished."

Why this matters here specifically: the Meta-Harness cross-model-transfer result above is this document's evidence that "harness quality is model-independent — good infrastructure helps any model." Ronacher's finding does not contradict the transfer result (harness *structure* still transfers), but it carves out a real exception at the **tool-schema layer**: on Anthropic models, schema shape is now a model-specific variable, and a schema that looks cleaner in the abstract may score worse than one that mirrors Claude Code's conventions. It also cuts against the naive reading of the Bitter Lesson — "build whatever, the model will wash out the difference." Not at this layer, not on these models, not right now.

It is a single practitioner's observation on one tool, and it is **falsifiable in the obvious way**: fix a task, run the same non-Claude-Code-shaped schema against Claude and non-Claude models, and count invented fields. Until someone runs that, treat it as a design caution with a cheap mitigation — when writing custom tool definitions for Claude, mirror the shapes Claude Code already uses (its edit/read/bash argument conventions) rather than inventing a house style, and check tool-call arguments against the schema rather than assuming well-formedness.

Ronacher's ["The Coming Loop"](https://lucumr.pocoo.org/2026/6/23/the-coming-loop/) (2026-06-23, Tier B) supplies the matching framing for the layer above: he names **harness loops** — external orchestration that keeps agent work alive past the model's own stopping point, where *"The task stays alive beyond the point where the model by itself would normally have said: 'I am done.'"* He rates them good for narrow tasks and worrying for permanent codebases, because they *"add fallbacks instead of making bad states impossible…paper over unclear design with more machinery."* That is this document's accretion anti-pattern arriving from the opposite direction: a loop that survives the model's own judgment about completion is machinery, and machinery is the thing the Bitter-Lesson diagnostic asks you to justify each release.

---

## Three Harness Philosophies: The Bitter-Lesson Read

Three community approaches sit at different points on the Bitter-Lesson spectrum. ECC (renamed from everything-claude-code) is batteries-included — 136+ skills, 30 subagents, 60+ commands as of the 2026-03-30 snapshot, an Anthropic hackathon winner, mass-adopted (dated stats: SOURCES.md dossier) — and ranks lowest on Bitter-Lesson alignment: its runtime profiles (`ECC_HOOK_PROFILE=minimal`) let you dial complexity down, but the default trajectory adds tooling with each release, working against the Vercel/Manus evidence above. Superpowers is methodology-enforced — a mandatory 7-stage workflow, ~14 skills, 294K+ installs at the 2026-03-30 snapshot (~1.0M by 2026-11-04) — and ranks in the middle: it enforces process without adding tools, so it doesn't accrete the way ECC does, though the ceremony has a real cost on small tasks. Anthropic's own minimal approach (CLAUDE.md + progress file, a 2-agent architecture, external artifacts as memory) ranks highest: it's the one most clearly built for deletion. GitHub stars and plugin installs are different metrics measuring different things — useful within their own claim, not comparable to each other.

---

## Anti-Patterns

| Anti-Pattern | Source | Symptom | Fix |
|-------------|--------|---------|-----|
| Tool proliferation | Vercel experiment | Low accuracy despite many specialized tools | Strip to general-purpose tools |
| Context stuffing | Manus experience | Performance degrades at 50+ tool calls | File system as external memory |
| Hook storms | ECC patterns | Excessive token consumption from cascading hooks | Runtime profiles (`ECC_HOOK_PROFILE=minimal`) |
| Ceremony overhead | Superpowers pattern | Small tasks take disproportionate time | Scale harness to task complexity |
| Configuration drift | Anthropic minimal | Team members get inconsistent results | Hooks for enforcement + shared settings.json |
| Swimming against the current | Bitter Lesson | Harness complexity grows with each model upgrade | Build every component for deletion |
| Harness-as-specification neglect | Video thesis | Building agent first, retrofitting tests later | Define harness (behavioral tests) before agent logic |
| Accretion without pruning | Practitioner heuristic | Repo accumulates custom code and raw captures the model must re-read each session | Necessity ladder before writing code (see [Secure Code Generation](./secure-code-generation.md)); archive or delete superseded material |

---

## The "Model Doesn't Matter" Thesis: Evaluation

### Evidence Supporting the Thesis

| Evidence | Source | Tier |
|----------|--------|------|
| Harness design was the breakthrough for long-running agents | Anthropic engineering blog (Nov 2025) | A |
| Best agent 24.0% Pass@1 on real professional tasks at the 2026-01 launch (max Pass@8 40.0%); ~57-61% by 2026-08-28 — the *failure modes* are harness (loops, unproductive tool use), the *level* has moved | Vidgen et al., APEX-Agents, Mercor, [arXiv:2601.14242](https://arxiv.org/abs/2601.14242) (Jan 2026; leaderboard read 2026-08-28) | B |
| Removing tools improved accuracy, speed, and cost (Vercel): ~15-18 tools → 2, tokens -37%, steps -42%, 3.5x faster; accuracy 4/5 → 5/5 on n=5 | [Vercel engineering blog](https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools), Andrew Qu, 2025-12-22 (first-party production measurement) | C, vendor bias flagged (was A; re-tiered 2026-11-09, Decision 15; n=5) |
| Removing features was the primary optimization (Manus) | Manus context engineering (5 rebuilds) | B |
| Same harness works across Claude Code, Cursor, OpenCode, Codex | everything-claude-code cross-platform support | B |
| Boris Cherny's success depends on parallel sessions, hooks, permissions — all harness | Boris Cherny interviews (March 2026) | A |
| NLH representation: same harness logic, 30.4% → 47.2% perf + 1200 → 34 LLM calls (dated v1 record, 2026-03-26; withdrawn in v2, 2026-05-18) | Pan et al. (Tsinghua + Harbin IT), [arXiv:2603.25723](https://arxiv.org/abs/2603.25723) (March 2026) | B |
| Meta-Harness: Haiku 4.5 ranks #1 among Haiku agents on TerminalBench-2 via harness optimization alone | Lee, Nair, Zhang, Lee, Khattab, Finn (Stanford + MIT), [arXiv:2603.28052](https://arxiv.org/abs/2603.28052) (March 2026) | B |
| **"Changing the harness around a fixed LLM can produce a 6× performance gap on the same benchmark"** (paper's headline quote) | Lee et al., Meta-Harness, [arXiv:2603.28052](https://arxiv.org/abs/2603.28052) (March 2026) | B |
| Independent convergent finding: Opus 4.5 scores 12% on Cursor vs 2% on OpenCode (6×, scaffold-only) — but the same table gives 3× for Sonnet 4.5, 1.5× for GLM-4.6, and an inverted Cursor/OpenCode result for GPT-5.1 (2% vs 6%, gap marked ∞ because Codex scores 0). The paper hedges to "up to 6×" | Tian et al., SWE-Bench Mobile, [arXiv:2602.09540](https://arxiv.org/abs/2602.09540) (Feb 2026; KDD '26, [DOI 10.1145/3770855.3818488](https://doi.org/10.1145/3770855.3818488)) | B |
| v2 harness simplification: removed sprints/negotiation, DAW in 4h/$125 | Anthropic engineering blog (April 2026) | A |
| **1000+ PRs in 3 weeks** with ~5 manual IDE edits — review-loop development | Nick Schrock, Dagster founder (Dec 2025) | B |
| **3x velocity** with agents handling commits, changelogs, docs, releases — org transformation | Matthias Vallentin, Tenzir CEO (Dec 2025) | B |
| Grep with a good harness ≥ vector retrieval on LongMemEval across 4 harnesses; scores depend strongly on harness regardless of retrieval choice | Sen, Kasturi, Lumer, Gulati, Subbiah (PwC US), [arXiv:2605.15184](https://arxiv.org/abs/2605.15184) (May 2026) | B |

### Production-Scale Agent-Driven Development (New Evidence, April 2026)

Two practitioners give the production-scale version of the table rows above, and both attribute the gains to the harness rather than the model. **Nick Schrock (Dagster)** merged 1,000+ PRs in 3 weeks with about 5 manual IDE edits, via a local-dev -> cloud-review -> agent-applies-feedback loop where CI errors are downloaded and fixed automatically ("This isn't vibe coding. The process is still software engineering forward."). **Matthias Vallentin (Tenzir)** got a 3x velocity improvement with agents handling commits, changelogs, docs, and releases, framed as org transformation rather than individual productivity — the same team whose MCP vs Skills production data ([MCP vs Skills Economics (archived 2026-11-03)](../archive/mcp-vs-skills-economics.md)) showed a 50% cost reduction through architecture choices.

### DeepSeek Harness and SANS Find Evil! (New Evidence, 2026-08-19)

Two events from the same August week extend the thesis with adoption evidence rather than another benchmark, and both are recorded as delta only, per the follow-lane freeze above. **DeepSeek Harness (dsh) v0.1** (released 2026-08-13, MIT, [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness); Tier A, each claim to the named file in that repo) is a major-lab everything-is-a-plugin runtime that independently adopted the Claude Code artifact set rather than inventing an alternative: it reads AGENTS.md and CLAUDE.md natively (packages/context/agent-instructions/README.md), implements the SKILL.md format with the same frontmatter keys, `disable-model-invocation` and `user-invocable` included (docs/subsystems/skills.md), speaks MCP client-side (docs/config-catalog.md), bridges Claude Code hooks.json partially (7 of Claude Code's 30 hook events, command-type hooks only; packages/hooks/hooks-claude-code/README.md), and drives Claude Code itself as an opt-in one-shot subagent through the official Agent SDK (packages/subagent/subagent-claude-code/README.md). A competing runtime re-implementing these artifacts is convergence evidence of a kind the benchmark rows above don't supply, because it prices the harness layer as the thing worth being compatible with, though the partial hooks bridge cuts the other way: hooks-for-automation practice transfers partially, not as-is.

The same week, SANS' **Find Evil!** autonomous-IR hackathon reached its finalist stage with the harness as the explicit unit of competition — the winners page promises "What separates a harness from a model" and notes that several judges "wrote their own harnesses to check the harnesses" (Tier A, [sans.org/go/find-evil-hackathon-winners](https://www.sans.org/go/find-evil-hackathon-winners) plus the Devpost finalists update at findevil.devpost.com; winners pending 2026-08-26). The base platform, Protocol SIFT ([teamdfir/protocol-sift](https://github.com/teamdfir/protocol-sift)), is a DFIR-tuned Claude Code configuration; 4 of the 5 finalists ride Claude Code plus a custom MCP server as the security boundary, and one runs a DeepSeek model through the Anthropic-compatible Messages API. All five enforce hallucination control architecturally, gating findings on citations validated against an append-only audit log before they can be reported, which reads as the harness thesis operating as security engineering.

### Evidence Nuancing the Thesis

| Evidence | Source | Tier |
|----------|--------|------|
| Lower-tier models (Haiku, Flash) still need more structured tooling | Video acknowledgment | B |
| **Harness value depends on model tier, in one controlled run.** On 178 acceptance tests with 10 paired runs per model, the stronger model was accepted 10 of 10 with and without a behavioral harness and paid about 10.5 times the tokens and 2.9 times the time for it; the cheaper model was accepted 3 of 10 without the harness and 10 of 10 with it, at about 3.9 times the tokens. Limits: one greenfield Java service with a detailed brief, low reasoning effort, non-Anthropic models (GPT-6 Sol and Luna), and the harness added guides and sensors together so their separate effects are not known. Jain's own reading: "A behavioral harness is not an automatic win for every model on every task" | Naresh Jain, ["Are harnesses worth the cost?"](https://martinfowler.com/articles/are-harnesses-worth-the-cost.html) (2026-10-13, read 2026-11-29); supports hedge 1 below with a measured case and does not change the verdict | B |
| Model version changes (Opus 4.5→4.6) require harness retuning | Behavioral Insights — prompt sensitivity | A |
| Opus 4.7 literalism pushes *prompt* complexity up while harness simplifies; persisted on 4.8 (**4.8 is Legacy as of 2026-07-24**) | Anthropic migration guide (April 2026); [4.8 docs](https://platform.claude.com/docs/en/about-claude/models/whats-new-claude-4-8) (May 2026) | A |
| Opus 4.8 recovered harness-stressing 4.7 failure modes (fewer compactions, better tool triggering); one hard-break: extended-thinking budgets now 400 | [4.8 docs](https://platform.claude.com/docs/en/about-claude/models/whats-new-claude-4-8) (May 2026) | A |
| **Opus 5 partly reverses the prompt-complexity pressure — by instructing deletion**: remove carried-over verification instructions (they cause over-verification), cap subagent delegation explicitly (readier delegation + depth 3 default in CC v2.1.219). Length is the one addition: prompt for it explicitly | [What's new in Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5) + [Opus 5 prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) (July 2026) | A |
| **Opus 5 hard-break**: `thinking: disabled` at `xhigh`/`max` returns 400; thinking on by default; effort ladder gains `max` | [What's new in Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5) (2026-07-24) | A |
| **Tool schemas are not model-neutral**: Opus 4.8 and Sonnet 5 invent spurious fields in a third-party edit schema (absent in older Claude models and in Codex) — a named exception to the cross-model-transfer result | Armin Ronacher, ["Better Models: Worse Tools"](https://lucumr.pocoo.org/2026/7/4/better-models-worse-tools/) (2026-07-04) | B |
| Sonnet 5's tokenizer emits ~30% more tokens than Sonnet 4.6 — token thresholds, context triggers, and cost models calibrated on 4.6 under-count | Anthropic Sonnet 5 model docs (price confirmed permanent $2/$10, 2026-08-10) | A |
| 1M context window fundamentally changes context management strategies (4.8 default on API/Bedrock/Vertex; 200k Microsoft Foundry; Opus 5 ships 1M, cutoff May 2026) | Anthropic model release; 4.8 docs; [What's new in Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5) | A |
| Specification gap: model architecture determines task feasibility | Nate B. Jones (2026) | B |
| Explicit verifier modules: mixed, baseline-dependent. v2 (2026-05-18) +0.2 SWE / +8.4 OSWorld from a 73.0 / 44.4 Basic; v1 (2026-03-26) -0.8 / -8.4 from 75.2 / 41.7 | Pan et al. (Tsinghua + Harbin IT), [arXiv:2603.25723](https://arxiv.org/abs/2603.25723) (v1 March 2026, v2 May 2026) | B |
| **Among maintained harnesses on a pinned model, the differences are mostly inside the noise.** Harness Leaderboard v0.1.2: Claude Code 2.1.300, mini-swe-agent (bash only), Kimi Code and Hermes are statistically tied with the leader, OpenCode 2.2.6 (52.0%); re-running a trial flips its outcome 23.6% of the time against 28.6% for switching harness. The large gaps are at the bad end (OpenClaw 27.3%) and came partly from configuration: harness defaults for unknown models set the context window and reply limit until the board started passing them in (2026-11-07), and OpenCode moved from eighth (35.5%, v1.19.0) to first between v0.1.1 and v0.1.2 | [Niklaus, Harness Leaderboard](https://huggingface.co/spaces/joelniklaus/harness-leaderboard) v0.1.2 (board JSON 2026-11-09; open Flash-class models, two coding benchmarks) | B |
| **On the same board, the model moved the score more than the choice among good harnesses.** With Claude Code fixed, Flint scores 17.1%, GLM-5.3-Flash 60.7% and DeepSeek-V4.1-Flash 69.8% (about 4.1x); on any one model the five best harnesses sit within about 2-5 points | Same source, per-model rows | B |

**Practical implication of the nuancing evidence**: The "harness simplifies as models improve" thesis holds, but three specific decisions should be hedged:

1. **Don't strip harness for lower-tier models.** If your project routes some tasks to Haiku for cost reasons, the harness those tasks need is *not* the same as the harness Opus needs. Keep fallback scaffolding for cheaper models rather than optimizing for the top tier only.
2. **Retune prompts on every model release, even if the harness is unchanged.** Opus 4.6 → 4.7 is the canonical case: the harness did not need to change, but prompt idioms that assumed inferred intent silently regressed. See [model-migration-anti-patterns.md](model-migration-anti-patterns.md).
3. **Treat verifier value as mixed, and decide per baseline and task.** The Pan et al. ablation (arXiv:2603.25723) gives no stable answer: v1 (2026-03-26) measured verifiers at -0.8 SWE-bench / -8.4 OSWorld, and v2 (2026-05-18) measured +0.2 / +8.4 from a different Basic, so the sign depends on the starting harness and the size on the task. What does hold is narrower. Opus 5's own guidance says to remove verification instructions carried over from older models because they cause over-verification, which argues for deleting self-report tails ("now double-check your work") on that model, and v2's appendix finds checking helps when it stays close to the real acceptance gate, which argues for keeping verification as a *separate evaluator* wired to tests or an evaluator rather than the agent's own sense of done. Add one where you have evidence the agent gets the task wrong, and measure it on your harness before keeping it. *(Revised 2026-11-05; until then this item read "don't add verifier modules" on the strength of v1.)*
4. **Don't assume your tool schemas are model-neutral.** Ronacher's Opus 4.8 / Sonnet 5 observation (above) is one practitioner's finding, but the mitigation is nearly free: mirror Claude Code's own tool-argument conventions in custom tool definitions rather than inventing a house style, and validate arguments instead of trusting schema adherence.

### Verdict

**Avoid a bad harness, and configure the one you have for the model you run.** A badly matched or misconfigured harness can cost a large share of a model's score, but among maintained harnesses on a pinned model most measured differences sit inside run-to-run noise, and a model swap moves the score more than the choice among the leading harnesses.

As models improve, the optimal harness gets simpler, and the work shifts from adding scaffolding to removing what the model no longer needs and matching the harness's settings (context window, reply limit, compaction point, tool shapes) to the model it runs. That configuration work is where a team's harness effort pays, more than switching to a different maintained harness.

**Confidence**: Medium (lowered from Medium-High by owner ruling 2026-11-09, Decision 16). The "Less Is More" evidence is strong and convergent, and the misconfiguration rows (the 6x scaffold gaps, the Leaderboard's changelog of harness defaults) support the "avoid a bad harness" half. The first controlled board that holds the model fixed with intervals and a tie test (Harness Leaderboard v0.1.2) is the evidence against the broader reading, within its limits of open Flash-class models and two coding benchmarks.

~~Prior verdict (to 2026-11-09): "The model is necessary but not sufficient. The harness is the multiplier." Confidence Medium-High.~~ Retired because the general form fails the falsifiability test adopted on 2026-11-09 (Decision 15): on the one public board that reports both spreads, the model spread is the larger.

---

## Cross-Harness Portability (Added 2026-08-19)

The 2026-08-19 source refresh raised this topic as a candidate new document, and it is resolved as this bounded section instead because the shrinking-corpus charter cuts against opening a new doc. What changed is that the portability split this repo could previously only assume became testable once a second runtime started consuming the same artifacts first-party, and the practices divide into two layers:

- **Harness-portable layer** (executable under dsh today through first-party consumption or bridges): CLAUDE.md/AGENTS.md discipline, SKILL.md authoring, MCP server curation, subagent context-isolation, compaction-aware budgeting.
- **CC-specific layer** (does not transfer): per-rule permission allowlists, the network sandbox and credential masking, the marketplace trust model, output styles, checkpoints.

The registered evidence already pointed this way: the Fudan harness-evolution paper's finding that "factual harness structure transfers while prose-level strategy does not" (Lin et al., [arXiv:2604.25850](https://arxiv.org/abs/2604.25850), Tier B, registered in SOURCES.md), Harness-Bench's position that capability should be reported at the model-harness configuration level (Yao, Tan et al., [arXiv:2605.27922](https://arxiv.org/abs/2605.27922), Tier B, registered in SOURCES.md), and this document's own 6× scaffold-gap section above. dsh adds the experiment those sources could only gesture at, because the same CLAUDE.md, SKILL.md, and hooks.json can now be executed under both harnesses and the transfer measured per practice.

For checking what a given harness actually does before comparing it, [Harness Lens](https://huggingface.co/spaces/harness-hub/harness-lens) (harness-hub, Hugging Face Space, read 2026-11-08 at commit d1ad16b, Tier B) documents system prompts, tools, edit formats, compaction, subagents and permissions per harness, each claim linked to the exact source line at a pinned commit, and makes no performance claims. Its `harnesses/` folder held 37 entries on 2026-11-08, including Claude Code, Codex, Gemini CLI, OpenHands, Aider and SWE-agent.

One Agent SDK behavior makes the boundary between the two layers a config-hygiene fact as well as a taxonomy: when an outer harness spawns Claude Code through the SDK's `query()` with `settingSources` omitted, the SDK loads user, project, and local filesystem settings plus CLAUDE.md relative to the cwd, matching the CLI (Tier A, [Agent SDK: Claude Code features](https://code.claude.com/docs/en/agent-sdk/claude-code-features), verified 2026-08-19). A project's CLAUDE.md and settings.json allowlist therefore bind a dsh-spawned run, so config discipline written for interactive sessions silently extends to foreign-orchestrator spawns — and read from the exposure side, an over-broad allowlist becomes remotely drivable capacity for any outer harness that shells into the project headless, with no human at the prompt. The `second-runtime-present` audit signal routes here.

---

## Hypothesis Status and Falsifiability

This document's thesis is tracked across repositories as **H-HARNESS-01: Harness Engineering Yields Larger Gains Than Model Upgrades**. Consolidating the evidence in one place lets future revalidations check the claim systematically rather than re-deriving it from scattered sources.

### Consolidated Claim

> Avoiding a misconfigured or mismatched harness, and configuring the one you run for its model, recovers performance a model upgrade alone does not; among maintained harnesses on a pinned model, the choice of harness moves results less than the choice of model.

Narrowed 2026-11-09 with the verdict (Decision 16). The prior claim, "Investing in agent harness architecture yields larger, faster, and more reliable performance gains than waiting for the next model upgrade", is the general form that failed the adopted falsifiability test.

**Current evidence-tier**: B+ leaning A. The Meta-Harness primary source ([arXiv:2603.28052](https://arxiv.org/abs/2603.28052), Lee/Nair/Zhang/Lee/Khattab/Finn, Stanford+MIT, 2026-03-30) and the Tsinghua NLH paper ([arXiv:2603.25723](https://arxiv.org/abs/2603.25723), Pan et al., 2026-03-26) are now both located and registered (resolution: 2026-05-24). The 6× orchestration-only figure is the Meta-Harness paper's headline quote, and SWE-Bench Mobile ([arXiv:2602.09540](https://arxiv.org/abs/2602.09540), Opus 4.5: 12% Cursor / 2% OpenCode) is an independent convergent finding seven weeks *earlier* — not a corroboration after the fact, and its 6× is the maximum row in a table whose other rows run 1.5×-3× (see the qualifications above). Karpathy's independent convergence on meta-optimization (Authority 4/5) and Anthropic's v2 simplification with Opus 4.6 (Authority 5/5, Tier A) remain the strongest practitioner corroboration.

### Falsifiability

The test, adopted by owner ruling 2026-11-09 (Decision 15):

> **On one task set, compare the spread between maintained harnesses on a pinned model with the spread between models on a fixed harness, each reported with intervals and a re-run noise floor.** If the model spread is the larger one, "the harness is the multiplier" fails as a general claim, and what survives is the narrower one now in the Verdict: a bad or misconfigured harness can cost a large share of a model's score.

**Result on current evidence (2026-11-09): the general claim fails this test.** The Harness Leaderboard v0.1.2 is the first public source that reports both spreads on one task set, and on it the model spread is the larger one: about 4.1x across models on a fixed Claude Code harness (17.1% to 69.8%), against 2-5 points among the five best harnesses on any one model, with a 23.6% re-run flip rate setting the noise floor. Its limits are open Flash-class models and two coding benchmarks, so a board with frontier models or other task types could reverse it, and the test should be re-run when one appears (next scheduled check 2027-02-08 with the board's measurement claim above).

~~Prior test (2026-05-24 to 2026-11-09): "Find a benchmark where a model upgrade (e.g., Sonnet → Opus) holding harness constant provides >6× improvement."~~ Retired because it compared a model swap against the *maximum* harness row (6x), when the same SWE-Bench Mobile table's other rows run 1.5x to 3x, so the thesis could pass it without being tested on typical spreads.

### Provenance

An academic-source sweep on 2026-05-24 closed all three previously-tracked provenance gaps: the 6× figure is the Meta-Harness paper's own headline quote, not a transcript paraphrase (Lee et al., [arXiv:2603.28052](https://arxiv.org/abs/2603.28052), 2026-03-30, corrected result quantification: 76.4% Opus 4.6 / 37.6% Haiku 4.5 on TerminalBench-2); and "Tingua NLH" was a misspelling of Tsinghua — the paper is Pan, Zou, Guo, Ni, Zheng (Tsinghua + Harbin Institute of Technology), [arXiv:2603.25723](https://arxiv.org/abs/2603.25723), 2026-03-26, whose ablation numbers in this doc (verifiers -0.8 SWE / -8.4 OSWorld; multi-candidate search -2.4 / -5.6; self-evolution +4.8 / +2.7) match the published paper exactly (true of v1; v2 of 2026-05-18 revised them, see Ablation Evidence above). Net effect: H-HARNESS-01 moves from "B+ with three outstanding gaps" to "B+ with primary sources verified."

### Cross-Repository Tracking

The hypothesis is mirrored in a personal hypothesis tracker (`project1/01-knowledge-base/hypotheses/relocated-out-of-scope.md`) that aggregates evidence across the author's portfolio (security data, MCP prototypes, second-brain). Findings flow into this document; tracker-side updates do not propagate automatically, so revalidation should consult both.

---

## Where Failure Actually Lives

The most counterintuitive finding: developers expect failures in agent logic (bad prompts, hallucinations). In practice, **most reliability failures happen in the harness itself**.

| Failure Location | Expected | Actual |
|-----------------|----------|--------|
| Agent logic (prompts, reasoning) | Primary source | Secondary |
| **Harness infrastructure** | Secondary | **Primary** |

### Common Harness Failures

- **Flaky tool mocks** that differ from production environments
- **Test inputs** that don't cover real-world data distribution
- **Hermetic/production gap** — isolated tests are fast and reproducible, but the gap between them and production is where the worst bugs hide

### Recommended Testing Strategy

1. **Hermetic testing** for unit-level agent behaviors (fast, reproducible)
2. **Production-like testing** for integration behaviors (catches the real bugs)
3. **Harness-first development** — define behavioral test suite before implementing agent logic

---

## Sources

### Tier A (Primary Vendor)

- Anthropic: ["Effective harnesses for long-running agents"](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) (November 2025)
- Anthropic: Prithvi Rajasekaran, ["Designing a harness for long-running application development"](https://www.anthropic.com/research/harness-design-long-running-apps) (2026-03-24) — the generator/evaluator source the v2 simplification derives from
- Anthropic: v2 harness simplification with Opus 4.6 (April 2026)
- Anthropic: [Migration Guide](https://platform.claude.com/docs/en/about-claude/models/migration-guide) (April 2026) — Opus 4.7 literal interpretation
- Anthropic: ["What's New Claude 4.8"](https://platform.claude.com/docs/en/about-claude/models/whats-new-claude-4-8) (Tier A, fetched 2026-05-30) — 4.8 moved to Legacy models 2026-07-24
- Anthropic: ["What's new in Claude Opus 5"](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5) (Tier A, fetched 2026-08-13) — released 2026-07-24, `claude-opus-5`, $5/$25, 1M context, May 2026 cutoff; source for the self-verification / readier-delegation / longer-output deltas and the `thinking: disabled` 400 at `xhigh`/`max`
- Anthropic: ["Prompting Claude Opus 5"](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) (Tier A, fetched 2026-08-13) — remove carried-over verification instructions, cap subagent delegation explicitly, prompt explicitly for response length
- Anthropic: Fast mode — [Claude Code docs](https://code.claude.com/docs/en/fast-mode) + [API docs](https://platform.claude.com/docs/en/build-with-claude/fast-mode) (Tier A, fetched 2026-08-13) — research preview, Opus 5 / Opus 4.8 only, up to 2.5× output tok/s, same model and no capability change, $10/$50, `/fast` toggle
- Boris Cherny: Interviews and posts (March 2026) — parallel sessions, hooks, permissions pre-configuration, Document-and-Clear pattern
- DeepSeek: [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) v0.1 (2026-08-13, MIT, developer preview) — Tier A for its own docs/code; the `settingSources` behavior the portability section depends on is at [Agent SDK: Claude Code features](https://code.claude.com/docs/en/agent-sdk/claude-code-features) (verified 2026-08-19); full refresh dossier: `SOURCE-REFRESH-2026-08-19-deepseek-harness.md` (added 2026-08-19)
- SANS: [Find Evil! hackathon winners page](https://www.sans.org/go/find-evil-hackathon-winners) plus the Devpost finalists update (findevil.devpost.com) — finalist-stage facts as of 2026-08-19; winners pending 2026-08-26 (added 2026-08-19)

### Tier B (Validated / Expert Practitioner)

- Prompt Engineering: ["The AI Model Doesn't Matter Anymore"](https://www.youtube.com/watch?v=1Ohf2aeSPFA) (February 2026) — **discovery path, not evidence.** Source for the Harness Thesis framing, Manus, and Bitter Lesson material above. The two quantitative claims it carried were re-sourced to their primaries on 2026-08-28: APEX-Agents ([arXiv:2601.14242](https://arxiv.org/abs/2601.14242), Tier B) and the [Vercel engineering blog](https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools) (Tier A). An unfetchable video standing in for a study it cites is a Tier C/D attribution chain presented as better than it was.
- Pan, Zou, Guo, Ni, Zheng (Tsinghua University + Harbin Institute of Technology): ["Natural-Language Agent Harnesses"](https://arxiv.org/abs/2603.25723) — arXiv:2603.25723, 2026-03-26. *(Previously cited as "Tingua NLH" — attribution corrected 2026-05-24.)*
- Lee, Nair, Zhang, Lee, Khattab, Finn (Stanford + MIT): ["Meta-Harness: End-to-End Optimization of Model Harnesses"](https://arxiv.org/abs/2603.28052) — arXiv:2603.28052, 2026-03-30. **Source for the "6× performance gap from harness changes alone" headline figure.**
- Tian, Wang, Yang et al.: ["SWE-Bench Mobile: Can Large Language Model Agents Develop Industry-Level Mobile Applications?"](https://arxiv.org/abs/2602.09540) — arXiv:2602.09540, 2026-02-10. Published at KDD '26 (ACM SIGKDD, Proceedings Vol. 2, pp. 8077-8087, 2026-08-08; [DOI 10.1145/3770855.3818488](https://doi.org/10.1145/3770855.3818488), confirmed via Crossref publisher deposit). *(Title corrected and venue added 2026-08-28; previously rendered with an abbreviated title.)*
- Sen, Kasturi, Lumer, Gulati, Subbiah (PwC US): ["Is Grep All You Need? How Agent Harnesses Reshape Agentic Search"](https://arxiv.org/abs/2605.15184) — arXiv:2605.15184, May 2026. Tier B preprint, not yet peer-reviewed.
- Joel Niklaus: [Harness Leaderboard](https://huggingface.co/spaces/joelniklaus/harness-leaderboard) (Hugging Face Space; v0.1.0 2026-11-05, v0.1.1 2026-11-06, v0.1.2 2026-11-09; board JSON and CHANGELOG.md read 2026-11-09). Independent practitioner measurement, method and every scored trajectory published; not peer-reviewed. Changes between versions, so cite the version and the date read.
- harness-hub: [Harness Lens](https://huggingface.co/spaces/harness-hub/harness-lens) (Hugging Face Space, created 2026-10-20, read 2026-11-08 at commit d1ad16b). Source-linked documentation of what each harness does; no performance claims.
- Andrej Karpathy: Meta-optimization of program.md (March 2026, No Priors podcast). Authority 4/5.
- Andrej Karpathy: ["Sequoia Ascent 2026"](https://karpathy.bearblog.dev/sequoia-ascent-2026/) (2026-04-30). Authority 4/5.
- Armin Ronacher: ["The Coming Loop"](https://lucumr.pocoo.org/2026/6/23/the-coming-loop/) (lucumr.pocoo.org, 2026-06-23) — inner agent loop vs. outer harness loop distinction; names "harness loops" (work kept alive past the model's own stopping point) and their cost on permanent codebases. Tier B, re-verified 2026-08-13.
- Armin Ronacher: ["Better Models: Worse Tools"](https://lucumr.pocoo.org/2026/7/4/better-models-worse-tools/) (2026-07-04) — Opus 4.8 / Sonnet 5 invent spurious fields in a third-party edit schema; "Tool schemas are not neutral, at least not on Anthropic models." **Source for the tool-schema counter-signal above.** Tier B, fetch-verified 2026-08-13.
- Armin Ronacher: ["The Tower Keeps Rising"](https://lucumr.pocoo.org/2026/7/13/the-tower-keeps-rising/) (2026-07-13) — agent-assisted coding removes the friction that maintained shared team understanding. Tier B, fetch-verified 2026-08-13.
- Simon Willison: ["Judgement"](https://simonwillison.net/2026/Jul/3/judgement/) (2026-07-03) — grant the model judgment over implementation choices; delegate mechanical subagent work to cheaper tiers, keep judgment in the main loop. Tier B, fetch-verified 2026-08-13.
- Simon Willison: ["Agentic Engineering Patterns"](https://simonwillison.net/2026/Feb/23/agentic-engineering-patterns/) (announced 2026-02-23, added to through August 2026) — the current home of the agentic-loops canon this doc follows; no direct sequel to "Designing agentic loops" exists. Tier B, verified 2026-08-13.
- Simon Willison: ["Introducing Claude Opus 5"](https://simonwillison.net/2026/Jul/24/introducing-claude-opus-5/) (2026-07-24) — *"a thoughtful and proactive model that comes close to the frontier intelligence of Claude Fable 5 at half the price"*; briefly led Artificial Analysis ahead of Fable 5. Tier B, fetch-verified 2026-08-13.
- Simon Willison: ["One-shotting a Raccoon Heist game using Claude Fable 5"](https://simonwillison.net/2026/Aug/5/raccoon-heist/) (2026-08-05) — minimal-harness one-shot high-water mark; *"As a finished game project, it's mediocre. As a starting point from a single prompt I think it's very impressive."* Tier B, fetch-verified 2026-08-13.
- `project1` (security-data research portfolio), `"SDW Loop Engineering"` (2026-06-15) + `BENCH-LOOP-STATE.md` / `CONSOLE-LOOP-STATE.md` — single-source, bias-flagged; cites Arike et al., AIES 2025, on emergent goal-drift
- LangChain DeepAgents team: ["Improving Deep Agents with Harness Engineering"](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering) (2026-02-17). Authority 4/5.
- [ECC](https://github.com/affaan-m/everything-claude-code) (renamed from everything-claude-code) — Anthropic hackathon winner; dated adoption stats in the SOURCES.md dossier
- [superpowers](https://github.com/obra/superpowers) — 294K+ installs at the 2026-03-30 snapshot; 1,009,371 on the plugin directory 2026-11-04
- Richard Sutton: "The Bitter Lesson"

### Related Analysis

- [Behavioral Insights](./behavioral-insights.md) — Context thresholds, CLAUDE.md adherence, prompt sensitivity
- [Domain Knowledge Architecture](./domain-knowledge-architecture.md) — Companion document for domain-heavy projects
- [MCP vs Skills Economics (archived 2026-11-03)](../archive/mcp-vs-skills-economics.md) — Cost trade-offs the Schrock/Vallentin evidence draws on
- [Model Migration Anti-Patterns](./model-migration-anti-patterns.md) — Prompt anti-patterns that break on Opus 4.7 (carry forward to 4.8); split between harness (simpler) and prompt (more explicit); 4.8 net-deltas table
- [Scheduled & Looping Primitives](./scheduled-and-looping-primitives.md) — the scheduling-facing companion: `/loop`, `/goal`, Routines, Desktop scheduled tasks, the Ralph lineage, and the "loop engineering" framing turned into audit signals; carries the matching "weak RETHINK limb" treatment from the scheduling side plus the `project1` case study
- [Intent-Alignment Audit](./intent-alignment-audit.md) — the RETHINK companion: the standing "does each mechanism still match its intent?" pass, of which an absent loop RETHINK limb is one instance
- [Safety & Sandboxing](./safety-and-sandboxing.md) + [Secure Code Generation](./secure-code-generation.md) — the security layer of the harness stack
- [Agent-Driven Development](./agent-driven-development.md) — harness concepts tested against 7-repo evidence

---

*Last updated: 2026-11-29 (Jain harness-on/off result added to Evidence Nuancing the Thesis with a frontmatter entry; APEX-Agents entry frozen at its launch figures. Verdict text not touched). Prior: 2026-11-09, third entry (Decision 16: verdict rewritten to the narrower reading, "avoid a bad harness, and configure the one you have for the model you run", confidence Medium-High to Medium; the scope note folded into it; the consolidated claim narrowed to match; the prior verdict kept struck with its date). Prior: 2026-11-09, second entry (Decision 15: falsifiability test re-set adopted, and the general verdict fails it on the v0.1.2 board, recorded in Falsifiability and the scope note; verdict text and confidence still awaiting a ruling; Vercel rows re-tiered A to C with vendor bias flagged under the claim-type split). Prior: 2026-11-09 (Harness Leaderboard v0.1.2 added: a measurement claim, two Evidence Nuancing rows, a scope note under the Verdict, and a proposed re-set of the falsifiability test to compare typical harness and model spreads on one task set; Harness Lens added to Cross-Harness Portability; the verdict text and confidence left unchanged for an owner ruling). Prior: 2026-11-05 (NLH re-argued on arXiv v2, owner-approved: the Ablation Evidence section now leads with v2 Table 5 and keeps v1 as a struck dated prior; practical implication #3 rewritten from "don't add verifier modules" to verifier value being mixed and baseline-dependent; the Opus 5 row no longer claims convergence with the ablation; the NLH representation table relabelled a dated v1 record withdrawn in v2 and frozen in frontmatter; NEEDS REVALIDATION banners removed). Prior: 2026-11-04 (measurement-claims expiry sweep: ECC, Meta-Harness and DAW figures re-verified; superpowers installs re-measured; NLH figures found superseded by arXiv v2, which reverses the verifier result, flagged NEEDS REVALIDATION pending an owner re-argument). Prior: 2026-08-19 (delta only, per the follow-lane freeze: DeepSeek Harness v0.1 and SANS Find Evil! adoption evidence added to the thesis evaluation; new bounded Cross-Harness Portability section, the refresh brief's new-doc question resolved as a section per the shrinking-corpus charter; `second-runtime-present` added to applies-to-signals; frontmatter last-verified left unchanged because no full-doc reverification ran — additions are date-stamped inline). Prior: 2026-08-13 (Opus 5 sweep — added the "Opus 5 update (2026-07-24)" block: self-verification means carried-over verification instructions must be **deleted** (accretion debt named by the vendor), readier delegation + depth-3 nesting means delegation **caps** replace 4.7-era dispatch nudges, longer outputs/narration need explicit length prompts, and `thinking: disabled` at `xhigh`/`max` is a new 400; Fast mode logged as a serving-speed lever, not a harness lever; Sonnet 5 tokenizer +~30% flagged as a re-baselining trigger for token thresholds. New counter-signal section from Ronacher's "Better Models: Worse Tools" — tool-schema shape is model-specific on Anthropic models, a named exception to the cross-model-transfer result — plus "The Coming Loop" harness-loops framing and "The Tower Keeps Rising". Willison canon-home note (Agentic Engineering Patterns; no "Designing agentic loops" sequel) + "Judgement" + the raccoon-heist one-shot. Nuancing table gained four rows and the practical-implications list a fourth item; Sources extended Tier A (Opus 5 what's-new, Opus 5 prompting guide, Fast mode) and Tier B (three Ronacher, four Willison). Osmani leg untouched — separate sweep.) Prior: 2026-07-16 (follows: Willison/Ronacher/Osmani harness canons added — doc now tracks those canons for harness-design commentary, keeps the Bitter-Lesson diagnostic, accretion heuristics, and portfolio measurements as delta; added Ronacher's "The Coming Loop" to Sources). Prior: 2026-07-10 (Reduction Phase 4 — collapsed the harness-design mechanism half now carried by Anthropic's official best-practices page and "How Claude Code works in large codebases"; kept the Bitter-Lesson diagnostic, the accretion heuristics, and all measured/portfolio evidence; cut the 6-layer harness stack, the harness-toolkit changelog table, the philosophy feature-comparison detail, the symptom-to-mechanism diagnostic router, the task-complexity decision tree, and the standalone Resource Map — all now owned by the two first-party sources; confirmed no surviving links to the docs retired elsewhere in this pass). Prior: 2026-06-21 (RETHINK limb elevated). Prior: 2026-06-15 (loop-engineering framing + `/goal` version/claim fix + Rajasekaran and Scaling Managed Agents primary citations + Karpathy Sequoia Ascent). Prior: May 2026 (Opus 4.8 harness-layer deltas).*
<!-- graphify-footer:start -->

## Related (from graph)

- [`analysis/model-migration-anti-patterns.md`](model-migration-anti-patterns.md) [EXTRACTED (1.00)] — references
- [`analysis/claude-md-progressive-disclosure.md`](claude-md-progressive-disclosure.md) [EXTRACTED (1.00)] — references

<!-- graphify-footer:end -->
