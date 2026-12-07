# 10 · When to build an agent (and when not to)

**Short answer: less often than people think.** When a harness like ChatGPT or Claude picks a skill, reads its steps, and uses a connector, that *is* an agent. The harness runs the loop; the skill is the procedure. A "dedicated agent" is the same parts packaged to run on their own.

So the real question is: **when should a skill be promoted?**

## The promotion ladder

```mermaid
flowchart LR
  A[1 · Ask the harness] --> B[2 · Write a skill]
  B --> C[3 · Add a script to the skill]
  C --> D[4 · Schedule it or hand it to an always-on harness]
  D --> E[5 · Dedicated agent]
```

| Rung | Move up when… |
|---|---|
| 1 · Ask the harness | One-off task. |
| 2 · Write a skill | You've done it more than twice. The markdown holds the steps. |
| 3 · Add a script | Parts are identical every time. Code is cheaper and more reliable than a model rereading instructions. |
| 4 · Schedule / always-on | It should happen without you asking. An always-on harness like a ChatGPT Dot covers much of this rung. |
| 5 · Dedicated agent | One of the tests below is true. |

## Build a dedicated agent only when

| Test | Why a harness isn't enough |
|---|---|
| **It needs its own narrow identity** | Your main harness has everything connected. An unattended job should hold only the permissions it needs. |
| **It serves other people** | A customer-facing voice or chat agent *is* the product. |
| **Limits must be enforced in code** | Hard limits belong in permissions and code, not in markdown. |
| **Volume and cost matter** | A thousand runs a day want a small model plus code, not a frontier model rereading a skill each time. "Do it the cheapest way" in a skill is a wish; the harness still runs its default model. |
| **It must be tested** | A fixed agent can be scored against a golden set; a free-form conversation is hard to evaluate. |

## Where "the harness picks the right skill" breaks

With dozens of skills whose descriptions overlap, the model starts picking the wrong one. That's a description-writing problem, not an agent problem. Fix it by writing descriptions like search queries and testing them: for a set of sample requests, does the right skill fire?

## Enterprise version

Same answer. A general assistant (ChatGPT Enterprise, Microsoft 365 Copilot, Claude) with governed skills and connectors covers most work. Build dedicated agents for unattended, customer-facing, or high-volume processes. Teams that build an agent for everything end up with hundreds of unowned, untested agents.

## My example

| | |
|---|---|
| **Harness** | Hooli (ChatGPT Dot), always on, approve-or-deny on every external action |
| **Stays as skills** | Briefs, drafting, research, scheduling |
| **Already promoted** | Website sales agents and voice agents for my companies and for small businesses; they serve customers. See [11](11-customer-facing-agents.md). |
| **Candidate for promotion** | Job-pipeline screening: scheduled, read-only, scored against a golden set built from past applied vs. passed decisions |
