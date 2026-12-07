# Personal AI Architecture → Enterprise AI Architecture

**A teaching repo: the setup I run for myself, layer by layer, next to what the same layer looks like in a regulated enterprise.**

Most people treat their personal AI setup as a pile of chat windows. I treat mine as a small enterprise: it has an orchestrator, a context layer, tool connectors, identity boundaries, approval tiers, and an evidence trail. That turns out to be the best way to learn enterprise AI architecture, because **the layers are the same. Only the controls change with scale.**

This repo walks through each layer twice:

1. **Personal (what I run today):** the pattern, the reason, and a sanitized example.
2. **Enterprise (what you'd use at scale):** the products and standards that do the same job for thousands of users, and what changes.

> Everything here was built and run on personal accounts. No employer or client data, names, or configuration appear in this repo. Examples use placeholders.

---

## The thesis in one picture

```mermaid
flowchart LR
  subgraph P[Personal lab]
    P1[Front-door orchestrator] --> P2[Specialist agents]
    P2 --> P3[Markdown context: skills, AGENTS.md, memory]
    P2 --> P4[MCP connectors, one per tenant]
    P4 --> P5[Approval tiers A / B / C]
    P5 --> P6[Work order in, receipt out]
  end
  subgraph E[Enterprise]
    E1[Agent platform + model gateway] --> E2[Governed agents]
    E2 --> E3[Skills + governed knowledge + retention]
    E2 --> E4[MCP gateway + private registry]
    E4 --> E5[Policy engine + human-in-the-loop + change mgmt]
    E5 --> E6[OpenTelemetry traces, evals, SIEM audit]
  end
  P1 -. same job .-> E1
  P3 -. same job .-> E3
  P4 -. same job .-> E4
  P5 -. same job .-> E5
  P6 -. same job .-> E6
```

## The six layers (how I explain it)

You need a **model** and a **harness** to execute, **context** so it knows how you work, and **scoped connections** so it can act. What most people skip are the last two: **controls** that are enforced, not requested, and **feedback** that tells you whether it's still working. That's the difference between a demo and production.

| # | Layer | Analogy (a new loan officer) | Personal (today) | Enterprise (at scale) | Read |
|---|---|---|---|---|---|
| 1 | **Model** | The talent | Best model per job; no lock-in | Model gateway with an approved catalog, quotas, cost tracking | [03](docs/03-enterprise-architecture.md) |
| 2 | **Harness** | The desk and workflow | **Hooli**, my always-on ChatGPT Dot, as the front door; specialists behind it | Agent platform with registered agents, identities, routing | [02](docs/02-personal-architecture.md) |
| 3 | **Context** | The onboarding binder | Skills, AGENTS.md, memory, one source-of-truth tree | Versioned skills library, governed knowledge, retention rules | [05](docs/05-context-engineering.md) |
| 4 | **Connections, scoped** | System access by role | Plugins and MCP servers, one per tenant; read-only where possible | MCP gateway, private registry, delegated short-lived tokens | [06](docs/06-connectors-and-mcp.md) |
| 5 | **Controls** | Approval authority limits | Approve-or-deny on every external action; trust ramp | Policy engine, human-in-the-loop, DLP, change management | [07](docs/07-guardrails-and-approvals.md) |
| 6 | **Feedback** | QC audits | Logs and receipts I review; golden test sets | Traces, evaluations, audit logs, AI risk reporting | [08](docs/08-observability-and-evals.md) |

**Do you need to build agents?** Usually not. A strong harness plus skills plus scoped connections handles most work. See [10 · When to build an agent](docs/10-when-to-build-an-agent.md). When the agent serves customers, controls change: see [11 · Customer-facing agents](docs/11-customer-facing-agents.md).

The full side-by-side, including **where they don't align**, is in [docs/04-side-by-side.md](docs/04-side-by-side.md).

## How to read this repo

| If you are… | Start here |
|---|---|
| New to agent architecture | [01 Principles](docs/01-principles.md) → [02 Personal](docs/02-personal-architecture.md) |
| An architect or platform owner | [04 Side by side](docs/04-side-by-side.md) → [06 MCP](docs/06-connectors-and-mcp.md) → [07 Guardrails](docs/07-guardrails-and-approvals.md) |
| A leader deciding how to roll this out | [09 Rollout playbook](docs/09-rollout-playbook.md) → [10 When to build an agent](docs/10-when-to-build-an-agent.md) |
| Looking for working examples | [skills/](skills/) · [config/](config/) · [scripts/](scripts/) |

## Repo map

```
README.md                  ← you are here
AGENTS.md                  ← instructions for any coding agent working in this repo
docs/
  01-principles.md         ← the eight rules I build by
  02-personal-architecture.md
  03-enterprise-architecture.md
  04-side-by-side.md       ← the core teaching table, alignments and gaps
  05-context-engineering.md
  06-connectors-and-mcp.md
  07-guardrails-and-approvals.md
  08-observability-and-evals.md
  09-rollout-playbook.md   ← 30/60/90 path from lab to production
  10-when-to-build-an-agent.md ← the promotion ladder: ask → skill → script → schedule → agent
  11-customer-facing-agents.md ← website and voice agents that sell; approval moves to design time
  glossary.md
  sources.md               ← every standard cited, with links
skills/                    ← Agent Skills (SKILL.md) examples that follow the open spec
config/                    ← placeholder configs: MCP servers, domain registry, work order, receipt
scripts/                   ← validators: skill spec check, secret and name scan
diagrams/                  ← Mermaid sources
```

## What's verified

Standards move fast. Every claim about ChatGPT Dots, MCP, Agent Skills, AGENTS.md, gateways, and security frameworks is checked against the primary source listed in [docs/sources.md](docs/sources.md), current as of **December 2026**. Where a product feature is in preview, it's labeled.

## License

Code and configs: MIT. See [LICENSE](LICENSE).
