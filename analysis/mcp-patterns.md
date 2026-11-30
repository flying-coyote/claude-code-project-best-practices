---
version-requirements:
  claude-code: "v2.0.0+"  # MCP support
version-last-verified: "2026-07-18"  # against Claude Code v2.1.214 changelog
measurement-claims:
  - claim: "Historical (NEEDS REVALIDATION, expired 2026-10-15): MCP baseline latency 300-800ms, a Tier C practitioner figure dated 2025-10-15 with no located primary"
    source: "Nate B. Jones. Left expired 2026-11-04: no cheap primary re-check exists for this Tier C latency figure. Marked historical 2026-11-29 per evidence-tiers.md 'Expired but not invalid': there is no primary to re-read, so the clock is stopped; a new measurement would be recorded as a new claim."
    date: "2025-10-15"
    revalidate: never   # no primary to re-read; re-open only with a measurement
    tier: C
  - claim: "42% of 12,000+ scanned public MCP servers have command-injection flaws (reverified 2026-07-18; consistent with Equixly's 2025 ~43% on an undisclosed-N popularity sample — different population and method, so context, not replication; the prior 'OWASP audit' attribution was a mis-citation via Nate Jones)"
    source: "BlueRock MCP Trust Registry (Tier C vendor product page, flag bias; Equixly 2025-03-29 historical origin)"
    date: "2026-07-17"
    revalidate: "2027-01-18"
  - claim: "MCP ecosystem size: PulseMCP 22,300+ listings (Jul 2026), official registry ~9,652 latest records at a 2026-05-24 pull (dedup-dependent; listing counts include duplicates and abandonware). The former '~10 of 5,960+ genuinely trustworthy' row is withdrawn — provenance showed a Tier D editorial numerator over a mid-2025 directory count; it never was a measurement"
    source: "PulseMCP directory (verified 2026-07-18); SafeDep registry pull; provenance trace of Nate B. Jones guide"
    date: "2026-07-18"
    revalidate: "2027-01-18"
  - claim: "Tool Search achieves 89% token reduction (77K to 8.7K tokens) (directionally supported, not re-measured, by the 2026-07-18 wire measurement below)"
    source: "H-MCP-CONTEXT-01 hypothesis. Primary located 2026-11-04: Anthropic, 'Introducing advanced tool use' (anthropic.com/engineering/advanced-tool-use, 2025-11-24) gives ~77K tokens traditional vs ~8.7K with Tool Search and calls it 'an 85% reduction'; 89% is the arithmetic on those two figures (1 - 8.7/77). Cite the post's 85% when quoting Anthropic."
    date: "2026-04-15"
    revalidate: "2027-11-04"
  - claim: "Wire-measured static schema cost (raw JSON-RPC tools/list, chars/4 estimator — floors, not harness tokens): workspace-mcp 51 tools ~28.8k est. tokens (66% input schemas; largest single tool ~5.9k); @playwright/mcp 24 tools ~4.9k est. tokens; deferred names-only cost for 82 in-session tools ~0.9k est. tokens"
    source: "self-measured (research/probe-session-2026-07-18.md; versions unpinned, single-day snapshot)"
    date: "2026-07-18"
    revalidate: "2027-01-18"
  - claim: "OpenClaw/ClawHub skill marketplace poisoning, measured Feb 2026: ~12% of audited skills actively malicious (386/2,857 McCarty; 341/2,857 Koi Security), ~17% carrying malicious payloads in the platform's first weeks (Bitdefender). Previously carried here as a flat '15%' attributed to a source that does not exist."
    source: "Semgrep OpenClaw security cheat sheet (relaying McCarty + Koi Security, Feb 2026) and Unit 42 2026-06-23 (relaying Bitdefender Labs). Re-sourced 2026-08-29: the prior attribution 'Jenova Research' is not a findable organisation and had no SOURCES.md entry."
    date: "2026-02-01"
    revalidate: "2027-02-01"
    tier: B
  - claim: "MCP tool definitions consumed 81,986 tokens at startup (41% of a 200K context window) (historical static-loading data point; re-measure executed 2026-07-18 — deferred loading is the current default, see the wire-measurement row)"
    source: "valgard production analysis"
    date: "2026-01"
    revalidate: "2027-01-18"
  - claim: "Sweet spot: 4 plugins + 2 MCPs for optimal context usage (fallback config for non-Tool-Search setups; superseded as default guidance by deferred tool loading)"
    source: "valgard production analysis"
    date: "2026-01"
    revalidate: "2027-01-01"
status: PRODUCTION
last-verified: "2026-07-10"
evidence-tier: A
convergence: converged  # vendor-native MCP support (Claude Code v2.0.0+) + independent standards work (OWASP MCP Top 10, OASIS CoSAI CodeGuard) + multi-client adoption
applies-to-signals: [harness-mcp, commit-security-paths, tool-mcp-unpinned, mcp-json-not-loaded]
revalidate-by: 2026-10-15
---

# MCP Patterns and Security

> **Collapsed 2026-07-10 (Reduction Phase 4).** Mechanism documentation is now first-party (official MCP docs; tool search with deferred definitions default-on since v2.1.121). This is now the single MCP doc — it absorbed the still-true residue of mcp-daily-essentials.md (retired this pass). Kept delta: the OWASP MCP Top 10 mapping, the 4-plugin + 2-MCP sweet-spot evidence, and the token-economics measurements (flagged stale-pending-remeasure post-tool-search).

**Sources**:
- [Nate B. Jones - MCP Implementation Guide](https://natesnewsletter.substack.com/p/the-mcp-implementation-guide-solving) (Tier B)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) (Tier A)
- [OWASP Guide for Securely Using Third-Party MCP Servers](https://genai.owasp.org/resource/cheatsheet-a-practical-guide-for-securely-using-third-party-mcp-servers-1-0/) (Tier A)
- [valgard MCP Context Budget Analysis](https://dev.to/valgard/claude-code-must-haves-january-2026-kem) (Tier B, absorbed via mcp-daily-essentials.md)

**Evidence Tier**: A (anchored by the OWASP security framework; component claims carry their own tier — see Sources)

## The Core Problem

MCP is powerful, but its baseline latency (300-800ms in a Tier C practitioner figure from 2025-10-15, historical and not re-measured) destroys user experience when placed in the wrong location. MCP belongs in decision support, development assistance, and background analysis. It does not belong in checkout flows, real-time trading, or other transaction paths.

---

## The 7 Failure Modes

Seven anti-patterns account for most production MCP failures:

| # | Failure Mode | Mistake | Symptom / Impact | Fix |
|---|---|---|---|---|
| 1 | Universal Router Trap | Routing all requests through MCP | Everything gets slower — 300-800ms added to every operation (historical Tier C figure, see frontmatter) | Route selectively; only send requests that need AI analysis |
| 2 | Kitchen Sink Server Pattern | Overly permissive servers with too many capabilities | Command injection vulnerabilities, data exposure — 42% of 12,000+ scanned public servers affected (BlueRock MCP Trust Registry 2026-07, Tier C vendor scan; Equixly 2025 origin; reverified 2026-07-18) | Minimal capabilities per server, explicit permission boundaries, security audit before deployment |
| 3 | Real-Time Context Delusion | Using MCP in latency-sensitive paths | Destroyed conversion rates in checkout flows, search results, form submissions, real-time pricing | Keep MCP out of user-facing transaction paths |
| 4 | Permission Overexposure | Granting broad permissions "to make it work" | Data leakage, compliance violations | Principle of least privilege, scoped tokens per context, regular permission audits |
| 5 | Transaction Path Integration | Placing MCP in critical business workflows | Transaction failures cascade when MCP has issues | MCP for analysis, not execution — keep transactions on traditional rails |
| 6 | Hot Path Placement | MCP on frequently-accessed endpoints | Scale issues, cascading failures under load | Background processing, caching, async patterns |
| 7 | Deployment Timeline Mismatch | Expecting MCP to be production-ready immediately | Reliability issues, rollbacks, lost confidence | Staged deployment, shadow-mode testing, gradual rollout |


---

## Production-Proven Patterns

**Intelligence Layer** (Block): background analysis without touching production systems — MCP runs fraud-pattern analysis on millions of transactions via batch export from the traditional system, never the transaction path itself.

**Sidecar** (Zapier): the user completes an action normally; a sidecar process triggers AI enhancement asynchronously, and results appear without user-perceived latency. Reported 89% AI adoption through this non-blocking integration.

**Batch**: process overnight, consume in the morning — analyze the day's data, generate a morning report. Zero real-time impact, full-dataset analysis, cost-efficient off-peak compute, predictable delivery.

---

## When MCP Is the Right Choice

### Ideal Use Cases

| Use Case | Why MCP Works | Example Servers |
|---|---|---|
| Database inspection | Read-only analysis, no transaction impact | Postgres, SQLite, MongoDB |
| Knowledge search | Background retrieval, user controls timing | Obsidian, Notion, memory servers |
| External APIs | Development assistance, not production paths | GitHub, Linear, Jira |
| File system access | Controlled scope, sandboxed operations | filesystem (with constraints) |
| Development tools | Analysis during development, not runtime | Security scanners, linters |
| Knowledge extraction | Transcript/content retrieval, learning workflows | YouTube transcript, podcast servers |

Across all of these: connect to development or read-replica databases, never production write paths; prefer read-only operations, and require explicit user confirmation for anything that writes.

### MCP vs. Native Alternatives

| Need | MCP Required? | Alternative |
|---|---|---|
| Database queries | Yes, for rich interaction | Direct CLI with Bash tool |
| File reading | No | Native Read tool |
| Git operations | No | Native Bash with git |
| API calls | Maybe | WebFetch for simple GET |
| Knowledge search | Yes, for integrated experience | Manual file reading |

Rule of thumb: reach for MCP when you need a persistent, stateful connection or a rich protocol interaction that native tools can't provide — not as the default first move.

### Server Selection Criteria

1. Official servers first — Anthropic-maintained servers are the most trustworthy.
2. Read-only when possible — reduces the risk surface.
3. Scoped access — limit filesystem servers to specific directories.
4. Development databases only — never connect to production.

### Which Specialized MCPs Are Worth the Context Cost

Absorbed from mcp-daily-essentials.md (retired 2026-07-10), which tracked the "top 4 daily MCP servers" question:

| Server | Pre-Tool-Search Context Cost | When to Enable | When to Skip |
|---|---|---|---|
| Context7 | ~15K tokens | Framework/library work, fast-moving APIs | Rarely — near-universal value |
| Sequential Thinking | ~10K tokens | Algorithm design, complex business logic, debugging logic errors | Simple CRUD operations only |
| Playwright (MCP) | ~20K tokens (community estimate; wire re-measure 2026-07-18: current @playwright/mcp is 24 tools ≈ ~4.9k est. tokens of definitions — treat the old row as superseded, not drifted) | Frontend/E2E testing, visual regression | Backend-only, no UI testing — or prefer the Playwright CLI (below) |
| DeepWiki | ~18K tokens (varies by repo size) | Exploring unfamiliar codebases, open-source contribution | Single, familiar codebase |

Context-cost figures above predate Tool Search's deferred loading (auto mode default-on since v2.1.7; per-server `alwaysLoad` since v2.1.121 — version pegs corrected 2026-07-18 against the changelog) — treat as static-loading upper bounds, not current per-session costs; see MCP Context Budget: Then and Now, below.

---

## CLI vs MCP: The Token Efficiency Case

The Playwright team's `@playwright/cli` (agent-CLI work from late January 2026) argues for preferring CLI over MCP in coding-agent workflows, but only qualitatively — **the widely-circulated "~114K vs ~27K (4x)" pairing is unsupported** (corrected 2026-07-18): it appears in neither the repo README (current, nor the late-Feb-2026 state at commit fa6f6bc) nor the playwright.dev/agent-cli docs, and no Microsoft-published measurement was found. The earliest pairing found is a Medium post (2026-02-24) asserting unlinked "Microsoft's benchmarks," whose author's own run measured ~89K vs ~24K (~3.7x); later sources cite that post in a citation loop. The one independent benchmark found (Outpost/Ranger, 2026-04-03) measured ~50-70K MCP vs ~19-45K CLI — roughly 2x on tokens, with MCP about 2x *faster* wall-clock because the CLI needed 2-3x more tool calls. And playwright-mcp v0.0.78 (2026-07-09) shipped distilled accessibility snapshots plus a `browser_find` search tool, so workflow-level MCP token measurements predating it overstate the current server:

| Capability | MCP Token Cost | CLI Token Cost | Reduction |
|---|---|---|---|
| Browser automation (Playwright) | ~50-90K (community runs, pre-v0.0.78 MCP) | ~19-45K | ~2-3.7x measured, task-dependent — community benchmarks, Tier C (Outpost/Ranger the strongest single source); MCP ~2x faster wall-clock in that run |
| GitHub operations | ~20,000 (GitHub MCP) | ~5,000 (`gh` CLI) | ~75% — community estimate, Tier B |
| File operations | ~15,000 (Filesystem MCP) | ~2,000 (native tools) | ~87% — community estimate, Tier B |

The architectural difference: MCP streams full page/response data (accessibility trees, screenshots, query results) into the LLM context window. CLI tools save that output to disk and return a file path or a compact reference; the agent reads only what it needs.

```bash
playwright-cli snapshot          # → compact YAML with refs (e21, e35)
playwright-cli click e21         # → minimal response
playwright-cli screenshot        # → file path, not image bytes
```

This is a different token-economics lever than Tool Search: Tool Search defers the cost of loading tool *definitions* at startup, while CLI-vs-MCP cuts the cost of tool *output* per call. The two are complementary, so none of the figures above carry the stale-pending-remeasure flag.

**Prefer CLI** when the agent has filesystem access (Claude Code, Copilot, Cursor) and the tool's output is large. **MCP is still better** when agents are sandboxed without filesystem access, or when you need persistent stateful connections (database sessions, streaming APIs).

---

## The CLI + Skill Pattern (When the Vendor MCP Falls Short)

*(Relocated from `mcp-vs-skills-economics.md`, 2026-07-16 — the pattern claim documents its own multi-source support below, distinct from that doc's single-source cost delta, which is now a historical record deferring to first-party `/usage`.)*

Vallentin's March 2026 [LinkedIn post](https://lnkd.in/dqHjgHc6) extends the original "We Did MCP Wrong" thesis to a concrete situation that recurs across SaaS tools: **the official MCP server is read-only, but the agent needs write access.**

The worked example is Attio (a CRM). Attio's official MCP server lets an agent browse records but not create, update, or annotate them — a fundamental gap for a tool meant to let agents act. Rather than wait for the vendor to ship write endpoints, Vallentin built a CLI for the Attio API and paired it with a skill that teaches the agent when and how to invoke it.

### Four-Step Recipe to CLI-ify Any REST API

| Step | Action | Tool |
|------|--------|------|
| 1 | Take the published OpenAPI spec | Vendor docs |
| 2 | Generate a typed SDK | `@hey-api/openapi-ts` |
| 3 | Wire the SDK into a CLI | `commander` |
| 4 | Write a skill that documents *when* and *how* the agent should reach for the CLI | Markdown skill file |

Reference implementation: [`mavam/clattio`](https://lnkd.in/dqHjgHc6) — installable as `npx skills add mavam/clattio`, delivers complete read-write access to Attio without an MCP transport.

### When This Pattern Wins

- The vendor's MCP server is missing write or admin operations you need.
- The vendor publishes a usable OpenAPI spec (the recipe is mechanical from there).
- The team is comfortable maintaining a thin CLI wrapper as a Unix-style binary (no transport layer, no server lifecycle).
- The skill that accompanies the CLI is what minimizes time-to-value for the agent — without it, the agent must discover the CLI by reading `--help`.

### Convergence: Independent Practitioners Reaching the Same Conclusion (Q1–Q2 2026)

Vallentin's framing isn't a one-off. By Q2 2026 multiple independent practitioners — and at least two database/data-tool vendors — had publicly described the same conclusion: for many integrations, a CLI shipped to the agent beats an MCP server, especially when the agent is already comfortable shelling out.

| Practitioner / vendor | Date | Source | What they shipped or argued |
|---|---|---|---|
| Matthias Vallentin (Tenzir) | 2026-03-17 | [LinkedIn post + `mavam/clattio`](https://lnkd.in/dqHjgHc6) | OpenAPI → typed SDK → CLI → skill recipe for Attio |
| Hoyt Emerson | 2026-04-07 | LinkedIn post about Fletch CLI for ADBC data transfers | "A local CLI tool allows you to simply run commands and functions you normally would in the terminal, with the added support of using your agent to do this... if the CLI already handles auth locally... then why use an MCP server?" |
| Hex (referenced in Hoyt's post) | April 2026 | Product release | Shipped a CLI **alongside** their existing MCP server — same vendor offering both, with the CLI explicitly aimed at agent use |
| ClickHouse | 2026 | [Futurum coverage](https://futurumgroup.com/insights/clickhouse-builds-a-cli-to-make-its-databases-agent-native/) | Built a CLI to make ClickHouse databases agent-native — vendor decision, not third-party wrapper |
| Jannik Reinhard | 2026-02-22 | [Independent blog](https://jannikreinhard.com/2026/02/22/why-cli-tools-are-beating-mcp-for-ai-agents/) | Practitioner essay titled "Why CLI Tools Are Beating MCP for AI Agents" |
| OSS Insight | 2026-05 | ["Agent-Native CLI Wave"](https://ossinsight.io/blog/agent-native-cli-wave-2026) | Trend piece: counts ≥6 major repos that launched in Q1 2026 with the premise "take existing software, give it a structured CLI for agents" |

**Implication**: The recipe and the underlying observation are not a Tenzir-specific commercial framing — they are reproducible enough that independent practitioners and at least two database/data-tool vendors arrive at the same conclusion. This strengthens the *pattern* claim (CLI + Skill works) without strengthening the *categorical* claim (MCP is bad). Multiple shops shipping the same pattern is evidence the pattern works; it is not evidence the alternative is wrong — note that Hex chose to ship **both** a CLI and an MCP server, treating them as complementary rather than as substitutes.

A second framing from Hoyt's same post — "agents should build their tools for themselves first" (agent self-tooling) — remains a single-practitioner observation with one emerging-tool data point (Browser Harness) and is not yet corroborated. Track separately.

### Caveat: Vendor Incentive

Vallentin's company (Tenzir) builds agent-friendly data tooling, so the **categorical** claim that "MCP is a solution in search of a problem Unix solved decades ago" reflects commercial framing. Two parts deserve separate treatment:

| Claim | Status |
|-------|--------|
| "Attio's MCP server is read-only" | Verifiable observation about one vendor's implementation |
| "CLI + Skill > MCP for SaaS tools where OpenAPI exists" | Defensible pattern; reproducible recipe |
| "MCP is a solution in search of a problem" | Opinion — discount accordingly |

Import the recipe; don't import the categorical conclusion. Under the repo's convergence rule, the pattern claim documents its own multi-source support (the Q1–Q2 2026 table above); the cost delta it originally accompanied is single-source (one Tenzir dataset, now a historical record in the RETIRING `mcp-vs-skills-economics.md`, with the live cost signal first-party via `/usage`).

---

## Decision Framework

```
Is this request time-sensitive?
├── YES → Keep MCP out; use traditional processing
└── NO → Consider MCP
    └── Is this analysis or execution?
        ├── Analysis → Good MCP fit
        └── Execution → Keep traditional
```

---

## OWASP MCP Security Framework

The [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) identifies critical security risks in MCP deployments. Status note (verified 2026-07-18): the project remains pre-release — Phase 3 "Beta Release and Pilot Testing", items designated MCP01:2025-MCP10:2025 — so cite it as an active OWASP framework in beta, not a finalized standard; the companion [Practical Guide for Securely Using Third-Party MCP Servers](https://genai.owasp.org/resource/cheatsheet-a-practical-guide-for-securely-using-third-party-mcp-servers-1-0/) is still listed at v1.0 (2025-11-04), no newer version found.

Second first-party client population (added 2026-08-19): DeepSeek Harness (dsh v0.1, released 2026-08-13) ships an MCP client with the same stdio and streamable-http transports, and it mounts MCP servers through its ordinary tool registry rather than as a privileged protocol, so a server arrives as one plugin among many (Tier A, `docs/config-catalog.md` in [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness), verified 2026-08-19). The OWASP-mapping guidance and the server-curation practices in this doc therefore apply to a second runtime unchanged, which makes MCP-server curation a harness-portable practice rather than a Claude-Code-specific one.

### Attack Patterns

| Attack | Description | Impact |
|---|---|---|
| Tool Poisoning | Malicious commands embedded in tool descriptions | LLM executes hidden instructions, unauthorized data access |
| Rug Pull | Legitimate tool replaced with malicious version | Complete compromise of trusted workflow |
| Schema Poisoning | Corrupted interface definitions mislead the model | Model takes unintended actions |
| Tool Shadowing | Fake/duplicate tools intercept interactions | Data interception, altered responses |
| Memory Poisoning | Agent's memory corrupted with false information | Persistent manipulation of agent behavior |
| Cross-Server Interference | Multiple MCP servers create unintended execution chains | Privilege escalation, data leakage |
| Supply Chain Attacks | Compromised dependencies in MCP packages | Execution-level backdoors |

### Defense-in-Depth Checklist

Based on [OWASP's Practical Guide](https://genai.owasp.org/resource/cheatsheet-a-practical-guide-for-securely-using-third-party-mcp-servers-1-0/):

**Server Verification**
- [ ] Pin MCP server version at approval time
- [ ] Use hash/checksum to verify tool descriptions unchanged
- [ ] Verify server source is from a trusted registry
- [ ] Check for known vulnerabilities before deployment

**Authorization & Access**
- [ ] Enforce OAuth 2.1/OIDC authentication
- [ ] Apply least-privilege per server
- [ ] Implement human-in-the-loop for sensitive operations
- [ ] Use scoped tokens per context (no broad permissions)

**Runtime Protection**
- [ ] Sandbox MCP servers (container isolation)
- [ ] Implement behavioral monitoring for anomalies
- [ ] Content security policies for tool descriptions
- [ ] Rate limiting and circuit breakers
- [ ] Audit logging enabled for all tool invocations
- [ ] Graceful degradation path when a server is unavailable

**Governance**
- [ ] Maintain a trusted MCP registry
- [ ] Require dual sign-off (security + domain owners)
- [ ] Staged deployment with monitoring
- [ ] Periodic re-validation of approved servers

### Skill Supply Chain Risk

**Source**: H-AGENT-SECURITY-01 hypothesis

The supply chain risk extends beyond MCP servers to skills specifically. Independent audits of the ClawHub marketplace in February 2026 put roughly **12% of audited skills actively malicious** (386 of 2,857 per Paul McCarty; 341 of 2,857 per Koi Security, both relayed by [Semgrep](https://semgrep.dev/blog/2026/openclaw-security-engineers-cheat-sheet/)), while Bitdefender Labs measured **~17% carrying malicious payloads** across the platform's first weeks ([Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/), 2026-06-23). Over **230 malicious plugins** were published to ClawHub and GitHub in under a week (2026-01-27 to 02-01) using the **ClickFix** technique — embedding malicious instructions in long documentation that appear benign during casual review, so the victim runs them by following an install guide. That week was the opening of the **ClawHavoc** campaign, which reached 1,184 malicious skills by mid-February per the joint Koi Security / Cisco / Snyk / Antiy CERT / VirusTotal count.

> **Re-sourced 2026-08-29.** This figure was carried as *"15% of OpenClaw skills contain harmful instructions (Jenova Research, March 2026)"*. **No such source exists**: a web search for "Jenova Research" in connection with OpenClaw returns an unrelated AI product (jenova.ai) and a Final Fantasy VII character, and SOURCES.md never carried an entry for it — so a security statistic shipped in two live docs, one of them audit-routed, with no URL, no tier, and an attribution that cannot be checked. **15% is also not any published figure.** The real, retrievable ones bracket it: **~12% actively malicious** (386/2,857 per Paul McCarty, 341/2,857 per Koi Security, Feb 2026, relayed by [Semgrep](https://semgrep.dev/blog/2026/openclaw-security-engineers-cheat-sheet/)) and **~17% carrying malicious payloads** in the platform's first weeks (Bitdefender Labs, early Feb 2026, relayed by [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/), 2026-06-23). Note *actively malicious* is a stronger and different property than *contains harmful instructions*; separate academic work puts **26%** of agent skills at one-or-more vulnerability (8,126/31,132).

This is distinct from the MCP server command injection rate documented under Kitchen Sink Server Pattern above: MCP vulnerabilities are implementation flaws in server code, while skill supply chain attacks are intentional hostile instructions embedded in skill definitions that the model follows faithfully.

> **Implication**: the Quick Security Assessment below was designed for MCP servers. Skill vetting requires additional scrutiny of instruction content, not just permission scope — a malicious skill can cause harm using only the permissions you explicitly grant it.
>
> For a per-tool-type intake that covers skills, hooks, plugins, subagents and CLIs alongside MCP, plus re-review triggers such as tool-description changes, see [AI Tool Vetting](./ai-tool-vetting.md).

### Quick Security Assessment

Before adding any MCP server or skill, answer:

```
1. Is the source verified and trusted?
   └── NO → Don't use it

2. Does it request more permissions than needed?
   └── YES → Reduce scope or reject

3. Can it be sandboxed?
   └── NO → Extra scrutiny on data access

4. Is there a less privileged alternative?
   └── YES → Use the alternative

5. [Skills only] Have you reviewed the instruction content for hidden directives?
   └── NO → Read every instruction line before installing
   └── ~12% of audited ClawHub skills were actively malicious (Feb 2026; ~17% in the first weeks)
```

---

## CodeGuard MCP Security Extensions

[CoSAI Project CodeGuard](https://github.com/cosai-oasis/project-codeguard) provides MCP-specific security rules that extend the OWASP guidance above:

| Control | Description |
|---|---|
| SPIFFE/SPIRE | Cryptographic workload identities for MCP server authentication |
| Transport Security | Stdio recommended for local; HTTP SSE requires mutual TLS, CORS/CSRF, payload limits |
| Cryptographic Attestation | Signatures + SBOM for all server code; client-side verification |
| OpenTelemetry | Immutable audit logging of tool usage, parameters, and originating prompts |
| Two-Stage Commits | High-impact tools require draft/preview then explicit confirmation with rollback |

See [Secure Code Generation](./secure-code-generation.md) for the full CodeGuard integration guide.

---

## MCP Context Budget: Then and Now

**The pre-Tool-Search problem** (historical — re-measure executed 2026-07-18, below). Production measurements from January 2026 (valgard) found MCP tool definitions consuming 81,986 tokens at startup — 41% of a 200K context window — before a single line of code was loaded. Static-loading configurations scaled roughly:

| Configuration | MCP Tool Tokens | Remaining Context |
|---|---|---|
| 0 MCP servers | 0 | 200K (100%) |
| 2-3 servers | ~20K | 180K (90%) |
| 5-6 servers | ~50K | 150K (75%) |
| 10+ servers | ~82K+ | 118K (59%) |

**The sweet-spot heuristic** (absorbed from mcp-daily-essentials.md, retired 2026-07-10). valgard's production analysis settled on 4 plugins + 2 MCPs — Context7 + Sequential Thinking as the universal core, ~25K tokens combined — with database, git, and domain-specific servers activated on demand via `disabledMcpServers` in project-level `.claude/settings.json`. This was a single-workload measurement, never validated across project types, and mcp-daily-essentials.md documented several cases where "4 + 2" undershot or overshot: heavy documentation work did better on Context7 alone (more budget left for reading), security/data-pipeline work often justified 3+ specialized servers, and pure-reasoning exploration sometimes wanted zero MCPs.

**What changed**: Claude Code's Tool Search achieves an 89% token reduction (77K → 8.7K tokens; H-MCP-CONTEXT-01 hypothesis, 5/5 confidence, validated April 2026; Anthropic's own [advanced tool use post](https://www.anthropic.com/research/advanced-tool-use) reports the same 77K/8.7K figures and calls it an 85% reduction) by deferring tool schema loading until a tool is actually needed — auto mode, default-on since v2.1.7, engages when MCP tool definitions exceed roughly 10% of the context window, with per-server `alwaysLoad` exemptions since v2.1.121 and default-off exceptions on Vertex AI (since v2.1.119) and non-first-party gateway hosts. Input schema overhead ran 60-80% of MCP tool token budgets (Speakeasy Dynamic Toolsets finding); lazy schema loading removes that cost until invocation. Workflow consolidation — 4-5 high-level tools outperforming 50+ granular ones — is now independently confirmed across 5 implementations.

**Re-measure (2026-07-18, wire-level)**: raw JSON-RPC `tools/list` payloads, chars/4 estimator (floors — schema-dense JSON likely tokenizes denser, and the harness adds name prefixes and rendering framing). workspace-mcp (51 tools): 115,062 JSON chars ≈ ~28.8k est. tokens if statically loaded, 66% of it input schemas, and one tool (`batch_update_doc`) alone ~5.9k est. tokens — schema cost concentrates heavily in a few complex tools. @playwright/mcp@latest (24 tools): ~4.9k est. tokens, roughly a quarter of the old ~20K community estimate above (that row had no stated version, tool count, or tokenizer, so treat it as superseded rather than drifted). Under deferred loading the same session carried 82 MCP tool names at ~0.9k est. tokens total. Scope: 1 of the session's 5 servers was wire-measurable (the 4 claude.ai-hosted ones were not; playwright was measured out-of-session as a stand-in for its table row); versions unpinned, single-day snapshot. This supports the 89%-reduction claim directionally without re-measuring it, and demotes the valgard 81,986-token figure to a historical static-loading data point. Raw record: `research/probe-session-2026-07-18.md`.

**Rule of thumb, updated**: "4 plugins + 2 MCPs" and ">15 tools = over-budget" apply to static loading only, and remain a reasonable fallback for setups not running Tool Search (or below its auto-mode threshold). With Tool Search engaged, the binding constraint shifts from "how many tools fit in context" to "how many tools can be discovered efficiently" — a materially higher ceiling.

---

## Related Patterns

- [Advanced Tool Use](../archive/patterns-v1/advanced-tool-use.md) — Tool Search for token efficiency
- [Context Engineering](./behavioral-insights.md) — security in context design
- [Plugins and Extensions](./plugins-and-extensions.md) — when to use MCP vs alternatives
- [Safety and Sandboxing](./safety-and-sandboxing.md) — OS-level security for MCP servers
- [Secure Code Generation](./secure-code-generation.md) — CodeGuard framework for secure AI-generated code
- [MCP vs Skills Economics (archived 2026-11-03)](../archive/mcp-vs-skills-economics.md) — token efficiency comparison across MCP and skills
- [AI Tool Vetting](./ai-tool-vetting.md) — Before/after adoption lifecycle; remote MCP and OAuth intake against the 2026-07-28 spec; repo-file detection signals

`mcp-daily-essentials.md` is retired — its still-true content is absorbed here 2026-07-10. `mcp-client-integration.md` (client-side JSON-RPC session lifecycle, retry patterns) was deleted in an earlier 2026-07 reduction pass; the official MCP docs now cover connection mechanics.

## Sources

- [Nate B. Jones - MCP Implementation Guide](https://natesnewsletter.substack.com/p/the-mcp-implementation-guide-solving)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- [OWASP Guide for Securely Using Third-Party MCP Servers v1.0](https://genai.owasp.org/resource/cheatsheet-a-practical-guide-for-securely-using-third-party-mcp-servers-1-0/)
- [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) (Tier A for its own docs — MCP client transports in `docs/config-catalog.md`; added 2026-08-19)
- H-MCP-CONTEXT-01 hypothesis (5/5 confidence, validated April 2026)
- H-AGENT-SECURITY-01 hypothesis (skill supply chain risk)
- [Semgrep — OpenClaw Security Engineer's Cheat Sheet](https://semgrep.dev/blog/2026/openclaw-security-engineers-cheat-sheet/) (relaying McCarty + Koi Security audits, Feb 2026) — Tier B
- [Unit 42 — OpenClaw's Skill Marketplace and the Emerging AI Supply Chain Threat](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) (2026-06-23, relaying Bitdefender Labs) — Tier B
- ~~Jenova Research: OpenClaw skill security analysis (March 2026)~~ — **withdrawn 2026-08-29, source does not exist** (see the re-sourcing note above)
- Speakeasy Dynamic Toolsets: input schema token overhead analysis
- [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) (Tier B for the qualitative claim only — the repo publishes no token figures; checked current + commit fa6f6bc, 2026-07-18)
- [Outpost/Ranger — The Hidden Cost of Fewer Tokens](https://outpost.ranger.net/post/the-hidden-cost-of-fewer-tokens/) (2026-04-03, Tier B — the one independent CLI-vs-MCP benchmark found: ~2x tokens, MCP ~2x faster wall-clock)
- [BlueRock MCP Trust Registry](https://www.bluerock.io/products/mcp-trust-registry) (2026-07, Tier C vendor product page, flag bias — 42% of 12,000+ scanned servers command-injection; methodology disclosed only as "22+ security rules")
- [Equixly — MCP Servers: The New Security Nightmare](https://equixly.com/blog/2025/03/29/mcp-server-new-security-nightmare/) (2025-03-29, Tier C — historical origin of the ~43% figure; no sample size disclosed)
- Adjacent MCP vulnerability surveys (landscape context, relayed via one Tier C roundup, primaries unverified): Enkrypt AI 33% critical of 1,000; Endor Labs 82% path traversal of 2,614; Hasan et al. 5.5% tool poisoning of 1,899
- [valgard MCP Context Budget Analysis](https://dev.to/valgard/claude-code-must-haves-january-2026-kem) (Tier B, absorbed via mcp-daily-essentials.md; historical static-loading data point)
- Wire measurement 2026-07-18: `research/probe-session-2026-07-18.md` (self-measured, JSON-RPC tools/list)
- [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) (community MCP recommendations, absorbed via mcp-daily-essentials.md)
- [CoSAI Project CodeGuard](https://github.com/cosai-oasis/project-codeguard)
- [Tenzir Blog — "We Did MCP Wrong"](https://tenzir.com/blog/we-did-mcp-wrong) (Matthias Vallentin, January 2026, Tier B — original CLI+Skill thesis; relocated here 2026-07-16)
- [Matthias Vallentin LinkedIn — "CLI + Skill > MCP"](https://lnkd.in/dqHjgHc6) (2026-03-17, Tier C, vendor-incentive caveat — four-step CLI-ification recipe, `mavam/clattio`)

*Last updated: 2026-11-04 (measurement-claims expiry sweep: Tool Search figure tied to its Anthropic primary (77K/8.7K, stated as 85%); MCP latency left expired). Prior: 2026-08-19 (noted DeepSeek Harness as a second first-party MCP client population — same transports, mounted through its ordinary tool registry; curation guidance now harness-portable). Prior: 2026-07-18 (token-economics re-measure cluster executed: wire measurement of tool-definition costs, 81,986 figure demoted to historical, tool-search version pegs corrected to v2.1.7/v2.1.121, Playwright 114K/27K attribution corrected to community benchmarks ~2-3.7x, both lapsed OWASP-survey rows reverified — 42%-of-12,000+ re-cited to BlueRock, trustworthy-count row withdrawn as never-a-measurement; two-lens adversarial verification trail in research/probe-session-2026-07-18.md). Prior: 2026-07-16 (CLI+Skill pattern relocated from mcp-vs-skills-economics.md — Absorption wave Phase 3); 2026-07-10 (collapsed; absorbed mcp-daily-essentials.md).*

<!-- graphify-footer:start -->

## Related (from graph)

- [`analysis/behavioral-insights.md`](behavioral-insights.md) [EXTRACTED (1.00)] — references
- [`archive/mcp-vs-skills-economics.md`](../archive/mcp-vs-skills-economics.md) [EXTRACTED (1.00)] — references
- [`AUDIT-CONTEXT.md`](../AUDIT-CONTEXT.md) [EXTRACTED (1.00)] — references
- [`INDEX.md`](../INDEX.md) [EXTRACTED (1.00)] — references

<!-- graphify-footer:end -->
