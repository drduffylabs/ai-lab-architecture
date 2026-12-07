# 06 · Connectors and MCP

The [Model Context Protocol](https://modelcontextprotocol.io) is the standard way agents reach tools and data. Anthropic donated it to the Agentic AI Foundation (Linux Foundation) in December 2025. The current revision is **2026-07-28**.

## What MCP gives you

| Primitive | Plain meaning |
|---|---|
| **Tools** | Actions the agent can call (search CRM, create a ticket) |
| **Resources** | Data the agent can read |
| **Prompts** | Reusable templates a server offers |
| **Extensions** | Optional, independently versioned features, e.g. **MCP Apps** (interactive UI in sandboxed iframes) and **Tasks** (long-running work) |

## What changed in 2026-07-28 that architects should know

| Change | Why it matters |
|---|---|
| **Stateless core.** The `initialize` handshake is removed (`server/discover` added); the `Mcp-Session-Id` header is gone. | Any server instance can handle any request, so MCP servers scale horizontally behind a normal load balancer. |
| **Required `Mcp-Method` and `Mcp-Name` headers** on Streamable HTTP | Gateways can route and authorize by tool name without parsing the body. |
| **Caching hints** (`ttlMs`, `cacheScope`) on list and read results | Fewer round trips; gateways can cache safely. |
| **W3C Trace Context in `_meta`** | End-to-end traces across agent → gateway → server. |
| **Full JSON Schema 2020-12** for tool input and output | Stronger validation at the gateway. |
| **Roots, Sampling, and Logging deprecated** (annotation only for now) | Don't build new designs on them. |

## Authorization: the part that decides whether this survives a security review

MCP authorization is OAuth-based. The resource-server requirements did not change in 2026-07-28: servers publish **Protected Resource Metadata (RFC 9728)**, clients send **Resource Indicators (RFC 8707)**, and servers validate token **audience**. What changed is on the client side:

| Change | What to do |
|---|---|
| **Client ID Metadata Documents (CIMD) preferred; Dynamic Client Registration (RFC 7591) deprecated** (not removed) | Prefer pre-registered clients or CIMD. Order: pre-registered → CIMD → DCR → ask the user. |
| **`iss` validation (RFC 9207)** | Clients must check the issuer on the authorization response, exact string match. |
| **Credential binding to issuer** | Don't reuse a client registration with a different authorization server; re-register. |
| **`application_type`** declared at registration | Native apps declare `native`. |

## Personal vs. enterprise

| Concern | Personal (today) | Enterprise (at scale) |
|---|---|---|
| Server inventory | A config file of named servers, one per tenant | A **private registry** that implements the official MCP Registry's OpenAPI spec. The public MCP Registry (preview) holds metadata for *public* servers only; private servers belong in your own registry. |
| Front door | The agent client connects to each server directly | An **MCP gateway**: Azure API Management (expose REST APIs as MCP servers, or proxy existing ones; supports tools, not resources or prompts, today) or Amazon Bedrock AgentCore Gateway (Lambda, OpenAPI, Smithy, and MCP server targets) |
| Inbound auth | My own sign-in per connector | SSO; the gateway validates JWTs from Entra ID, Okta, or Cognito |
| Outbound auth | A token or key referenced from my keychain | Per-target: OAuth client credentials, authorization code, **on-behalf-of token exchange**, IAM, API key from a token vault, or workload identity (AgentCore JWT-SVID is in preview) |
| Tenant binding | Exact server name per tenant; similar labels aren't authority | Separate gateways or targets per trust boundary; policy engine limits which callers reach which targets |
| Least privilege | I only connect what a domain needs | Tool-level allow lists at the gateway; scoped tokens; separate gateways for different sensitivity levels |

## Sanitized example

[`config/mcp-servers.example.json`](../config/mcp-servers.example.json) shows the personal pattern: every server named for its tenant, every secret a reference, every server tagged with its domain and maximum approval tier.

## Threats to design for

OWASP Agentic Top 10: **ASI02 Tool Misuse and Exploitation**, **ASI03 Identity and Privilege Abuse**, **ASI04 Agentic Supply Chain Vulnerabilities** (an unvetted MCP server is a supply-chain risk). Mitigations: gateway allow lists, scoped short-lived tokens, registry-only installs, and human approval for side effects.

Next: [07 · Guardrails and approvals](07-guardrails-and-approvals.md)
