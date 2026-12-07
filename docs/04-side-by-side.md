# 04 · Side by side: where they align and where they don't

The core teaching table. Read across a row: the pattern I use, the enterprise equivalent, what's genuinely the same, what's different, and why.

| Layer | Personal (today) | Enterprise (at scale) | Same | Different | Why it differs |
|---|---|---|---|---|---|
| **Front door** | One assistant classifies and routes | Agent platform with registered agents and routing rules | Single entry point; routing by domain and policy | Routing is configured and versioned, not just instructed | Hundreds of agents need discoverability and ownership |
| **Specialists** | Different vendors for execution vs. judgment | Approved agents per business capability | Narrow roles, clear handoff contracts | Each agent has an owner, an identity, and a lifecycle | Audit needs to know who built it and who answers for it |
| **Models** | Best model per job, swapped freely | Model gateway with approved catalog | Model-agnostic by design | Approval, data residency, and cost controls per model | Contracts, privacy terms, and budgets |
| **Instructions** | AGENTS.md and project instructions | AGENTS.md in repos; platform-level system policies | Plain markdown, close to the work | Central policies layered above local instructions | Local files can't override corporate policy |
| **Skills** | `SKILL.md` folders, progressive disclosure | Versioned, reviewed skills library | Same open spec, same format | Review, signing, and distribution through a catalog | A skill can run scripts; that's supply-chain risk (OWASP ASI04) |
| **Knowledge** | Project docs and a source-of-truth tree | Governed retrieval over systems of record | Context lives in sources, not chat history | Retrieval must honor each document's permissions and labels | Oversharing through retrieval is a common risk in enterprise assistant rollouts |
| **Memory** | Per-project memory, separated by domain | Memory with retention, deletion, and legal hold | Separation by domain | Retention schedules and eDiscovery | Regulated records rules apply to agent memory too |
| **Tools** | MCP servers, one per tenant | MCP gateway plus private registry | MCP as the integration standard | Central auth, rate limits, allow-listed servers, discovery | You can't let 10,000 people install arbitrary servers |
| **Identity** | Separate accounts per domain | SSO, SCIM, agent identities, delegated tokens | Least privilege; one identity per boundary | Short-lived, audience-bound tokens per hop | Long-lived personal tokens don't survive an audit |
| **Secrets** | `${ENV}` / keychain references | Vault plus workload identity | Never by value | Rotation, leasing, no human ever sees the value | Scale and turnover |
| **Approvals** | Tiers A/B/C by reversibility | Policy engine plus human-in-the-loop plus change management | Reversibility decides the gate | Gates are enforced in infrastructure and logged | "The model promised" is not a control |
| **Data boundaries** | Default-deny domain registry | DLP, sensitivity labels, network and tenant isolation | Default-deny; fail closed when ambiguous | Automated classification and blocking | Humans can't classify every document |
| **Evidence** | Work order in, receipt out | OpenTelemetry traces, audit logs, SIEM | Every action tied to a request and an approval | Machine-searchable, retained, alertable | Incident response and regulators |
| **Quality** | I review every output | Offline and online evaluations, red-teaming | Define "good" before you scale | Automated scoring and regression gates | Volume |
| **Change** | I edit a file and test it | CAB or ITSM change, staged rollout | Small, reversible changes | Formal approval, segregation of duties | SOX and similar controls |

## Where the personal pattern is actually *ahead*

- **Approval tiers by reversibility** are clearer than many enterprise "all agent actions need approval" policies, which train people to click Approve without reading.
- **Work-order contracts** (allowed context, prohibited context, exact binding) are a cleaner handoff spec than most multi-agent frameworks ship with.
- **Fail closed on ambiguity** ("return a recommended route, don't guess") is the right default for agents and is often missing from pilots.

## Where it would fail at scale

- Instructions as policy: vulnerable to prompt injection (OWASP ASI01, Agent Goal Hijack).
- No evals: quality drift goes unnoticed.
- Manual receipts: no correlation across systems during an incident.

Next: [05 · Context engineering](05-context-engineering.md)
