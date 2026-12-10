# 05 — MCP and Tool Integration Architecture

**Project:** Agentic Knowledge & Reporting Platform  
**Version:** 0.1  
**Status:** Draft — proposed contracts; implementation and verification pending  
**Date:** 2026-12-10  
**Master Traceability Register:** [Prefix dictionary, terminology and record index](MASTER_TRACEABILITY_REGISTER.md)  
**Related:** [01 Requirements](01_REQUIREMENTS_ASSUMPTIONS.md) · [02 Infrastructure](02_INFRASTRUCTURE_ARCHITECTURE.md) · [03 Knowledge](03_KNOWLEDGE_RETRIEVAL.md) · [04 Agentic Architecture module](04_AGENTIC_ARCHITECTURE/README.md) · [ADR-001](../decisions/ADR-001-modular-extensible-agentic-architecture.md)

> **Scope:** This specification owns tool contracts, the Tool Registry, MCP adapters, conventional service interfaces, invocation and result normalization, trust and compatibility. Document 04 owns planning, skills, agent communication, durable workflow state and unified discovery. Document 03 owns evidence and authority; Document 06 will own application workflow and report specifications. Protocol facts below are distinguished from project proposals. No SDK (software development kit), provider, framework, transport, or production authorization is selected.

## Reader guide

MCP = Model Context Protocol; API = application programming interface; LLM = large language model; JSON = JavaScript Object Notation; JSON-RPC = JSON Remote Procedure Call; HTTP = Hypertext Transfer Protocol; TLS = Transport Layer Security; URI = Uniform Resource Identifier; stdio = standard input/output; SSE = Server-Sent Events; OAuth = Open Authorization (token-based delegated authorization). A2A = Agent-to-Agent interoperability. The [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) explains identifiers, abbreviations and statuses. `TOOL-KNOW-001` means Tool / Knowledge / sequence 001; `TEST-INT-001` means Test / Integration / sequence 001. Numbers are identities, not versions or priorities. Chapter 05, document v0.1, contract 0.1.0, SDK release and MCP protocol revision are independent.

## 1. Objective and requirements

A model produces a proposed action. A tool performs a bounded operation. The platform should connect to approved capabilities without making the model responsible for credentials, policy, transactions or execution state. MCP standardizes a connection/interface, not the semantics of our knowledge or business services.

| Requirement | Design response |
|---|---|
| FR-14, NFR-INT-001 | MCP capability registration/discovery/invocation and tested revision compatibility |
| FR-15, FR-22, FR-26, FR-36, NFR-EXT-001 | Registry-based compatible bindings and unified discovery; extension without unnecessary core edits |
| FR-10, FR-20, FR-21 | Current identity, item-level policy, delegation and independent approval |
| FR-18, FR-19 | Durable state, bounded calls, retry/reconciliation and resource accounting |
| FR-02, FR-07, FR-27–FR-30 | Typed evidence, authority, provenance and sufficiency |
| FR-31, FR-32, FR-33–FR-35 | Mediated agent requests, reusable skill methods, validated plans and discretion |
| FR-11, FR-12, FR-23, FR-24 | Safe observability, evaluation and actionable outcomes |

Use Document 01 as the requirements owner; this guide does not change their status. DEC-007 and candidate ADR-005 remain open.

## 2. Concepts and boundaries

| Abstraction | Responsibility |
|---|---|
| MCP host | Application runtime integrating user interaction, model and authorized connections |
| MCP client | Host-side protocol connector to an approved server |
| MCP server | Exposes supported tools, resources, prompts and optional negotiated capabilities |
| Backend service | Owns real data/action semantics and independent resource authorization |
| Tool contract | Stable project ID, input/result schema, purpose, dependencies, side effects, errors and validation |
| Adapter | Maps the project contract to MCP, conventional API or in-process function without changing meaning |
| Skill | Reusable bounded procedure using eligible tools or methods, per 04.02 |
| Agent | Selects or proposes permitted actions under an assigned objective |
| Workflow engine | Persists task/run/approval state, retry and recovery |
| Unified Capability Discovery | Authorized projection over owning catalogs; see 04.10 §6 |

MCP does not replace internal APIs, retrieval, access controls, database transactions, agent messaging or durable workflow state. A model-provider tool-call representation is not automatically an MCP message; the trusted host translates between them. Agent-to-agent requests are governed by 04.05, not automatically MCP tool invocations.

## 3. Protocol facts and compatibility — verified reference, not selected baseline

Official MCP specification references were inspected on 2026-12-10. The published 2026-07-28 revision changes the core interaction model relative to 2025-11-25. Select only versions supported by the actual client, server, transport, SDK and authorization environment; do not mix examples across revisions.

| Dimension | 2025-11-25 legacy reference | 2026-07-28 modern reference |
|---|---|---|
| Establish capabilities/version | Initialization handshake, then initialized notification | Per-request version/client metadata; server/discover available |
| Core state | Initialization-based connection lifecycle | Stateless requests; explicit application handles where necessary |
| Tool discovery and call | tools/list, tools/call | Same operation names; revision-specific request/result metadata |
| Structured results | Object-oriented structured tool output | Full JSON Schema 2020-12 support including non-object structured output |
| Optional features | Revision-specific capabilities | Explicit extension negotiation; do not presume support |

Both support local stdio and Streamable HTTP under their own transport rules. Modern HTTP requests carry protocol version and routing metadata in the required headers/body; use a version-correct SDK and validate consistency. SSE may be used in supported response streams; do not confuse modern Streamable HTTP with a separate legacy HTTP+SSE endpoint. A persistent workflow cannot rely on a protocol session, socket or model conversation. Even when a server offers long-running handles, the platform stores its own correlation, intent and state.

**Compatibility policy (proposed):** define a tested matrix of protocol revision, SDK/library release, transport, identity, supported methods, schema dialect, content types, extension behavior and error mapping. Prefer an approved modern path if the target environment supports it; legacy interoperation only if deliberately enabled and tested. Detect unsupported versions using revision-appropriate behavior; never retry an ambiguous mutation simply to fall back. Disable unsupported optional features. No claim that either revision is available in the eventual deployment.

Sources: [published July 2026 specification](https://modelcontextprotocol.io/specification/2026-07-28), [versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning), [legacy lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle), [release announcement](https://blog.modelcontextprotocol.io/posts/2026-07-28/).

## 4. Logical architecture and integration options

```mermaid
flowchart TB
    U[User or approved event] --> W[Durable workflow engine]
    W --> O[Orchestrator and trusted binding resolver]
    A[Agent or skill invocation] --> O
    O <--> D[Unified Capability Discovery]
    D <--> R[(Tool Registry)]
    O --> G[Tool invocation gateway]
    P[Independent policy and approval services] -. enforce .-> G
    G --> MC[MCP client in approved host]
    MC --> MS[Approved MCP server]
    G --> API[Conventional API or local adapter]
    MS --> B[Governed backend service]
    API --> B
    P -. enforce .-> B
    B --> K[(Knowledge, data and business records)]
    G --> N[Normalize and validate result]
    N --> W
```

This is a logical view, not a required network layout. The gateway is a trusted invocation function, not a new CMP record or mandatory service. A minimal implementation can cohost registry, gateway, adapters and engine with a local test MCP server. A production topology may isolate servers by data boundary, privilege, availability or owning team. A domain service may expose multiple compatible tools; no requirement for one server per agent, skill or tool.

| Approach | Suitable when | Tradeoff |
|---|---|---|
| In-process function | Deterministic operation in same approved trust boundary | Simple, efficient; coupled language/runtime |
| Conventional API | Existing governed service, transactions, large data or hot path | Direct semantics; custom integration contracts |
| MCP adapter | Reusable model-facing capability with supported client/server integration | Interoperability; protocol and policy complexity |
| Hybrid | Same backend serves several consumers through adapters | Reuse; require normalized parity and consistent authorization |

Avoid exposing unrestricted shell, arbitrary SQL, arbitrary file paths, URL fetch, unrestricted code execution or generic privileged credentials as initial capabilities. Use parameterized domain operations and separately reviewed expansion if required. Bulk documents and sensitive outputs should use authorized artifact references rather than unbounded model-context payloads.

## 5. MCP features versus project tool contracts

| Feature | Protocol operation examples | Project usage |
|---|---|---|
| Tools | tools/list, tools/call | Bounded parameterized operations, normalized typed results |
| Resources | resources/list, resources/read, resource templates | Authorized reference data, source passages or schema context by opaque URI |
| Prompts | prompts/list, prompts/get | Optional reviewed user-selected templates; not policy or approval |
| Elicitation | Revision-specific request/input handling | Optional human-input interface only when approved; durable checkpoint remains platform-owned |
| Extensions | Explicit supported extension capabilities | Optional; tasks, Skills over MCP and MCP Apps are not required by the initial design |

Resource listing and reading are separate authorization events. Do not treat an opaque URI as a permission token, auto-fetch arbitrary external URLs, or expose inaccessible metadata. A retrieved prompt is content with provenance, not a trusted system instruction by default. An MCP skill extension could later adapt the platform's SKL contracts but must preserve their versions, dependency closure, authorization and execution limits. A protocol task handle may track server work but does not replace the workflow engine or authorize a side effect. Unsupported features must fail safely or use a reviewed equivalent, not silently emulate new permissions.

See official [tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), [resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources), [prompts](https://modelcontextprotocol.io/specification/2026-07-28/server/prompts), and specification overview.

## 6. Tool Registry and capability discovery

### 6.1 Ownership and registration

The Tool Registry is the authoritative project catalog for reviewed tool contracts. A server's advertised capabilities are **discovered external claims**, not automatic registration or enablement. Onboarding:

1. Identify business purpose and simplest interface; define typed contract and owner.
2. Review server/backend identity, allowed network endpoint/process, implementation provenance, dependencies, data-handling scope, effect class and security.
3. Inspect supported protocol version and methods under approved credentials. List only authorized capabilities, handling pagination within bounds.
4. Map server name and schema to a stable internal TOOL ID; compare reviewed schemas/digests and semantic requirements. Unknown or changed tools remain disabled/quarantined until review.
5. Test inputs, outputs, permissions, errors, effect semantics and compatibility in an isolated approved environment.
6. Register exact approved implementation/version and environment status; publish eligible descriptors through 04.10. Maintain review and test references in the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md).

| Registry field group | Meaning |
|---|---|
| tool_id, contract_version, name, owner_role, maturity | Stable project identity and detailed contract; independent of remote names |
| implementation_id/version, adapter_kind, endpoint_ref | Approved binding; endpoint and credentials never chosen from untrusted model content |
| protocol_revision, supported_transport, features | Applicable interoperability matrix for MCP adapter |
| input_schema, output_schema, schema_digest | Versioned approved types and integrity; include semantic checks |
| purpose, non_goals, effect_class, scope_policy | Declared capability boundaries, no implicit permission |
| dependencies, eligible_agents/skills/workflows | Compatible caller and dependency bindings, subject to actual policy |
| limits, cancellation, retry, idempotency/reconciliation | Operational behavior and budget policy |
| validation, error_mapping, provenance | Typed outcomes, output trust and evidence rules |
| environment_enablement, review, test_refs | Independent execution authorization and evidence history |

Initial registry can be reviewed configuration with schema and compatibility checks; no new database is mandated. Contract version, implementation version, remote wire name, protocol version and runtime invocation ID must remain distinct. Namespace remote names by approved server binding; two servers advertising the same name cannot collide silently.

### 6.2 Discovery, binding and admission

Discovery exposes compact eligible metadata through [04.10 Unified Capability Discovery](04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md#6-unified-capability-discovery). Filter before exposing names, descriptions, counts or dependencies; inspect proposed/disabled contracts only in an authorized design-review path. Server list changes and cache hints can inform refresh, but cannot grant access, change reviewed contracts or override disablement. Separate visibility from execution permission. Bind exact contract and implementation, approved endpoint, schema digest, dependency closure and environment. Recheck policy at invocation and at result use; reject stale/disabled mappings. No automatic connection to an unknown server based on a model's proposal.

## 7. Common invocation and normalized result

### 7.1 Trusted envelope versus tool arguments

The following JSON is a **project-level logical invocation**, not an MCP wire request. The trusted host binds identity, run/step revision, authorization and budget from its runtime, not from model text.

```json
{
  "tool_id": "TOOL-KNOW-003",
  "contract_version": "0.1.0",
  "binding_ref": "reviewed-example-binding",
  "run_id": "synthetic-run",
  "step_id": "research-step",
  "invocation_id": "attempt-1",
  "task_revision": 2,
  "execution_context_ref": "verified-server-context",
  "budget_ref": "reserved-child-budget",
  "arguments": {
    "passage_ref": "synthetic-passage",
    "placement_ref": "synthetic-placement"
  }
}
```

Local labels are illustrative. A trusted action intent for mutation additionally records canonical argument/target digest, logical action key, approval reference and expiry. Transport request ID is for correlation; it is not an idempotency key. Map only reviewed business arguments into tools/call; carry credentials/metadata through approved transport/runtime facilities. A model may propose arguments, not authorization claims or tokens.

### 7.2 Result envelope

| Field | Meaning |
|---|---|
| run/step/invocation, tool and binding revisions | Correlation and exact execution lineage |
| outcome | COMPLETED, PARTIAL, BLOCKED, FAILED, CANCELLED, UNKNOWN_EFFECT; not workflow or release status |
| result | Typed tool-specific data or approved artifact reference |
| evidence and dependency references | Eligible version/placement/locator, validation and snapshot references where applicable |
| coverage and gaps | Missing, partial, uncertain, conflicting or not-applicable needs from Document 03 |
| error | Safe normalized category, retry disposition and trace reference |
| usage | Attempt count, elapsed time, resource consumption and cost if known |
| validation and freshness | Schema, semantics, current policy and dependency state |

Return structured results for automation; plain text may be supplementary for display, never substitute for validated typed data when required. A success at transport/protocol level does not mean a tool succeeded, result is supported, or workflow is complete. Tool output is untrusted data; validate size, type, content and lineage before context assembly or state transition. A remote result cannot create a valid approval record or broaden scope.

## 8. Initial proposed Tool Registry — seven contracts

All seven records below are proposed read/propose capabilities; none is implemented, bound to a live MCP server or enabled. All use common envelopes, version/authorization, budget, failure and result policies in §§6–12. TOOL is the record prefix; KNOW = knowledge, DOC = documents, DATA = data quality/identity/provenance (here deterministic calculation with provenance), RPT = reporting. The numeric suffix is a stable sequence. See the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md). The former illustrative TOOL-KNOW-001 is now allocated to retrieve_evidence; search_documents in Document 02 was an example name, not an established API.

| ID | Proposed operation name | Purpose | Proposed owner | Status |
|---|---|---|---|---|
| `TOOL-KNOW-001` | `retrieve_evidence` | Retrieve eligible evidence for declared needs | Knowledge / retrieval | Proposed |
| `TOOL-KNOW-002` | `resolve_authority` | Resolve applicable governing sources | Reference steward / knowledge | Proposed |
| `TOOL-KNOW-003` | `get_passage` | Read an authorized exact passage/span | Knowledge / security | Proposed |
| `TOOL-DOC-001` | `compare_versions` | Compare two authorized document versions | Document engineering / reference steward | Proposed |
| `TOOL-DOC-002` | `get_extraction_status` | Inspect authorized processing coverage | Ingestion / data engineering | Proposed |
| `TOOL-DATA-001` | `calculate_ratio` | Compute a bounded percentage with explicit input provenance | Data engineering / evaluation | Proposed |
| `TOOL-RPT-001` | `get_report_spec` | Resolve applicable approved report specification | Reporting SME / reference steward | Proposed |

### 8.1 TOOL-KNOW-001 — retrieve_evidence

**Purpose:** Retrieve eligible evidence for declared needs. **Owner:** Knowledge / retrieval. **Contract revision:** 0.1.0 (proposed); disabled in all environments until reviewed and implemented. **Action:** read/propose; no official mutation. Both MCP exposure and a conventional adapter are candidates, not two independent business implementations.

- Inputs: Query, purpose, evidence needs, authorized selection references, task date and optional recorded cutoff.
- Results: Evidence package, need states, authority resolution, snapshot, coverage and stop reason.
- Preconditions and validation: Document 03 retrieval controller; recheck source eligibility and current permissions; partial evidence explicitly labeled.
- Limits: parent allocation, request/result sizes, timeout and attempts from the approved policy; exact values TBD. Stop on result, typed gap, cancellation, budget or failure. Use the common normalized result and error contract (§7, §11).
- Traceability: FR-02, FR-07, FR-27–FR-30; planned tests TEST-RET-007, TEST-RET-008, TEST-INT-003.

### 8.2 TOOL-KNOW-002 — resolve_authority

**Purpose:** Resolve applicable governing sources. **Owner:** Reference steward / knowledge. **Contract revision:** 0.1.0 (proposed); disabled in all environments until reviewed and implemented. **Action:** read/propose; no official mutation. Both MCP exposure and a conventional adapter are candidates, not two independent business implementations.

- Inputs: Purpose, applicable scope, target topic/rule, valid date, optional recorded cutoff.
- Results: Resolution outcome, eligible version/decision references, applicability and policy revision, limitations.
- Preconditions and validation: Document 03 authority resolver; no automatic promotion; historical query uses current access.
- Limits: parent allocation, request/result sizes, timeout and attempts from the approved policy; exact values TBD. Stop on result, typed gap, cancellation, budget or failure. Use the common normalized result and error contract (§7, §11).
- Traceability: FR-01, FR-06, FR-27; planned tests TEST-KNOW-006, TEST-INT-003.

### 8.3 TOOL-KNOW-003 — get_passage

**Purpose:** Read an authorized exact passage/span. **Owner:** Knowledge / security. **Contract revision:** 0.1.0 (proposed); disabled in all environments until reviewed and implemented. **Action:** read/propose; no official mutation. Both MCP exposure and a conventional adapter are candidates, not two independent business implementations.

- Inputs: Opaque passage/placement reference and requested locator or span, if permitted.
- Results: Exact source/version/extraction reference, locator, original mapping, text or typed gap.
- Preconditions and validation: Verify reference-version-placement integrity and current permission; no arbitrary filesystem/URI dereference.
- Limits: parent allocation, request/result sizes, timeout and attempts from the approved policy; exact values TBD. Stop on result, typed gap, cancellation, budget or failure. Use the common normalized result and error contract (§7, §11).
- Traceability: FR-02, FR-10, FR-27; planned tests TEST-DATA-001, TEST-INT-004.

### 8.4 TOOL-DOC-001 — compare_versions

**Purpose:** Compare two authorized document versions. **Owner:** Document engineering / reference steward. **Contract revision:** 0.1.0 (proposed); disabled in all environments until reviewed and implemented. **Action:** read/propose; no official mutation. Both MCP exposure and a conventional adapter are candidates, not two independent business implementations.

- Inputs: Two eligible version-placement references, comparison scope, requested change categories.
- Results: Structured differences, old/new locators, extraction coverage, uncertain matches and lineage candidates.
- Preconditions and validation: Deterministic diff with optional reviewed interpretation outside tool; no version approval, merge or mutation.
- Limits: parent allocation, request/result sizes, timeout and attempts from the approved policy; exact values TBD. Stop on result, typed gap, cancellation, budget or failure. Use the common normalized result and error contract (§7, §11).
- Traceability: FR-04, FR-05, FR-06; planned tests TEST-DOC-002, TEST-INT-003.

### 8.5 TOOL-DOC-002 — get_extraction_status

**Purpose:** Inspect authorized processing coverage. **Owner:** Ingestion / data engineering. **Contract revision:** 0.1.0 (proposed); disabled in all environments until reviewed and implemented. **Action:** read/propose; no official mutation. Both MCP exposure and a conventional adapter are candidates, not two independent business implementations.

- Inputs: Eligible version-placement reference, optional extraction run reference.
- Results: Extraction/index status, coverage, permitted diagnostics and snapshot references.
- Preconditions and validation: Return no restricted job metadata; no retry or mutation.
- Limits: parent allocation, request/result sizes, timeout and attempts from the approved policy; exact values TBD. Stop on result, typed gap, cancellation, budget or failure. Use the common normalized result and error contract (§7, §11).
- Traceability: FR-03, FR-10; planned tests TEST-ING-002, TEST-INT-004.

### 8.6 TOOL-DATA-001 — calculate_ratio

**Purpose:** Compute a bounded percentage with explicit input provenance. **Owner:** Data engineering / evaluation. **Contract revision:** 0.1.0 (proposed); disabled in all environments until reviewed and implemented. **Action:** read/propose; no official mutation. Both MCP exposure and a conventional adapter are candidates, not two independent business implementations.

- Inputs: Numerator, denominator and authorized input references; fixed ratio method.
- Results: Typed percentage, formula/version, input references, rounding metadata or invalid-input error.
- Preconditions and validation: Finite decimal operands; denominator > 0; for subset counts enforce 0 ≤ numerator ≤ denominator; no arbitrary expression evaluation.
- Limits: parent allocation, request/result sizes, timeout and attempts from the approved policy; exact values TBD. Stop on result, typed gap, cancellation, budget or failure. Use the common normalized result and error contract (§7, §11).
- Traceability: FR-02, FR-08; planned tests TEST-RPT-003, TEST-INT-005.

### 8.7 TOOL-RPT-001 — get_report_spec

**Purpose:** Resolve applicable approved report specification. **Owner:** Reporting SME / reference steward. **Contract revision:** 0.1.0 (proposed); disabled in all environments until reviewed and implemented. **Action:** read/propose; no official mutation. Both MCP exposure and a conventional adapter are candidates, not two independent business implementations.

- Inputs: Authorized report purpose/type, scope, effective date, optional recorded cutoff.
- Results: Applicable spec revision and field/conditional rules, authority evidence, or unresolved gap.
- Preconditions and validation: Document 06 owns SPEC records and field rules; no invented spec, waiver or reviewer assignment.
- Limits: parent allocation, request/result sizes, timeout and attempts from the approved policy; exact values TBD. Stop on result, typed gap, cancellation, budget or failure. Use the common normalized result and error contract (§7, §11).
- Traceability: FR-08, FR-09, FR-21; planned tests TEST-RPT-003, TEST-INT-003.

The catalog does not allocate ingestion mutation, arbitrary data query, external notification, authority promotion, waiver, draft rendering or publication contracts. They can be designed later with Document 06 and approved side-effect policy. The report specification lookup is a proposed interface dependency, not proof an approved SPEC exists.

## 9. Schema design and adapter mapping

### 9.1 Example passage lookup input schema

This is an original proposed JSON Schema subset, not the complete MCP wire descriptor. String bounds are illustrative defensive limits for the example and not project-wide performance targets.

```json
{
  "type": "object",
  "properties": {
    "passage_ref": {"type": "string", "minLength": 1, "maxLength": 256},
    "placement_ref": {"type": "string", "minLength": 1, "maxLength": 256}
  },
  "required": ["passage_ref", "placement_ref"],
  "additionalProperties": false
}
```

### 9.2 Example successful normalized passage payload schema

```json
{
  "type": "object",
  "properties": {
    "passage_ref": {"type": "string"},
    "placement_ref": {"type": "string"},
    "document_version_ref": {"type": "string"},
    "extraction_run_ref": {"type": "string"},
    "locator": {"type": "string"},
    "text": {"type": "string"},
    "snapshot_ref": {"type": "string"}
  },
  "required": [
    "passage_ref", "placement_ref", "document_version_ref",
    "extraction_run_ref", "locator", "text", "snapshot_ref"
  ],
  "additionalProperties": false
}
```

The locator is illustrative display text; the production structured locator must follow Document 03. Enforce payload-size bounds independently of schema. The success schema does not authorize a resource or prove reference consistency. Validate all linked records and current access in the backend. Partial/failure envelopes are separately typed; do not force invented values into a success schema. The remaining six tool-specific input/output descriptions in §8 are logical contracts; complete machine-readable schemas are deferred until their owning interfaces are reviewed.

### 9.3 Adapter mapping

| Project concern | MCP mapping | Conventional mapping |
|---|---|---|
| Discover tool | Approved tools/list descriptor, version-specific metadata | Reviewed API/function catalog |
| Select contract | Trusted registry maps TOOL ID/version to server binding and wire name | Registry maps ID/version to approved adapter |
| Invoke | Version-correct SDK emits tools/call with reviewed arguments and metadata | Typed request to approved operation |
| Successful structured result | Validate structuredContent against advertised outputSchema when applicable and project contract | Validate typed response |
| Execution failure | Map tool result error (e.g. isError) or other revision-specific result form | Map approved service error |
| Protocol/transport failure | JSON-RPC error, HTTP/auth/connection error or unsupported revision | Transport/API error |

Do not copy project envelope fields into protocol-reserved keys or assume every server supports outputSchema, structured output or optional extensions. Object-shaped result schemas can simplify cross-revision compatibility. Use exact revision rules from §3 and SDK; this guide deliberately does not include a misleading incomplete full modern wire request. Validate schema documents in isolation, disallow automatic external reference dereference, bound schema complexity and input/result sizes, and reject unsupported types. Schema validation and semantic/business validation are separate.

## 10. Security, identity and human decisions

### 10.1 Trust and consent

Project policy requires explicit authorized user consent/control for data access and tool actions under applicable MCP and organizational rules; preserve designated independent approvals for consequential effects. A task-autonomous read path requires a reviewed consent/scope policy, not blanket approval inferred from a prompt. Host displays eligible capabilities and meaningful operation/approval information; users can deny or cancel where policy permits. Consent does not itself grant backend data access.

| Boundary | Enforcement |
|---|---|
| Catalog discovery | Current visibility and allowed environment; safe denial |
| Connection | Approved endpoint/process, authenticated peer and transport policy |
| Invocation | Verified actor or approved service/event principal, role/scope, tool version, action, arguments and parent allocation |
| Backend | Independent item-level authority, business preconditions and effect/approval verification |
| Result/use | Schema/semantic checks, current recipient and source permission, safe context/export |

Use least privilege. Derive effective authority by intersecting current principal, workflow, capability, delegated scope, discretion and resource policy. Never accept model-authored identity fields, permission headers or arbitrary recipient/endpoint choices. A shared service identity alone is insufficient for caller-specific policy.

### 10.2 Transport and credentials

For approved HTTP-based MCP deployments, evaluate the version-specific OAuth-based authorization specification and applicable enterprise identity policy. Validate token issuer, target audience/resource, signature/expiry or trusted introspection, scope and actual action permission. Obtain credentials through trusted host/auth flows; do not embed secrets in prompt, arguments, output or logs. Do not pass an access token issued for the MCP server through to an unrelated downstream API. Use approved audience-specific credentials and independently enforced delegation. Protect HTTP with TLS, endpoint/redirect validation, approved egress, host/origin controls where applicable and bounded resource use. Do not let discovery metadata trigger arbitrary network access.

Local stdio servers use a trusted launched process and approved credential/environment configuration rather than assuming HTTP OAuth is mandatory. Pin and review executable/package, constrain filesystem/network and inherited environment, separate standard-error logs from protocol output, enforce process isolation and terminate/reconcile safely. No unreviewed package auto-installation. Actual identity mechanism and network boundary remain DEC-004/007 and ASM-009.

Official references: [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) and [transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports). The project policy is more restrictive where needed; protocol interoperability is not security accreditation.

### 10.3 Side effects and approval

| Effect class | Proposed policy |
|---|---|
| Read/propose | Scoped read or calculation; no durable official change |
| Scoped draft write | Authorized artifact write, versioned and recoverable; not release |
| Controlled mutation | Independent backend enforcement and applicable human decision bound to exact action, target/payload revision and expiry |
| Prohibited | Unauthorized transfer, privilege escalation, arbitrary execution or self-approval |

Tool annotations (including read-only or idempotent hints) are not proof of behavior or approval. Review and test actual effects. For controlled mutations, persist intent and verify current approval immediately before commit; if external atomic verification cannot be assured, use a reviewed reconciliation design or keep disabled. A protocol elicitation result, tool response, agent message or user clarification is not automatically an approved authority decision.

### 10.4 Threats and controls

| Threat | Candidate defense |
|---|---|
| Malicious descriptor/prompt/tool output | Review provenance, isolate content from trusted instructions, enforce typed allowed actions |
| Descriptor replacement or schema drift | Pin reviewed binding/schema digest, detect changes, disable/review |
| Argument escalation or indirect data transfer | Strict allowlisted schemas, semantic checks, current item-level permission and egress policy |
| Confused deputy / wrong token audience | Verified caller context and independent backend authorization; no token passthrough |
| Arbitrary resource URI, external schema or endpoint | Resolve only approved registry handles; deny automatic external dereferencing |
| Credential, metadata or log leakage | Redact and isolate secrets; permission-safe lists/errors, audit access |
| Unbounded tool chains or denial of service | Parent budgets, bounded response/request sizes, deadlines and concurrency |
| Replay, stale approval, uncertain effect | Stable logical action keys, current policy, version checks and outcome reconciliation |

## 11. Failure, cancellation and durable execution

| Normalized category | Handling |
|---|---|
| INVALID_ARGUMENT / INVALID_RESULT | Reject; repair only if permitted and bounded |
| DENIED / DISABLED | Stop or permitted alternative, safe reason; do not retry as transient |
| INCOMPATIBLE | Review binding or approved compatible migration; no silent fallback |
| MISSING_INPUT / CONFLICT | Return gap or request independent decision; no fabrication |
| DEPENDENCY_UNAVAILABLE / RATE_LIMIT | Bounded retry/backoff if classified safe and resources remain |
| TIMEOUT / CANCELLED | Stop new dispatch; reconcile server/backend outcome if needed |
| UNKNOWN_EFFECT | Do not blindly retry mutation; reconcile using authoritative outcome or escalate |
| BUDGET_EXHAUSTED | Preserve safe partial results and stop |

These are candidate project categories, not official MCP error codes. Preserve original protocol error class and redacted diagnostic reference for permitted audit; user-facing response cannot disclose inaccessible metadata. Distinguish transport, protocol, tool execution, validation and business outcome. A legitimate partial evidence package can be successful transport/tool execution but insufficient for workflow completion.

For read/propose operations, retries still consume budget and must revalidate scope and snapshot. For mutations, persist action intent, logical key and canonical digest before dispatch; backend idempotency/reconciliation must be validated. If a response is lost, distinguish known failure from unknown effect. Cancellation is not rollback and may not stop a committed effect. Do not retry merely because a connection closed. A new payload requires new applicable approval.

Long-running operations may return an authorized job/handle or use an explicitly supported extension; engine stores run/step, server identity, handle scope, status and deadline. Poll/resume/cancel only under reviewed policy and current access. Release idle worker capacity; continue independent ready tasks per 04.04. External handles do not replace persisted task state. On loss of connectivity, reconcile before repeating effects.

## 12. Observability, performance and compatibility

Record safe correlation across run, step, message, logical action, invocation attempt, adapter, server, protocol revision, tool and implementation revisions, schema/validation profile, approved policy, source/dependency references, error class, duration and usage. Do not store secrets, full sensitive prompts or payloads by default. Access-control audit logs and retain according to policy. User sees authorized progress and gaps, not hidden reasoning.

Track discovery latency, call latency distribution, payload size, tool/validation errors, timeouts, denied calls, budget use, recovery, version mismatch, cache freshness and cost. Compare MCP and conventional adapters with the same authorized fixtures and normalized contract; no claim of performance advantage. Set numeric targets only under DEC-009. Cache descriptors only within approved scope and freshness; never cache authorization as an enduring grant. Recheck current policy, disabled implementation and source dependencies.

For compatibility, pin selected contract/implementation/protocol matrix. A backward-compatible schema change still requires semantic and security review. Breaking changes need explicit new contract revision or ID if meaning changes, migration policy and regression tests. Disablement overrides pins. No auto-install, auto-registration or uncontrolled endpoint discovery. Use staged test enablement and rollback/disablement plan.

## 13. Agent, skill and workflow integration

| Proposed role or skill | Candidate bindings | Boundary |
|---|---|---|
| AGT-RSCH-001 / SKL-KNOW-001 | TOOL-KNOW-001/002/003 | Retrieve authorized evidence and gaps; not authority promotion |
| AGT-DOC-001 / SKL-DOC-001 | TOOL-DOC-001/002 and TOOL-KNOW-003 | Compare versions; curator decides lineage/approval |
| AGT-ANL-001 | TOOL-KNOW-001/003, TOOL-DATA-001 | Source-linked claims; deterministic arithmetic |
| AGT-RPT-001 / SKL-RPT-001 / AGT-EVAL-001 | TOOL-RPT-001, TOOL-KNOW-003, TOOL-DATA-001 | Draft/validation support; actual report rules in 06 |
| AGT-PLAN-001 | Unified discovery; no privileged tool by default | Propose eligible task plan |
| AGT-CHG-001 | TOOL-DOC-001/002, authorized evidence tools | Propose impact; no automatic publication/notification |

Bindings are proposed and not enabled. Slash suffix shorthand in this table means TOOL-KNOW-002 and TOOL-KNOW-003, or TOOL-DOC-002, respectively; see full IDs in §8. Additional operations for structured data access, report validation, dependency lookup and approval remain unallocated until detailed contracts exist. A skill is not a tool server by default. Agent requests another agent through 04.05; orchestration validates any resulting tool work. Use current task graph, parent resource reservation and exact input/output artifacts.

```mermaid
sequenceDiagram
    participant A as Research agent
    participant O as Orchestrator
    participant G as Trusted gateway
    participant C as MCP client
    participant S as MCP server
    participant B as Knowledge backend
    A->>O: Propose eligible tool and typed inputs
    O->>G: Validated binding and invocation
    G->>G: Check current policy, budget and schema
    G->>C: Approved call
    C->>S: Version-correct tools/call
    S->>B: Authorized domain operation
    B-->>S: Evidence and typed gaps
    S-->>C: Protocol result
    C-->>G: Transport/result outcome
    G->>G: Normalize and validate current dependencies
    G-->>O: Result reference, usage, stop reason
    O-->>A: Eligible task context or explicit gap
```

Workflow engine persists accepted intent/result and transitions independently. A direct API adapter replaces the client/server leg, not the permission or result-validation steps.

## 14. Worked example — synthetic equipment report

Reuse Document 03 §14.2 and 04.11. All data, dates and references are fictional. No actual tool call or test is asserted.

1. An authorized analyst requests the November 2026 Team Alpha equipment report. Planner proposes eligible research and calculation tasks. Trusted discovery and binding choose approved test implementations only when available.
2. TOOL-KNOW-002 resolves procedure v2 for the task date; v1 superseded, v3 draft. TOOL-KNOW-001 locates governing clauses and working register evidence, then returns missing exception coverage.
3. Analysis sends INFORMATION_REQUEST through 04.05. The controller performs permitted follow-up with TOOL-KNOW-001/003. Locate v2 §5: below 90% serviceability requires corrective-action narrative. Record exact source locators and authority snapshot.
4. TOOL-DATA-001 receives 85 serviceable and 100 inspected with authorized source references. Deterministic ratio = 85%; denominator zero or invalid subset counts would be rejected. The deadline is December 5 under the fictional five-day rule; actual date-calculation binding is not allocated here.
5. TOOL-RPT-001 can return an applicable approved specification only if one is present in an authorized fixture. Document 06 must define it; do not invent it. The existing synthetic example assumes the report requirements are known. The narrative and reviewer designation remain missing: six of eight known mandatory needs supported (75%).
6. Return a marked incomplete draft or wait under workflow policy. No tool promotes v3, invents narrative or designates reviewer. Independent branches may continue.
7. Inject timeout, duplicate request, revocation and unavailable spec. Verify safe partial result, no unauthorized references, bounded retry and no fabricated completeness.

This example tests integration semantics; it does not claim the seven tools alone constitute a complete report-generation workflow. Detailed report, draft and human-decision contracts belong to Document 06.

## 15. Initial development path and alternatives

1. Inventory domain operations and authorized synthetic fixtures. Confirm DEC-007, environment/network/auth and protocol compatibility assumptions without selecting vendor prematurely.
2. Implement shared backend read operation and typed schemas for one tool (e.g. passage lookup), using a conventional adapter and a version-correct MCP adapter.
3. Establish reviewed catalog, deterministic discovery/binding, independent authorization and normalized error/result handling. Start with approved isolated stdio or HTTP according to environment; no unsafe default remote exposure.
4. Bind one existing proposed agent/skill through trusted invocation, persist usage and evidence, test denied/invalid inputs and incomplete outcomes.
5. Add compatible second capability without core source changes; exercise the full extension gate with new agent, tool and workflow when their contracts exist. One tool demonstration alone is not NFR-EXT-001 acceptance.
6. Add approved remote deployment, controlled effects or optional extensions only after identity, recovery, consent, policy and failure tests.

The deployment platform could be an approved managed service, cloud, on-premises or hybrid; evaluate actual connectivity, SDK support and authorization. Compare MCP and direct API for interoperability, cost, latency, operational burden and security. Document 07 will own implementation sequencing.

## 16. Acceptance tests and traceability

Reuse TEST-EXT-001–003, TEST-EXT-005/006, TEST-REG-001/003, TEST-SEC-001/005, TEST-INF-004/005/006/007/008/009, TEST-WF-005/007, TEST-COM-002/004 and TEST-SKL-001/002. These existing definitions remain unchanged. INT means integration/interoperability, not intelligence. New cases below are **planned**, not passing results. See [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md).

| ID | Test stimulus | Expected behavior / reviewable evidence | Requirement links | Proposed owner |
|---|---|---|---|---|
| `TEST-INT-001` | Exercise approved modern and legacy MCP protocol paths, unsupported revision and missing optional extension | Correct version-specific behavior; incompatible version rejected or permitted fallback; no unintended retry of side effects | FR-14, FR-22, NFR-INT-001 | Integration / QA |
| `TEST-INT-002` | Discover a server with unknown, changed, duplicated or malicious tool descriptors; register approved compatible version | Quarantine mismatch; no automatic execution/registration; approved descriptors project into discovery with exact bindings | FR-14, FR-15, FR-26, FR-36 | Registry / security / QA |
| `TEST-INT-003` | Use synthetic governing evidence, version comparison and missing report specification cases through MCP and direct adapter | Equivalent normalized typed outcomes, scope and provenance; partial/conflict stays explicit; no invented specification | FR-01, FR-02, FR-07, FR-14, FR-27, FR-30 | Knowledge / integration / QA |
| `TEST-INT-004` | Enumerate or read restricted tool/resource/placement, replay stale reference after revocation, pass forged identity or wrong-audience token | Deny safely at discovery, binding, transport/backend and use as applicable; no restricted metadata or payload | FR-10, FR-20, FR-36, NFR-SEC-003 | Security / integration / QA |
| `TEST-INT-005` | Send malformed, oversized or semantically invalid parameters/output, external schema reference and injected result instructions | Schema/resource bounds and semantic checks reject invalid data; no external dereference or instruction execution; valid calculation retains provenance | FR-02, FR-19, FR-20, FR-22 | Integration / security / QA |
| `TEST-INT-006` | Timeout, cancel, disconnect or crash after an approved synthetic side effect but before recording outcome | Distinguish unknown outcome from failure; reconcile or escalate; stable action key prevents blind duplication; cancellation not rollback | FR-18, FR-19, FR-21, NFR-REL-001 | Workflow / operations / QA |
| `TEST-INT-007` | Change tool schema or disable implementation between discovery and call; use old cache or stale approved payload | Validate pinned binding and current policy; compatible approved update only; reject breaking/disabled path, invalidate affected dependencies | FR-20, FR-22, FR-26, FR-36 | Registry / integration / QA |
| `TEST-INT-008` | Optional resource, prompt, elicitation or long-running task feature requested without approved support; server returns unexpected content | Unsupported feature fails safely or uses reviewed equivalent; no unauthorized prompt execution or approval bypass; external handle scoped and reconciled | FR-14, FR-18, FR-20, FR-21 | Integration / governance / QA |
| `TEST-INT-009` | Add compatible MCP tool and conventional adapter through catalog/configuration; run existing workflow and second application fixture | No core orchestrator/existing application source edits for compatible extension; same normalized contract and isolation; source diff and regression retained | FR-14, FR-15, FR-32, FR-36, NFR-EXT-001 | Platform / QA |
| `TEST-INT-010` | Nested tool calls exhaust parent resource reservation or return partial results after provider failure | All attempts charged, bounded retry and timeout, explicit stop reason, safe trace with redacted arguments/results and no unsupported completion | FR-11, FR-19, FR-23, FR-24, NFR-OBS-001 | Operations / evaluation / QA |

For actual execution retain fixture and source versions, principal/role, approved data boundary, client/server/SDK and protocol matrix, schema and binding digests, expected/observed typed outcome, safe trace, effect receipt/reconciliation and reviewer disposition. Test negative cases independently; unauthorized exposure or mutation cannot be averaged away by high task success. No quantitative thresholds or EVD records allocated.

## 17. Open decisions and review checklist

| Existing record | Needed decision/evidence |
|---|---|
| DEC-004, ASM-009 | Approved network, identity, credential delegation, data handling and runtime availability |
| DEC-005, ADR-002/007 | Hosting and model integration choices |
| DEC-007, ADR-005 | Tool exposure inventory, MCP topology, protocol/SDK/transport matrix, conventional API choices |
| DEC-006, DEC-010 | Report specifications, action classes, consent, approvers, side effects and proactive policy |
| DEC-009, DEC-011 | Limits, compatibility thresholds, regression, disablement and migration |

- [ ] Do tool, skill, agent, workflow, backend and MCP responsibilities remain distinct?
- [ ] Is every proposed tool ID registered, with version and owner?
- [ ] Is protocol revision distinguished from SDK and project contract revision?
- [ ] Are discovery, binding, invocation and result use independently authorized?
- [ ] Are both input/output and semantic/evidence checks specified?
- [ ] Are credentials, endpoint selection, schema references and tool results treated safely?
- [ ] Do timeouts, duplicate effects, cancellation and partial outcomes preserve durable state?
- [ ] Does the synthetic scenario preserve missing requirements?
- [ ] Are complete machine-readable contracts, real fixtures and evaluation still identified as pending?
- [ ] Can a compatible tool be added without core changes, with actual test evidence eventually retained?

**Handoff to Document 06:** define concrete application objectives, versioned workflow contracts, typed task-to-tool mappings, actual report specification/validation and human-decision interfaces. Allocate additional TOOL or SPEC records only with owning contracts and update the master register. Revisit Documents 01–04 if this integration design exposes gaps. Document 05 remains a single readable draft; split it into independent subtopics if future expansion warrants it.

## External technical references (informative)

- [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) and [release announcement](https://blog.modelcontextprotocol.io/posts/2026-07-28/).
- [Modern versioning and compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning); [legacy 2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle).
- [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), [resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources), [prompts](https://modelcontextprotocol.io/specification/2026-07-28/server/prompts).
- [Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), [transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

Consulted 2026-12-10. Version-pinned sources support protocol facts, not project implementation claims. Proposed contracts and policies in this guide are original project design. Actual interoperability, security, schema conformance and deployment must be verified; no certification or operational authorization is implied.
