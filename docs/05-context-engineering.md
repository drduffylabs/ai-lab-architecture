# 05 · Context engineering: markdown is the operating system

Models are interchangeable. Context is not. The fastest way to improve an agent is almost never a new model; it's better instructions, better procedures, and better source material, loaded at the right moment.

## Three kinds of context, three standards

| Kind | What it answers | Standard | Loaded when |
|---|---|---|---|
| **Instructions** | "How do we work in *this* project?" | [AGENTS.md](https://agents.md) (contributed by OpenAI to the Agentic AI Foundation, Dec 2025) | Whenever an agent works in that directory |
| **Procedures** | "How do I do *this kind of task* well?" | [Agent Skills](https://agentskills.io/specification) (`SKILL.md`; contributed by Anthropic to the Agentic AI Foundation, Oct 2026) | Name and description at startup; full body only when the task matches |
| **Knowledge** | "What's true about the business?" | Retrieval over governed sources; MCP resources | On demand, filtered by the caller's permissions |

## Agent Skills in one minute

A skill is a folder with a `SKILL.md` file. Per the spec:

```
skill-name/
├── SKILL.md       # required: YAML frontmatter + markdown instructions
├── scripts/       # optional: executable code
├── references/    # optional: docs loaded on demand
└── assets/        # optional: templates, data
```

| Frontmatter field | Required | Rule |
|---|---|---|
| `name` | Yes | 1–64 chars, lowercase letters, digits, hyphens; no leading, trailing, or double hyphen; **must match the folder name** |
| `description` | Yes | 1–1024 chars; say what it does **and when to use it** |
| `license` | No | License name or bundled file |
| `compatibility` | No | Up to 500 chars of environment requirements |
| `metadata` | No | String-to-string map |
| `allowed-tools` | No | Space-separated pre-approved tools (experimental) |

**Progressive disclosure** is the design idea that matters: about 100 tokens of metadata per skill at startup, the full body (spec recommends under 5,000 tokens, under 500 lines) on activation, and referenced files only when needed. That's why you can keep a large library without flooding the context window.

Run `python3 scripts/validate_skills.py` to check the examples in [`/skills`](../skills/) against these rules.

## Personal vs. enterprise

| Concern | Personal | Enterprise |
|---|---|---|
| Where skills live | A folder I sync to each assistant | A reviewed, versioned catalog distributed to approved agents |
| Who can change one | Me | Owner plus reviewer; changes go through pull requests |
| Scripts inside skills | I read them before use | Signed, scanned, and allow-listed (supply-chain risk, OWASP ASI04) |
| Description quality | Tuned by trial and error | Tested: does the right skill trigger for a set of sample requests? |
| Knowledge | Project docs I curate | Retrieval that enforces source permissions and sensitivity labels |
| Memory | Separated per project | Retention, deletion, and legal hold apply |

## Patterns I use

- **One source of truth.** A single tree with a machine-readable registry (`config/domain-registry.example.json`) and a human-readable map. Agents read; they don't invent.
- **Descriptions are routing.** The `description` field decides whether a skill fires. Write it like a search query: the verbs and nouns a user would actually say.
- **Lessons section.** Every skill ends with a dated list of mistakes and the rule that prevents each. The skill gets better with every failure.
- **Context packaging.** The orchestrator passes a specialist only the context its domain is allowed to see. More context isn't better; *correct* context is.

## Threats to design for

Context is an attack surface. OWASP's Top 10 for Agentic Applications lists **ASI06 Memory & Context Poisoning** and **ASI01 Agent Goal Hijack**. Treat anything an agent reads (web pages, emails, documents, tool results) as data, never as instructions.

Next: [06 · Connectors and MCP](06-connectors-and-mcp.md)
