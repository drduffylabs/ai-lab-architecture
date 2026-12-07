# 01 · The eight rules I build by

These are the rules behind both halves of this repo. They hold at one user and at fifty thousand. What changes with scale is **who enforces them** (me vs. a platform) and **how you prove they held** (a receipt vs. an audit trail).

| # | Rule | Personal version | Enterprise version |
|---|---|---|---|
| 1 | **Context is the product.** | One markdown source-of-truth tree. Skills, instructions, and decisions live in files, not in chat history. | Versioned skills library and governed knowledge sources with owners, permissions, and retention. |
| 2 | **Orchestrate; don't build a monolith.** | A front-door assistant routes work to specialists with defined roles. | An agent platform with registered agents, routing, and handoff contracts. |
| 3 | **Default-deny, bind to an exact identity.** | Every domain (career, each business, school) has its own account and connectors; nothing crosses without a reason. | Least privilege through SSO groups, scoped OAuth tokens, per-tenant gateways, and data-boundary policy. |
| 4 | **Tier approvals by reversibility.** | Tier A runs, Tier B asks, Tier C is human-only. | Policy engine decides; human-in-the-loop for side effects; change management for production. |
| 5 | **Secrets by reference, never by value.** | No key or token ever appears in a prompt, file, or chat. Configs point to an environment variable or keychain entry. | Vault plus workload identity; agents get short-lived, audience-bound tokens, never raw secrets. |
| 6 | **Work order in, receipt out.** | Each delegated task has an objective, scope, allowed connections, and approval state. Each result comes back with evidence. | Traces, evaluations, and audit logs tie every agent action to a request, an identity, and an approval. |
| 7 | **Climb the automation ladder in order.** | API or MCP first, then the app's native builder, then browser automation, then a human. Drop a rung only when the higher one is proven impossible. | Same ladder, plus vendor support and an architecture review before anything screen-scrapes production. |
| 8 | **Prove small, then harden.** | Build it for myself, run it for weeks, write down what broke. | Pilot with a bounded group, measure, then scale with the controls in place first. |

## Why these matter more than the tool picks

Products change every quarter. These rules don't. If you can explain *which rule* a product implements, you can evaluate any new product in minutes, and you can move between Microsoft, AWS, Google, OpenAI, and Anthropic stacks without relearning the architecture.

Next: [02 · Personal architecture](02-personal-architecture.md)
