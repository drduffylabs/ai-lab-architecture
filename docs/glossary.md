# Glossary

| Term | Plain meaning |
|---|---|
| **Agent** | A model that can plan and take actions through tools, not just answer. |
| **AGENTS.md** | A markdown file in a project that tells coding agents how to work there. Open standard stewarded by the Agentic AI Foundation. |
| **Agent Skills / SKILL.md** | A folder with a `SKILL.md` file that teaches an agent a repeatable procedure. Open standard at agentskills.io. |
| **Agentic AI Foundation (AAIF)** | Linux Foundation project formed Dec 2025 to steward MCP, AGENTS.md, goose, and (since Oct 2026) Agent Skills. |
| **Approval tier** | A rule for how much human approval an action needs, based on whether it can be undone. |
| **CIMD** | Client ID Metadata Document: the preferred way for an MCP client to identify itself to an authorization server. |
| **ChatGPT Dot** | OpenAI's always-on agent in ChatGPT, with its own cloud computer, connected apps, memory, and Custom Rules that allow, require approval for, or block actions. My front door, Hooli, is one. |
| **Default-deny** | Anything not explicitly allowed is blocked. |
| **DLP** | Data loss prevention: controls that stop sensitive data leaving where it should stay. |
| **Fail closed** | When unsure, stop and ask instead of guessing. |
| **Golden set** | A fixed set of test tasks with known good answers, re-run after every change. |
| **MCP** | Model Context Protocol: the open standard for connecting agents to tools and data. |
| **MCP gateway** | A single controlled entry point in front of many MCP servers that handles auth, routing, policy, and logging. |
| **MCP Registry** | The official metadata catalog for public MCP servers (preview). Enterprises run private registries that implement its API. |
| **On-behalf-of (token exchange)** | Swapping a user's token for a new, narrowly scoped token for one downstream service, carrying both user and agent identity. |
| **Progressive disclosure** | Loading only a skill's name and description until it's needed, then the full instructions, then extra files. |
| **Receipt** | The structured result an agent returns: what it used, what it did, evidence, and what still needs approval. |
| **Tenant binding** | Tying an action to one exact account or tenant by name, never by a similar label. |
| **Trust ramp** | Start an agent on approve-everything; promote action types to autonomous only when the approval log shows they're safe. |
| **Work order** | The structured request given to an agent: objective, scope, allowed context and connections, approval state. |
