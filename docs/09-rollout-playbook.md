# 09 · Rollout playbook: from lab to production in 90 days

How I'd take the patterns in this repo into an enterprise. The order matters: **controls before scale.**

## Days 0–30 · Foundations and one use case

- Pick one workflow with a clear owner, measurable outcome, and Tier A/B actions only.
- Stand up identity first: SSO for users, managed identities for agents.
- Put one MCP gateway in front of the tools that workflow needs; allow-list only those tools.
- Write the skills and AGENTS.md for the workflow; put them in version control.
- Define the golden test set and "what good looks like" before anyone uses it.
- Turn on tracing from day one.

**Exit criteria:** works end to end for the pilot group; every action traceable to a user, an agent, and an approval.

## Days 31–60 · Pilot and harden

- 25–100 users. Weekly review of traces, overrides, and blocked receipts.
- Add policy enforcement at the gateway for anything Tier B.
- Run the trust ramp ([07](07-guardrails-and-approvals.md)): approve every side effect at first, then promote only the action types the data says are safe.
- Add DLP and content safety at the boundary.
- Security review against the OWASP Agentic Top 10; fix findings before expanding.
- Publish the private registry: which MCP servers and skills are approved, who owns each.

**Exit criteria:** quality stable on the golden set; no open high-severity findings; approval and override rates understood.

## Days 61–90 · Scale with a factory, not one-offs

- Turn the pilot into a repeatable intake: request → risk tier → build from approved skills and connectors → test → change approval → release.
- Add evaluations to the release pipeline as a gate.
- Report adoption, value, cost, and risk monthly to an AI governance group aligned to NIST AI RMF (Govern, Map, Measure, Manage).
- Retire anything without an owner.

## Roles

| Role | Owns |
|---|---|
| Platform owner | Agent platform, gateway, registry, model catalog |
| Use-case owner | Outcome, skills, golden set, adoption |
| Security and identity | Policies, tokens, DLP, reviews |
| Risk and compliance | Tiering, evidence, regulatory mapping |
| Change management | Release approval and rollback |

## Common failure modes

| Failure | Prevention |
|---|---|
| Pilot purgatory | Exit criteria and an owner per use case, set on day one |
| Approval fatigue | Tier by reversibility; don't gate Tier A |
| Shadow MCP servers | Registry-only installs, enforced at the gateway |
| "It worked in the demo" | Golden set and evals before expansion |
| Oversharing through retrieval | Permission-aware retrieval and sensitivity labels before broad rollout |
