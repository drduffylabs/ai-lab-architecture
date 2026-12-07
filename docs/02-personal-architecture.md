# 02 · Personal architecture (what I run today)

A one-person system that behaves like a small enterprise. Five zones.

```mermaid
flowchart TB
  subgraph O[Orchestration]
    FD[Hooli: always-on front door, ChatGPT Dot] --> EX[Execution specialist]
    FD --> JD[Judgment specialist]
  end
  subgraph C[Context layer]
    TREE[Source-of-truth folder tree]
    SK[Skills as markdown]
    MEM[Memory and project docs]
  end
  subgraph G[Guardrails]
    AT[Approval tiers A/B/C]
    DD[Default-deny domain registry]
    TB[Tenant binding]
    SR[Secrets by reference]
  end
  subgraph T[Connectors and MCP]
    MAIL[Mail and calendar]
    DOCS[Docs and files]
    CRM[CRM MCP servers, one per tenant]
    BR[Browser and desktop]
  end
  subgraph R[Outcomes]
    BRIEF[Briefs and reminders]
    PAGES[Shareable pages]
    AUTO[CRM automations]
  end
  O --> C
  O --> G --> T --> R
```

## 1. Harness: Hooli, an always-on front door

My front door is **Hooli**, a ChatGPT Dot: an always-on agent with its own cloud computer and browser, connected apps through plugins, and its own phone number so it can call and text to handle things like reservations. I run all of my ChatGPT work through it.

| Role | Job | Why separate |
|---|---|---|
| **Front door (Hooli)** | Always on. Classifies requests by domain, applies policy, does read-only research in the background, packages only the context a domain may see, and asks me to approve or deny before any action. | One place makes routing and policy decisions. Specialists never promote themselves to orchestrator. |
| **Execution specialist** | Builds and operates: files, connectors, automations, multi-step tool work. | Strong at long tool-using tasks. |
| **Judgment specialist** | Strategy, writing that needs a point of view, research synthesis. | A second opinion that isn't grading its own work. |

The specialists are different vendors' assistants. The architecture doesn't depend on which one; swapping one is a config change, not a redesign. That's **model-agnostic routing**, the same property an enterprise model gateway gives you.

### The phone number is an identity decision

Giving Hooli a phone number means it acts in the outside world under its own identity. That's the personal version of an enterprise agent getting a **managed identity and its own outbound channel**. It comes with rules:

- Hooli says who it is: "I'm Kevin's assistant."
- Asking about availability, hours, or prices is research. Booking, changing, or texting anyone personal needs my approval.
- It never gives out payment details or agrees to deposits or fees.
- Recording or transcribing calls requires every party's consent where the law requires it (Illinois is an all-party consent state).

## 2. Context layer: markdown is the operating system

- **Source-of-truth tree.** One folder hierarchy holds the machine-readable registry (domains, identities, connectors) and the human-readable map. If it isn't in the tree, it isn't true.
- **Skills.** Repeatable procedures written as `SKILL.md` files that follow the open [Agent Skills spec](https://agentskills.io/specification). Examples in [`/skills`](../skills/). Agents load only the name and description until a task needs the full instructions (progressive disclosure), so I can keep dozens on hand cheaply.
- **Memory and project docs.** Durable facts and decisions, separated by project so one domain's context never leaks into another.

## 3. Guardrails

- **Approve or deny, every time.** Today, any action Hooli takes in the outside world comes to me as an approve-or-deny request. Reading and research run freely. See the trust ramp in [07](07-guardrails-and-approvals.md).
- **Approval tiers.** A = reversible (research, drafts, local files): just do it. B = external side effects (send, schedule, publish, write to production): exact approval. C = human-only (credentials, money movement, legal or financial attestation, destructive actions): the agent prepares, I act. See [07](07-guardrails-and-approvals.md).
- **Default-deny domain registry.** Each domain lists its allowed identities, connectors, and data. Ambiguous requests fail closed and return a recommended route instead of guessing.
- **Tenant binding.** Every CRM sub-account has its own named MCP server. An action names the exact binding; a similar-looking label is never authority.
- **Secrets by reference.** Configs hold `${ENV_VAR}` or keychain references, never values. See [`config/mcp-servers.example.json`](../config/mcp-servers.example.json).

## 4. Connectors

MCP servers for the CRM tenants, connectors for mail, calendar, and documents, and browser or desktop control as the lower rungs of the automation ladder.

## 5. Evidence: work orders and receipts

Every delegated task starts as a [work order](../config/work-order.template.md) (ID, domain, exact binding, objective, allowed and prohibited context, approval tier and state) and ends as a [receipt](../config/receipt.template.md) (sources actually used, facts vs. assumptions, deliverables, evidence, approvals still needed). Missing fields produce a blocked receipt, not a guess.

## Honest limits of the personal version

| Gap | Why it's acceptable for one person | Why it isn't at scale |
|---|---|---|
| No automated evals | I review every output myself. | Nobody can review 10,000 runs a day. |
| Logs are receipts, not traces | One operator, low volume. | Incident response and audit need correlated traces. |
| Some policy is written instructions, not platform rules | Hooli's approve-or-deny rule is platform-enforced; other rules live in skills. | Instructions can be ignored or injected; enforcement must sit outside the model. |
| Secrets in my OS keychain | One device, one user. | Needs a vault, rotation, and workload identity. |

These gaps are exactly the enterprise layers in [03](03-enterprise-architecture.md).
