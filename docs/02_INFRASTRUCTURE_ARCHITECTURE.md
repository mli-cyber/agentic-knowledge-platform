# 02 — Infrastructure and System Architecture

**Project:** Agentic Knowledge & Reporting Platform  
**Status:** Draft — design options and implementation blueprint; no product or environment selected  
**Version:** 0.1  
**Date:** 2026-12-10  
**Related:** [00 System Overview](00_SYSTEM_OVERVIEW.md) · [01 Requirements and Assumptions](01_REQUIREMENTS_ASSUMPTIONS.md) · [ADR-001 Modular Extensibility](../decisions/ADR-001-modular-extensible-agentic-architecture.md)  
**Next specifications:** `03_KNOWLEDGE_RETRIEVAL.md`, `04_AGENTIC_ARCHITECTURE.md`, `05_MCP_INTEGRATION.md`, `06_APPLICATION_WORKFLOWS.md`

> **Scope:** A vendor-neutral infrastructure reference architecture that can become a build specification. This document explains logical components, interfaces, data flows, security boundaries, deployment choices, and verification. Example technologies, manifests, and numbers are illustrative—not a deployment plan, product selection, benchmark result, authorization, or statement of compliance. Only synthetic / explicitly approved material belongs in the development repository.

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

The diagram describes logical subsystems and their communication. It is not one physical pod/container per box.

```mermaid
flowchart TB
  subgraph ACCESS[User access boundary]
    USER[Authorized users] --> UI[Web UI / application API]
    UI --> AUTH[Identity / session and policy enforcement]
  end
  subgraph CONTROL[Application and workflow boundary]
    AUTH --> ROUTE[API / request router]
    ROUTE --> ORCH[Orchestrator and durable workflow engine]
    ORCH --> AG[Bounded agent workers]
    ORCH --> APPROVE[Approval task service]
    ORCH --> AUDIT[Structured audit / event records]
  end
  subgraph INTEGRATION[Tool and service boundary]
    AG --> HOST[MCP host/client connections]
    AG --> DIRECT[Approved direct service API]
    HOST --> MCPS[MCP servers / capability gateways]
    MCPS --> SERVICES[Authorized backend domain services]
    DIRECT --> SERVICES
  end
  subgraph DATA[Governed data boundary]
    SERVICES --> DOCS[(Original documents / object store)]
    SERVICES --> META[(Metadata / authority / versions DB)]
    SERVICES --> VEC[(Vector index / embeddings)]
    SERVICES --> LEX[(Lexical search index)]
    SERVICES --> STATE[(Workflow / approval state DB)]
    SERVICES --> REPORT[(Report specifications / generated artifacts)]
    SERVICES --> GRAPH[(Optional structured / graph store)]
  end
  subgraph AI[Approved model execution boundary]
    AG --> MODEL[LLM gateway / model endpoint]
    SERVICES --> EMB[Embedding gateway / model endpoint]
  end
  POLICY[Central policy / secrets / identity controls] -. enforced by services .-> AUTH
  POLICY -. enforced by services .-> MCPS
  POLICY -. enforced by services .-> SERVICES
  OBS[Monitoring / telemetry / evaluation] -. observe .-> ORCH
  OBS -. observe .-> SERVICES
  OBS -. observe .-> MODEL
```

### 2.1 Understanding the diagram

- **Control plane:** Registration/versioning of agents, tools, workflows, report specifications; permissions, configuration, approvals, deployment policy.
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
| Orchestrator | Dispatch plans, bounded decisions, invocation, state transitions, escalation | `start_workflow(definition_id, input, principal)` | FR-15–19 |
| Durable workflow store | Run/step state, checkpoints, retries, idempotency keys, approval waits | Transactional workflow APIs | FR-18; NFR-REL-001 |
| Capability registry | Versioned agent / MCP tool / workflow descriptors, compatibility, status | `discover_capability(scope, version)` | FR-13–16, FR-22, FR-26 |
| MCP integration | Connect host/client to approved servers; discover authorized tool descriptions, validate calls/results | MCP tool/resource protocol operations | FR-14, FR-20 |
| Document ingestion | Immutable original, malware/file validation, parsing/OCR, page/table extraction, provenance | `ingest(document, workspace)` | FR-03, FR-04 |
| Document/authority registry | Canonical IDs, source version lineage, effective dates, authority/approval status, ACL | `resolve_document_authority(query, as_of)` | FR-01, FR-06 |
| Retrieval gateway | Metadata/access/authority filters, lexical + vector retrieval, fusion/rerank, evidence assembly | `retrieve(query, authorized_scope, policy)` | FR-02, FR-07 |
| Vector index | Embeddings, model-space ID, chunk-to-document references, similarity/filters | `upsert_vectors`, `search_vectors`, `delete_by_document_version` | FR-07; NFR-DATA-001 |
| Lexical index | Term/postings, searchable fields and permitted filters | `index_passages`, `search_lexical` | FR-07 |
| Report specification service | Versioned templates, mandatory fields, rules, source governing versions | `get_report_spec(type, effective_date)` | FR-08, FR-09 |
| Reporting/validation services | Deterministic checks, editable draft rendering, evidence links, approval rules | `validate_report`, `render_draft` | FR-08–09, FR-21 |
| Artifact store | Exported drafts, review states, approved outputs and their immutable lineage | `store_artifact`, `get_artifact` | FR-11 |
| Monitoring and evaluation | Metrics, event traces, evaluation cases/versions, failure categories | `record_event`, test-run pipeline | FR-11–12; NFR-EVAL-001 |

**Contract boundary:** External routes are conceptual; authorization and tenant context should be derived from verified identity and service context, not trusted because they appear as client-supplied JSON fields. Detailed request/response schemas belong in later documents and `contracts/` once selected.

## 4. Runtime and deployment units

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

### 4.2 Asynchronous processing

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

**Mandatory processing states (proposed):** `RECEIVED`, `VALIDATED`, `EXTRACTING`, `EXTRACTED`, `INDEXING`, `INDEXED`, `PARTIAL`, `FAILED`, `QUARANTINED`, `SUPERSEDED`. Status names may be refined; the system must never silently pretend partially extracted documents are fully indexed.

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
  "capability_id": "TOOL-KNOW-001",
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

The sample's timeout and fields are **illustrative only**. Real input/output JSON Schemas, version negotiation, error payloads and permission policy will be specified and tested in `05_MCP_INTEGRATION.md`.

## 8. Agent, workflow, and model runtime

### 8.1 Orchestration contract

An orchestrator should accept a validated **workflow definition** and authenticated initiating principal, create a durable run, dispatch bounded steps, and persist outputs/decisions. Independent agents consume tasks and can request approved tools or submit proposed next actions; only the workflow controller enforces transitions and side effects.

**Workflow states (candidate):** `CREATED`, `RUNNING`, `WAITING_FOR_INPUT`, `WAITING_FOR_APPROVAL`, `RETRY_PENDING`, `COMPLETED`, `FAILED`, `CANCELLED`.

For each workflow declare:
- Trigger (user, event, or schedule) and permissible input scope.
- Eligible agent IDs/tool IDs/versions and approved data scopes.
- Step dependencies, conditional branches, evidence outputs.
- State persistence and ownership / authorization on resume.
- Retryable versus nonretryable errors, idempotency/compensation, timeout and cancellation.
- Maximum steps, tool calls, model tokens, runtime and financial budget.
- Human checkpoint with actual approver identity, approved action and expiry as necessary.

**Agent autonomy does not expand authorization.** Proactive execution requires an approved event source and an explicit permission model; no silent publication, source promotion, waiver or cross-boundary action.

### 8.2 Model and embedding gateway

Use a provider/endpoint adapter contract (not a mandated vendor):

- **LLM:** `generate(messages_or_task, model_id, context_policy, output_schema, budget)`.
- **Embedding:** `embed(passages, embedding_space_id)`, with recorded model, dimension and processing policy.
- **Policy enforcement:** Permitted model endpoint, data classification, logging/retention behavior, rate and cost limits, secret management.
- **Trace evidence:** Model ID/version, prompt-template version, context source IDs, output/validation status, token usage where exposed.

Model fallback is an **evaluated feature**, not automatic substitution: a different model may change embeddings, behavior, prompt compatibility, output format, cost, or permitted data boundary.

### 8.3 Task memory versus knowledge

- Conversation state: short-lived user interaction details, subject to privacy controls.
- Durable task state: accepted user decisions, pending actions, evidence/source references and progress; resumable and permission-scoped.
- Long-lived reference knowledge: original documents and approved versions, not model parameters.
- Index/cache: derived retrieval representations with rebuild, expiry, deletion and invalidation rules.

The scope and retention of memory need authorization and explicit user/workspace isolation; the system should not persist private user content merely because an LLM summarized it.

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
5. **Index staleness:** Revoked document permission or supersession is reflected in search and output according to approved freshness policy.
6. **Replay/duplicate side effects:** Retries never silently create duplicate approvals, publication records, or destructive actions.
7. **Sensitive logs and caches:** Traces, prompts, embeddings and generated reports must obey classification, retention and export policy.
8. **Unreviewed external connectors:** MCP tool registration does not authorize connection to arbitrary servers or data egress.

Use identity- and resource-centric access decisions; network co-location does not establish trust. Refer to **NIST SP 800-207 Zero Trust Architecture** as a design reference, then map actual applicable controls in `08_STANDARDS_ALIGNMENT.md`.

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
- Regular, tested backup and restore for originals, metadata, workflow/approval state and report artifacts; derived indexes may be rebuilt if originals/extraction metadata and model version remain available.
- Recovery objectives (RPO/RTO), backup encryption, retention/deletion policy, key rotation, patch/vulnerability management and upgrade procedures to be set by the selected environment authority.
- Index rebuild procedure using immutable source IDs, versioned embedding space and a staged generation switch.
- Queue dead-letter handling and incident response for persistent failures or suspicious tool behavior.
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

The project owner agreed on a **small end-to-end prototype**, but the first target workflow remains open. This section defines a *candidate* build sequence that can support either reference reconciliation or report generation:

1. Set up approved synthetic data, project identity/authorization fixtures, and a simple API/UI request.
2. Store a source document and metadata/version record; ingest and extract with page locators.
3. Build lexical **and** vector indexes from the same source/passages, with embedding-space identity.
4. Implement an authorization-aware retrieval service returning passage IDs and citations.
5. Expose one read-only knowledge tool through an MCP server and invoke it using a test MCP client.
6. Run a bounded orchestrated task using the tool; persist run/step state, execution results, limits and failure outcomes.
7. Demonstrate a human checkpoint or a gated report draft—not an auto-approved official product.
8. Execute negative access-control and prompt-injection tests, simulate a tool failure, and confirm traceable recovery.
9. Register **one additional compatible tool or workflow** without modifying orchestrator source, demonstrating ADR-001.
10. Record latency, retrieval/evidence quality, approval behavior and engineering effort; compare against a simpler non-agentic baseline.

No item above counts as complete without observable test output. If document comparison or report generation is selected first, tailor steps 6–7 accordingly.

## 15. Infrastructure acceptance and traceability

These are **proposed test cases**, not test results or production certification.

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
- [ ] The extension test passes without substantial changes to core orchestration.
- [ ] Capacity, cost, data-protection, backup/recovery and deployment gates have owners and evidence.
- [ ] Documentation, schemas, tests, and selected ADRs are updated with implementation changes.

**What follows:** `03_KNOWLEDGE_RETRIEVAL.md` will detail document identity/versions, ingestion, OCR, passage extraction, lexical/vector search, hybrid fusion, authority-aware citation, memory and retrieval testing. `04_AGENTIC_ARCHITECTURE.md` and `05_MCP_INTEGRATION.md` will detail the agent registry, tool contracts, MCP compatibility/security, and autonomous execution design.

---

## Appendix — External technical references (informative only)

These sources inform terminology and security expectations; **their inclusion does not assert conformance or prescribe a particular vendor product**. Exact version/clause mappings, exceptions and evidence belong in `08_STANDARDS_ALIGNMENT.md`.

1. [Model Context Protocol — Specification](https://modelcontextprotocol.io/specification) — host/client/server roles, tools/resources/prompts, interoperability and trust responsibilities. **Version reviewed:** specification displayed as `2026-07-28` when consulted 2026-12-10; select and test supported versions in the implementation environment.
2. [NIST SP 800-207 — Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final) — identity/resource-centric authorization, no implicit trust based on network location.
3. [ADR-001 — Modular, Extensible Agentic Architecture](../decisions/ADR-001-modular-extensible-agentic-architecture.md) — accepted internal project design direction.
