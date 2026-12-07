# 03 · Enterprise architecture (the same layers at scale)

The enterprise version keeps every layer from the personal lab and adds the controls that a single operator can do by hand but a company cannot: central identity, enforcement outside the model, telemetry, evaluation, and change management.

```mermaid
flowchart TB
  U[Employees and systems] --> IDP[Identity provider: SSO, MFA, SCIM]
  IDP --> AP[Agent platform: registered agents, routing]
  AP --> MG[Model gateway: approved models, quotas, cost]
  AP --> CTX[Context: skills library, governed knowledge, memory retention]
  AP --> GW[MCP gateway + private registry]
  GW --> POL[Policy engine, content safety, DLP]
  POL --> SYS[Systems of record: CRM, ERP, ticketing, data platform]
  AP -. traces .-> OBS[OpenTelemetry → observability + SIEM]
  GW -. traces .-> OBS
  OBS --> EV[Evaluations and AI risk reporting]
  CM[Change management] --> AP
  CM --> GW
```

## Layer by layer, with representative products

Products are examples, not endorsements. Pick by which cloud and identity stack the company already runs.

| Layer | What it must do at scale | Microsoft | AWS | Other / open |
|---|---|---|---|---|
| **Agent platform** | Host, register, and route agents; give each an identity | Copilot Studio; Microsoft Foundry Agent Service; Agent 365 as the control plane | Amazon Bedrock AgentCore (Runtime, Memory, Identity, Gateway) | Google Vertex AI agent tooling; OpenAI Agents SDK; open-source frameworks |
| **Model gateway** | Approved model catalog, quotas, cost attribution, failover | Microsoft Foundry models; Azure API Management AI gateway | Amazon Bedrock | Vertex AI; LLM proxy layers |
| **Context** | Versioned skills, governed retrieval that respects source permissions, memory with retention | SharePoint and Graph connectors with sensitivity labels | Bedrock Knowledge Bases; AgentCore Memory | Agent Skills spec; AGENTS.md |
| **Tool gateway** | One controlled front door for MCP tools: auth, routing, rate limits, discovery | Azure API Management (REST APIs exposed as MCP servers, or existing MCP servers proxied) | AgentCore Gateway (Lambda, OpenAPI, Smithy, MCP server targets) | Private registry that implements the MCP Registry OpenAPI spec |
| **Identity** | Users, groups, and agents as managed identities; delegated, audience-bound tokens | Microsoft Entra ID; Entra Agent ID | IAM; AgentCore Identity; on-behalf-of token exchange | Okta; OAuth 2.1 per the MCP authorization spec |
| **Secrets** | No secret in a prompt or repo; rotation; short-lived credentials | Azure Key Vault | AWS Secrets Manager; AgentCore token vault | HashiCorp Vault |
| **Guardrails** | Enforce policy outside the model; filter content; stop data leaving | Azure AI Content Safety; Microsoft Purview DLP | Amazon Bedrock Guardrails; AgentCore Gateway policy engine and interceptors | Policy-as-code (e.g., OPA) |
| **Evidence** | Trace every step; evaluate quality; keep audit logs | Azure Monitor / Application Insights; Purview audit | CloudWatch; CloudTrail | OpenTelemetry; SIEM; evaluation harnesses |
| **Governance** | Risk framework, inventory, ownership, change approval | — | — | NIST AI RMF; ISO/IEC 42001; OWASP Top 10 for Agentic Applications; ITSM change process |

## The three things that change most

1. **Enforcement moves out of the prompt.** In my lab, "never send without approval" is an instruction an agent follows. In an enterprise, the gateway or policy engine refuses the call regardless of what the model wants. Instructions guide; infrastructure enforces.
2. **Identity becomes delegated and per-hop.** Instead of one long-lived token per connector, a user signs in once and each hop gets a short-lived token scoped to one audience (for example, AgentCore Gateway's on-behalf-of token exchange, which carries both the user's and the agent's identity).
3. **Evidence becomes telemetry.** A receipt I read becomes a trace a platform stores, searches, alerts on, and evaluates.

Next: [04 · Side by side](04-side-by-side.md)
