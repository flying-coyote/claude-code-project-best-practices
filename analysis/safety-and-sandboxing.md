---
evidence-tier: A
convergence: emerging
applies-to-signals: [harness-hooks, commit-security-paths, model-version-opus-5, model-version-sonnet-5, model-version-4-8, harness-loop-config, harness-scheduled-agent, ci-scheduled-agent, second-runtime-present, tool-repo-self-approval, tool-project-env-redirect, tool-hook-network, tool-hook-fail-open, tool-guardrails-local-only]
last-verified: 2026-08-29
revalidate-by: 2026-11-30
status: PRODUCTION
---

# Safety and Sandboxing

> **Collapsed 2026-07-10 (Reduction Phase 4).** The sandboxing/permission/auto-mode mechanism half is now first-party (official sandboxing + permission-modes docs; autoMode.classifyAllShell v2.1.193). Kept delta: the OWASP mapping, the security-stack evaluation, unattended-execution controls, and the credential-boundary hook pattern absorbed from the retired templates/.

**Evidence Tier**: A (Primary vendor + industry standard) — full source list at the bottom of this doc

**SDD Phase**: Cross-phase (security applies to all phases)

---

## The Permission Stack, Evaluated

Official docs now own the mechanism for each layer — OS-level sandboxing, the auto-mode classifier, permission rules, hooks. What's kept here is what those docs don't cover: measured impact, where the stack fails, and how far a `hard_deny` override actually reaches.

### Measured impact

Anthropic's internal testing found permission prompts per session fell from roughly 25 to roughly 4 (an 84% reduction) once OS-level sandboxing removed the need to ask about most operations -- the security benefit comes from what the agent can't reach, not what it's told not to do.

### `hard_deny`: a backstop, not a primary control

`settings.autoMode.hard_deny` (v2.1.128+) takes precedence over every `allow` rule, including project, user, and managed settings — it's the one layer that can't be allow-listed around, even by an auto-mode classifier approval.

Use it for catastrophic-blast-radius commands that should never run regardless of context (`rm -rf /`, force-push to protected branches, secret-file overwrites), org-mandated denylists that need to survive broad `allow` grants, and cases where the auto-mode classifier itself shouldn't be trusted to refuse an operation. It's the wrong tool for conditional restrictions ("block this except during deploys" — use scoped `allow` rules instead), per-user policy (it's global to the settings layer it's defined in, not per-identity), or tripwires for normal mistakes, since overusing it erodes its signal value. The primary defense stays the `allow` list plus the classifier; `hard_deny` covers the failure mode where those fail open.

### Defaults that moved, and what a block means (added 2026-11-03)

Three changes since the 2026-08-29 pass shift what an audit should assume about a project with no permission config, all from the Claude Code changelog (Tier A):

- **Auto mode is the default when nothing is configured.** v2.1.284: "interactive terminal and VS Code sessions [now] start in auto mode when no permission mode is configured, on every plan and provider; `permissions.defaultMode` still overrides it." So a repo with no `permissions.defaultMode` is no longer a repo that prompts on every risky call; it is a repo that delegates those calls to the classifier. v2.1.302 walks this back for `claude -p` and Agent SDK sessions on third-party providers, with telemetry off, or on a fresh install, which start in `default` mode.
- **Hooks can fail closed.** v2.1.295 added `onFailure: "block"` for command and HTTP hooks, so "a hook that can't start, times out, or exits with an unexpected code blocks the action instead of letting it through." A security hook without it fails open on a crash, which is the same fail-open shape this repo found in its own published credential-scan example (PLAN.md, 2026-08-29). Recommend `onFailure: "block"` on every PreToolUse hook that acts as a control rather than a convenience.
- **Auto mode is a classifier, and it has been bypassed.** Johann Rehberger's August 2026 research, summarized by [Simon Willison on 2026-08-27](https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/) (Tier B), got a malicious process past the Opus 5 auto-mode classifier, which then "blocked the command intended to stop it." The sandbox and `hard_deny` stay the boundary; the classifier is a convenience layer on top of them, as the Measured-impact note above already implies.

One related point from first-party guidance on unattended agents: the [Opus 5.5 prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5#unattended-agentic-runs) lists, among the stops an unattended agent should still make, the case "where the thing blocking you is deliberately protected from you" (Tier A), and auto mode's Containment Escape rule (v2.1.257) stops auto-approving "cloud metadata-credential fetches, egress evasion, and cross-tenant reach" unless the environment marks them expected, which is the classifier-side counterpart: evasion of a boundary is itself something the classifier declines. The maintainer's long-running project wrote the same rule into its agent prompts from experience (Tier B, single practitioner, not independently corroborated): on a permission-denied result the agent stops and reports, because the block is information about where the boundary is, and an agent that works around it produces exactly the activity a security team watching the host is there to notice.

### The sandbox delta when a workflow leaves Claude Code (added 2026-08-19)

The two-layer stack above is not an industry baseline. DeepSeek Harness v0.1 (released 2026-08-13) ships a sandbox that is filesystem-only and fail-closed, and its docs draw the boundary explicitly: "Network and process visibility are outside this vocabulary" (Tier A, [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) sandbox docs, verified 2026-08-19). Claude Code enforces filesystem and network isolation as two independent layers, with `network.allowedDomains` egress control and credential masking on top ([sandboxing docs](https://code.claude.com/docs/en/sandboxing), Tier A), which means network egress control and credential masking are CC-specific practices rather than portable ones, so a workflow that moves to a filesystem-only runtime keeps its file confinement but leaves read-and-exfiltrate open by design, because a confined process that can still reach any network endpoint can carry out anything it reads. That non-portability is a concrete risk delta to weigh before moving any workflow that handles credentials or untrusted content.

## Where each control is present (added 2026-11-29)

The four layers above are not present everywhere a project's sessions run. Before relying
on a layer, check the column for the environment the session is in.

| Control | Local terminal session | Projects cloud thread | Hosted cloud session or cloud scheduled task | Code Mode script (terminal, opt-in) | What can switch it off |
|---|---|---|---|---|---|
| OS command sandbox | Present when enabled. Since v2.1.325 sandboxed Bash follows the normal permission flow unless `sandbox.autoAllowBashIfSandboxed` is `true` | Not stated on the Projects page. Threads run in a cloud environment, so the next column probably applies (this doc's inference, Tier D) | None: "the hosted container has no command sandbox" (v2.1.325), and these sessions start despite `sandbox.failIfUnavailable` | Applies to the shell commands the script runs. The JavaScript and its file, web and MCP calls run outside it | A sandbox that cannot start is reported and the next sandboxed command is refused (v2.1.328); `sandbox.failIfUnavailable` makes that a hard stop locally |
| `permissions.deny` and `ask` in `.claude/settings.json` | Applied | Not applied; approvals happen inside the thread | Applied in a single-repo cloud session per this repo's `tool-guardrails-local-only` row (cloud sessions page not re-read for this table) | Applied per tool call under the tool's usual name | On a setup with no managed settings, no `managed-mcp.json` and no Team or Enterprise login, an installed mod can approve some calls a deny rule refuses and can skip an ask prompt |
| `PreToolUse` hooks in `.claude/settings.json` | Run. A hook that crashes or times out lets the call through unless it sets `onFailure: "block"` (v2.1.295) | Not run | Run in a single-repo cloud session per the same row | Run per tool call. From v2.1.329 a hook that errors does not refuse the call unless it sets `onFailure: "block"`; a timeout refuses it | `disableAllHooks: true` in a local or user settings file, by settings precedence; on the unmanaged setup above, a mod can approve a call the hook blocked. Managed hooks are not affected by a local `disableAllHooks` |
| `UserPromptSubmit` hooks | Run on prompts | Not run | As above | Do not receive script output from v2.1.328, managed hooks included; use a `PostToolUse` hook on `REPL` | Same as hooks |
| Auto-mode classifier | Reviews each action | Reviews actions in the thread when the thread's model supports auto mode | Cloud scheduled tasks start in auto mode (see the unattended-loops table below) | Reviews each piece of code before it runs, not each tool call, and does not see values computed at run time | On the unmanaged setup above, a call a mod approves can run without a classifier check |
| User-level settings, skills and local git hooks | Present on the machine that has them | Absent, apart from skills enabled on the claude.ai account | Absent | Present | They do not travel with a clone |
| Required CI checks and branch protection | n/a | Hold | Hold | n/a | Repository administrators; a required check behind a path filter never reports on a PR that touches no listed path |

All cells are Tier A (Claude Code changelog, and the permissions, hooks, code-mode and
claude-projects docs, read 2026-11-29) except the cells marked as taken from this repo's
existing rows or as this doc's inference. One measured data point sits beside the documented behaviour: in the
maintainer's public lab bench on Claude Code 2.1.321 (pre-registered, one host, one run
per cell, Tier B; `flying-coyote/sdw-lab-benchmarks`, `t9-pretooluse-hook-enforcement/RESULTS.md`),
a hook deny and a `permissions.deny` rule each held in the 24 cells where one was in
force, and a `disableAllHooks: true` in a developer's local settings file switched off
the hook committed in the project file, also when the project file set it to `false`.
The managed tier was not measured.

**What a reader should do with this.**

- Put a rule that must hold in managed settings where the organization has them, and in
  `permissions.deny` otherwise. A hook is the right place for a check that needs code,
  and it needs `onFailure: "block"` to be a control. Server-managed settings were not
  applied when a stored API key was preferred over a Team or Enterprise sign-in, on
  Claude Code 2.0.68 to below 2.1.260 for Enterprise and from 2.1.38 for Team, while
  endpoint-managed (MDM or file-based) settings were not affected (GHSA-gfvf-j8jh-jxxw, low; Tier A, advisory record read through
  the GitHub API 2026-11-29), so "managed" is a statement about a client version as well
  as a settings file.
- Do not install a mod you have not read on a machine with no managed layer. The
  permissions page says it plainly: "Don't rely on a permission rule to stop a tool call a
  mod makes itself."
- Anything that must hold in clones, cloud threads and other people's machines belongs in
  a required CI check, because local hooks and user settings do not exist there.
- If your team used the sandbox as the reason not to prompt for Bash, set
  `sandbox.autoAllowBashIfSandboxed: true` explicitly or expect prompts from v2.1.325.
- Code Mode is experimental and off by default. An administrator can keep it off with
  `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE` set to `0` in managed settings.

---

## MCP Security

MCP servers introduce additional attack surfaces. Key risks from [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/):

| Risk | Mitigation |
|------|------------|
| **Tool poisoning** | Pin server versions, verify checksums |
| **Rug pull attacks** | Monitor for tool description changes |
| **Schema poisoning** | Validate tool schemas before use |
| **Memory poisoning** | Audit agent memory writes |
| **Supply chain** | Use official servers, review dependencies |

**See**: [MCP Patterns](./mcp-patterns.md) for comprehensive MCP security guidance.

**See also**: [AI Tool Vetting](./ai-tool-vetting.md) — hooks, MCP servers, monitors and LSP servers run outside the Bash sandbox (Tier A, plugin security docs), so containment for those is a vetting decision, not a sandbox setting.

---

## Model-Level Prompt-Injection Robustness Across Model Versions

Injection robustness is a **model property the sandboxing / permission / hook stack above does not replace**: those layers constrain what a compromised agent can *do*; injection robustness governs how easily the agent is compromised in the first place. It also moves in both directions across releases, so it has to be re-checked per model rather than assumed monotonic — 4.7 → 4.8 was a regression (measured, below), Opus 5 reverses it (card-measured, below, read 2026-08-29), and within the same generation the direction differs by surface (Fable 5 leads the bug bounty yet regressed on browser use).

**Current-model status as of 2026-08-13**: Opus 5 (`claude-opus-5`, released 2026-07-24) is the current Opus and the Claude Code default Opus model from v2.1.219; **Opus 4.8 is now a Legacy model**. The measured 4.7→4.8 comparison below is retained because it is the only §-level numeric comparison this document has, and because projects still pinning `claude-opus-4-8` inherit exactly those figures.

### Opus 4.8 regressed vs 4.7 (system card §5.2)

**Source**: [Opus 4.8 system card](https://www.anthropic.com/claude-opus-4-8-system-card) §5.2 (Evidence Tier A). Released 2026-05-28; model ID `claude-opus-4-8` (Legacy as of 2026-07-24).

Opus 4.8 is an alignment *improvement* over 4.7 on most measures — but **prompt-injection robustness is the exception: 4.8 regressed vs 4.7**.

The numbers below are easy to mis-cite. **Always state the safeguard / attempt-count / thinking conditions** — an unqualified headline percentage is meaningless here.

| Evaluation | Conditions | Opus 4.7 | Opus 4.8 |
|---|---|---|---|
| Gray Swan ART, tool-use | k=100 attempts, with thinking | 6.0% | **9.6%** |
| Shade adaptive attacker — coding / text injection | single attempt, **no safeguards**, with thinking | 2.34% | **7.03%** |
| Shade adaptive attacker — computer-use | single attempt, **no safeguards**, with thinking | 0.46% | **7.14%** |
| Shade adaptive attacker — computer-use | single attempt, **with safeguards**, with thinking | — | **5.11%** |

Reading the table: these are attack *success* rates (lower is better), so every 4.7→4.8 movement here is a regression. The computer-use single-attempt rate is the sharpest: 0.46% → 7.14% with no safeguards. **Safeguards materially reduce it** — the same computer-use single-attempt rate drops from 7.14% to 5.11% with safeguards enabled — but does not return it to the 4.7 level.

**What this does and does not mean:**

- It does **not** mean 4.8 is broadly less safe — Anthropic reports 4.8 as an improvement over 4.7 on most alignment measures (honesty in agentic settings "markedly improved"; Petri 3.0 "best-aligned publicly accessible model by nearly all these metrics"). Injection robustness is a specific, named exception.
- The widely-circulated **"0.07% → 0.26%" pair is wrong** — those are error-bar margins, not injection rates. Do not cite them.
- The single-attempt / k=100 distinction is load-bearing: a 7% single-attempt success rate compounds badly under repeated adversarial attempts (the Gray Swan k=100 column shows the multi-attempt regime).

**Defensive implication**: on 4.8, lean harder on the layers that don't depend on model injection-robustness — OS-level sandboxing, `hard_deny` for catastrophic-blast-radius commands (see above), and least-privilege networking — especially for **computer-use and tool-use agents handling untrusted content**, where the regression is largest. Enable injection safeguards where available; the system-card figures show they cut the computer-use single-attempt rate by roughly a third.

### Opus 5 (2026-07-24): the 4.8 injection regression is reversed — card-measured (§5.2, read 2026-08-29)

The Opus 5 system card was read in full on 2026-08-29 (extraction record: [research/opus5-system-card-extraction-2026-08-29.md](../research/opus5-system-card-extraction-2026-08-29.md); revision including the 2026-08-19 bug-bounty update), closing the follow-up that previously blocked a numeric update here. The card's own headline (§5.2, p. 73, Tier A verbatim): *"Claude Opus 5 improves on Claude Opus 4.8 across all surfaces we evaluate, making it our most robust Opus-class model to date for coding, tool use, GUI computer use, and browser use."* The §-level figures, same-source comparable (ASR = attack success rate, evaluated without safeguards unless noted):

| Eval (card §, page) | Opus 5 | Opus 4.8 | Family context |
|---|---|---|---|
| Gray Swan IPI, k=15 attempts (§5.2.1, p. 74) | **2.0%** | 5.5% | Best model evaluated — beats Sonnet 5 (5.9%) and Mythos 5 (2.6%); k=1: 0.2% vs 0.5%. (ART benchmark retired as saturated.) |
| Live bug bounty, >20k attempts (§5.2.2.1, p. 76) | **0.08%** | 0.11% | **Fable 5 is the most robust here (0.04%)**; Sonnet 5 worst in family (0.12%); *"No Claude model had successful computer use attacks."* |
| Shade adaptive, coding, thinking (§5.2.2.2, p. 78) | **0.56%** (0.18% with probes) | 7.03% (2.09%) | 4.8 no-thinking was 17.44% — the regression documented above, reversed by an order of magnitude; Sonnet 5 slightly better (0.31%) |
| Shade adaptive, computer use, thinking (§5.2.2.3, p. 79) | **0.54%** | 7.14% | With probes 0.25% |
| Browser use, Cowork harness (§5.2.2.4, p. 80) | **3.84%** (11/129 scenarios) | 11.15% (26/129) | Sonnet 5 best (0.47%); **Fable 5 regressed to 14.75%** (found in the 2026-08-19 re-run, under investigation); with auto mode, zero successful attacks on Opus 5 across all 129 scenarios |

**The Cherny superlative, now resolved against the card.** "Opus 5 is our least prompt injectable model yet" (2026-07-25, previously carried only as a Tier B relay via [Willison](https://simonwillison.net/2026/Jul/25/boris-cherny/)) is **card-supported for the Opus lineage on every surface and for the IPI benchmark outright — but it is surface-dependent across the family**: Fable 5 beats Opus 5 on the live bug bounty and Sonnet 5 beats it on Shade coding and browser use. Cite the per-surface number, not the superlative.

**Defensive implication — mostly unchanged, deliberately.** The absolute rates are now low but non-zero, and two Opus 5 behavioral deltas still argue for holding the 4.8-era posture (OS-level sandboxing, `hard_deny` for catastrophic-blast-radius commands, least-privilege networking, injection safeguards enabled): it delegates to subagents more readily, Claude Code v2.1.219 raises nested subagent depth from 1 to 3 by default — so a single injected instruction has more machinery beneath it than on 4.8 (see [Harness Engineering — Opus 5 update](harness-engineering.md)) — and the card itself records that *"the model can relay claims from subagents to users without verifying them"* (p. 85, an acknowledged assessment limitation). Two card findings do change practice: **auto-mode safeguards took Opus 5 browser-use ASR to 0/129** (a measured argument for keeping safeguards enabled rather than a hygiene nicety), and **Fable 5's browser-use regression** means a harness that treats "bigger model = safer model" as monotonic is wrong on this surface today.

**Cybersecurity capability — the card splits the claim in two** (§3.3, read 2026-08-29, Tier A): Opus 5 is *"almost as good as Mythos 5 at vulnerability identification—but not as strong at exploit development"* (p. 39) — OSS-Fuzz non-zero score on 79.4% of targets vs Mythos 5's 80%, but only 4 complete exploits to Mythos 5's 13 (Opus 4.8: 38.5% of targets). This confirms and sharpens Willison's launch-day read (Tier B): the identification half of the capability is near-frontier, the exploitation half is substantially behind. The card holds Opus 5 at **CB-1, not CB-2**, under the same ASL-3 protections as 4.8, and §3.4 relaxes one safeguard: *"Opus 5 now permits vulnerability discovery in source code at all access levels... while continuing to block vulnerability discovery in compiled binaries."* Practical consequence for defensive work: Opus 5 is now a strong *finder* for source-level review, still not a Mythos-class *exploiter* — a security review can trust its discovery more than before, but exploitation-feasibility judgments remain over-trust at this tier.

**Sonnet 5 adds a refusal path the harness must handle** (Tier A, ["What's new in Sonnet 5"](https://platform.claude.com/docs/en/about-claude/models/whats-new-sonnet-5)): Sonnet 5 is the **first Sonnet with real-time cybersecurity safeguards**, which surface as `stop_reason: "refusal"` on an **HTTP 200** response. Any harness, hook, or CI wrapper that treats HTTP 200 as success will silently record a refusal as a completed step — check `stop_reason` explicitly and fail loudly. This matters most in unattended contexts (below), where nobody reads the transcript.

### A refused request can be answered by an older model (added 2026-11-29)

Claude Fable 5.2 runs safety classifiers that can decline a request with
`stop_reason: "refusal"`. With server-side fallback, the request is retried on another
model, and "The permitted fallback targets for Claude Fable 5.2 are Claude Opus 4.8 and
Claude Opus 5" (Tier A, What's new in Claude Fable 5.2, read 2026-11-29). The reading that
follows is this doc's inference (Tier D): a harness that enables fallback should assume the
injection robustness of the weakest model in its fallback list for the turns that run
there, and this doc records above that Opus 4.8 regressed against 4.7 on the vendor's own
injection measures. Injection figures for Fable 5.2 itself are not cited here because the
system card has not been read for this doc.

---

## Agent-Specific Attack Surface

**Source**: H-AGENT-SECURITY-01 hypothesis (4.8/5 confidence, settled)

The 4-layer security stack (Sandboxing, Auto Mode, Permissions, Hooks) is project-scoped -- it protects the local development environment, and not every layer is present in every environment a project runs in (see "Where each control is present" above). The attack surface for AI coding agents extends well beyond the project boundary into skill marketplaces, agent-to-agent communication, and social engineering vectors, and the sandboxing case is not hypothetical: CVE-2026-25253 (OpenClaw, CVSS 8.8) demonstrated one-click RCE via an unvalidated WebSocket gateway combined with authentication token theft -- without OS-level sandboxing, a compromised agent skill has direct access to the host system.

The skill-marketplace supply chain is under attack at scale: ~12% of audited ClawHub skills were actively malicious and ~17% carried malicious payloads in the platform's first weeks (McCarty/Koi via Semgrep, and Bitdefender via Unit 42, Feb 2026 — re-sourced 2026-08-29 from a *"15% (Jenova Research)"* attribution that does not exist; this doc already had the ClickFix half right), and 230 malicious plugins were published on ClawHub in a single week using the ClickFix social-engineering technique (Cisco/Kaspersky, February 2026), with vectors spanning agent self-destruction, identity spoofing, and semantic manipulation of agent behavior through crafted skill descriptions. Multi-agent architectures add a risk single-agent deployments don't have: infinite reply loops between agents have burned 60K+ tokens in 9 days without human intervention, and a compromised agent can propagate malicious instructions laterally through an orchestration chain.

A competing-runtime contrast (added 2026-08-19): in DeepSeek Harness v0.1, plugins run in-process with host authority and no runtime isolation (Tier B, Hedemark code-level review, corroborated by the official no-privileged-core architecture doc), install is pnpm passthrough (npm names, `github:` specs, tarballs) with no registry, signing, or review layer (Tier A, publish.md in [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)), and DeepSeek's Safe Use Policy assigns prompt-injection mitigation to the operator, conceding that "the Agent may execute commands embedded in content, even if those commands conflict with the assigned task" (Tier A, [deepseek.com/harness/en/privacy/](https://www.deepseek.com/harness/en/privacy/)). That combination is the contrast case for Claude Code's marketplace-plus-permission-prompt model, where a curated channel and a human approval step sit between an installed extension and host authority, so the marketplace controls in this doc read as a differentiator to preserve rather than a default every runtime shares.

### Host-side habits on monitored machines (added 2026-11-03)

Two habits from the maintainer's long-running project, neither backed by a public source this repo has found (Tier B, single practitioner, not independently corroborated):

- **Keep byte-dump utilities out of agent prompts.** Tools that dump raw bytes (`dd`, `xxd`, `od` and similar) can look like exfiltration or tampering to endpoint protection, which may flag the session. The project told agents to read part of a file with the Read tool's offset and limit, or with search, and put that instruction in the prompt text, since a prompt that never mentions the tools is less likely to produce them.
- **Stop only processes the agent started.** An agent cleaning up a headless browser render once stopped the browser by process name and closed the user's own browser with open work in it. The fix was to run headless renders under a scratch profile and have the agent stop only the process IDs it launched, never kill by name.

### Unbounded & Unattended Loops

Scheduling and looping primitives (`/loop`, cloud Routines, Desktop scheduled tasks) move the blast radius from "what one approved tool call can do" to "what an autonomous loop can do before anyone looks." Filip Verloy (Rubrik, 2026-06-07, Tier C — vendor-adjacent, flag bias) names the failure modes even if the source is promotional: agentic overreach (the agent broadens its own permissions to fix a local problem), infinite hallucination loops that hammer APIs, and prompt injection executed at machine speed — "if a security engine discovers a violation after an agent has recursively run 500 loops, the damage is already done."

The defensible response leans on the concrete, auditable controls the primitives already ship rather than on the framing:

| Risk | Control (Tier A — Claude Code docs) |
|---|---|
| Forgotten recurring loop runs for up to 30 days while its session stays open | `/loop` recurring tasks auto-expire 30 days after creation from v2.1.330; tasks created on earlier versions keep the old limit |
| Scheduler running at all | `CLAUDE_CODE_DISABLE_CRON=1` disables `/loop`, the cron tools, and scheduled tasks |
| Cloud Routine acts with no approval | Cloud Routines (now cloud scheduled tasks) start in **auto mode**, where a classifier rather than a person approves actions (this row said "no permission prompts" until 2026-11-04) — scope them deliberately and confirm with the operator; they may leave no on-disk footprint to audit |
| Desktop task touches uncommitted work | Runs against the working dir *including uncommitted changes* unless worktree isolation is on |
| Autonomous CI agent commits/PRs | Scope `GITHUB_TOKEN`/workflow permissions; require human review on agent-authored PRs |

See [Scheduled & Looping Primitives](scheduled-and-looping-primitives.md) for the full primitive surface and the audit signals that detect each.

### Foreign-Orchestrator Trust Boundary (added 2026-08-19)

Claude Code now also runs as the inner agent under a non-Anthropic outer loop: DeepSeek Harness v0.1 ships an opt-in `subagent-claude-code` provider that drives the host's `claude` install through the official Agent SDK's `query()`, one-shot and headless, with no `canUseTool` callback and AskUserQuestion disabled (Tier A, packages/subagent/subagent-claude-code/README.md in [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)). Because the provider omits `settingSources`, the SDK loads user, project, and local settings plus CLAUDE.md relative to cwd exactly as the CLI would (Tier A, [Agent SDK docs](https://code.claude.com/docs/en/agent-sdk/claude-code-features), verified 2026-08-19), so the project's own `settings.json` allowlist and CLAUDE.md are the only permission surface in that spawn path, which converts allowlist hygiene from an interactive-comfort concern into an exposure question, because an over-broad allowlist is remotely drivable capacity for any outer harness that shells into the project with nobody at the prompt. PreToolUse hooks and the `hard_deny` denylist do still load (project `.claude/` resolves from cwd only, with no parent-directory fallback), so the hard-deny backstop above and the credential-boundary hook below keep working in this topology. This is the same class of blind spot as the cloud-Routines row in the table above — an autonomous outer loop acting with nobody at the prompt — and the same deliberate scoping discipline applies before any foreign orchestrator is pointed at a repo.

### Agents in CI read attacker-controlled text (added 2026-11-29)

An agent that runs on a pull request or an issue reads text an outside contributor wrote.
OWASP's Secure Coding with AI Cheat Sheet, Section 11, treats this as a confused-deputy
problem: "PR content is attacker-controlled input", so "Scope CI agent credentials to the
minimum required permissions", "Implement approval gates before CI agents can push
commits, modify workflows, or access sensitive resources", and do not "Allow CI agents to
process PR content from external contributors without sandboxing" (Tier A, OWASP, read
2026-11-29). Section 13 adds the multi-agent case: "Treat output from one agent as
untrusted input when passed to another agent."

Three checks follow from that, and this repo's own workflow is the worked example for the
first.

- **Gate who can trigger a writing job.** A comment-triggered job that holds
  `contents: write` and an API key needs a gate on the commenter's association with the
  repository (`OWNER`, `MEMBER`, `COLLABORATOR`), stated in the job's `if:`. This repo's
  `claude-code.yml` carries that gate, and its comments record that a typo in the trigger
  string was for a time the only access control on the job.
- **Separate the agent from the write.** GitHub's Safe Outputs MCP Gateway Specification
  (1.36.0, Working Draft, 2026-11-28) states the design as requirements: "Agents MUST
  execute without GitHub write permissions", "Safe-output write credentials MUST remain
  confined to downstream safe-output processing jobs", and "Communication occurs through
  structured data artifacts, not shared credentials or memory" (Tier A for what the draft
  requires, read 2026-11-29).
- **Pin what the job runs.** Third-party actions pinned to a commit SHA, not a tag (OWASP
  Section 10), and a model named in a job that writes.

### Outward channels the stack does not name (added 2026-11-29)

The sandbox's network rules cover shell commands. Three other ways out of a session have
their own controls, each first-party (Tier A, Claude Code docs and changelog, read
2026-11-29):

- **Published artifacts.** From v2.1.323 an artifact update asks first, even under an
  allow rule, "when people outside your organization can see the artifact or Claude can't
  check who can". From v2.1.327, in organizations that require approval of each new
  artifact, a session with nobody to ask refuses a new artifact at once. v2.1.325 fixed
  cases where subagents changed an externally visible artifact without asking.
- **Messages between sessions.** A message from another session "never counts as your
  consent", cannot answer a pending permission prompt, and the receiving session is
  instructed not to change permission settings or `CLAUDE.md` because another session
  asked. `isolatePeerMachines: true` requires approval before a message leaves the
  machine, and a project file can turn that requirement on but not off.
- **Pre-approved fetch hosts.** WebFetch skips the prompt for a built-in set of
  documentation domains. One such host was usable as an out-of-band exfiltration channel
  until 2.1.163 (GHSA-fg94-h982-f3mm, CVE-2026-54316, moderate), which is a reason to keep
  the client current and to treat "pre-approved" as a convenience list, not a trust list.

### Governance and Credential Isolation at Scale

Two reference architectures address the fleet-scale version of this problem. Microsoft's Agent 365 model pairs a centralized, Entra-based agent registry (unique Agent IDs, one designated human sponsor per agent) with shadow-agent detection -- worth having, since 50% of employees already use non-company-issued AI tools, 53% hide that usage, and only 18.5% are aware of company AI policy (H-AI-SHADOW-01, 4.5/5 confidence); technical enforcement via sandboxing and hooks is more reliable than policy alone. Anthropic's Managed Agents take the credential-isolation route -- Lance Martin, Gabe Cemaj, Michael Cohen, ["Scaling Managed Agents"](https://www.anthropic.com/research/managed-agents) (2026-04-08, Tier A): a durable Session log outside the container, a stateless Harness "brain", and an isolated Sandbox for the "hands", with OAuth credentials in an external vault so a prompt-injected agent cannot exfiltrate them -- directly relevant to the unbounded-loop risks above. OWASP's AI Vulnerability Scoring System (February 2026) extends CVSS-style scoring for this non-determinism and multi-agent amplification.

---

## Anti-Patterns

### ❌ Disabling Sandboxing
**Problem**: Turning off sandboxing because it blocks a needed operation
**Symptom**: Reduced security posture, back to frequent permission prompts
**Solution**: Configure sandbox exceptions for specific paths rather than disabling entirely

### ❌ Over-Approving Permissions
**Problem**: `"allow": ["Bash(*)"]` to avoid all permission prompts
**Symptom**: Claude can execute any command without restriction
**Solution**: Approve specific command patterns, not wildcards for destructive tools

### ❌ Security Hooks Without Sandboxing
**Problem**: Relying only on application-level hooks for security
**Symptom**: Hooks can be bypassed by bugs or unexpected tool behavior
**Solution**: Use sandboxing for hard boundaries, hooks for soft quality gates

### ❌ Ignoring MCP Security
**Problem**: Installing MCP servers without security review
**Symptom**: ~43% of community MCP servers have command injection vulnerabilities
**Solution**: Apply OWASP MCP checklist, prefer official servers, audit before use

---

## Credential-boundary enforcement (absorbed from templates/, 2026-07-10)

The retired templates/ directory shipped a generic `rules/security-boundaries.md` checklist for repos handling credentials or customer data:

- Never commit `.env` files, API keys, tokens, passwords, or certificates.
- Never hardcode credentials — use environment variables instead.
- Never log request bodies, prompts, or tool output that may contain credentials.

A checklist is only a reminder unless something enforces it. A `PreToolUse` hook can scan staged content for credential patterns before a commit-touching tool call is allowed to run:

`.claude/settings.json`:
```json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Bash", "hooks": [{ "type": "command", "command": ".claude/hooks/scan-credentials.sh" }] }
    ]
  }
}
```

`.claude/hooks/scan-credentials.sh`:
```bash
#!/bin/bash
# `input=$(cat)`, not `read -r input`: read stops at the first newline, so a
# pretty-printed payload arrives as truncated JSON and the scan silently passes.
# This doc had the SCHEMA right and the read wrong; secure-code-generation.md had
# both wrong. Third instance of the same truncation bug in this repo.
input=$(cat)
cmd=$(echo "$input" | jq -r '.tool_input.command // ""')
[[ "$cmd" == *"git commit"* ]] || exit 0
git diff --cached | grep -EqI '(AKIA[0-9A-Z]{16}|-----BEGIN[A-Z ]*PRIVATE KEY-----|(api|secret)[_-]?key\s*=)' \
  && { echo "Blocked: staged diff matches a credential pattern." >&2; exit 2; }
exit 0
```

`/init` and the official hooks documentation ("Claude can write hooks for you") now generate project-specific versions of what the deleted tier templates did generically — this hook is one worked instance of that pattern, not a template to copy verbatim. Approval-gating / human-in-the-loop tooling is rated emerging rather than converged, so adopting gating infrastructure of this kind requires converged status or an explicit owner exception.

### Testing a hook that acts as a control (added 2026-11-29)

A test that only confirms the hook is registered passes on a hook that does nothing. The
checks below come from this repo's own fail-open history and one practitioner's hook test
suite (Tier B, single source, not independently corroborated), plus the first-party
behaviour cited on each line (Tier A, hooks docs and changelog, read 2026-11-29).

- [ ] **Effect, not presence.** Feed the hook a payload that must be refused and assert
      exit code 2, then a benign payload and assert exit 0. Exit 2 is the blocking code;
      any other non-zero exit is a non-blocking error and the call goes ahead, unless the
      hook sets `onFailure: "block"` or prints a JSON decision that blocks it.
- [ ] **Real payload shape.** Build the test payload from the documented fields
      (`tool_name`, `tool_input`, `hook_event_name`). A hook that reads field names that
      do not exist never matches and never fails.
- [ ] **Whole input.** Put the forbidden value on a line other than the first of a
      multi-line payload. A hook that reads one line of stdin passes it.
- [ ] **Failure posture.** Assert `"onFailure": "block"` on every hook that is a control
      (v2.1.295 or later). Without it a crash, a wrong path or a timeout lets the call
      through. Then break the script path on purpose and confirm the call is refused.
- [ ] **Every copy.** If the same hook is installed at user scope and project scope, test
      both files and assert they are identical. A suite that tests one copy says nothing
      about the other.
- [ ] **Pattern coverage.** List the credential formats the hook hard-blocks and compare
      the list with the providers the project uses.
- [ ] **Does it fire at all.** Run `/status`: from v2.1.327 it lists "hook matchers that
      never match" and ignored permission settings. From v2.1.326 a `PreToolUse` hook that
      exits 127 is reported as a check that may not have run.
- [ ] **Who can switch it off.** `disableAllHooks` follows settings precedence, so a local
      settings file can disable a project hook. Hooks set in managed settings are not
      affected by a local `disableAllHooks`.

---

## Related Patterns

- [Secure Code Generation](./secure-code-generation.md) - Securing the code Claude generates (output-level security)
- [Advanced Hooks](../archive/patterns-v1/advanced-hooks.md) - Hook patterns for security and quality gates
- [MCP Patterns](./mcp-patterns.md) - MCP security framework and OWASP compliance
- [Agent-Driven Development](./agent-driven-development.md) - PreToolUse security hooks and permission matrices from production repos (review-pipeline case study)
- [AI Tool Vetting](./ai-tool-vetting.md) - What to check before an agent may use a tool, and when to check again

---

## Sources

**Corporate agentic-practice canons (directional framing only, 2026-07-16)**: Vercel's "Agent responsibly" (vercel.com/blog/agent-responsibly) and Shopify's AI-first engineering playbook are cited here as directional framing only (Tier C, verified 2026-07-16) — they are not absorbers for this doc's OWASP mapping, cred-boundary pattern, or unattended-execution delta. The one community security-hub attempt in this space, `efij/awesome-claude-code-security`, was created and abandoned the same day (2026-03-12); the durable sources for this doc remain Anthropic, named vendors, and academic/standards work.

- [Beyond Permission Prompts: Making Claude Code More Secure](https://www.anthropic.com/research/claude-code-sandboxing) (October 2025, Tier A) — sandboxing impact measurement
- [Claude Code Auto Mode](https://www.anthropic.com/research/claude-code-auto-mode) (March 25, 2026, Tier A) — classifier cited in the `hard_deny` and attack-surface analysis above
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) (Tier A)
- [Claude Code Security Documentation](https://code.claude.com/docs/en/security) (Tier A)
- H-AGENT-SECURITY-01 — Agent-specific attack surface analysis (4.8/5 confidence, settled)
- H-AI-SHADOW-01 — Shadow AI usage in enterprises (4.5/5 confidence)
- [OWASP AI Vulnerability Scoring System (AIVSS)](https://owasp.org/) (February 2026)
- Anthropic Managed Agents — Environment scoping and credential management (April 2026)
- [What's new in Claude Opus 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-opus-5) (Tier A, fetched 2026-08-13) — Opus 5 released 2026-07-24 (`claude-opus-5`); 4.8 moved to Legacy; readier subagent delegation (with Claude Code v2.1.219 nested depth 3 by default) is the delta with security consequences here. Launch post (Tier A): Opus 5 remains behind Mythos 5 on cybersecurity tasks.
- Claude Opus 5 system card (Tier A, **contents read 2026-08-29** — full-text extraction, revision incl. the 2026-08-19 bug-bounty update): §5.2 prompt-injection figures (IPI 2.0% vs 5.5% @k=15; bug bounty 0.08% vs 0.11% with Fable 5 best at 0.04%; Shade coding 0.56% vs 7.03% thinking; browser 3.84% vs 11.15%, auto-mode 0/129; Fable 5 browser regression 14.75%), §3.3 cyber ladder (vulnerability identification near Mythos 5, exploit development substantially behind: OSS-Fuzz 79.4% of targets but 4 vs 13 complete exploits), CB-1/not-CB-2, ASL-3 held. Extraction record: [research/opus5-system-card-extraction-2026-08-29.md](../research/opus5-system-card-extraction-2026-08-29.md). Canonical URL: https://www.anthropic.com/claude-opus-5-system-card
- Boris Cherny (2026-07-25) via [Simon Willison](https://simonwillison.net/2026/Jul/25/boris-cherny/) — *"Opus 5 is our least prompt injectable model yet."* **Tier B relay of a vendor claim** attributed to the Opus 5 System Card's evals and red-teaming. The Opus 5 system card PDF exists (2026-07-24) but its contents were **not read** in the 2026-08-13 pass — no Opus 5 injection percentages are cited in this document, and extracting the card's §-level figures is a tracked open follow-up.
- Simon Willison, ["Introducing Claude Opus 5"](https://simonwillison.net/2026/Jul/24/introducing-claude-opus-5/) (2026-07-24, Tier B) — vulnerability-finding substantially improved but deliberately capped relative to Mythos 5.
- [What's new in Claude Sonnet 5](https://platform.claude.com/docs/en/about-claude/models/whats-new-sonnet-5) (Tier A, fetched 2026-08-13) — first Sonnet with real-time cybersecurity safeguards; refusals arrive as `stop_reason: "refusal"` on HTTP 200.
- [Opus 4.8 system card](https://www.anthropic.com/claude-opus-4-8-system-card) §5.2 (Tier A, released 2026-05-28; model now Legacy) — prompt-injection robustness regressed 4.7→4.8: Gray Swan ART tool-use (k=100, thinking) 6.0%→9.6%; Shade coding/text injection (single attempt, no safeguards, thinking) 2.34%→7.03%; computer-use (single attempt, no safeguards, thinking) 0.46%→7.14%, dropping to 5.11% with safeguards. The "0.07%→0.26%" figure circulating elsewhere is error-bar margins, not injection rates — not used here.
- templates/rules/security-boundaries.md, templates/settings.json, templates/hooks/{pre-commit-lint.sh, post-edit-test.sh} — retired 2026-07-10; credential-boundary rule set and hook pattern absorbed into this doc
- [DeepSeek Harness v0.1](https://github.com/deepseek-ai/deepseek-harness) (released 2026-08-13, MIT, developer preview; Tier A for its own docs/code, added 2026-08-19) — subagent-claude-code provider, filesystem-only fail-closed sandbox, pnpm-passthrough install path (publish.md); Safe Use Policy at [deepseek.com/harness/en/privacy/](https://www.deepseek.com/harness/en/privacy/) (Tier A); in-process plugin authority per Hedemark code-level review (Tier B). Full entry in SOURCES.md.
- [Agent SDK Claude Code features](https://code.claude.com/docs/en/agent-sdk/claude-code-features) (Tier A, verified 2026-08-19) — omitting `settingSources` loads user + project + local settings and CLAUDE.md relative to cwd; [Claude Code sandboxing](https://code.claude.com/docs/en/sandboxing) (Tier A) — two independent isolation layers, `network.allowedDomains`, credential masking
- Maintainer's own long-running, multi-session Claude Code project (direct observation, recorded 2026-11-03) — stop-and-report on a denied command, no byte-dump tools in prompts, stop only self-started process IDs. **Tier B, one practitioner, one project, not independently corroborated.**
- Claude Code changelog v2.1.295 and v2.1.323 to v2.1.332 ([code.claude.com/docs/en/changelog](https://code.claude.com/docs/en/changelog), Tier A, read 2026-11-29; release dates from the npm registry) and the docs pages [permissions](https://code.claude.com/docs/en/permissions) ("Precedence among rules, hooks, and mods"), [hooks](https://code.claude.com/docs/en/hooks), [code-mode](https://code.claude.com/docs/en/code-mode), [claude-projects](https://code.claude.com/docs/en/claude-projects) ("What threads pick up from your repositories") and [cross-session-messaging](https://code.claude.com/docs/en/cross-session-messaging) ("How a session treats an incoming message"), all Tier A, read 2026-11-29: the "Where each control is present" table, the outward-channels subsection and the hook test checklist.
- [Claude Code security advisories](https://github.com/anthropics/claude-code/security/advisories) (Tier A, vendor's own record; GHSA-fg94-h982-f3mm and GHSA-gfvf-j8jh-jxxw read through the GitHub advisory API 2026-11-29).
- OWASP, [Secure Coding with AI Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html), Sections 10, 11 and 13 (Tier A, standards body, read 2026-11-29).
- GitHub, [Safe Outputs MCP Gateway Specification](https://github.github.com/gh-aw/specs/safe-outputs-specification/) 1.36.0, Working Draft, 2026-11-28 (Tier A for what the draft requires, read 2026-11-29).
- Anthropic, [What's new in Claude Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2), "Refusals, fallback, and billing" (Tier A, read 2026-11-29). The Claude Fable 5.2 and Mythos 5.2 system card has not been read for this doc.
- Maintainer's public lab bench, `flying-coyote/sdw-lab-benchmarks`, `t9-pretooluse-hook-enforcement/RESULTS.md` (Tier B: pre-registered, one host, Claude Code 2.1.321, one run per cell; the managed tier was not measured).

*Last updated: 2026-11-29 (new sections: where each control is present by environment, agents in CI, outward channels, fallback to an older model on refusal, and a hook test checklist; not a full revalidation of the doc, so `revalidate-by` is unchanged). Prior: 2026-11-03 (new subsection: auto mode as the unconfigured default v2.1.284 and its v2.1.302 partial reversal, `onFailure: "block"` v2.1.295, the Rehberger auto-mode bypass via Willison, and deliberate blocks as stop conditions per the Opus 5.5 prompting guide, corroborated by a single-practitioner observation; new subsection on byte-dump tools and stopping only self-started processes). Prior: 2026-08-29 (Opus 5 system card read in full — the extraction task open since 2026-08-13: the "no numbers extracted" injection subsection replaced with the card's §5.2 figures (IPI, live bug bounty, Shade coding/computer-use, Cowork browser — the 4.8 regression reversed by roughly an order of magnitude on Shade coding; auto-mode 0/129 on browser; Fable 5 browser regression 14.75% recorded), Cherny's superlative resolved as card-supported-but-surface-dependent, cyber section split into identification-vs-exploitation per §3.3 with CB-1/ASL-3 status and the §3.4 source-code-vulnerability-discovery relaxation; defensive posture deliberately held. Extraction record: research/opus5-system-card-extraction-2026-08-29.md.) Prior: 2026-08-19 (DeepSeek Harness v0.1 deltas: foreign-orchestrator trust boundary, filesystem-only sandbox contrast, in-process plugin supply chain; second-runtime-present signal added). Prior: 2026-08-13 (Opus 5 currency pass — injection section restructured: umbrella heading + the 4.7→4.8 numeric comparison demoted to a subsection (4.8 now Legacy), new Opus 5 subsection carrying the vendor's "least prompt injectable model yet" position as a **Tier B relay** (Cherny 2026-07-25 via Willison; Opus 5 system-card contents unread this pass, so **no numbers**) with the card-figure extraction flagged as a blocking open follow-up; defensive posture explicitly held unchanged, with readier delegation + Claude Code v2.1.219 nested depth 3 as reasons not to relax it; Opus 5 remains behind Mythos 5 on cybersecurity tasks (Tier A) with Willison's deliberately-capped read (Tier B); Sonnet 5's real-time cyber safeguards add a `stop_reason: "refusal"` on HTTP 200 that unattended harnesses must check. Frontmatter gained `model-version-opus-5` / `model-version-sonnet-5`.) Prior: 2026-07-16 (added corporate agentic-practice canons note — Vercel/Shopify cited as directional framing only, not absorbers; awesome-claude-code-security noted as abandoned same-day). Prior: 2026-07-10 (Reduction Phase 4 collapse: cut sandbox/permission/auto-mode mechanism now owned by official docs; absorbed templates/ credential-boundary material). Prior: 2026-06-15 (unbounded/unattended-loop blast radius + controls; Scaling Managed Agents citation; loop/schedule audit signals). Prior: May 2026 (Opus 4.8 prompt-injection regression, §5.2).*
<!-- graphify-footer:start -->

## Related (from graph)

- [`analysis/mcp-patterns.md`](mcp-patterns.md) [EXTRACTED (1.00) ×2] — references
- [`analysis/domain-knowledge-architecture.md`](domain-knowledge-architecture.md) [EXTRACTED (1.00)] — references
- [`AUDIT-CONTEXT.md`](../AUDIT-CONTEXT.md) [EXTRACTED (1.00)] — references
- [`INDEX.md`](../INDEX.md) [EXTRACTED (1.00)] — references

<!-- graphify-footer:end -->
