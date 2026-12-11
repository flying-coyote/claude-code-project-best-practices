---
version-requirements:
  claude-code: "v2.1.0+"  # Skills auto-reload feature
version-last-verified: "2026-03-23"
measurement-claims:
  - claim: "Static-loading comparison, in the cited post's own words: each skill 'only takes up a few dozen extra tokens' at session start, while GitHub's official MCP server 'famously consumes tens of thousands of tokens of context'. No multiplier is claimed. With tool search engaged (default since v2.1.7) MCP definitions defer to ~11 est. tokens/tool names-only (re-measured 2026-07-18), so the gap is a static-loading one"
    source: "Simon Willison, 'Claude Skills are awesome, maybe a bigger deal than MCP', simonwillison.net/2025/Oct/16/claude-skills/, both quotations re-read 2026-11-29. Prior: 'Skills are 4x more token-efficient than MCP for methodology', struck 2026-11-29 because the post gives no multiplier and no primary for the 4x was located (re-checked 2026-11-04)."
    date: "2025-10-16"
    revalidate: "2027-05-29"
status: PRODUCTION
last-verified: "2026-07-18"
evidence-tier: B
convergence: converged
applies-to-signals: [harness-skills, harness-mcp, tool-plugin-marketplace-declared]
revalidate-by: 2026-09-30
---

# Claude Code Plugins and Extension Mechanisms

> **Kept, now the entry point to [AI Tool Vetting](./ai-tool-vetting.md) (owner ruling 2026-11-03).** The staged retirement approved 2026-07-16 is cancelled rather than executed: this doc carries the pre-install checklist and hands off to `ai-tool-vetting.md` for the full lifecycle, and first-party `/skill-doctor`, the `/doctor` extension checks and `claude plugin eval` report on installed tools but do not tell a reader what to check before installing one.
>
> **Collapsed 2026-07-10 (Reduction Phase 4).** Mechanism documentation is now first-party (official plugins/skills docs, /plugin marketplace, nested skills v2.1.157). Kept delta: marketplace evaluation and the measured token economics.

**Evidence Tier**: B (Validated secondary — community + expert practitioner)

## Purpose

This document used to cover the full extension landscape: plugin structure, skills vs. MCP vs. hooks vs. slash commands, subagents, agent teams, permission configuration, the `.claude/rules/` directory, channels, and skill hot-reload mechanics. All of that is now native — the [official plugins docs](https://code.claude.com/docs/en/plugins), the `/plugin` marketplace, and nested skills (v2.1.157) document the mechanisms directly and stay current with the harness in a way a static analysis doc can't. What survives here is the two things those docs don't cover: how to evaluate a third-party plugin or skill before adopting it, and the measured token/context cost of each extension mechanism. The full walkthrough of each mechanism — plugin YAML structure, the skill/MCP/hook/command decision matrix, subagent design, the extended skill-frontmatter field table — is cut; a reader who needs that gets more accurate, more current information straight from the vendor than a snapshot analysis doc could offer.

## Evaluating Third-Party Plugins and Skills

### Official sources

1. **Claude Plugins Directory** ([claude.com/plugins](https://claude.com/plugins))
   - Official Anthropic plugin marketplace
   - Anthropic-verified and community-contributed plugins
   - Verified plugins: Frontend Design, Code Review, GitHub (official MCP)
   - High-installation plugins: Context7, Superpowers, Playwright
   - Installation statistics and compatibility information

2. **Anthropic Official Marketplace** (`claude-plugins-official`)
   - Automatically available in Claude Code
   - Run `/plugin` → Discover tab
   - **Keep updated**: run `/plugin marketplace update claude-plugins-official` periodically — the official marketplace receives new plugins and updates regularly, and running the update is what surfaces them when browsing

3. **Anthropic Demo Plugins** (`claude-code-plugins`)
   - Example plugins showing platform capabilities
   - Not auto-included; must add manually

```bash
# Update the official marketplace (recommended: weekly or before searching for new plugins)
/plugin marketplace update claude-plugins-official

# View available marketplaces
/plugin marketplace list
```

### Community marketplaces

Curated, but not Anthropic-vetted — apply the checklist below before installing from any of these:

| Source | Description | Link |
|--------|-------------|------|
| awesome-claude-code-plugins | Curated list + tools | [GitHub](https://github.com/ccplugins/awesome-claude-code-plugins) |
| Claude Code Plugins Hub | 243 plugins, Skills-compliant | [GitHub](https://github.com/jeremylongshore/claude-code-plugins-plus-skills) |
| claude-plugins.dev | CLI manager (⚠️ Stale: site returns 402 DEPLOYMENT_DISABLED since about 2026-11-11) | [Archived 2026-11-05](https://web.archive.org/web/20261105112617/https://claude-plugins.dev/) |
| claudecodemarketplace.com | AI-curated marketplace (⚠️ Stale: domain no longer resolves as of 2026-11-30; the only archived capture, 2025-10-09, shows an empty listing) | [Archived 2025-10-09](https://web.archive.org/web/20251009201823/https://claudecodemarketplace.com/) |
| shanraisshan/claude-code-best-practice | Community workflow tips, top 4 MCP servers | [GitHub](https://github.com/shanraisshan/claude-code-best-practice) |

### Before installing

- [ ] Source reputation — known author or organization?
- [ ] Active maintenance — recent commits?
- [ ] Documentation — clear README with usage examples?
- [ ] Security review — no overly permissive capabilities?
- [ ] Minimal scope — does one thing well?
- [ ] Version pinned — can you lock to a specific version?

> 42% of 12,000+ scanned public MCP servers have command-injection flaws — BlueRock MCP Trust Registry (2026-07, Tier C vendor scan; the figure originated with Equixly's 2025 test of an undisclosed sample). The oft-quoted companion line "only ~10 of 5,960+ servers are genuinely trustworthy" was withdrawn from this repo 2026-07-18: provenance tracing showed it was Nate B. Jones's editorial judgment over a mid-2025 directory count, never a measurement — the ecosystem passed 22,000 directory listings by mid-2026.

Apply the same skepticism to plugins: an unvetted community source can bundle arbitrary hooks, MCP servers, and shell access alongside whatever it's actually marketed for, so the checklist above is a gate, not a formality — run it before installing, not after something looks wrong.

For the full lifecycle beyond this checklist (reach tiers per component, pinning by source type, re-review triggers, removal, and repo-file detection), see [AI Tool Vetting](./ai-tool-vetting.md).

### A worked example: Project CodeGuard

[CoSAI Project CodeGuard](https://github.com/cosai-oasis/project-codeguard) is an open-source security framework that embeds secure coding rules into AI agent workflows, with a `.claude-plugin/` directory for direct Claude Code integration. It provides 23 security rules covering cryptography, input validation, authentication, authorization, supply chain, cloud security, platform security, and data protection — worth naming here as a concrete pass against the checklist above (known author/organization, active maintenance, documented rules, minimal scope) rather than leaving that checklist abstract. Three integration depths, in increasing order of commitment: add 3 mandatory rules directly to CLAUDE.md (5 min), build a security skill with progressive disclosure (15 min), or install the full plugin (30 min). See [Secure Code Generation](./secure-code-generation.md) for the detailed integration instructions.

### Adoption anti-patterns

| Anti-Pattern | Problem | Fix |
|---|---|---|
| Plugin sprawl | Installing more plugins than you use, bloating context | Enable only what you need; disable when done |
| Kitchen sink plugin | One plugin trying to do everything | Prefer small, focused plugins that compose |
| Skipping security review | Trusting community plugins blindly | Run the checklist above before installing, every time |
| Version drift | Different team members on different plugin versions | Pin versions in shared `settings.json`; review plugin updates like any other dependency |

### Team governance

Once a plugin clears the checklist and is adopted, treat it as a dependency, not a one-time install:

1. **Pin versions** in `settings.json`, subject to the same change control as code.
2. **Review changes** before upgrading, the same way you'd review a library bump.
3. **Test in staging** before a team-wide rollout.
4. **Document exceptions** for configurations that diverge from the team default.

```json
{
  "plugins": {
    "marketplaces": ["claude-plugins-official"],
    "installed": {
      "team-standards": "1.2.0",
      "security-gates": "2.0.1"
    }
  }
}
```

### Cross-runtime counterpoint (added 2026-08-19)

DeepSeek Harness v0.1 (released 2026-08-13, developer preview) ships an everything-is-a-plugin architecture with no privileged core, which means a plugin can replace the model adapter, the session log, and the agent loop itself, and installation is pnpm passthrough — npm names, `github:` specs, or tarballs, with no registry, no signing, and no review, the official advice being commit-SHA pinning and reading the source (Tier A, [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) architecture doc + publish.md). The evaluation checklist above is therefore Claude-marketplace-scoped: it assumes a curated directory and plugins that extend the harness rather than ones that can rewrite its kernel, so it does not cover kernel-level plugin ecosystems of this shape. This also bears on the doc's staged 2026-09-30 retirement, whose premise was that the extension slice went first-party: a competing plugin-native runtime with an uncurated install path is evidence the cross-runtime residual may grow, and PLAN.md carries the re-examination note.

## Token Economics

The choice between MCP and Skills is a cost decision as much as a capability one: whichever mechanism reaches the same outcome with fewer tokens per call compounds across a session, especially for agents that make many tool calls in a row. Measured context costs of the extension mechanisms follow (Evidence Tier B). Tool search (auto mode default-on since v2.1.7; per-server `alwaysLoad` since v2.1.121 — pegs corrected 2026-07-18) changed how tool schemas load into context, so static-loading numbers are upper bounds, not current session costs:

- **MCP servers** are an open protocol adopted by every major model provider, which is exactly why they carry more overhead than a Claude-specific mechanism: statically loaded, they can consume thousands of tokens per server in tool-schema definitions — a 2026-07-18 wire measurement found 51 tools of workspace-mcp at ~28.8k est. tokens, 66% of it input schemas (see [MCP Patterns — Context Budget](./mcp-patterns.md#mcp-context-budget-then-and-now)) — though with tool search engaged the same session carried 82 tool names at ~0.9k est. tokens, deferring schemas until invocation. The 300-800ms baseline latency that makes MCP unsuitable for transaction paths is unchanged by either loading mode.
- **Skills** are token-efficient by design: metadata loads first, at roughly dozens of tokens, with the full SKILL.md body loading only on invocation. The skill listing is budgeted at 1% of the context window in total, with each entry's description capped at 1,536 characters and the fraction raisable through `skillListingBudgetFraction` ([skills docs](https://code.claude.com/docs/en/skills), fetched 2026-12-11; see [Domain Knowledge Architecture](domain-knowledge-architecture.md)); keep SKILL.md itself under 500 lines and move reference material into a `references/` subdirectory. — [Agent Skills Engineering Blog](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills) (March 19, 2026)
- **Measured comparison** *(corrected 2026-07-18)*: the widely-quoted "Microsoft-measured 4x (114K → 27K)" Playwright figure is unsupported — it appears in no Microsoft source, and traces to a Medium-post citation loop. Community benchmarks put the CLI's token reduction at roughly 2-3.7x, task-dependent, with the one independent run also finding the MCP roughly 2x faster wall-clock (the CLI needed 2-3x more tool calls). The prior stale-pending-remeasure flag here was also misapplied: tool search defers tool *definitions* at load time, while CLI-vs-MCP cuts tool *output* per call, so the two levers are orthogonal. See [MCP Patterns — CLI vs MCP](./mcp-patterns.md#cli-vs-mcp-the-token-efficiency-case) for the full corrected comparison.
- Simon Willison draws the same conclusion from the CLI-tool angle: "Almost everything achievable with an MCP can be handled by a CLI tool instead. LLMs know how to call `cli-tool --help`... Skills have exactly the same advantage, only now you don't even need to implement a new CLI tool — you can just drop a Markdown file describing how to do a task instead." — [Simon Willison](https://simonwillison.net/2025/Oct/16/claude-skills/), also the source behind this doc's frontmatter measurement-claim.

For the fuller MCP-vs-Skills cost comparison — Tenzir's production numbers ($10.27 vs $20.78 per task, 50% cheaper, 38% slower, 55% less cached tokens) — see [MCP vs Skills Economics](../archive/mcp-vs-skills-economics.md), a dated pre-tool-search record that was retired and archived 2026-11-03; for your own live cost mix use first-party `/usage`, which attributes usage to skills, plugins and individual MCP servers. Both documents converge on the same directional finding from independent evidence (Willison's practitioner analysis here, Tenzir's production telemetry there): Skills win on token cost, MCP sometimes wins on wall-clock speed, and the right choice depends on which one you're optimizing for.

## Related Patterns

For the mechanism documentation itself, start with the official docs linked in Purpose above. These are the companion analysis docs for what isn't first-party yet:

- [MCP Patterns](./mcp-patterns.md) — Failure modes + positive patterns + security
- [MCP vs Skills Economics (archived 2026-11-03)](../archive/mcp-vs-skills-economics.md) — The fuller measured cost comparison referenced above, now a historical record
- [Secure Code Generation](./secure-code-generation.md) — CodeGuard integration for secure AI-generated code
- [Harness Engineering](./harness-engineering.md) — Diagnostic framework for choosing the right extension mechanism
- [Domain Knowledge Architecture](./domain-knowledge-architecture.md) — How to structure domain knowledge using these extension mechanisms without overwhelming context
- [AI Tool Vetting](./ai-tool-vetting.md) — Risk-tiered intake, pinning, re-review and removal for plugins and every component a plugin can bundle

## Sources

- [Claude Plugins Directory](https://claude.com/plugins) — Official Anthropic plugin marketplace
- [Anthropic Claude Code Plugins Documentation](https://code.claude.com/docs/en/plugins) — Official mechanism docs (plugin structure, skills, MCP, hooks, commands)
- [Simon Willison: Claude Skills are awesome, maybe a bigger deal than MCP](https://simonwillison.net/2025/Oct/16/claude-skills/) — Token-economics source
- [awesome-claude-code-plugins](https://github.com/ccplugins/awesome-claude-code-plugins) — Community marketplace
- [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) — Community-driven best practices (5.6k+ stars)

---

*Last updated: 2026-11-03 (owner ruling: staged retirement cancelled, kept as the entry point to `ai-tool-vetting.md`; the archived `mcp-vs-skills-economics.md` links repointed to `archive/`; cross-links to `ai-tool-vetting.md` added earlier the same day). Prior: 2026-07-18 (token-economics corrections: Playwright 114K/27K attribution corrected to community benchmarks ~2-3.7x with the misapplied stale flag removed, the withdrawn trustworthy-count quote replaced with BlueRock 2026 scan data, tool-search version pegs corrected, wire-measurement data point added; verification trail in research/probe-session-2026-07-18.md). Prior: 2026-07-10.*

<!-- graphify-footer:start -->

## Related (from graph)

- [`analysis/mcp-patterns.md`](mcp-patterns.md) [EXTRACTED (1.00)] — references
- [`analysis/domain-knowledge-architecture.md`](domain-knowledge-architecture.md) [EXTRACTED (1.00)] — references
- [`archive/mcp-vs-skills-economics.md`](../archive/mcp-vs-skills-economics.md) [EXTRACTED (1.00) ×2] — references
- [`AUDIT-CONTEXT.md`](../AUDIT-CONTEXT.md) [EXTRACTED (1.00)] — references
- [`INDEX.md`](../INDEX.md) [EXTRACTED (1.00)] — references

<!-- graphify-footer:end -->
