# 08 · Observability and evaluations

This is the layer where the personal lab is **weakest**, and I'd rather say so than pretend. It's also where most enterprise pilots stall on the way to production.

## Personal: receipts

Every delegated task returns a [receipt](../config/receipt.template.md): sources actually used, facts vs. assumptions, deliverables, evidence, risks, approvals still required. I read every one. That's a real control at one person's volume. It doesn't scale.

## Enterprise: three separate things people blur together

| Capability | Question it answers | Typical building blocks |
|---|---|---|
| **Tracing** | What happened, step by step, for this request? | OpenTelemetry spans across agent → model → gateway → tool. MCP 2026-07-28 documents W3C Trace Context in `_meta`, so a trace can follow a request into the MCP server. |
| **Audit** | Who (user and agent) did what, with which approval, and when? | Immutable logs to a SIEM; platform audit (e.g., Purview audit, CloudTrail) |
| **Evaluation** | Is the output any good, and is it getting worse? | Offline test sets before release; online sampling and scoring after; red-team runs; regression gates in the release pipeline |

## What to measure

| Metric | Why |
|---|---|
| Task success rate on a fixed test set | Catches regressions when a model, prompt, or skill changes |
| Tool-call error rate per server | Finds broken or drifting connectors |
| Human approval rate and override rate | High overrides mean the agent is guessing; near-100% approval may mean rubber-stamping |
| Escalations and blocked receipts | Shows where scope or permissions are wrong |
| Cost and latency per task | Keeps the business case honest |
| Adoption: weekly active users, repeat use | The only proof anyone values it |

## How I'd close the gap in the lab

1. Keep a small golden set of real (sanitized) tasks per skill with the expected result.
2. Re-run it whenever a skill or model changes; diff the outputs.
3. Emit a structured receipt (JSON) so receipts become queryable.

Next: [09 · Rollout playbook](09-rollout-playbook.md)
