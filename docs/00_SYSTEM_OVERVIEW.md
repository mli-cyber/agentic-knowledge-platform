# 00 — System Overview

**Project:** Agentic Knowledge & Reporting Platform  
**Status:** Candidate foundation revision — owner-approved correction scope; revised text pending review  
**Version:** 0.3  
**Architecture posture:** Platform-independent reference design; technologies and hosting unselected  
**Purpose:** Explain what the system is, how its major components interact, what autonomy means, and how this document becomes the basis for implementation.

> **Scope of this document:** Conceptual architecture and initial design assumptions. Detailed requirements, schemas, tool interfaces, deployment decisions, tests, and selected technologies belong in subsequent specifications. Nothing here represents a completed deployment or formal authorization.

## Reader guide: interpreting identifiers and abbreviations

The central [Master Identifier and Terminology Guide](MASTER_TRACEABILITY_REGISTER.md) explains every project **prefix**, **domain code**, **sequence number**, and common engineering acronym used across this repository. For example, `ASM-001` means **Assumption 001** (still open), `ADR-001` means **Architecture Decision Record 001** (accepted as a project design direction), and `NFR-EXT-001` means **Nonfunctional Requirement / Extensibility / 001** (proposed). The `00` in this document's filename denotes **chapter order**, while `v0.3` denotes **document revision**. Neither denotes deployed software version.

Key technical acronyms: **AI** = artificial intelligence; **LLM** = large language model; **MCP** = Model Context Protocol; **RAG** = retrieval-augmented generation; **API** = application programming interface; **OCR** = optical character recognition. Additional acronyms, including those used for standards organizations, are defined in the master guide.

## 1. Mission and intended outcomes

The proposed platform helps **authorized users** discover and manage relevant organizational knowledge, analyze evidence, and produce traceable reports that follow approved source, formatting, workflow, and review requirements.

The system addresses three related problems:
1. **Knowledge:** Find the correct authorized information from large document collections, distinguishing governing references from merely relevant material.
2. **Analysis:** Compare and synthesize evidence, surface inconsistencies, and identify unanswered questions without fabricating missing facts.
3. **Reporting:** Turn authorized evidence into standardized, editable outputs using versioned report rules, validations, and appropriate human decisions.

**Not an objective:** Build the largest possible collection of agents. The goal is measurable mission value with controlled automation, reproducible results, and explainable decisions.

### Cross-application mission and reuse model (positioning clarification)

**Mission interpretation:** The intended platform is a reusable, policy-governed capability for transforming *authorized organizational knowledge and data* into source-linked analysis and validated **draft** products according to applicable standard operating procedures (SOPs), guidelines, report specifications and human-approval policies. A motivating NORTHBOT assessment is a **candidate application/use case**, not a platform dependency, a NORTHBOT-replacement requirement, or evidence that a pilot has run.

Three separately governed layers describe the same architecture, **not three new deployable services**:

1. **Common core:** governed source/authority resolution, retrieval, evidence lineage, bounded agent/workflow execution, typed tools, deterministic validation, audit, and draft product composition.
2. **Application composition:** versioned scope, objectives, workflows, existing agent/skill/tool bindings, rules, output specification, budgets, data-use policy, user experience and required human checkpoints. Document 06.01 owns the manifest; configuration cannot grant access.
3. **Domain-specific extensions only when justified:** connectors, deterministic processing, specialized skills or agent roles and compatible workflow definitions. A new mission task does **not** imply a new agent or MCP server; existing reviewed contracts and mandatory roles cannot be bypassed.

Distinct products can include comparisons, evidence assessments, decision-support drafts and structured reports **only when supported by a reviewed workflow and governing specification**. An authorized factual workspace is not a governing SOP library. Generated results and uploaded instructions cannot automatically acquire policy authority. Examples, including possible command reporting, are hypothetical until permissions, owners, permitted sources, acceptance criteria and release authorities are selected.

This clarifies the existing [ADR-001](../decisions/ADR-001-modular-extensible-agentic-architecture.md) reuse direction, [Document 03](03_KNOWLEDGE_RETRIEVAL.md) source-role separation and [Document 06](06_APPLICATION_WORKFLOWS/06.01_APPLICATION_COMPOSITION.md) composition, without changing existing technical identifiers or approval gates. See the [non-normative use-case overview](PLATFORM_REUSE_AND_USE_CASES.md).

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

The diagram below shows the *target logical roles*, not one-to-one deployment services. Distinguish the target capability model from the minimum viable profile in [07 §§2–3](07_IMPLEMENTATION_ROADMAP.md) and the physical deployment alternatives in [02 §4](02_INFRASTRUCTURE_ARCHITECTURE.md). Specific components may be co-hosted, split, or implemented using approved platform-native capabilities.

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

Both journeys describe the broader target capabilities. The disabled candidate profiles in [06.04](06_APPLICATION_WORKFLOWS/06.04_DOCUMENT_RECONCILIATION.md) and [06.07](06_APPLICATION_WORKFLOWS/06.07_CONTROLLED_REPORT_WORKFLOW.md) narrow the initial demonstrations; upload, discovery, promotion and official release are not initial-profile commitments. [07 §2](07_IMPLEMENTATION_ROADMAP.md) recommends a pre-ingested selected-pair assessment (A), followed by a controlled report draft (B). DEC-001 remains open.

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
8. In a separately authorized future release profile, an authorized human reviews/releases the result when required; the draft-only profile does not release it; the run retains evidence, decisions, versions, and outputs.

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

**No deployment platform or technology is selected.** The target architecture requires governed storage, lexical and vector retrieval, MCP interoperability where suitable, durable workflow state and controlled reporting. Candidate products, model endpoints, integration patterns and physical deployment choices are owned by [Document 02](02_INFRASTRUCTURE_ARCHITECTURE.md) and evaluated through [Document 07](07_IMPLEMENTATION_ROADMAP.md). Stable contracts and security requirements precede product selection; neither a separate vector database product nor an MCP hop for every internal function is required.

### 6.1 Foundry evaluation rule

Palantir Foundry is an **existing candidate environment** whose suitability and limitations must be assessed—not assumed. For each needed capability:

**Requirement → Native Foundry capability (if available and verified) → Integration/custom alternative → security and performance evaluation → decision record.**

A Foundry component may be reused if it meets requirements and policy. Where partial support exists, permitted adapters or external services may bridge gaps. Where it cannot meet needs, alternate hosting/services remain eligible. Avoid unnecessary proprietary coupling and document any accepted lock-in.

## 7. Preliminary assumptions and open questions

The original ASM-001–ASM-008 assumptions, additional assumptions, risks and decisions are maintained in [Document 01 §§7–8](01_REQUIREMENTS_ASSUMPTIONS.md). No assumption is closed by this overview. Key uncertainties remain actual users, authority and report rules, corpus, data handling, platform/model availability, workload, costs, retention and release permissions. The master register indexes their stable identities.

## 8. Engineering lifecycle and proof of value

Work iteratively: **Define → Design → Prototype/Evaluate → Implement/Verify → Deploy/Operate → Refine**. [Document 07 §§2–3.1](07_IMPLEMENTATION_ROADMAP.md) owns the proposed delivery sequence: M0 decision and separate experiment gates; M1 reviewed contracts and simulated harness; M2 real shared core; M3 selected-pair assessment; M4 controlled draft; M5 extension and bounded adaptation evaluation; M6 operational readiness decision.

The initial vertical slice should demonstrate **one selected profile**, with genuine authorized retrieval, lineage, controlled execution and negative tests. The recommended A-then-B sequence is not a selection or authorization. Preparing synthetic pre-ingested fixtures is not delivery of the full upload/OCR feature. Compare simpler baselines with model-assisted approaches and track retrieval quality, authority and citation correctness, completeness, exact-data accuracy, time/cost and user effort. Proposed thresholds in 07 require accountable approval before formal evaluation; none are measured here. M0 and implementation remain inactive.

## 9. Documentation-to-implementation traceability

Use the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) for stable identifier definitions, record status, and links to owning specifications. When an architecture component or workflow receives a new ID, add its detailed contract in the appropriate guide and synchronize the master index.

Every substantive requirement should eventually connect to:
`Requirement ID → Architecture decision → Component/contract → Workflow → Automated/SME test → Recorded result`.

Treat document status and product readiness separately. Draft specifications remain changeable; approved designs require controlled revision; completed code is not considered verified without evidence. Changes to contracts, policy, models, index versions or agent behavior must trigger relevant regression tests and documentation updates.

## 10. Standards and governance posture

[Document 08](08_STANDARDS_ALIGNMENT.md) owns proposed standards alignment, applicability, evidence requirements and assurance gates. Recognized NIST, ISO/IEC, OWASP and protocol references are design inputs, not proof of compliance. Applicability, independent assessment, security authorization and operational release require the responsible authorities. No external certification or operational permission is implied by reviewed documents.

## 11. Agreed directions and outstanding review decisions

**Project-owner review, 2026-12-10:** Agreed to (1) retain knowledge, analysis, and reporting in the target architecture while phasing implementation; (2) design for multiple authorized user roles but begin with a limited pilot; (3) build a small end-to-end vertical slice first; (4) support all three autonomy modes, starting with read-only and draft-producing actions; and (5) separate authoritative reference governance from user/team working libraries. See [the five design directions in Document 01](01_REQUIREMENTS_ASSUMPTIONS.md#31-project-owner-review--five-architecture-questions-2026-12-10).

**Still open:** Which pilot users and workflow to prioritize, the first report specification, governing source owners and precedence, specific autonomy/approval policy, acceptable model and retrieval targets, infrastructure platform, and operational authorization. The overview remains a **draft** until relevant stakeholders and security authorities review outstanding requirements.

**Already agreed in earlier conversations:** MCP interfaces and vector retrieval are explicit architectural capabilities; Foundry is an option for evaluation, not a mandated platform. These choices do not establish their specific implementation.

**Agreed architectural direction (2026-12-10):** New agents, MCP services, tools, and workflows should be addable with minimal changes to the core orchestrator and existing applications. Define versioned capability contracts, catalogs, bounded autonomy modes (reactive, task-autonomous, proactive/event-driven), and extension tests. See [ADR-001 — Modular, extensible agentic architecture](../decisions/ADR-001-modular-extensible-agentic-architecture.md). This is a project design commitment, not evidence of implementation or platform selection.

**Current review gate:** The foundation correction candidate is subject to integrated owner review. Subsequent agentic architecture re-evaluation requires separate direction. Actual pilot, stack, thresholds and permission decisions remain open in Document 01; no M0 activation.

---

*Source lineage: Adapted from the prior vendor-neutral “Designing a Governed Knowledge and Reporting Assistant” design guide (v1.0, 30 November 2026), with subsequent project direction emphasizing explicit MCP/vector components, agentic workflows, platform neutrality, and future implementation traceability. All examples are illustrative and use no operational data.*
