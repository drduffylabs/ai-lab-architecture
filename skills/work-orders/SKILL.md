---
name: work-orders
description: Write and validate work orders for delegating tasks to another agent, and the completion receipts that come back. Use when handing work between agents, when a task arrives without clear scope, or when reporting results with evidence.
license: MIT
metadata:
  author: kevin-duffy
  version: "1.0"
---

# Work orders and receipts

## A valid work order has
- ID, domain, exact tenant or account binding
- Objective and expected output
- Allowed and prohibited context
- Allowed connections
- Approval tier, approval state, any human-only condition
- Where results are stored

Template: [assets/work-order.md](assets/work-order.md). Missing or conflicting fields → return a **blocked receipt**; do not infer.

## A receipt reports
- Work order ID and domain
- Connections and sources actually used
- Facts vs. assumptions
- Recommendation and deliverables
- Evidence (links, test output, confirmations)
- Risks and approvals still required
- Next action

Template: [assets/receipt.md](assets/receipt.md). Never include secret values or raw private-message bodies.

## Lessons
- (add dated lines here)
