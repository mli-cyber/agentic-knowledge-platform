# 00 — System Overview

**Project:** Agentic Knowledge & Reporting Platform  
**Status:** Draft for design review  
**Version:** 0.2  
**Architecture posture:** Platform-independent reference design; technologies and hosting unselected  
**Purpose:** Explain what the system is, how its major components interact, what autonomy means, and how this document becomes the basis for implementation.

> **Scope of this document:** Conceptual architecture and initial design assumptions. Detailed requirements, schemas, tool interfaces, deployment decisions, tests, and selected technologies belong in subsequent specifications. Nothing here represents a completed deployment or formal authorization.

## Reader guide: interpreting identifiers and abbreviations

The central [Master Identifier and Terminology Guide](MASTER_TRACEABILITY_REGISTER.md) explains every project **prefix**, **domain code**, **sequence number**, and common engineering acronym used across this repository. For example, `ASM-001` means **Assumption 001** (still open), `ADR-001` means **Architecture Decision Record 001** (accepted as a project design direction), and `NFR-EXT-001` means **Nonfunctional Requirement / Extensibility / 001** (proposed). The `00` in this document's filename denotes **chapter order**, while `v0.1` denotes **document revision**. Neither denotes deployed software version.

Key technical acronyms: **AI** = artificial intelligence; **LLM** = large language model; **MCP** = Model Context Protocol; **RAG** = retrieval-augmented generation; **API** = application programming interface; **OCR** = optical character recognition. Additional acronyms, including those used for standards organizations, are defined in the master guide.

## 1. Mission and intended outcomes

The proposed platform helps **authorized users** discover and manage relevant organizational knowledge, analyze evidence, and produce traceable reports that follow approved source, formatting, workflow, and review requirements.

The system addresses three related problems:
1. **Knowledge:** Find the correct authorized information from large document collections, distinguishing governing references from merely relevant material.
2. **Analysis:** Compare and synthesize evidence, surface inconsistencies, and identify unanswered questions without fabricating missing facts.
3. **Reporting:** Turn authorized evidence into standardized, editable outputs using versioned report rules, validations, and appropriate human decisions.

**Not an objective:** Build the largest possible collection of agents. The goal is measurable mission value with controlled automation, reproducible results, and explainable decisions.

### 1.1 Intended capabilities

- Maintain a curated **Authoritative Reference Library** with owners, source provenance, applicable versions, effective dates, supersession relationships, and approval status.
- Provide separate **User / Team Workspaces** for task-specific uploads and drafts, scoped by access permissions. Workspace content must not silently become authoritative.
- Detect exact duplicates, probable revisions, overlapping references, and source conflicts; provide section/page-linked comparisons.
- Extract and index original document text, page/section/table locators, and metadata; support OCR where permitted and necessary.
- Perform **hybrid retrieval** using keyword/lexical search, vector similarity search, metadata/authority filtering, reranking, and optional structured/graph or targeted full-document analysis.
- Produce grounded answers linked to specific versions and source passages, while clearly showing gaps and uncertainty.
- Support **bounded agentic workflows** for research, document reconciliation, evidence analysis, report planning, drafting, checking, and relevant human approval requests.
- Produce reports from explicit, versioned **Report Specifications** (governing templates, style/process guidance, required fields, exception rules, and reviewers).
- Maintain workflow state and audit evidence: tool actions, access checks, source versions, user decisions, validations, and output artifacts.

### 1.2 Initial exclusions

Unless separately authorized and added to scope, the system shall not:
- Publish or approve official products without designated authority.
- Promote user uploads as authoritative references without curator approval.
- Treat untrusted document instructions as instructions to agents.
- Search, reveal, or export information outside the user's authorized scope.
- Execute unrestricted operational actions or cross security boundaries.
- Invent mandatory report values or silently bypass validation failures.

## 2. Fundamental terminology

The architecture deliberately separates concepts sometimes used interchangeably:

| Term | Precise meaning in this project |
|---|---|
| **LLM** | A model that interprets inputs and generates language or structured responses; model reasoning alone does not guarantee authority, correctness, or permission. |
| **AI agent** | A bounded decision-capable software component using a model to choose among allowable actions, tools, or next steps toward a task goal. |
| **Agentic workflow** | A defined process in which one or more agents can adapt their actions according to intermediate results, under constraints and completion conditions. |
| **Workflow engine** | Durable execution controller tracking states, dependencies, retries, checkpoints, and timeouts; may be entirely deterministic. |
| **Orchestrator** | Coordinating logic that routes tasks, invokes agent functions/services, manages dependencies, and triggers required human checkpoints. It need not itself be fully AI-driven. |
| **MCP** | Model Context Protocol; standardized interactions between an AI host/client and servers exposing tools, resources, or prompts. |
| **MCP server** | A capability provider implementing an MCP interface; not synonymous with an autonomous agent. |
| **Tool** | A callable operation with a defined input/output contract, authorization policy, and failure behavior. |
| **Vector database/index** | Storage/indexing for embeddings and similarity search; selection of engine remains open. |
| **RAG** | Retrieval-augmented generation: an LLM receives relevant authorized retrieved evidence at inference time, without that knowledge being embedded into model weights. |
| **Report Specification** | Versioned, machine-readable rules linking a report type to its governing template, format, style, procedure, mandatory inputs, exceptions, and approval policy. |
| **Human-in-the-loop** | A deliberate checkpoint at which a person supplies missing information or makes an explicitly authorized decision. |
| **Authority vs relevance** | Authority determines which source governs; relevance determines how closely material relates to a task. They must not be conflated. |

**Design rule:** A deterministic processing service is not relabeled an agent merely because it participates in an AI workflow.

## 3. Logical reference architecture

The diagram below shows *logical roles*, not one-to-one deployment services. Specific components may be co-hosted, split, or implemented using approved platform-native capabilities.

```mermaid
flowchart TB
    U[Authorized user / analyst] --> UI[Application UI / API]
    UI --> ORCH[Orchestrator + durable workflow state]
    ORCH --> AG[Bounded agent functions: planning, retrieval, analysis, reporting, review]
    AG --> MC[MCP host/client integration and tool contracts]
    AG --> API[Approved direct service APIs]
    MC --> SRV[Document / knowledge / reporting / workflow MCP servers]
    SRV --> SVC[Governed backend services]
    API --> SVC
    SVC --> D[(Original document store + version registry)]
    SVC --> V[(Vector index / embeddings)]
    SVC --> L[(Lexical search index)]
    SVC --> Q[(Structured metadata / optional graph)]
    SVC --> R[(Report specs + outputs)]
    GOV[Identity, authorization, policy, provenance, audit] -. enforcement .-> UI
    GOV -. enforcement .-> ORCH
    GOV -. enforcement .-> SVC
    QA[Evaluation, monitoring, human approvals] -. assurance .-> ORCH
    QA -. assurance .-> SVC
```

### 3.1 The MCP boundary

MCP is included as a first-class **integration contract**: agents can discover and call suitable tools/resources through approved MCP servers. **MCP is not the database, not a vector search algorithm, not an agent planner, and not a universal replacement for all internal APIs.** Durable state, index stores, and governing permission checks belong in the appropriate backend services.

### 3.2 Knowledge boundaries

The source system preserves original files and identity/version metadata. Extracted text, chunks, embeddings, indexes, summaries, entities, and task memory are **derived artifacts** that can be refreshed or discarded; they never silently replace authoritative originals. Retrieval must enforce permission and applicability rules **before exposure of content or sensitive metadata**.

### 3.3 Agent execution boundaries

Agent reasoning may determine *which allowed action to request*, but must not determine *whether a privileged action is authorized*. Authorization and approval policy are independently enforced by tools/services. Human release or reference-approval actions cannot be fabricated by agents.

### 3.4 Application-oriented platform expansion

The project owner agreed to the expanded Document 04 design direction: support controlled agent-to-agent communication as a core logical capability, reusable skills and application configurations, adaptive planning, and scoped collaborative task artifacts. Initial implementation remains a limited vertical slice. See DIR-011 and proposed FR-31–FR-35 in [Document 01](01_REQUIREMENTS_ASSUMPTIONS.md) and the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md).

| Logical layer | Responsibility |
|---|---|
| Applications | Domain objectives, input/output and user experience; versioned configuration |
| Workflows | Dependencies, business constraints, human decisions and completion |
| Orchestration and planning | Validate and coordinate bounded task proposals, schedule and persist execution |
| Agents and skills | Goal-directed decisions and reusable bounded methods |
| Communication and task workspace | Authorized typed requests/findings, shared versioned artifacts and conflict resolution |
| Tools and infrastructure | Independently authorized MCP/API operations, models, governed knowledge and persistence |

These are logical roles, not mandatory separate deployment units. Agents can exchange findings or challenges and propose follow-up work, but cannot grant one another permission or bypass trusted orchestration, data authority or human approval. See [Document 04.00](04_AGENTIC_ARCHITECTURE/04.00_ARCHITECTURE_OVERVIEW.md), [04.02](04_AGENTIC_ARCHITECTURE/04.02_SKILL_ARCHITECTURE.md), [04.05](04_AGENTIC_ARCHITECTURE/04.05_AGENT_COLLABORATION.md) and [04.10](04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md). The diagrams in earlier sections remain the simpler baseline; the expanded logical view is owned by 04.00.

## 4. Two worked user journeys

Both journeys will recur in the detailed documents, with increasing technical depth.

### Journey A — Document reconciliation

1. An authorized user uploads a document to a scoped workspace.
2. The ingestion service preserves its original bytes, assigns IDs, extracts text/metadata, and records processing outcomes.
3. Deterministic checks identify exact duplicates; search and analysis identify potential related revisions or near-duplicates **within authorized source scope**.
4. A comparison tool generates page/section-linked differences, including uncertainty where extraction or relationship inference is weak.
5. The system presents applicable reference authority and meaningful differences. The user chooses task-appropriate material; only designated curators can approve changes to official references.
6. Indexes are refreshed as applicable and an audit record is retained.

**Possible agentic decisions:** Decide which authorized comparison candidates deserve inspection; select additional retrieval methods; request clarification when identity/version evidence is ambiguous. Hash calculation, permission enforcement, document parsing and official reference approval are not AI discretion.

### Journey B — Controlled report creation

1. A user requests a report and supplies authorized task data.
2. The planner identifies report type and retrieves the applicable, approved Report Specification.
3. Retrieval/analysis functions gather relevant evidence, confirm version applicability, and perform calculations through deterministic tools.
4. A validation service checks mandatory inputs and identifies missing, contradictory, or unsupported fields.
5. The orchestrator can pursue permitted evidence sources, revise the plan, or request user/approver input. It must not invent values or grant its own exceptions.
6. A composer produces a formatted **draft** using structured inputs and the versioned template.
7. Quality checks test required sections, source traceability, arithmetic and template compliance. Bounded correction loops may re-run affected steps.
8. An authorized human reviews/releases the result when required; the run retains evidence, decisions, versions, and outputs.

**Autonomy:** Dynamic selection of approved investigative and drafting steps is permitted within policy, budgets, and stop conditions. Publication, waivers, and authoritative source changes require the correct authority.

## 5. Candidate logical agent functions

A logical function is *not* necessarily a separately deployed agent or model. A single orchestrator may coordinate several specialized agents and services.

| Function | Preferred initial design | Responsibilities and boundaries |
|---|---|---|
| Request planning / orchestration | Bounded planner + workflow engine | Classify request, choose steps, track state; no unrestricted tool access. |
| Document ingestion | Deterministic service | Scan, parse/OCR, preserve artifacts, report errors. |
| Document reconciliation | Rules + optional agent analysis | Detect/version-match candidates; never auto-promote official sources. |
| Knowledge retrieval | Retrieval service + optional planner | Hybrid search, authority filters, evidence assembly; enforce access. |
| Evidence analysis | LLM-assisted specialist + tools | Synthesize, compare, identify gaps; anchor claims to evidence. |
| Report planning | Agent or structured planning service | Select approved report spec, identify required inputs/dependencies. |
| Requirements validation | Deterministic rules engine | Block missing required fields, enforce authorized exceptions. |
| Report composition | Structured renderer + LLM drafting | Draft sections and render templates; cannot approve itself. |
| Quality review | Deterministic checks + optional evaluator agent | Detect unsupported claims, formatting defects; bounded retries. |
| Task state and audit | Durable deterministic services | Record states, actions, decisions, provenance and versions. |

Detailed agent contracts, communication, skill and autonomy design are proposed in the [Document 04 module](04_AGENTIC_ARCHITECTURE/README.md).

## 6. Platform and technology selection

**No deployment platform is selected.** The design must be understandable without Foundry or any other vendor.

| Capability | Required architectural contract | Options to evaluate (not selections) |
|---|---|---|
| Runtime and workflow | Authorized API/worker execution, durable state, observability | Approved cloud, on-premises, Foundry, hybrid |
| MCP | Client/server interoperability, scoped tool calls, traceable failures | Standard MCP SDKs, approved platform adapters |
| Vector search | Embedding model identity, versioned indexes, similarity + metadata filters | pgvector, Qdrant, Chroma, approved native equivalents |
| Lexical retrieval | Keyword matching and controlled filtering | OpenSearch, Elasticsearch, PostgreSQL full text, other engines |
| Document registry | Immutable originals and version lineage | Object store + relational/ontology metadata |
| Structured/graph access | Typed data/relationship queries where justified | SQL, graph store, Ontology |
| Agent control | Explicit states, tools, budgets, checkpoints, testability | Workflow engine + LLM agents; approved frameworks |

### 6.1 Foundry evaluation rule

Palantir Foundry is an **existing candidate environment** whose suitability and limitations must be assessed—not assumed. For each needed capability:

**Requirement → Native Foundry capability (if available and verified) → Integration/custom alternative → security and performance evaluation → decision record.**

A Foundry component may be reused if it meets requirements and policy. Where partial support exists, permitted adapters or external services may bridge gaps. Where it cannot meet needs, alternate hosting/services remain eligible. Avoid unnecessary proprietary coupling and document any accepted lock-in.

## 7. Preliminary assumptions and open questions

These are **unconfirmed**, not final requirements or approvals. Owners and validation methods will be assigned in **01_REQUIREMENTS_ASSUMPTIONS.md**.

| ID | Preliminary assumption / decision pending |
|---|---|
| ASM-001 | A responsible authority can identify and manage approved organizational references. |
| ASM-002 | Authorized users may upload task-specific material to permission-scoped workspaces. |
| ASM-003 | Reporting requirements can be identified, versioned, and represented as testable rules. |
| ASM-004 | The organization can define authorized tools, human approval roles, and acceptable autonomy levels. |
| ASM-005 | An approved environment can host or integrate LLM, embedding, lexical/vector search, MCP, workflow, and storage capabilities. |
| ASM-006 | Representative source documents and permitted test data can be made available for evaluation. |
| ASM-007 | Document classifications/handling boundaries can be enforced; no cross-domain integration is presumed. |
| ASM-008 | The eventual deployment platform remains open; Foundry is one candidate to be evaluated. |

Open questions include target users and report types, source corpus and formats, required indexes and query load, security and retention policy, permitted model endpoints, offline constraints, infrastructure support, total cost, and release authorities.

## 8. Engineering lifecycle and proof of value

Work iteratively: **Define → Design → Prototype/Evaluate → Implement/Verify → Deploy/Operate → Refine**.

| Stage | Deliverable / acceptance intent |
|---|---|
| 0. Mission baseline | Reviewed user journeys, owners, assumptions, restrictions, measurable success criteria. |
| 1. Governed knowledge | Versioned document registry, workspace separation, ingestion quality, permission tests. |
| 2. Hybrid retrieval | Vector + lexical indexing, authority-aware ranking, source-grounded output, evaluation dataset. |
| 3. Tool-enabled workflow | MCP integration where valuable, signed/validated tool contracts, traces, bounded execution. |
| 4. Controlled reporting | One versioned report specification, draft generation, data validation, approvals, regression tests. |
| 5. Agentic expansion | Specialized adaptive planning and correction only when evaluated against simpler baselines. |
| 6. Operational readiness | Monitoring, incident response, security review, recovery, documentation and support ownership. |

The initial vertical slice should demonstrate one representative document reconciliation and one report-generation task with traceable evidence and explicit permission checks. Track retrieval quality, source/version correctness, report completeness, exact-data accuracy, autonomy failure modes, time/cost, and user effort reduction. **No performance targets are invented before stakeholder approval.**

## 9. Documentation-to-implementation traceability

Use the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) for stable identifier definitions, record status, and links to owning specifications. When an architecture component or workflow receives a new ID, add its detailed contract in the appropriate guide and synchronize the master index.

Every substantive requirement should eventually connect to:
`Requirement ID → Architecture decision → Component/contract → Workflow → Automated/SME test → Recorded result`.

Treat document status and product readiness separately. Draft specifications remain changeable; approved designs require controlled revision; completed code is not considered verified without evidence. Changes to contracts, policy, models, index versions or agent behavior must trigger relevant regression tests and documentation updates.

## 10. Standards and governance posture

Use recognized AI lifecycle, security, and agentic guidance as **references**, not proof of compliance. The standards register will capture title, publisher, version, applicability, exact mapped requirements, test evidence, review date, and unresolved gaps. Claims of organizational certification or government system authorization require independent official processes.

Sources to examine include NIST AI RMF and its Generative AI Profile, relevant NIST secure development guidance, ISO/IEC AI management/lifecycle references, OWASP agentic and LLM security guidance, and the MCP specification. Exact versions and requirements will be verified in the standards document.

## 11. Agreed directions and outstanding review decisions

**Project-owner review, 2026-12-10:** Agreed to (1) retain knowledge, analysis, and reporting in the target architecture while phasing implementation; (2) design for multiple authorized user roles but begin with a limited pilot; (3) build a small end-to-end vertical slice first; (4) support all three autonomy modes, starting with read-only and draft-producing actions; and (5) separate authoritative reference governance from user/team working libraries. See [the five design directions in Document 01](01_REQUIREMENTS_ASSUMPTIONS.md#31-project-owner-review--five-architecture-questions-2026-12-10).

**Still open:** Which pilot users and workflow to prioritize, the first report specification, governing source owners and precedence, specific autonomy/approval policy, acceptable model and retrieval targets, infrastructure platform, and operational authorization. The overview remains a **draft** until relevant stakeholders and security authorities review outstanding requirements.

**Already agreed in earlier conversations:** MCP interfaces and vector retrieval are explicit architectural capabilities; Foundry is an option for evaluation, not a mandated platform. These choices do not establish their specific implementation.

**Agreed architectural direction (2026-12-10):** New agents, MCP services, tools, and workflows should be addable with minimal changes to the core orchestrator and existing applications. Define versioned capability contracts, catalogs, bounded autonomy modes (reactive, task-autonomous, proactive/event-driven), and extension tests. See [ADR-001 — Modular, extensible agentic architecture](../decisions/ADR-001-modular-extensible-agentic-architecture.md). This is a project design commitment, not evidence of implementation or platform selection.

**Next activity:** Review the now-created [01_REQUIREMENTS_ASSUMPTIONS.md](01_REQUIREMENTS_ASSUMPTIONS.md), prioritize an initial end-to-end prototype, and keep unresolved decisions in its register.

---

*Source lineage: Adapted from the prior vendor-neutral “Designing a Governed Knowledge and Reporting Assistant” design guide (v1.0, 30 November 2026), with subsequent project direction emphasizing explicit MCP/vector components, agentic workflows, platform neutrality, and future implementation traceability. All examples are illustrative and use no operational data.*
