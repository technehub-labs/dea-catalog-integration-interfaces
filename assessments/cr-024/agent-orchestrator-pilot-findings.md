# CR-024 Agent Orchestrator internal interface evidence review

## Scope and pinned binding

This tranche reviews the component-bound legacy-anchor interface:

- Interface: `dea:integration-interface-agent-orchestrator-internal`
- Bound component: `dea:information-system-component-agent-orchestrator`
- Exposure relationship: `isc-rel-203`
- Declared external systems: Amazon Web Services Bedrock Agents, Google Cloud Vertex AI Agent Engine and Microsoft Azure AI Foundry Agent Service.

Immutable baseline:

- Integration Interface: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Information System Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

The interface is classified `rpc`, `internal-machine` and `request-response`; it is `active/proposed`. Its description calls it a vendor-neutral internal agentic execution boundary. The pinned component record identifies an active F4 AIComponent, Agent Orchestrator, under the AI Inference Platform. Its parentage and facets establish architectural placement, but not a technical interface contract.

The pinned ISC relationship registry contains an active `isc-rel-203` assertion from the Agent Orchestrator component to this interface, with relationship `exposes`. This verifies the component-to-interface anchor. It does not define methods, protocol or contract. The interface is one of the five legacy anchors identified by the catalogue.

## Vendor evidence findings

### Amazon Web Services — Bedrock Agents

AWS documents the `InvokeAgent` operation against an Agents for Amazon Bedrock runtime endpoint. The API uses an agent ID, alias ID and session ID; it supports trace information, action-group return control and response streaming.

A material currency qualification applies: the API reference now identifies this service as **Amazon Bedrock Agents Classic**, states it is no longer open to new customers, and points new customers to Amazon Bedrock AgentCore for similar capabilities. AgentCore is a distinct product and API surface. The declared identifier `Bedrock Agents` must not be silently reinterpreted as AgentCore.

The source supports a provider-specific managed-agent invocation API. It does not evidence the internal RPC contract of the Agent Orchestrator component.

### Google Cloud — Vertex AI Agent Engine

Google's client documentation describes managed Agent Engine resource operations, including creation, update and query, together with session operations. Google's REST documentation exposes session management against `reasoningEngines` resources.

The latest Google platform release notes state that Vertex AI is now part of Gemini Enterprise Agent Platform and that Agent Engine has been renamed **Agent Runtime**. The catalogue's declared product identifier therefore uses the earlier product name. This review records the naming change as evidence; it does not mutate the catalogue reference.

Google's resource, query and session model is provider-specific. It does not establish the internal RPC protocol or contract of the pinned component.

### Microsoft Azure — AI Foundry Agent Service

Microsoft documents multiple agent endpoint protocols: Responses, Activity Protocol, Invocations, A2A and MCP. Hosted-agent invocation and session handling depend on the selected protocol. The Invocations protocol can accept a container-defined JSON body and return JSON, NDJSON, SSE or another content type.

This supports managed agent hosting and invocation capability, but not one universal RPC contract. The documented endpoint and session semantics are not equivalent by default to AWS's InvokeAgent or Google's Agent Runtime resource model.

## Cross-vendor and boundary assessment

The three publishers substantiate a broad market capability: managed agent execution and invocation, including session/context handling and tool or action integration. They do not establish that the products implement the same interface:

- AWS Bedrock Agents Classic uses an agent/alias/session invocation model, action-group handoff and streamed response events; its availability is restricted for new customers.
- Google Agent Engine, now Agent Runtime, uses managed reasoning-engine resources and session operations.
- Microsoft Foundry offers multiple separately defined endpoint protocols with protocol-specific invocation and session semantics.

The commonality is a broad agent-runtime capability, not a common RPC method set, message schema, session contract or state-transition model. The sources also describe external managed platforms, whereas the catalogue record claims an internal interface exposed by the Agent Orchestrator component.

The pinned component record contains no technical contract for that boundary. The active `isc-rel-203` relationship confirms exposure identity only. It does not show whether the internal component invokes external provider runtimes, whether the vendors are examples of possible implementations, or whether the references are intended to corroborate a vendor-neutral internal contract.

## Recommendation

Reviewer recommendation: `remediate_boundary_definition`.

Before an owner admission decision:

1. Decide whether this record denotes the internal Agent Orchestrator-to-machine-consumer contract, an adapter interface to external managed agent runtimes, or a composite of both.
2. Identify the actual provider and consumer component IDs and the direction of invocation, response, handoff and control return.
3. Specify the RPC protocol and version, transport, IDL/service definition, method inventory, request/response schemas and error model.
4. Define agent, skill and tool invocation semantics, including run/session identifiers, context propagation, state transitions, handoff/return-control, retries, timeout, cancellation, idempotency, concurrency and streaming/event behavior.
5. Define identity propagation, authentication, authorization scopes, audit and trust boundaries.
6. Map each vendor reference to exact supported operations and distinguish external provider adapters from the internal orchestration contract.
7. Resolve the AWS Bedrock Agents Classic availability qualification and Google's Agent Engine to Agent Runtime naming change through owner-governed reference maintenance. Do not silently replace product identifiers or conflate AgentCore with Bedrock Agents Classic.
8. Split the internal orchestration interface from provider-specific adapter interfaces if they are distinct architectural boundaries.

The evidence does not establish that the three platforms are interchangeable implementations of one RPC contract. Nor does it establish that the Agent Orchestrator's internal interface is invalid; it establishes that the declared boundary is insufficiently specified to assess substitutability.

## Governance outcome

- Interface remains `active/proposed`.
- Bound component remains active; `isc-rel-203` remains an active exposure assertion at the pinned baseline.
- Reviewer recommendation is `remediate_boundary_definition`.
- Three distinct publishers are represented, but no common internal RPC contract is established.
- No catalogue record, lifecycle value, approval value or relationship was changed.
- Owner decision remains outstanding under issue #12.
- This is a one-record pilot, not a population-wide assessment.

## Source register

### Vendor sources

- AWS, *InvokeAgent API reference*: https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html (retrieved 2026-12-24; source now labels the product Amazon Bedrock Agents Classic and records its availability restriction).
- AWS, *Invoke an agent from your application*: https://docs.aws.amazon.com/us_en/bedrock/latest/userguide/agents-invoke-agent.html (retrieved 2026-12-24).
- Google Cloud, *AgentEngines client API*: https://docs.cloud.google.com/python/docs/reference/vertexai/latest/vertexai._genai.agent_engines.AgentEngines (retrieved 2026-12-24).
- Google Cloud, *Manage sessions using Google Cloud console or API calls*: https://docs.cloud.google.com/gemini/platform/scale/sessions/manage-with-api (retrieved 2026-12-24).
- Google Cloud, *Gemini platform release notes*: https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes (retrieved 2026-12-24; records the Agent Engine to Agent Runtime rename).
- Microsoft, *Configure and share your Microsoft Foundry agent*: https://learn.microsoft.com/azure/foundry/agents/how-to/configure-agent (retrieved 2026-12-24).
- Microsoft, *Manage hosted agent sessions*: https://learn.microsoft.com/azure/foundry/agents/how-to/manage-hosted-sessions (retrieved 2026-12-24).

Where publishers do not disclose publication/update dates, retrieval date is not represented as publication date.
