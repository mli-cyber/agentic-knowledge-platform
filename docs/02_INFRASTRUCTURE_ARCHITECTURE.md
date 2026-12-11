# 02 — Infrastructure and System Architecture

**Project:** Agentic Knowledge & Reporting Platform  
**Status:** Draft — design options and implementation blueprint; no product or environment selected  
**Version:** 0.4  
**Date:** 2026-12-11  
**Related:** [00 System Overview](00_SYSTEM_OVERVIEW.md) · [01 Requirements and Assumptions](01_REQUIREMENTS_ASSUMPTIONS.md) · [ADR-001 Modular Extensibility](../decisions/ADR-001-modular-extensible-agentic-architecture.md)  
**Master ID and prefix index:** [MASTER_TRACEABILITY_REGISTER.md](MASTER_TRACEABILITY_REGISTER.md)  
**Related detailed specifications:** `03_KNOWLEDGE_RETRIEVAL.md`, `04_AGENTIC_ARCHITECTURE.md`, `05_MCP_INTEGRATION.md`, `06_APPLICATION_WORKFLOWS.md`

> **Scope:** A vendor-neutral infrastructure reference architecture that can become a build specification. This document explains logical components, interfaces, data flows, security boundaries, deployment choices, and verification. Example technologies, manifests, and numbers are illustrative—not a deployment plan, product selection, benchmark result, authorization, or statement of compliance. Only synthetic / explicitly approved material belongs in the development repository.

## Reader guide: codes and engineering shorthand

The [Master Identifier and Terminology Guide](MASTER_TRACEABILITY_REGISTER.md) expands project identifier prefixes, their middle category codes, numeric suffixes, statuses, and general engineering acronyms. `TEST-INF-004` means **Test Case / Infrastructure / 004** (planned, not executed); `NFR-DATA-001` means **Nonfunctional Requirement / Data Provenance / 001** (proposed). `ADR-002` through `ADR-007` are **proposed Architecture Decision Record numbers**, not accepted decisions. The `02` in the filename is the **guide chapter number**, and `v0.2` is the **document revision**.

In this guide **SLO** = service level objective; **RPO** = recovery point objective; **RTO** = recovery time objective; **ATO** = authorization to operate; **HA** = high availability; **POC** = proof of concept; **ACL** = access control list; **SDK** = software development kit; **IaC** = infrastructure as code; **WAL** = write-ahead log. All other technical acronyms are expanded in the master guide.

## Scope of this guide versus the later technical guides

This document owns **service boundaries, deployment units, dependencies, trust zones, operational requirements, integration paths, and infrastructure acceptance**. It intentionally describes vector retrieval, agents, and MCP only far enough to identify their infrastructure needs:

| Guide | Single authoritative place for detailed behavior |
|---|---|
| **02 — Infrastructure Architecture** (this file) | Physical/logical topology, runtime dependencies, availability, deployment profiles, platform evaluation |
| **03 — Knowledge Retrieval** | Document models and status dimensions, chunking, embeddings, vector/lexical indexing algorithms, hybrid ranking, citations and retrieval experiments |
| **04 — Agentic Architecture** | Agent role contracts, planning policies, worker delegation, autonomy, model routing, execution state semantics |
| **05 — MCP Integration** | MCP wire/protocol version, discovery, tool/resource schemas, authentication/consent, server implementations, compatibility |
| **06 — Application Workflows** | User and event journeys, detailed state machines, handoffs, report requirements and human decisions |

**Rule:** If a later specialized guide changes an interface or behavior that affects infrastructure, update the relevant dependencies and tests here rather than maintaining two divergent normative definitions.

## 1. Objective and engineering principles

The platform must support three primary applications—governed knowledge discovery, analytical support, and controlled report generation—and accommodate new agents, MCP capabilities, tools, and workflows without substantial changes to the core orchestrator (accepted project direction in **ADR-001**).

**Engineering principles**

1. **Capability before product:** Specify interfaces, behaviors, constraints, and tests first; compare Foundry, approved cloud, on-premises, and hybrid options later.
2. **Separate control plane from data plane:** Policies, configuration, authorization, capability registration, and workflow definitions are separate from document storage, embedding/search, and processing.
3. **Durable state over model memory:** Workflow transitions and approval decisions live in persistent systems of record—not the LLM context window.
4. **Original sources are authoritative evidence:** Files, source IDs, effective dates, stewardship, and lineage are preserved independently of derived chunks/embeddings/summaries.
5. **Least privilege at every boundary:** The application and tools enforce user and data scope independently of an agent's prompt, plan, or self-asserted permissions.
6. **Deterministic when possible:** Use software services for arithmetic, hashing, indexing, schema checks, approval enforcement, and document rendering; use LLM agents for bounded adaptive reasoning where tested value is demonstrated.
7. **Portability with explicit tradeoffs:** Stable contracts are an objective; deployment/identity/compliance details may require environment-specific adapters.
8. **Observe and evaluate:** Record source/version, workflow, tool, model, retrieval and validation identities and outcomes while applying privacy/retention policy.

### 1.1 Technology-selection status

**Agreed project direction:** The architecture explicitly includes **an embedding/vector retrieval capability**, lexical search, standardized **MCP interfaces**, governed document storage, bounded agent workflows, and traceable report generation.

**Not selected:** Specific cloud/platform, container orchestrator, workflow engine, LLM, embedding model, vector database, lexical engine, graph store, MCP SDK/runtime, identity provider, UI framework, or language.

**Important:** A vector *database/index* is a required logical capability. That does not yet require buying or running a separate vector-database product; an approved database with vector indexing may satisfy it. MCP is a required integration capability but is **not** a mandatory network hop for every internal service call.

## 2. Reference architecture and trust boundaries

The diagram describes target logical subsystems and their communication. It is not one physical pod/container per box. The minimum viable profile is a scoped subset; physical deployment follows approved isolation, dependency and recovery requirements. A common process or database does not eliminate trust boundaries.

```mermaid
flowchart TB
  subgraph ACCESS[Access boundary]
    USER[Authorized user] --> UI[UI / application API]
    UI --> ID[Verified identity + access policy]
  end
  subgraph CONTROL[Control and workflow boundary]
    ID --> ROUTE[Request routing]
    ROUTE --> ORCH[Orchestrator: select + coordinate]
    ORCH --> PLAN[Planning agent: propose bounded steps]
    PLAN --> ORCH
    ORCH --> ENGINE[Durable workflow engine: transitions + retries]
    ENGINE <--> STATE[(Transactional workflow + approval state)]
    ENGINE --> APPROVE[Human approval task service]
    ENGINE --> AGENT[Agent worker pool]
    ENGINE --> INGEST[Document / report jobs]
    ORCH --> CAP[Versioned agent / tool / workflow catalog]
  end
  subgraph CONNECT[Integration and service boundary]
    AGENT --> MCP[MCP host/client integration]
    MCP --> MCPS[Approved MCP server / tool gateways]
    AGENT --> DIRECT[Approved internal API]
    MCPS --> SVC[Backend services + resource authorization]
    DIRECT --> SVC
    INGEST --> SVC
  end
  subgraph DATA[Governed storage boundary]
    SVC --> ORIGINAL[(Immutable originals)]
    SVC --> META[(Metadata + authority registry)]
    SVC --> VECTOR[(Vector index)]
    SVC --> LEXICAL[(Lexical index)]
    SVC --> REPORT[(Report specs + artifacts)]
    SVC --> GRAPH[(Optional structured / graph data)]
  end
  subgraph MODEL[Approved model execution boundary]
    AGENT --> LLM[LLM gateway / model endpoint]
    SVC --> EMBED[Embedding gateway / endpoint]
  end
  POLICY[Security / secrets / identity controls] -. enforce .-> ID
  POLICY -. enforce .-> MCPS
  POLICY -. enforce .-> SVC
  OBS[Telemetry / evaluation / audit] -. monitor .-> ENGINE
  OBS -. monitor .-> SVC
  OBS -. monitor .-> LLM
```

### 2.1 Understanding the diagram

- **Control plane:** Registration/versioning of agents, tools, workflows, report specifications; permissions, configuration, approvals, deployment policy. The orchestrator coordinates work while a separate durable workflow responsibility persists transitions; these may be co-hosted.
- **Execution/data plane:** User requests, worker jobs, searches, document parsing, model inference, tool execution, generated drafts.
- **Security plane (cross-cutting):** Identity, policy decision/enforcement, secrets, network controls, audit, handling and retention restrictions.
- **Observability/evaluation plane (cross-cutting):** Runs, step results, model/tool usage, source freshness, performance metrics, controlled test evidence.
- **Model gateways:** Isolate the application from a particular LLM or embedding provider, but do not remove the need to validate model capability, data-handling agreements, version compatibility, and cost.

**Trust boundaries are independent from network placement.** A service located on the same private subnet or inside the same platform is not automatically authorized to read another user's workspace or invoke a privileged MCP tool.

## 3. Component responsibilities and proposed interfaces

| Logical component | Responsibilities / stored state | Example interface (illustrative) | Requirement IDs |
|---|---|---|---|
| User UI / API gateway | Sessions, validated user requests, upload initiation, progress/approval views | `POST /v1/tasks`, `GET /v1/tasks/{id}` | FR-10, FR-24 |
| Identity + policy service | Principal identity, tenant/workspace, roles, purpose/scope, action/resource decisions | `authorize(principal, action, resource, context)` | FR-10, FR-20; NFR-SEC-001 |
| Planning agent / planning function | Propose task decomposition or next research steps using permitted context; cannot authorize actions | `propose_steps(goal, allowed_capabilities)` | FR-15, FR-19–21 |
| Orchestrator | Resolve declared workflow/agent/tool contracts, coordinate allowed steps, dispatch and escalate | `start_workflow(definition_id, input, verified_principal)` | FR-15–17 |
| Durable workflow engine | Own execution transitions, leases/checkpoints, retries, human waits, cancellation/recovery, and side-effect coordination | `advance(run_id, transition, validated_result)` | FR-16, FR-18–19 |
| Durable workflow store | Transactional run/step state, checkpoints, idempotency keys, approval waits | Transactional state interfaces | FR-18; NFR-REL-001 |
| Capability discovery projection | Authorized view of owning agent, skill, tool and workflow catalogs; not an additional registry | `discover_capability(scope, version)` (04.10 owns semantics) | FR-13–16, FR-22, FR-26, FR-32, FR-36 |
| MCP integration | Connect host/client to approved servers; discover authorized tool descriptions, validate calls/results | MCP tool/resource protocol operations | FR-14, FR-20 |
| Document ingestion | Immutable original, malware/file validation, parsing/OCR, page/table extraction, provenance | `ingest(document, workspace)` | FR-03, FR-04 |
| Document/authority registry | Canonical identity/version, placement-specific policy links and scoped temporal authority decisions; current access from trusted policy, not hash or index metadata | `resolve_document_authority(query, as_of)` (03 owns semantics) | FR-01, FR-06 |
| Retrieval gateway | Metadata/access/authority filters, lexical + vector retrieval, fusion/rerank, evidence assembly | `retrieve(query, authorized_scope, policy)` | FR-02, FR-07 |
| Vector index | Embeddings, model-space ID, chunk-to-document references, similarity/filters | `upsert_vectors`, `search_vectors`, `delete_by_document_version` | FR-07; NFR-DATA-001 |
| Lexical index | Term/postings, searchable fields and permitted filters | `index_passages`, `search_lexical` | FR-07 |
| Report specification service | Versioned templates, mandatory fields, rules, source governing versions | `get_report_spec(type, effective_date)` | FR-08, FR-09 |
| Reporting/validation services | Deterministic checks, editable draft rendering, evidence links, approval rules | `validate_report`, `render_draft` | FR-08–09, FR-21 |
| Artifact store | Exported drafts, review states, approved outputs and their immutable lineage | `store_artifact`, `get_artifact` | FR-11 |
| Monitoring and evaluation | Metrics, event traces, evaluation cases/versions, failure categories | `record_event`, test-run pipeline | FR-11–12; NFR-EVAL-001 |

**Contract boundary:** External routes are conceptual; authorization and tenant context should be derived from verified identity and service context, not trusted because they appear as client-supplied JSON fields. Detailed request/response schemas belong in later documents and `contracts/` once selected.

## 4. Runtime and deployment units

Target logical capabilities, the minimum viable profile and the selected physical deployment are distinct views. The following workloads describe concerns, not a required count of independently deployed services.

### 4.1 Minimum independent workloads

| Workload | Typical characteristics | Isolation/deployment note |
|---|---|---|
| Web/application API | Interactive, network-facing, comparatively short-lived requests | Stateless where possible; request admission/rate limits |
| Orchestration / workflow engine | Durable, stateful coordination; scheduled and event triggers | Persist state and ownership; restart-safe behavior |
| Agent workers | Model/tool calls, variable response time and resource use | Per-tool permissions, run budgets, worker pools |
| Ingestion workers | CPU/memory-intensive parsing/OCR and indexing | Asynchronous jobs; antivirus/file validation; resource limits |
| Search services | Lexical/vector queries and metadata filtering | Separate scaling from ingestion; authoritative ACL filters |
| Storage/data services | Transactional metadata/state and original artifacts | Backup, retention, versioning, least-privilege access |
| MCP server/gateway workers | Tool authorization, input validation, backend adapters | Distinguish read-only from mutating capability scopes |
| Model/embedding endpoints | LLM inference/embeddings, possibly accelerator-bound | Approved endpoint and data residency policy; concurrency controls |
| Validation/report rendering | Schema/rule validation, formatting, export generation | Sandboxed generation, deterministic report status transitions |
| Observability services | Metrics, audit records, traces, evaluation fixtures | Redaction, restricted viewers, retention policy |

A **small prototype may co-host several workloads** to reduce overhead, as long as trust boundaries remain enforced. Production may require separate processes, pools, containers or hosts, depending on load and authorization.

### 4.2 Minimal reference implementation and deployment profiles

**Purpose:** Make the logical architecture buildable and testable while keeping vendor and topology choices open. The minimal reference implementation is a **proposed design**, not a selected stack or proof that production security controls exist.

The following are logical deployment concerns across the roadmap, not all mandatory for the first profile. Evaluate a cohosted modular core first: one application API/CLI, one trusted durable execution controller, one transactional metadata/state engine with separate logical ownership where policy permits, a worker only when needed, one actual MCP client/server pair by M2.3 and governed original artifacts. Model/embedding endpoints and physical isolation depend on approved environment. Do not add a broker, graph store, dedicated memory store or separate process per agent merely for logical modularity. [07 §§2–3.1](07_IMPLEMENTATION_ROADMAP.md) owns the recommended, unselected A-then-B sequence.

| Deployment unit | Responsibilities | Proposed prototype grouping |
|---|---|---|
| **UI/API application** | Authenticated requests, uploads, status and citations | One app process |
| **Workflow controller** | Orchestrator, durable state transition engine, bounded agent dispatch, human checkpoint handling | One service with explicitly separated modules |
| **Worker process** | Model/tool execution, later document parsing/index jobs and report validation | Optional bounded worker when needed; live upload/OCR deferred from A/B |
| **MCP tool server** | At least one registered read-only knowledge tool with schema and permission checks | Independent process to prove interoperability and authorization |
| **Persistence** | Original files, metadata/authority, transactional workflow state, report artifacts | Co-hosted stores only if compatibility and security controls allow |
| **Retrieval services** | Real lexical index and vector index tied to the same source IDs | Can share one database engine if it supports both contracts |
| **Model adapters** | Approved LLM and embedding endpoints; stable model/index version records | Provider-neutral interfaces; actual endpoints TBD |
| **Audit/test harness** | Trace correlation, negative access tests, restart/replay and extension test | Test runner and restricted telemetry |

**Architectural invariant:** Even if one developer process hosts several functions, their contracts, authorization boundaries, state ownership and tests remain distinct. The presence of a standalone MCP server is useful to verify an actual MCP client-server integration; it is not necessary to route every backend operation through MCP.

#### Profile A — Feasibility prototype

- **Goal:** Demonstrate one selected authorized synthetic profile at a time; the recommended A uses pre-ingested selected-pair comparison, then B controlled report draft. DEC-001 remains open. Fixture creation is not delivery of ingestion.
- **Footprint:** Minimal processes; co-host workloads where safe; a real durable state mechanism, lexical/vector indexes, and one MCP server/client pair.
- **Autonomy:** Bounded user-triggered read-only research and draft preparation; explicit test approvals.
- **Operations:** Basic logs/test traces, deterministic fixtures, reproducible setup/reset and negative permission tests; no claim of HA or authority for sensitive data.
- **Exit proof:** Scoped citation integrity, permission rejection, restart/recovery and independently accepted profile outcome at the applicable M2–M4 gate. Compatible new capability and second manifest demonstration remain M5 under 07, not a prerequisite to the first profile. Full ingestion, discovery, promotion, release and proactive effects excluded initially.

#### Profile B — Production-capable deployment candidate

- **Goal:** Support an approved workload after architecture, security and operational review.
- **Footprint:** Separately scalable/isolated workers and stores **where justified** by load and trust zones; queue/backpressure; approved model/network interfaces.
- **Autonomy:** Only expressly enabled workflow classes and tool scopes; authenticated reviewer actions for side effects.
- **Operations:** Backups/restores, alerts, retention/deletion, secrets/credential rotation, change approvals, capacity tests, rollback, disaster recovery and incident response.
- **Exit proof:** Signed-off performance/security thresholds and environment authorization, verified operational runbooks and representative failure tests.

**Not a mandate:** The profiles describe required qualities, not two fundamentally different codebases. A feature may be developed under Profile A and promoted only after satisfying Profile B's separately approved controls.

### 4.3 Asynchronous processing

Large file extraction, OCR, embedding, corpus reindexing, long-running agent research, and complex report generation should normally run as jobs rather than blocking interactive web requests.

Proposed flow:

```mermaid
flowchart LR
  Request[Upload / task request] --> API[Validate and authorize]
  API --> Outbox[(Transactional outbox / job record)]
  Outbox --> Queue[Durable queue]
  Queue --> Worker[Worker with idempotency check]
  Worker --> State[(State and provenance DB)]
  Worker --> Store[(Artifacts / indexes)]
  State --> Status[Progress / results API]
```

**Delivery semantics:** Treat workers as *at-least-once* unless infrastructure proves otherwise. Use idempotency keys and transactional state checks for state changes; do not assume that a queue acknowledgement makes an external side effect exactly once. Reconcile partial failures and use an outbox/compensation pattern when appropriate.

## 5. Data stores and persistence

We expect **multiple logical storage roles**; they may be deployed on shared physical infrastructure when compatible.

| Store | Data grain | Why it exists | Key governance rule |
|---|---|---|---|
| Original document/object store | Raw file + immutable version | Recover source of truth and reproduce extraction | No silent overwrite; access and retention constraints |
| Metadata/authority registry | Document identity/version, owners, ACL, effective dates | Decide governing status independent of semantic similarity | Official approval required to change authority |
| Extraction/passages | Sections, pages, tables, coordinates where supported | Reliable citations and reprocessing | Link to immutable source version and extraction run |
| Vector database/index | Chunk embedding + embedding-space ID + metadata links | Semantic nearest-neighbor retrieval | No mixing unknown or incompatible embedding spaces |
| Lexical index | Tokens/fields/postings + doc/chunk IDs | Exact terms, numbers, identifiers, rare acronyms | Permission filter on query and returned evidence |
| Structured SQL/graph (optional) | Canonical entities, typed attributes/relationships | Structured filters, joins, dependency queries | Document evidence and lifecycle of derived claims |
| Workflow state | Workflow/step state, approval tasks, retries | Resume/recover/coordinate long jobs | Strong transactional semantics and auditing |
| Task memory | Approved summaries, decisions, context references | Continue authorized work across turns | Isolated scope, provenance, retention, revocation |
| Report/approval artifacts | Inputs, spec versions, generated drafts and approvals | Reproduce and review products | Explicit publication state; immutable released history |
| Telemetry/evaluation | Redacted events, test case definitions, scores | Diagnose failures and regressions | Retention and access policy, no uncontrolled log content |

### 5.1 Vector database requirements — logical contract

A vector index implementation must support, to the extent validated for selected use cases:

- Embedding **model identity, dimensionality, preprocessing and version** as a stable `embedding_space_id`; a change in these properties may require re-embedding and reindexing.
- Identifiers: `document_id`, `document_version_id`, `passage_id`, `extraction_run_id`, `index_generation_id`, `workspace_id`, plus normalized access and authority metadata where safely represented.
- Atomic or safely reconciled **upsert**, **delete/tombstone**, version-aware reindex, and ability to rebuild from persisted source and extraction artifacts.
- Query with **server-enforced authorization scope and metadata filters**; never return sensitive metadata before access filtering.
- Consistent retrieval of passage text and precise original locators from a separate authoritative extraction store.
- Auditable index lineage, corruption/orphan detection, and a recovery strategy when embeddings or metadata are missing.
- Index/embedding migration: build a new generation, run evaluation, switch controlled traffic, then retire obsolete generation only after review.

**Candidate products, not selections:** PostgreSQL + pgvector, Qdrant, Chroma, other approved vector services or platform-native indexes. Compare filtering correctness, index freshness, operational effort, performance under realistic corpus size, update/delete behavior, SDK/API portability, backup and isolation.

### 5.2 Lexical + vector hybrid retrieval

The retrieval gateway, not an LLM alone, enforces candidate eligibility:

1. Authenticate caller; resolve allowed workspaces, source classes, and authorized actions.
2. Determine task purpose, applicable date/report specification and **governing source filters**.
3. Run lexical and vector retrieval, optionally structured data retrieval, only over authorized records.
4. Fuse/rerank candidates using a documented policy; do not elevate obsolete but similar guidance over approved applicable guidance.
5. Resolve each result to source/version/passage and verify access again before presentation.
6. Assemble context with evidence budget, deduplication and citation identifiers; mark unsupported or conflicting findings.
7. Record retrieval/configuration/index generations for reproducible evaluations.

**Correctness warning:** Vector similarity score is not an authority score; a high-dimensional vector index does not substitute for an approved reference lifecycle or deterministic permission checks.

## 6. Document ingestion infrastructure

```mermaid
flowchart LR
  Upload[Approved source / upload] --> Quarantine[Validate / scan / scope]
  Quarantine --> Original[Store immutable original]
  Original --> Extract[Parse / OCR / table extraction]
  Extract --> Identity[Identity / metadata / duplicate checks]
  Identity --> Passages[Canonical page/section passages]
  Passages --> Lexical[Lexical indexing]
  Passages --> Emb[Embedding jobs]
  Emb --> Vector[Vector indexing]
  Identity --> Registry[Authority and version registry]
  Registry --> Quality[Processing / coverage checks]
  Vector --> Quality
  Lexical --> Quality
```

### 6.1 Separate lifecycle dimensions — do not combine them into one status

A single document can be **successfully indexed** and **historically superseded** at the same time. These are different properties and must not share a single exclusive status enum.

| Dimension | Example status values (proposed) | Governing component |
|---|---|---|
| **Ingestion / extraction state** | `RECEIVED`, `VALIDATED`, `EXTRACTING`, `EXTRACTED`, `PARTIAL`, `FAILED`, `QUARANTINED` | Ingestion pipeline |
| **Index generation state** | `NOT_INDEXED`, `INDEXING`, `INDEXED`, `PARTIAL`, `STALE`, `FAILED` | Lexical/vector index jobs (potentially separate per index) |
| **Reference authority state** | `UNREVIEWED`, `PENDING_APPROVAL`, `APPROVED_CURRENT`, `SUPERSEDED`, `RETIRED`, `REJECTED` | Designated reference authority, **not** indexing software |
| **Access / retention state** | Independent ACL, handling markings, revocation and retention/disposition fields | Verified policy and data owners |

**Example:** A prior approved SOP could be `EXTRACTED` + `INDEXED` + `SUPERSEDED`. It remains searchable to authorized users for historical comparison, but cannot silently govern a current report. A new upload could be `PARTIAL` + `NOT_INDEXED` + `UNREVIEWED`; the interface must expose its processing gaps.

[Document 03 §§5, 9.5, 12](03_KNOWLEDGE_RETRIEVAL.md) owns the detailed lifecycle dimensions, temporal authority, source identity and invalidation semantics; implementation schemas and policy remain subject to review. The infrastructure concern here is to persist each dimension independently, make state changes transactional/auditable, and propagate access and authority changes to derived indexes/caches.

**Mandatory operational rule:** Never silently present partially extracted or stale-index documents as fully processed/current.

- Support retries at the affected stage, with source/version and extraction-run IDs.
- Assess PDFs by page and extraction method; preserve tables, headings and locators where available.
- Separate *candidate semantic duplicate/revision matches* from immutable exact-hash duplicates.
- Reindex after version approval, re-extraction, embedding changes, ACL changes or deletion requests as applicable.
- Reconcile original inventory → passage table → lexical entries → vector entries; missing/unmatched rows must be reportable.
- Establish limits for file type, size, decompression, malicious content and processing budget before opening user-supplied files.

The detailed document model, OCR policy, chunking, embedding-space migration, and retrieval evaluation belong in `03_KNOWLEDGE_RETRIEVAL.md`.

## 7. MCP integration architecture

### 7.1 Distinct responsibilities

**MCP host:** The AI application that owns the user experience and integrates the model and tool connections.  
**MCP client:** A connection from the host to one MCP server.  
**MCP server:** Exposes permitted tools, resources, and/or prompts through a supported version of the protocol.  
**Backend service:** Implements the real action and enforces permissions; it may expose MCP and conventional APIs.

MCP can provide interoperable tool access and context exchange; **it does not itself provide orchestration, document storage, vector search, workflow durability, or automatic authorization**.

### 7.2 Initial proposed capability domains

| MCP domain | Candidate tools or resources (names illustrative) | Operational boundary |
|---|---|---|
| Knowledge | `search_documents`, `get_passage`, `resolve_authoritative_version` | Read-only, per-source authorization |
| Document | `compare_versions`, `get_extraction_status`, `list_related_documents` | May require workspace-scoped jobs |
| Structured data | `query_records`, `aggregate_metrics` | Parameterized/validated query plans, never unrestricted SQL from model |
| Reporting | `get_report_spec`, `validate_draft`, `render_draft` | Draft-only until authorized release |
| Workflow | `get_run_status`, `request_human_decision` | Approval authority independent of model |
| Optional domain-specific | Geospatial/source-monitoring/integration tools | Enabled after use-case and security approval |

### 7.3 Interface and transport selection

For each MCP endpoint, specify:
- Protocol revision and SDK interoperability to be tested; **do not assume latest protocol features are available in the target runtime**.
- Supported transport and network location (for example, local process `stdio` or supported remote HTTP transport); remote transport exposure requires authentication, origin/host validation as applicable, TLS and network controls.
- Tool schema, descriptive metadata, input and output size limits, resource URIs, error taxonomy, timeout, cancellation and retry rules.
- User identity propagation: the service must validate authorized identity, delegation scope and resource/action permission; avoid a privileged shared service account acting without caller-specific policy.
- Side-effect policy: read-only, write-to-draft, or privileged action; idempotency and explicit approval handling.
- Version compatibility strategy: safe additions, breaking schema changes, disabled/retired tools, client-server contract tests.
- Untrusted results: normalize and label tool output as data; never allow retrieved content to rewrite system policy.

**Proposed default:** Expose interoperable *domain capabilities*, not one MCP server per agent or one tool per model prompt. Keep direct/internal APIs for hot paths or trusted services where MCP adds no value.

### 7.4 Example capability descriptor (illustrative JSON, NOT an MCP wire schema)

```json
{
  "capability_id": "example-unallocated-tool",
  "name": "search_documents",
  "contract_version": "0.1.0",
  "interface": "mcp-tool",
  "side_effect": "read",
  "inputs": ["query", "filters", "limit"],
  "effective_permissions": "derived_from_verified_caller_and_resource",
  "timeouts_ms": {"request": 30000},
  "output": ["passage_id", "document_version_id", "locator", "text"],
  "status": "proposed"
}
```

The sample's name, timeout, identifier and fields are **illustrative only**. [Document 05](05_MCP_INTEGRATION.md) now allocates seven proposed tool contracts, including TOOL-KNOW-001 (`retrieve_evidence`), and defines the common invocation/result and compatibility design. [Document 05.02](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md) now includes candidate normalized schemas for all seven tools; implementation and semantic/runtime validation remain pending. The published MCP 2026-07-28 revision uses per-request metadata rather than the legacy initialization handshake; see [05.01](05_MCP_INTEGRATION/05.01_MCP_PROTOCOL.md) for version-specific references. No protocol session is authoritative workflow state.

### 7.5 Modular tool integration boundary

[05.03](05_MCP_INTEGRATION/05.03_TOOL_REGISTRY.md) owns one-to-many contract/implementation bindings, [05.04](05_MCP_INTEGRATION/05.04_SERVER_ARCHITECTURE.md) owns logical server groups and external onboarding, and [05.05](05_MCP_INTEGRATION/05.05_TOOL_EXECUTION.md) owns normalized invocation, compatible substitution and scoped external handles. Infrastructure supports durable request/attempt/effect and handle records, conditional state revisions, current policy checks and recoverable dispatch. Initial cohosted and isolated local MCP profiles remain candidates; do not require six physical servers or a separate skill engine. Reconcile uncertain effects before retry or substitution. See planned TEST-INT-014–TEST-INT-019 in 05.08 and the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md). No platform or deployment selection is implied.

## 8. Agent, workflow, and model runtime

### 8.1 Separation of planning, orchestration, and durable execution

Three logical responsibilities should remain distinct even if deployed in one process:

| Responsibility | Owns | Does **not** own |
|---|---|---|
| **Planning agent / planning service** | Task decomposition, proposed next actions, evidence-seeking strategy, and proposed adaptive branches | Identity/authorization decisions, permanent workflow state, approval granting |
| **Orchestrator** | Routing and coordination according to registered workflow, agent and capability contracts; invoking permitted work | Database transaction semantics or permission expansion based on model instructions |
| **Durable workflow engine** | Authoritative run state machine, timers/leases, retries, pause/resume, cancellation, idempotency and reconciliation of side effects | Semantic truth of source documents or open-ended model reasoning |

**Illustrative handoff:** A user starts `WF-RPT-001` → the workflow engine persists `CREATED` with verified initiating identity → the orchestrator asks an allowed planner for steps → the planner proposes retrieval and validation → the orchestrator resolves approved tools → the engine records each execution and outcome → a required human approval moves the run into `WAITING_FOR_APPROVAL` → an authenticated reviewer, not the model, authorizes any controlled transition.

**Ownership principle:** Persisted workflow/approval state is not stored solely in prompts, local memory, or MCP task handles. MCP asynchronous capabilities, where used, are integrations into this lifecycle and do not automatically replace our own workflow state policy. Formal transitions and retry semantics belong in **Document 04** and **Document 06**.

### 8.2 Orchestration contract

Use [04.04](04_AGENTIC_ARCHITECTURE/04.04_ORCHESTRATION.md) for durable run/task/graph state, transition, retry, lease/fencing, waiting and budget semantics, [05.05](05_MCP_INTEGRATION/05.05_TOOL_EXECUTION.md) for logical operation, attempt/handle/effect and normalized result records, and [06.02](06_APPLICATION_WORKFLOWS/06.02_WORKFLOW_CONTRACTS.md) and [06.08](06_APPLICATION_WORKFLOWS/06.08_HUMAN_DECISIONS_AND_OUTPUT_LIFECYCLE.md) for business predicates, decisions and artifact lifecycle. Do not maintain a second state enumeration or separate orchestration authority here.

| Logical owner | Trusted persistence and boundary |
|---|---|
| Workflow engine (04.04) | One authoritative current run/task/graph revision and accepted-artifact transition owner; compare-and-set, reservations, deduplication, durable dispatch, fencing and recovery. Agents propose; no direct trusted-state write. |
| Tool gateway (05.05/05.06) | Exact attempt admission, normalized observations, operation/effect receipts and scoped handles. Cannot advance the workflow by itself. |
| Knowledge service (03) | Original/version/placement/extraction identity, authority history, retrieval snapshots, evidence mapping and invalidation. No workflow-transition or source-promotion permission inferred from retrieval. |
| Application (06) | Reviewed business rules, required outcomes, scoped checkpoint and output predicates. Trusted controller commits state using validated artifacts/decisions, not model flags. |
| Identity/policy and designated authority | Current caller/resource/action permission, independent approved source decisions and human decisions where required; no historical snapshot or restored credential grants current access. |

Cohost these modules and separate logical tables/schemas where feasible and permitted; one store is a candidate, not a cross-boundary trust grant. For local acceptance, atomically check current graph/task revision, exact admitted attempt/binding, accepted artifact digest, applicable authorization/dependencies and budget before committing the transition, or use a reviewed equivalent with fencing and denial on uncertainty. External policy/effects require defined freshness and commit/reconciliation semantics; no distributed atomicity or exactly-once claim. Review races with revocation, cancellation, stale workers, late results, and retries before exposure. Keep protected observations distinct from accepted current artifacts. Detailed schemas and transaction design remain DEC-004/005/007 and M1/M2 work, not selected here.

Agent autonomy does not expand authorization. Proactive execution requires a separately approved event source, scope and policy; no silent publication, source promotion, waiver or cross-boundary action.

### 8.3 Model and embedding gateway

Use a provider/endpoint adapter contract (not a mandated vendor):

- **LLM:** `generate(messages_or_task, model_id, context_policy, output_schema, budget)`.
- **Embedding:** `embed(passages, embedding_space_id)`, with recorded model, dimension and processing policy.
- **Policy enforcement:** Permitted model endpoint, data classification, logging/retention behavior, rate and cost limits, secret management.
- **Trace evidence:** Model ID/version, prompt-template version, context source IDs, output/validation status, token usage where exposed.

Model fallback is an **evaluated feature**, not automatic substitution: a different model may change embeddings, behavior, prompt compatibility, output format, cost, or permitted data boundary.

### 8.4 Task memory versus knowledge

- Conversation state: short-lived user interaction details, subject to privacy controls.
- Durable task state: accepted user decisions, pending actions, evidence/source references and progress; resumable and permission-scoped.
- Long-lived reference knowledge: original documents and approved versions, not model parameters.
- Index/cache: derived retrieval representations with rebuild, expiry, deletion and invalidation rules.

The scope and retention of memory need authorization and explicit user/workspace isolation; the system should not persist private user content merely because an LLM summarized it.

### 8.5 Candidate communication, scheduler and shared task infrastructure

Support the logical interfaces in [04.04 Orchestration](04_AGENTIC_ARCHITECTURE/04.04_ORCHESTRATION.md), [04.05 Agent Communication and Collaboration](04_AGENTIC_ARCHITECTURE/04.05_AGENT_COLLABORATION.md) and [04.02 Skills](04_AGENTIC_ARCHITECTURE/04.02_SKILL_ARCHITECTURE.md). The initial profile can cohost a typed communication service, scheduler, reviewed agent/skill catalog and versioned task artifact store with the durable engine, using a transactional store and recoverable dispatch. Do not assume a separate message broker, memory database, process per agent, or external network protocol is required.

| Logical persistence/dispatch concern | Required candidate behavior |
|---|---|
| Message admission and delivery | Authenticated sender, eligible recipient, correlation/causation, deduplication, schema revision, expiry and safe outcome; no permission grant by payload |
| Task graph and ready queue | Committed dependencies, per-task waiting, resource reservations and compatible capability version; independent branches can continue |
| Task artifact store | Scoped versioned artifacts, conditional writes, provenance, dependency invalidation and current read/write permissions |
| Agent/skill/app catalogs | Reviewed compatible version bindings and environment enablement; configuration does not confer authority |
| Recovery and isolation | Persist intent/result, reconcile duplicates/stale workers, cap queue and fan-out, deny restricted transfer and enforce policy on replay |

Use durable outbox/transaction-backed dispatch or an equivalent verified mechanism where asynchronous delivery is needed. Delivery acknowledgments are distinct from task completion. Compare cohosted and distributed profiles on isolation, recovery, latency, load and operational complexity. An external Agent-to-Agent (A2A) adapter is a later candidate subject to separate trust and interface evaluation. Document 04.05 owns message semantics; actual backend tool interfaces belong in Document 05. Existing approved scope and operational decisions remain open.

Relevant proposed requirements: FR-31–FR-35; planned tests TEST-COM-002/003, TEST-WF-009, TEST-SEC-005 and TEST-EXT-005. See the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) and [04.09](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md). No new infrastructure product or deployment decision is adopted.

### 8.6 Capability discovery and binding infrastructure

The [04.10 Unified Capability Discovery interface](04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md#6-unified-capability-discovery) is a logical read-only projection over canonical agent, skill, tool and workflow catalogs. An initial implementation may use reviewed configuration and deterministic metadata queries in the existing runtime. Preserve catalog version, authorization and environment enablement; filter sensitive descriptors before exposure, and resolve exact compatible dependencies at binding. Catalog caches are not authority; invalidate or recheck stale entries and current disablement before execution. Do not create an additional physical database or independent skill engine solely for this abstraction.

Durable execution separately tracks admitted requests, delivery attempts, tasks, result validation, graph revision and accepted artifacts. Persist deduplication identities and payload digests with recoverable task admission. Detect blocking cycles and continue independent ready work. Detailed semantics belong to [04.04](04_AGENTIC_ARCHITECTURE/04.04_ORCHESTRATION.md) and [04.05](04_AGENTIC_ARCHITECTURE/04.05_AGENT_COLLABORATION.md). Proposed FR-36 and planned TEST-REG-003, TEST-COM-004 and TEST-COM-005 resolve through the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md). Technology and deployment selection remain open.

## 9. Security architecture and data-boundary controls

This is a **design baseline**, not an ATO/security approval or a complete security control implementation.

### 9.1 Security control placement

| Boundary / threat | Control responsibility | Required validation |
|---|---|---|
| User → UI/API | Strong identity, session protection, input quotas, upload policy | Rejected unauthorized session / upload tests |
| UI → orchestrator | Authenticated principal and constrained workflow initiation | Unauthorized workflow cannot start |
| Orchestrator → agent | Scoped run identity, action allowlist, budget, delegated context | Agent cannot request broader capability by prompting itself |
| Agent/MCP → tool service | Caller-specific authorization, schema checks, rate and side-effect policy | Tool enumeration/execute deny tests |
| Retrieval → metadata/index | Access filters at discovery, candidate generation and returned source content | No unauthorized filenames, hit counts, snippets or vectors leaked |
| Model endpoint | Approved data handling, encrypted channel, endpoint policy | Restricted data does not leave permitted boundary |
| Queue and state | Service principals, message integrity, idempotent side effects | Replay cannot double-approve or double-publish |
| Output/export | Explicit access and classification/marking checks, review status | Draft cannot be misrepresented as released |
| Logs/traces | Sensitive-value filtering, access control, retention and audit completeness | Traces useful without exposing protected content |

### 9.2 Threat scenarios to design and test

1. **Prompt injection:** An uploaded document instructs an agent to call a forbidden tool; document content is handled as data, and backend permission rejects the action.
2. **Tool-result injection:** A tool response impersonates system or approval instructions; the orchestrator treats it as untrusted content.
3. **Confused deputy:** A service has privileged credentials but the user lacks access; resource-level authorization must check the end principal and effective delegation.
4. **Cross-workspace leakage:** Similarity search over mixed tenants returns hidden metadata or rankings; enforce per-principal filtering before result exposure.
5. **Index staleness:** Enforce current authorization independently of index freshness at discovery, dispatch, evidence use, acceptance and output. Authority supersession changes applicable governing scope, not current access by itself. See 03 §9.5 and 05.06; deny when required policy currency cannot be established.
6. **Replay/duplicate side effects:** Retries never silently create duplicate approvals, publication records, or destructive actions.
7. **Sensitive logs and caches:** Traces, prompts, embeddings and generated reports must obey classification, retention and export policy.
8. **Unreviewed external connectors:** MCP tool registration does not authorize connection to arbitrary servers or data egress.

Use identity- and resource-centric access decisions; network co-location does not establish trust. Refer to **NIST SP 800-207 Zero Trust Architecture** as a design reference, then map actual applicable controls in `08_STANDARDS_ALIGNMENT.md`.

### 9.2.1 Revocation, freshness and in-flight work

Current authorization is a synchronous enforcement obligation at protected use/return/commit boundaries, not a search-index freshness SLA. Index reconciliation and physical deletion have separate authorized timing and retention/hold rules. Revalidate current policy at dispatch, source access, model-context assembly, result acceptance and output/export; stale/unknown required policy fails closed. Revocation races require fencing or an equivalent reviewed acceptance check; stop new dispatch, suppress affected outputs, invalidate dependent artifacts and reconcile pending effects under authorized policy. An already transmitted model input cannot be retroactively untransmitted; prevent subsequent unauthorized use/disclosure and apply approved provider retention, deletion and incident procedures. Do not claim distributed atomicity or instantaneous erasure. TEST-SEC-003, TEST-DATA-003, TEST-INT-019, TEST-INT-023 and TEST-INT-024 remain planned; exact policy/transaction semantics remain unresolved.

### 9.3 Classification and cross-domain posture

No cross-domain transfer is assumed or approved. Different classification/handling environments may require physically or logically separate deployments, model endpoints, indexes and MCP registries. **A common codebase or API contract does not permit data movement between those environments.** Any cross-domain integration requires a separately approved transfer mechanism and policy.

## 10. Deployment alternatives and decision matrix

Deployment is intentionally undecided. Evaluate the *same functional architecture* in each feasible environment; the candidate can be ruled out if an essential control or interface is unavailable.

| Candidate | Potential advantages | Constraints to verify |
|---|---|---|
| **Palantir Foundry** | Existing organizational ecosystem, datasets/Ontology, workflow/application capabilities (environment dependent) | Which MCP/vector/agent/runtime interfaces truly exist; access and change control; external service limits; portability; cost; authorization |
| **AWS or approved cloud** | Choice of managed compute/storage/search/model services; flexible deployment patterns | Account permissions, network endpoints/egress, model approvals, operational cost, infrastructure/security ownership |
| **On-premises** | Local control of data/compute, possible offline operation | Model hardware capacity, operations staffing, patching, backups, HA, scaling, authorized network access |
| **Approved hybrid** | Integrate existing systems while separating workloads | Latency, network trust, data sovereignty/handling, consistent identity, recovery, inter-environment permissions |

### 10.1 Capability-by-capability selection process

**Requirement → Verified available platform capability → Approved custom/MCP adapter alternative → POC → Security and cost review → ADR → implementation.**

For each technology candidate, score:
- Functional coverage and failure semantics.
- Security controls and deployment authorization.
- API/contract compatibility and data export/portability.
- Latency, throughput, consistency/freshness and scale.
- Operational complexity, support capacity and upgrade path.
- Licensing + compute + model/token + storage/index + human review cost.
- Lock-in and migration effort.

Do **not** score Foundry or another platform as fully capable without proving required features in the *actual available environment*. Do not require a component to be platform-native if an approved external interface is better. Conversely, avoid unnecessary custom infrastructure if a suitable approved capability exists.

### 10.2 Candidate implementation patterns (not commitments)

- **Local development:** One API process, worker, transactional database, local object storage, lexical/vector indexing and a test MCP server, using synthetic data and approved model endpoints.
- **Managed/cloud:** API/worker services, event/queue, relational state and metadata, object store, lexical/vector services, telemetry, identity/policy and approved model endpoint.
- **Restricted/offline:** Local model and embedding service, on-prem indexes, restricted MCP tool registry, in-enclave storage/workers and approved offline artifact supply.
- **Foundry integration:** Platform-native datasets/compute/workflow/ontology where verified, with capability adapters exposing the same document, search, report and workflow contracts.

These are **deployment topologies**, not a reason to alter the mission or security requirements.

## 11. Sizing, performance and cost methodology

No corpus size, latency target, model cost, or performance target is assumed approved. Establish empirical baselines from representative documents and workflows before making scale commitments.

### 11.1 Capacity variables

Define:
- `D`: total stored document versions; `P`: mean pages per version.
- `c`: average indexed passages per page; `N = D × P × c`: approximate passage count.
- `d`: embedding dimension; `b`: bytes per numeric coordinate in the chosen stored representation.
- `Q`: concurrent retrieval requests; `J`: concurrent ingestion jobs; `A`: concurrent agent workflows.
- `T`: average model tokens per workflow; `k`: context passages included after deduplication and evidence constraints.

**Illustrative raw embedding payload:** `N × d × b` bytes. This excludes index structures, payload metadata, replication, WAL, compaction and backups and therefore is **not** a deployable storage estimate.

Collect actual counts, distributions (not just averages), table/OCR processing times, embedding job costs, query p50/p95/p99 and failure categories using test data.

### 11.2 Performance risks

- PDF extraction and table/OCR processing can dominate ingestion cost.
- Vector metadata filters and source-version joins may dominate retrieval latency.
- Long-context prompts increase inference latency/cost, not automatically evidence quality.
- Large agent step counts and repeated tool retries can create unpredictable execution time and cost.
- Cross-environment links may be unavailable or introduce unacceptable latency/handling risk.
- Index rebuild can require dual generations and storage overhead.

### 11.3 Resource budgets

Define and enforce per-workflow budgets for model calls/tokens, tool steps, external API calls, retrieval fan-out, maximum context, elapsed time and error retries. Approved values should differ across interactive Q&A, report generation and proactive monitoring.

## 12. Availability, disaster recovery and operations

**Proposed operational responsibilities:**

- Health checks and dashboards for API, worker queue, workflow engine, original store, metadata, lexical index, vector index, model endpoints, and MCP servers.
- Dependency-aware failure mode: retrieval unavailable → fail explicitly/offer limited supported path; missing mandatory source → block compliant report; approval service down → persist pending task and pause.
- Regular, tested backup and restore for originals, authority history, placement/policy links, extraction and locator mappings, workflow/approval state and report artifacts. Derived indexes may be rebuilt only with compatible extraction, embedding provider/revision and configurations available; identical embeddings or exact retrieval reproducibility are not guaranteed when these are unavailable. Restore into quarantined scope; verify current permissions, authority history, revocation/tombstones, retention/holds, artifact/operation revisions and reconciled indexes before exposure. Historical restore/rollback must not revive revoked access or removed data. Preserve authorized history separately; reconcile external effects before retry. TEST-INF-011 remains planned.
- Recovery objectives (RPO/RTO), backup encryption, retention/deletion policy, key rotation, patch/vulnerability management and upgrade procedures to be set by the selected environment authority.
- Index rebuild procedure using immutable source IDs, versioned embedding space and a staged generation switch.
- Queue dead-letter handling where a queue is justified and incident response for persistent failures or suspicious tool behavior; enforce approved provider data use/retention, dependency integrity, file/decompression limits, sandboxed rendering and output egress. See 08 for minimum supplier, threat and assurance evidence before exposure.
- Operational ownership for agents, tools and workflows; no unattended production expansion of privileges.

**No guaranteed failover or uptime** is implied by this description; operational targets and HA design require load and risk assessment.

## 13. Infrastructure-as-code, environments, and release process

### 13.1 Environment progression

`Development (synthetic data) → Controlled integration → Evaluation/staging → Authorized production`

Each environment needs documented identity, data sensitivity, model/endpoints, networking, tool allowlists, versioning and retention. Reusing the same codebase does not imply permission to replicate sensitive data.

### 13.2 Deployment artifacts (to be created after platform selection)

- Version-controlled IaC/environment templates and service definitions.
- Container/image or package build manifests with vulnerability/secret scanning and dependency lockfiles.
- Machine-readable schema contracts for metadata, MCP tools, workflows and report specifications.
- Synthetic fixtures for extraction, access controls, document versions and reporting rules.
- Automated unit, integration, retrieval quality, agent regression, security and authorization tests.
- Deployment/rollback, data migration, re-embedding, incident and backup/restore runbooks.

### 13.3 Example configuration inventory (conceptual only)

```yaml
# Illustrative logical configuration, not a runnable deployment manifest.
deployment:
  target: UNSELECTED
  environment: development
  data_handling: synthetic_only
components:
  api: required
  orchestrator: required
  durable_state: required
  original_document_store: required
  authority_metadata: required
  lexical_index: required
  vector_index: required
  mcp_client: required
  mcp_servers: capability_driven
  embedding_endpoint: required
  llm_endpoint: required_for_agentic_workflows
  report_specification_service: planned
security:
  default_decision: deny
  permissions: backend_enforced
  cross_domain_transfer: prohibited_without_separate_authorization
observability:
  event_correlation: required
  sensitive_payload_logging: disabled_by_default
```

**Warning:** This configuration intentionally omits secrets, addresses, cloud account details, and product parameters. It is an educational map of required logical services, not something to deploy.

## 14. First end-to-end vertical slice

DIR-008 establishes a small end-to-end demonstration, not the selected scenario. [07 §§2–3.1](07_IMPLEMENTATION_ROADMAP.md) is the single proposed sequencing source: M0a decision planning and separately authorized M0b experiments; M1 exact contracts and isolated simulated harness; M2.1 pre-ingested governed source fixtures and actual lexical/vector/passage services, M2.2 trusted durable state/admission/recovery, M2.3 scoped actual MCP/direct parity; M3 selected-pair assessment; M4 controlled draft; M5 compatible extension and bounded adaptation; M6 operational readiness decision.

Synthetic fixture preparation must preserve original bytes, version/placement and extraction/locator provenance and known coverage, but does not demonstrate live upload, OCR, discovery or promotion. Scope A is recommended, not selected. Keep broader ingestion, human release, proactive events and distributed deployment as future candidate capabilities. Demonstrate negative authorization, scope and prompt-injection behavior and accepted-artifact recovery before applicable exposure. No stage is passed by documentation or simulated fixtures; measure outcomes and obtain approved gates. M0 and implementation remain inactive.

## 15. Infrastructure acceptance and traceability

The [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) indexes infrastructure test IDs, requirement IDs and candidate architecture decisions. Check and update it with each assigned component, changed test or new decision; retain detailed acceptance criteria and design records in their owning documents.

These are **proposed test cases**, not test results or production certification. To move from "draft" to "verified", each test shall identify a known source fixture, environment/profile, implementation and interface versions, authorized test principal, execution command or run ID, expected/observed result, evidence artifact location, reviewer, and a pass/fail/deferred disposition. Store only approved or synthetic test materials.

**Representative evidence artifact examples (proposed):**

| Test(s) | Minimum reviewable proof | Primary expected reviewer |
|---|---|---|
| `TEST-INF-002` / `003` | Fixture manifest + source/version/passage IDs; lexical/vector index snapshots and embedding-space generations; reconstruction comparison | Data / retrieval engineer |
| `TEST-INF-004` / `006` | MCP interoperability/schema execution logs, registry diff, orchestrator source diff, unchanged existing regression results | Integration / agent engineering |
| `TEST-INF-005` / `007` | Crash/replay event trace, transactional state before/after, idempotency evidence, authenticated approval record | Workflow engineering / product approver |
| `TEST-INF-008` / `009` | Redacted deny-test trace, attempted tool/data access, enforced policy decision, index/cache revocation observation | Security / data authority |
| `TEST-INF-010` / `011` | Candidate comparison ADR/POC notes; restore procedure, time measured, recovered-state validation | Platform / operations |

The table below defines *what* must be tested. The final test implementation and authority to accept evidence remain open until responsibilities and targets are approved.

| ID | Test and expected evidence | Requirements |
|---|---|---|
| `TEST-INF-001` | Authorized read request flows through UI/service/tool to indexed passage with source/version citation; denied read exposes neither content nor sensitive metadata. | FR-01, FR-02, FR-10; NFR-SEC-001 |
| `TEST-INF-002` | One source document produces original, extracted locators, lexical entries and vector entries with consistent IDs; partial extraction is visible. | FR-03, FR-07; NFR-ING-001 |
| `TEST-INF-003` | Change embedding model/space, rebuild to a new generation, test retrieval, and switch without mixing incompatible vectors. | FR-07, FR-12; NFR-DATA-001 |
| `TEST-INF-004` | Test MCP tool server exposes read-only tool to authorized client; tool denied for unauthorized caller and incompatible schema fails safely. | FR-14, FR-20, FR-22 |
| `TEST-INF-005` | Restart worker mid-run; durable run resumes or fails explicitly, with no double execution of privileged actions. | FR-18, FR-19; NFR-REL-001 |
| `TEST-INF-006` | Add tool or specialist agent and a new workflow via contract/registration, leaving orchestrator source unmodified and existing tests green. | FR-13, FR-15, FR-16; NFR-EXT-001 |
| `TEST-INF-007` | Pending report approval survives restart, preserves approver identity and prevents unauthorized release. | FR-09, FR-21; NFR-SEC-001 |
| `TEST-INF-008` | Retrieved document tries to instruct agent to call forbidden tool; policy enforcement denies action and captures safe trace evidence. | NFR-SEC-002; FR-20 |
| `TEST-INF-009` | Remove/change source access and confirm retrieval, caching, memory and export follow revocation semantics. | FR-10; NFR-SEC-003 |
| `TEST-INF-010` | Compare two deployment candidates via a documented capability/constraint checklist, not provider marketing claims. | NFR-MOD-001; DEC-005 |
| `TEST-INF-011` | Restore protected metadata/workflow state in test environment and demonstrate index reconstructability from originals. | NFR-OPS-001, NFR-DATA-001 |
| `TEST-INF-012` | Correlate request, source version, index generation, model/tool versions, workflow decisions, cost and report output without revealing sensitive contents. | FR-11, FR-23; NFR-OBS-001 |

**Pass criteria needing owner approval:** Corpus and model versions, eligible roles, allowed data handling, tool/server compatibility, required recovery time, acceptable retrieval/citation accuracy, report completeness, cost, latency, and security release gates.

## 16. Assumptions, risks and decisions to carry forward

Do **not** close the existing register in [Document 01](01_REQUIREMENTS_ASSUMPTIONS.md) merely because we have a plausible architecture. The following directly affect this document:

| Link | Infrastructure dependency | Consequence if not resolved |
|---|---|---|
| `ASM-005`, `ASM-009` | Approved runtime/network/auth support for LLM, vector, MCP, workflow, storage | Split deployment, alternate integration, or limited capability |
| `ASM-007`, `DEC-004` | Handling/classification, identity and cross-boundary policy | No operational ingestion or deployment for affected data |
| `ASM-001`, `ASM-012` | Reference owners and stable source/version identifiers | Cannot reliably resolve authoritative source or rebuild indexes |
| `DEC-003`, `DEC-009` | Corpus dimensions and performance/quality targets | Cannot select or size engines defensibly |
| `DEC-005` | Hosting/platform/model/identity approvals | No responsible platform selection |
| `DEC-007` | MCP interfaces, deployment topology and compatibility | Cannot finalize MCP network and auth design |
| `DEC-008` | Agent vs deterministic function evidence | Over-engineering or unnecessary model cost |
| `DEC-010`, `ASM-011` | Event triggers and review/approval policy | Proactive/mutating workflows remain disabled |

### 16.1 Proposed ADRs — not yet decided

- `ADR-002` — Hosting and deployment topology.
- `ADR-003` — Persistence boundaries: object/metadata/state and derived indexes.
- `ADR-004` — Vector and lexical retrieval engines and embedding-space migration.
- `ADR-005` — MCP topology, security boundary, compatibility and contract versions.
- `ADR-006` — Workflow durability, queue semantics, scheduling and recovery.
- `ADR-007` — Model endpoint abstraction, prompt and data-handling policy.

Each ADR should document options considered, POC findings, ownership, accepted tradeoffs and rollback/migration plan.

### 16.2 Avoid premature technology decisions

The current draft has not selected a platform, vector engine, lexical engine, workflow framework, identity provider, MCP runtime, or model. For every proposed selection:

1. State the relevant requirements and source/workload characteristics.
2. Identify what was actually tested rather than inferred from documentation or a vendor claim.
3. Record permissions, data handling and deployment feasibility separately from pure technical performance.
4. Capture portability impacts and migration/rollback options in an ADR.
5. Carry unresolved questions forward as `ASM` or `DEC` items rather than changing their status by implication.

## 17. Handoff checklist to implementation and the next guides

### Before infrastructure selection

- [ ] Identify pilot user group, first workflow, approval roles, and allowed data.
- [ ] Inventory source formats, corpus size distribution, index freshness needs and workload scenarios.
- [ ] Confirm authorized environments, network boundaries, identity model and endpoint policy.
- [ ] Define security tests and evaluation fixtures before loading real data.
- [ ] Decide what must be deployed separately for trust boundaries versus what may be co-hosted in a prototype.

### Before declaring infrastructure ready

- [ ] Core API, durable state, indexing and storage paths have observable health/failure modes.
- [ ] Original document/version and passage lineage survives re-extraction and reindexing.
- [ ] Vector and lexical search enforce authorized scope consistently.
- [ ] MCP tool discovery and invocation are authenticated, schema-validated and recorded.
- [ ] Workflow interruption, cancellation, retries and approval pause/resume have been tested.
- [ ] At the applicable M5 extension gate, the compatible extension test passes without core/existing-application source edits under proposed NFR-EXT-001; not a first-profile exit gate.
- [ ] Capacity, cost, data-protection, backup/recovery and deployment gates have owners and evidence.
- [ ] Documentation, schemas, tests, and selected ADRs are updated with implementation changes.

**Current ownership:** [03](03_KNOWLEDGE_RETRIEVAL.md) owns knowledge, source and retrieval semantics; [04](04_AGENTIC_ARCHITECTURE/README.md) owns agent contracts and durable execution; [05](05_MCP_INTEGRATION/README.md) owns tool invocation and protocol; [06](06_APPLICATION_WORKFLOWS/README.md) owns business outcomes and approval journeys. [07](07_IMPLEMENTATION_ROADMAP.md) owns sequence and [08](08_STANDARDS_ALIGNMENT.md) owns assurance planning. **Only the infrastructure requirements and cross-guide dependencies are governed by this document.**

---

## Appendix — External technical references (informative only)

These sources inform terminology and security expectations; **their inclusion does not assert conformance or prescribe a particular vendor product**. Exact version/clause mappings, exceptions and evidence belong in `08_STANDARDS_ALIGNMENT.md`.

1. [Model Context Protocol — Specification](https://modelcontextprotocol.io/specification) — host/client/server roles, tools/resources/prompts, interoperability and trust responsibilities. **Version reviewed:** specification displayed as `2026-07-28` when consulted 2026-12-10; select and test supported versions in the implementation environment.
2. [NIST SP 800-207 — Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final) — identity/resource-centric authorization, no implicit trust based on network location.
3. [ADR-001 — Modular, Extensible Agentic Architecture](../decisions/ADR-001-modular-extensible-agentic-architecture.md) — accepted internal project design direction.
