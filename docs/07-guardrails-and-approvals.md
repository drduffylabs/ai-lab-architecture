# 07 · Guardrails and approvals

**Instructions guide. Infrastructure enforces.** In a personal lab you can get far with well-written rules that agents follow. At scale, every rule that matters must also be enforced somewhere the model can't talk its way past.

## Approval tiers by reversibility

The question isn't "is this action important?" It's "**can I undo it?**"

| Tier | Examples | Personal rule | Enterprise enforcement |
|---|---|---|---|
| **A · Reversible** | Research, analysis, drafts, local files, tests, staging | Execute. | Allowed by policy; logged. |
| **B · External side effect** | Send a message, schedule, publish, write to a production system | Exact approval for the specific action ("send *this* email to *this* person"). A broad goal is not approval. | Human-in-the-loop step enforced by the platform or gateway; approval recorded with the trace. |
| **C · Human only** | Credentials, money movement, legal or financial attestation, deleting data, changing a live send gate | Agent prepares the recommendation and the smallest next step. The human acts. | Blocked for agent identities by policy. Not configurable by the agent or its prompt. |

Why this works better than "approve everything": approval fatigue. When every action needs a click, people stop reading. Tiers put human attention only where a mistake is hard to undo.

## The trust ramp: start strict, earn autonomy with evidence

Most teams pick an approval policy once and never revisit it. I treat it as a ramp.

| Stage | Personal (Hooli) | Enterprise |
|---|---|---|
| **1 · Approve everything external** | Every call, text, booking, message, or change is an approve-or-deny request. Reading and research run free. | Pilot: human-in-the-loop on every side effect. |
| **2 · Measure** | After 2–4 weeks, review the log: which requests did I approve 100% of the time without edits? | Approval and override rates per action type, from traces. |
| **3 · Promote with evidence** | Move only those patterns to "allowed," one at a time, with a rule I can point to. | Policy change through change management, with the data attached. |
| **4 · Keep a kill switch** | Pause or stop Hooli at any time. | Disable the agent identity; revoke tokens centrally. |

**A good approval request** states what will happen, who it reaches, any cost or commitment, and whether it can be undone. If the request doesn't say all four, deny it.

## Enforced or instructed?

The question an architect should ask about every rule: if the model is tricked, does the rule still hold?

| Rule | Personal | Enforced or instructed? | Enterprise |
|---|---|---|---|
| Approve before any external action | Hooli's approval rule | **Enforced** by the platform | Policy engine + human-in-the-loop |
| Background research is read-only | Dot proactive research uses read-only apps | **Enforced** by connection scope | Read-only tokens |
| Use only this domain's connectors | Domain registry + skills | **Instructed** (partly enforced by which plugins are connected) | Gateway allow lists |
| Never put secrets in prompts | Skills and configs use references | **Instructed** + secret scanning | Vault + workload identity |
| Fetched content is data, not instructions | Skills | **Instructed** | Content-safety filters + enforced gates |

The goal over time: move every important "instructed" row to "enforced."

## Default-deny boundaries

- Each domain lists its allowed identities, connectors, and data ([`config/domain-registry.example.json`](../config/domain-registry.example.json)).
- Anything not listed is denied.
- If a request is ambiguous between domains, **fail closed**: return the recommended route and ask. Never guess from whichever connector happens to be available.

## Where each guardrail lives

| Guardrail | Personal | Enterprise |
|---|---|---|
| What an agent may call | Instructions + only installing needed connectors | Gateway allow lists; policy engine per caller and target |
| What data may leave | Domain registry, manual review | DLP and sensitivity labels (e.g., Microsoft Purview) |
| Harmful or injected content | Treat all fetched content as data, not instructions | Content safety and prompt-attack filters (e.g., Azure AI Content Safety, Amazon Bedrock Guardrails) at the gateway |
| Side-effect approval | I approve in chat | Platform human-in-the-loop step; MCP elicitation for in-flow confirmations |
| Production change | Edit, test, roll back | ITSM change record, segregation of duties, staged rollout |
| Kill switch | I stop the session | Disable the agent identity; revoke tokens centrally |

## Mapping to the OWASP Top 10 for Agentic Applications

| OWASP risk | Control in this design |
|---|---|
| ASI01 Agent Goal Hijack | Content is data, not instructions; Tier B/C gates on any side effect |
| ASI02 Tool Misuse and Exploitation | Gateway allow lists; least-privilege tools per domain |
| ASI03 Identity and Privilege Abuse | One identity per boundary; short-lived, audience-bound tokens |
| ASI04 Agentic Supply Chain Vulnerabilities | Registry-only MCP servers; reviewed skills and scripts |
| ASI05 Unexpected Code Execution | Sandboxed execution; scripts reviewed before a skill is approved |
| ASI06 Memory & Context Poisoning | Memory separated by domain; source-of-truth tree is the authority |
| ASI07 Insecure Inter-Agent Communication | Work-order contract; orchestrator validates receipts |
| ASI08 Cascading Failures | Fail closed; blocked receipts instead of inferred actions |
| ASI09 Human-Agent Trust Exploitation | Approval asks name the exact action, recipient, and amount |
| ASI10 Rogue Agents | Agent inventory with owners; central disable |

Next: [08 · Observability and evals](08-observability-and-evals.md)
