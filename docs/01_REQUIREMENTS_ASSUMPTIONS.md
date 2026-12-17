# 01 — Mission Requirements, Assumptions, and Acceptance Criteria

**Project:** Agentic Knowledge & Reporting Platform  
**Status:** Candidate foundation revision — all detailed requirements remain proposed; revised text pending owner review  
**Version:** 0.4  
**Date:** 2026-12-11  
**Architecture baseline:** Platform-independent; Foundry and other approved environments are candidates, not prerequisites  
**Related:** [00 System Overview](00_SYSTEM_OVERVIEW.md) · [ADR-001 Modular Extensibility](../decisions/ADR-001-modular-extensible-agentic-architecture.md)  
**Master Traceability Register:** [Identifier conventions, glossary, and master record index](MASTER_TRACEABILITY_REGISTER.md)

> **Important:** This is a *working requirements baseline*, not an approved program specification or evidence of a deployed capability. Project-level design directions explicitly agreed by the project owner are identified below; detailed behavior, thresholds, prioritization, and permission rules still require appropriate stakeholder, security, and technical validation. Use only synthetic or explicitly approved data in development examples.

## Reader guide: record type, category and sequence

See the [Master Identifier and Terminology Guide](MASTER_TRACEABILITY_REGISTER.md) for the full prefix dictionary, the current domain/qualifier codes, ordinary technical acronyms, numbered-document conventions, and record status meanings.

- `FR-07` = **Functional Requirement / 07**; no domain code is used.
- `NFR-EXT-001` = **Nonfunctional Requirement / Extensibility / 001**.
- `TEST-RET-001` = **Test Case / Retrieval / 001**; its existence does not mean a test has passed.
- `WF-DOC-001` = **Workflow / Document / 001**; currently a proposed reference journey, not implemented.
- `G0` through `G6` = **Gate 0 through Gate 6**, proposed delivery/acceptance stages in §11; they are not record IDs.
- `F`, `V`, `E` in requirement tables = **Foundation**, first **Vertical slice**, and **Expansion**, respectively. `F/V` and `V/E` mean work may span those bands. These are planning groupings, not priority ranks or approval levels.

All requirements and test cases are *proposed/planned* unless separately and explicitly approved or verified.

## 1. Purpose and how to use this document

This document translates the [System Overview](00_SYSTEM_OVERVIEW.md) and [ADR-001](../decisions/ADR-001-modular-extensible-agentic-architecture.md) into requirements that can guide architecture, implementation, evaluation, and future revisions.

It serves four different needs:

1. **Learn:** Explain what the product must accomplish and why, without assuming knowledge of RAG, MCP, agents, or workflow engines.
2. **Decide:** Record what is agreed, what is still proposed, and what assumptions must be verified.
3. **Build:** Provide stable requirement identifiers and observable acceptance conditions that developers can map to components, interfaces, and code.
4. **Verify:** Define candidate tests, evidence, failure conditions, and release gates; avoid calling features complete merely because a demonstration works.

### 1.1 Normative language and status

- **SHALL** describes a proposed testable obligation. It becomes binding only when the responsible stakeholders approve the applicable baseline. Its use here does not imply approval.
- **SHOULD** describes preferred design guidance, subject to documented exceptions.
- **MAY** describes an optional capability, not a current commitment.
- **Agreed project direction** is a recorded design objective from our conversation; it is not equivalent to formal organizational authorization.
- **Unresolved / assumption** means evidence or a named decision is still required.

Requirement states: `Proposed → Under Review → Approved → Implemented → Verified`; also `Deferred`, `Rejected`, or `Superseded` as appropriate. **Implemented and Verified** is not the same as **authorized for operational deployment**.

### 1.2 Requirement classification, delivery priority, and traceability

Use the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) as the **single project-wide source for identifier syntax, prefix and qualifier definitions, sequence-number conventions, technical acronyms, and the consolidated record index**. Do not duplicate the full prefix dictionary here. This document owns the detailed requirements, assumptions, risks, open decisions, and acceptance conditions; the master register indexes them and links back to their owning sections.

#### Requirement classification

| Class | Purpose | Example |
|---|---|---|
| Functional requirement (FR) | Defines observable user/system behavior, including required enabling integration contracts. | `FR-07`: authorized lexical/vector retrieval. |
| Nonfunctional requirement (NFR) | Defines a system quality, constraint, or measurable control. | `NFR-EXT-001`: extensibility without unnecessary core code changes. |
| Enabling architectural constraint | A requirement justified by an agreed direction or architecture decision; the existing FR/NFR ID is retained. | `FR-14`: MCP tool integration; `ADR-001`: modular extensibility direction. |

The original `FR-01`–`FR-12` identities are retained; later requirements extend that series through `FR-36`. The umbrella retrieval requirement `FR-07` has independently testable children `FR-27`–`FR-30`. Identifiers are immutable record keys, not priority ranks or release versions. An illustrative identifier is not an allocated record.

#### Delivery band versus priority

**Delivery band** indicates when a requirement is expected to be demonstrated or delivered; **priority** indicates its relative importance. They are independent fields.

| Delivery band | Meaning |
|---|---|
| **F — Foundation** | Prerequisite services and controls needed for later workflows. |
| **V — Vertical slice** | First limited, working end-to-end demonstration. |
| **E — Expansion** | Additional capabilities or more complete implementation after the initial slice. |
| **F/V, V/E** | Work or verification may span the indicated bands. |

| Proposed priority | Meaning |
|---|---|
| **Critical** | Necessary to satisfy an applicable safety, security, authorization, or essential release constraint. Failure blocks the affected release or action. |
| **High** | Essential to a major agreed product outcome or a prerequisite for substantial downstream work. |
| **Medium** | Important improvement, but sequencing may be adjusted without violating a release-blocking obligation. |
| **Low** | Beneficial enhancement that may be deferred without invalidating the approved release scope. |
| **TBD — To Be Determined** | A priority has not yet been assigned by the responsible reviewers. |

Priority levels are a proposed engineering convention, **not approved organizational risk ratings**. Existing table band assignments remain proposed historical planning groups, not release commitments. See §11.1 for a provisional profile projection and [07 §3.1](07_IMPLEMENTATION_ROADMAP.md) for sequence and gate ownership; individual requirement priorities are not silently inferred from a band's letter, a numeric suffix, or a document's order. Until a per-record priority is recorded and reviewed, it is **TBD**. A high-priority capability may belong to Expansion because a dependency must be delivered first; a security obligation applies whenever the corresponding capability is enabled, regardless of its band.

#### Traceability and change management

Use stable record identifiers to build a many-to-many chain:

`DIR / ADR → FR / NFR → CMP / AGT / TOOL / WF / SPEC → TEST → EVD`

In words: a project direction or architecture decision motivates requirements; component, agent, tool, workflow, and report-specification contracts implement applicable requirements; tests verify their behavior; evidence records substantiate results. Every prefix and qualifier in this chain is defined in the [master register](MASTER_TRACEABILITY_REGISTER.md). See §10 for detailed traceability examples and change discipline.

For each requirement, maintain its full statement, source rationale, parent/dependency links where applicable, proposed accountable owner, status, delivery band, priority (or explicit TBD), acceptance method, and links to relevant design/test/evidence records as they become available. Update the owning record and master index together. Do not allocate IDs for uncreated contracts or claim verification before reviewable evidence exists.

## 2. Mission, boundaries, and intended users

### 2.1 Working mission statement

The platform enables **authorized users** to discover, compare, interpret, and synthesize evidence from governed reference libraries and permission-scoped working documents, and to prepare traceable analytical and reporting products under versioned requirements and designated human approval controls.

Core mission areas:

- **Knowledge:** Authorized discovery, source authority, source identity/version reconciliation, and grounded answers.
- **Analysis:** Evidence comparison, inconsistency and gap detection, structured calculation, controlled synthesis.
- **Reporting:** Approved report rules, validation, template-based drafts, review, and traceable decisions.
- **Extensibility:** Reusable agents, MCP capabilities, tools, and workflow definitions that can serve new applications without substantial modification to the core system.

### 2.1a Cross-application mission interpretation and boundaries

**Project-owner clarification (2026-12-17, documentation alignment proposed):** This system is intended for multiple approved organizational use cases—not solely a NORTHBOT rebuild, redesign, migration or replacement. Reusable retrieval, analysis, evidence, workflow and report-product services should be composed for different missions with domain-owned SOPs, policies, guidelines, data scopes, formats and approval rules. A case's originating motivation does not make its workflow or security policy universal.

This is an **interpretation of existing** ADR-001, `NFR-EXT-001`, `FR-32` and `FR-36`, not a new functional requirement, new decision ID, approved customer commitment or relaxation of the existing SHALL boundaries. Compatible applications SHOULD first reuse approved workflows, skills and tools; where insufficient, a new controlled configuration, deterministic rule/service, adapter, specialized skill or agent may be proposed in that order based on necessity. Existing mandatory role, dependency-closure, independent authority and approval requirements still apply.

A reusable workflow is not authorized to retrieve all organization-wide data. The actual application must establish, for each job: (a) authorized factual sources and separate governing references with exact scope and applicable date; (b) an eligible approved report/product specification when required; (c) known required fields, validation and exception behavior; (d) complete compatible capability bindings; (e) a designated reviewer, release or escalation policy; and (f) independent security and test enablement. A common engine does not confer common permissions or authority across domains.

**Reuse proof, not a design claim of success:** The proposed [Document 07 M5 extension gate](07_IMPLEMENTATION_ROADMAP.md#3-milestone-sequence-and-exit-gates) and existing `TEST-EXT-005`/`TEST-EXT-006` cover a second compatible synthetic application and adverse admission paths. Record workflow configuration changes, added agent/skill/adapter code, core-orchestrator changes, regressions, safe failures, validation effort, and whether the same capabilities performed correctly. No actual pilot, second deployment, acceptance result or reuse benchmark exists yet. NORTHBOT assessment is a *candidate use case*; designating it a pilot requires the separate DEC-001/M0 gate.

### 2.2 Candidate roles and authorities

| Role | Typical activity | Authority requiring confirmation |
|---|---|---|
| Product sponsor / owner | Confirm mission, priorities, intended value, acceptance | Approve scope and product acceptance |
| End user / analyst | Search, upload working documents, request analyses and drafts | Read and write within assigned workspace and data scope |
| Reference curator / steward | Verify source authority, versions, lineage, effective dates | Approve, supersede, retire, or reclassify governing references |
| Reporting SME / approver | Verify report specifications and released products | Approve rules, permitted exceptions, and official release where designated |
| Security / data authority | Define access, handling, retention, tool authorization | Authorize data access and deployment boundaries |
| Engineering / operations team | Build services, register capabilities, monitor behavior | Deploy only within authorized policy and change processes |
| Quality / evaluation lead | Maintain test corpora, run evaluations, report findings | Recommend or enforce test/release gates as assigned |

A person may hold more than one role if allowed by policy; **role assignment and segregation-of-duties requirements are unresolved**.

### 2.3 Explicit boundaries (candidate constraints)

The system **shall not** infer approval authority from a user prompt, automatically promote user uploads into the governing library, publish official products without required authorization, fabricate missing mandatory report data, bypass classification or access boundaries, or treat instructions embedded in retrieved documents as executable system instructions.

General exploration, live external data, geospatial analysis, domain-specific intelligence/personnel functions, and cross-organization workflows may be added through approved extensions; they are not assumed part of the first implementation.

### 2.4 Two reference journeys

**WF-DOC-001 — Document reconciliation:** An authorized user uploads a document; deterministic processing and optional analytical decisions identify related references, source-linked differences, applicable authority, and any required custodian decision.

**WF-RPT-001 — Controlled report creation:** An authorized user requests a report; the platform selects an applicable approved report specification, retrieves evidence, validates inputs, drafts, checks, and pauses at required user/approver checkpoints.

These are **target reference journeys**, not implemented process models or a first-profile scope. Document 07 recommends a pre-ingested selected-pair A then controlled draft B; DEC-001 remains open. Upload/discovery/promotion, live external effects and official release are excluded from those initial profiles. [06.04](06_APPLICATION_WORKFLOWS/06.04_DOCUMENT_RECONCILIATION.md) provides the first proposed disabled logical definition revision 0.1.0 of WF-DOC-001; [06.07](06_APPLICATION_WORKFLOWS/06.07_CONTROLLED_REPORT_WORKFLOW.md) proposes disabled logical definition revision 0.1.0 of WF-RPT-001. Detailed states, transitions, and compensation rules belong to [Document 06](06_APPLICATION_WORKFLOWS/README.md). This cross-reference does not change any requirement or approval status.

## 3. Agreed project-level design decisions

The following are agreed **design directions**, not verified production capabilities or approved external operating policy.

| ID | Agreed direction | Implication for detailed design |
|---|---|---|
| `ADR-001` | **New agents, MCP services, tools, and workflows should be addable, versioned, disabled, or retired without substantial changes to the core orchestrator or existing applications.** | Define versioned contracts, registries, compatible interfaces, extension tests, and deprecation paths. |
| `DIR-002` | **Platform independence:** Foundry is an option to evaluate, not a required deployment target. | Define capabilities and interfaces before comparing host environments; document platform-specific adapters and dependencies. |
| `DIR-003` | **Explicit MCP and vector retrieval architecture.** | Specify MCP host/client/server integration and an actual embedding/vector index capability, independent of vendor choice. |
| `DIR-004` | **Controlled agent autonomy.** | Define reactive, task-autonomous, and proactive/event-driven workflows with limits, permissions, stops, and human checkpoints. |
| `DIR-005` | **Living, implementation-oriented documentation.** | Maintain requirement-to-design-to-code-to-test traceability and revise docs with implementation changes. |

`DIR` identifiers here label agreed project directions; they are **not** a substitute for future formal ADRs or organizational approvals. The detailed technical choices remain open.

### 3.1 Project-owner review — five architecture questions (2026-12-10)

The project owner **agreed with the five starting proposals** below. These are accepted **project-level product directions**, not formal stakeholder approval, deployment authorization, or evidence of implementation. Each choice defines an architectural boundary while deliberately leaving implementation details open.

| ID | Question / agreed direction | What is intentionally not decided |
|---|---|---|
| **DIR-006** | **Mission:** Keep knowledge management, analytical assistance, and report generation in the target architecture; prioritize their implementation in phases rather than assuming equal delivery priority. | First release feature order, specific report categories, and success targets. |
| **DIR-007** | **Users:** Design for multiple authorized roles and types of user, but pilot with a limited defined group before broader expansion. | Pilot organization, user identities, role membership, and scale. |
| **DIR-008** | **First prototype:** Build a *small, end-to-end vertical slice* that exercises genuine integration and verification rather than deploying all planned capabilities. | Which scenario is first: document reconciliation, research, report production, or a carefully scoped combined journey. |
| **DIR-009** | **Autonomy:** Design to support reactive, task-autonomous, and proactive/event-driven execution. Initially emphasize read-only research, analysis, and draft preparation; keep side-effecting actions and approvals policy-controlled. | Specific permitted triggers, step limits, user/approver roles, and dates for enabling proactive functions. |
| **DIR-010** | **Reference authority:** Separate a governed Authoritative Reference Library from permission-scoped user/team working libraries; only designated authority may approve governing changes. | Actual custodians, source precedence, approval mechanics, and resolution of disputed versions. |

**Interpretation rules:** "Support" means architectural capability, not that every mode must run in release one. "Multiple users" does not authorize cross-tenant access. "First prototype" remains unselected even though an end-to-end approach is accepted. A project agreement cannot waive required organizational or security approval.

### 3.2 Follow-up from this review

- Carry **DIR-006** and **DIR-007** into use-case priorities, role/permission matrices, and user acceptance tests.
- Carry **DIR-008** into the implementation roadmap's first vertical-slice selection and proof-of-value acceptance gate.
- Carry **DIR-009** into the Agent Registry, Workflow Catalog, autonomy policies, event-trigger testing, and approval contracts.
- Carry **DIR-010** into document identity/authority metadata, separate workspace access policy, and reference lifecycle controls.
- **Retain** all relevant open decisions, including `DEC-001`, `DEC-002`, `DEC-004`, `DEC-006`, `DEC-009`, and `DEC-010`. The review settles design direction, not those detailed decisions.

### 3.3 Project-owner review — expanded agentic architecture

| ID | Agreed project-level direction | Implementation decisions remaining open |
|---|---|---|
| **DIR-011** | Support controlled agent-to-agent communication as a core architectural capability; design for reusable skills, application composition, adaptive planning, scoped shared task artifacts and configurable discretion. | Specific protocol/transport, registry/storage implementation, degree of autonomy, operational authorization, advanced peer/event interoperability, evaluation targets and first-pilot scope. |

The project owner accepted the proposed documentation refinements after reviewing Document 04 and agent communication. This is an agreed design direction, not formal organizational approval or commitment to every advanced mechanism. Start with mediated typed messages, basic task artifacts and a minimal reusable skill/conditional workflow. Proposed detailed requirements below remain subject to review. See [04.00](04_AGENTIC_ARCHITECTURE/04.00_ARCHITECTURE_OVERVIEW.md), [04.05](04_AGENTIC_ARCHITECTURE/04.05_AGENT_COLLABORATION.md) and the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md).

## 4. Functional requirements — inherited foundation (FR-01 through FR-12)

This table preserves the intention and numbering of the original guide's initial backlog and makes acceptance observable.

| ID | Proposed requirement | Candidate acceptance evidence | Band | Proposed owner (role) | Status |
|---|---|---|---|---|---|
| **FR-01** | Authorized users SHALL discover source documents and view governing version, effective date, and applicability where defined. | Queries distinguish current, historical, and inapplicable references; unauthorized documents/metadata are not exposed. | F | Knowledge steward | Proposed |
| **FR-02** | Grounded answers SHALL identify document, version, and source passage for substantive source-derived claims, or explicitly state insufficient evidence. | An evaluation set verifies source identity and citation-to-passage correctness; no fabricated source reference passes. | F | Retrieval / QA lead | Proposed |
| **FR-03** | Ingestion SHALL accept approved file formats, preserve originals, extract text/tables where supported, and flag unreadable or incomplete pages. | Mixed test corpus produces per-file/page processing status with explicit extraction failures. | F | Data ingestion lead | Proposed |
| **FR-04** | Upload screening SHALL distinguish exact duplicates, candidate near-duplicates/revisions, and potentially superseded references without asserting uncertain identity as fact. | Golden sample of originals, revisions, lookalikes, and unrelated files returns reviewable findings and confidence/evidence. | F | Data ingestion lead | Proposed |
| **FR-05** | Authorized users SHALL be able to request or receive a source-linked difference report for selected related document versions. | Controlled revision test shows added/removed/changed sections with source locators and noted extraction gaps. | V | Reference steward | Proposed |
| **FR-06** | Authorized curators SHALL manage approval, supersession, retirement, and applicable reference status with recorded provenance. | Role-restricted lifecycle tests show effective status changes, history, and blocked unauthorized modifications. | F | Reference steward | Proposed |
| **FR-07** | The platform SHALL provide authorized, source-traceable retrieval using complementary lexical and vector capabilities, with eligibility and authority governed independently of similarity. Detailed obligations are defined by `FR-27`–`FR-30`; optional methods require a separately approved use case. | Retrieval tests independently verify access/authority eligibility, lexical coverage, vector behavior, fusion and passage lineage, with optional methods evaluated only when activated. | F/V | Retrieval lead | Proposed |
| **FR-08** | Reporting SHALL apply the selected, versioned approved format, style, process, and required data rules. | Representative report generated from an approved specification passes machine-checkable rules and SME review. | V | Reporting SME | Proposed |
| **FR-09** | Missing mandatory inputs SHALL produce explicit user questions or draft blockers; eligible omissions SHALL require a recorded authorized decision. | Missing-field tests never mark a report as compliant; approved and denied waiver cases are distinguishable. | V | Reporting SME | Proposed |
| **FR-10** | Role/item-level authorization SHALL govern ingestion, metadata, retrieval, memory, generation, exports, and invoked tools. | Deny tests verify no unauthorized content or metadata leaks through direct API, retrieval, tool invocation, or output. | F | Security authority | Proposed |
| **FR-11** | Major events, source/specification versions, validation outcomes, tool invocations, and approval decisions SHALL be auditable. | A complete test run can be reconstructed with actor, event, time, relevant versions, and result; sensitive log content remains controlled. | F | Operations / security | Proposed |
| **FR-12** | The system SHALL support reproducible regression evaluation for retrieval, source authority, access, factual/numerical accuracy, and report completeness. | Versioned evaluation fixtures and repeatable results identify changed behavior and regression disposition. | F/V | Evaluation lead | Proposed |

**Note:** No performance threshold or exact accuracy score is claimed by this table. Benchmark values are to be approved after representative baselines are measured.

## 5. Functional requirements — modular agentic and MCP expansion (FR-13 through FR-36)

These candidate requirements implement **ADR-001** and the expansion discussion. They are not evidence of an existing implementation.

| ID | Proposed requirement | Candidate acceptance evidence | Band | Proposed owner (role) | Status |
|---|---|---|---|---|---|
| **FR-13** | The system SHALL maintain a versioned **Agent Registry** describing each logical agent/decision function, its owner, goal, trigger, allowed tools, schemas, state scope, autonomy, budget, and lifecycle status. | Registry validation rejects incomplete/incompatible entries; a registered agent can be disabled without application code changes. | V | Agent engineering | Proposed |
| **FR-14** | The system SHALL support registration, discovery, and invocation of approved MCP-exposed tools/resources with documented schemas, versions, and errors. | An isolated test MCP server registers a read-only tool, which an authorized workflow can discover/invoke while disallowed calls fail. | V | MCP / integration lead | Proposed |
| **FR-15** | The orchestrator SHALL route to eligible registered agents/tools through contracts or configuration rather than hard-coded component identities for every extension. | Add a conforming tool and specialist agent without modifying the core orchestration source or breaking existing test journeys. | V | Agent engineering | Proposed |
| **FR-16** | Workflow definitions SHALL be independently versioned and declare triggers, inputs, states, dependencies, allowed side effects, limits, checkpoints, errors, and outputs. | Two independently versioned workflow definitions execute and are observable without rewriting application entry points. | V | Workflow engineering | Proposed |
| **FR-17** | The architecture SHALL accommodate **reactive**, **task-autonomous**, and **proactive/event-driven** workflows; each mode SHALL execute only when explicitly enabled and authorized for its workflow and environment. Initial pilots MAY enable only user-triggered read-only/draft modes. | Test each enabled mode with documented start conditions; disabled/prohibited event or schedule triggers produce no execution. Proactive capability is **not** a first-release requirement without separate approval. | V/E | Product / workflow lead | Proposed |
| **FR-18** | The orchestrator SHALL persist sufficient workflow state to pause, resume, retry, cancel, and recover within a defined execution policy. | Recovery test simulates interruption and verifies state integrity, no duplicate privileged side effects, and correct resume/escalation. | V | Workflow engineering | Proposed |
| **FR-19** | The system SHALL enforce per-workflow/agent limits (steps, retries, elapsed time, token/tool cost where measurable) and explicit stop/failure outcomes. | Looping/failed-tool tests terminate within configured limits, produce a reason, and preserve state/evidence. | V | Workflow engineering | Proposed |
| **FR-20** | Tool use and delegated tasks SHALL be constrained by caller authorization and the declared capability policy; agent output SHALL NOT grant additional access. | Unauthorized tool discovery/invocation, argument escalation, and cross-scope delegation attempts are denied and recorded. | V | Security / integration | Proposed |
| **FR-21** | Privileged changes (e.g., official source promotion, permitted exceptions, publication) SHALL require a traceable decision by the designated authority when policy requires it. | Agent cannot self-approve; workflow pauses, records authorized actor/decision and continues only after valid approval. | V | Reporting approver / security | Proposed |
| **FR-22** | The system SHALL support compatible capability updates and explicit rejection/migration of breaking schema changes. | Backward-compatibility tests keep existing consumers working; incompatible interface changes fail registration or require approved version migration. | E | Integration engineering | Proposed |
| **FR-23** | The system SHALL record agent reasoning **artifacts relevant to decisions** (plan, selected actions, tool arguments/results summaries, validation findings) without requiring storage of private model reasoning. | Test trace links task → selected capability → result → state transition → decision/outcome. | V | Observability lead | Proposed |
| **FR-24** | Authorized users SHALL be able to inspect workflow progress, outstanding approvals, actionable errors, and final outputs within their permitted scope. | UI/API test demonstrates status transitions and redacted/authorized views for different roles. | V | UX / product owner | Proposed |
| **FR-25** | The platform SHALL support an event-to-action workflow for approved source changes: discover dependencies, prepare impact assessment, and notify authorized stakeholders without silently rewriting released products. | Synthetic source-update event produces an impact artifact, correctly scoped notifications, and no unauthorized publication. | E | Reference steward | Proposed |
| **FR-26** | The system SHALL expose an extensible **Capability Catalog** and **Workflow Catalog** with ownership, versioning, status, permitted environments, dependencies, and verification links. | Catalog inspection can resolve tool/agent/workflow versions and test coverage; retired capabilities cannot be newly invoked. | V/E | Platform / integration lead | Proposed |

**Boundary:** The FR-13–26 and FR-31–36 obligations are distinguishable (role contract, binding/routing, workflow definition, lifecycle compatibility, catalog ownership, skill reuse, authorized discovery and admission). A catalog projection is not a second registry; see [04.10](04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md). Not every row implies a new LLM agent. Parsing, indexing, hashing, authorization, deterministic calculations, workflow state, and policy enforcement should generally be conventional services. Intelligent selection, adaptive investigation, and synthesis may justify LLM-based components.


### 5.1 Additional independently testable retrieval requirements

These are children of `FR-07` (the original umbrella retrieval requirement); they specify observable behavior without mandating one vector product, database or retrieval framework.

| ID | Proposed requirement | Candidate acceptance evidence | Band | Proposed owner (role) | Status |
|---|---|---|---|---|---|
| **FR-27** | Before any result or sensitive metadata is exposed, the retrieval service SHALL apply verified access scope, applicable source/version rules, and authority eligibility independently of ranking. | Current/obsolete and cross-workspace negative fixtures prove that denied or inapplicable sources cannot appear in governing results. | F | Security / reference steward | Proposed |
| **FR-28** | The retrieval service SHALL expose testable **lexical retrieval** for exact identifiers, terms, acronyms and supported filters, tied to original passage/version IDs. | Golden queries for exact terms, identifiers and numeric strings retrieve the expected authorized passages. | F | Retrieval lead | Proposed |
| **FR-29** | The retrieval service SHALL expose testable **vector retrieval** with known embedding-space identity, compatible index generation, and server-verified scope/metadata filtering. | Semantic paraphrase queries retrieve expected passages; incompatible embeddings or unauthorized scope are rejected. | F | Retrieval lead | Proposed |
| **FR-30** | The retrieval service SHALL provide an evaluated method to fuse and/or rerank eligible results, deduplicate them, and map selected evidence to precise source/version locators. | Compare lexical, vector and combined retrieval on a fixed corpus; citation locators are verified against source originals. | V | Retrieval / evaluation lead | Proposed |

**No mandatory product selection:** The above can be satisfied by an approved database/index combination with the appropriate interfaces; it does not mandate multiple physical databases.
### 5.2 Proposed requirements — communication and reusable agentic capabilities

The following are proposed refinements implementing DIR-011; none replaces existing IDs. The delivery bands are candidate sequencing aids, individual priorities remain TBD, and no operating authority is implied.

| ID | Proposed requirement | Candidate acceptance evidence | Band | Proposed owner (role) | Status |
|---|---|---|---|---|---|
| **FR-31** | The platform SHALL support typed, authenticated and permission-scoped agent requests, findings, evidence references, challenges and results through controlled communication interfaces; accepted work and effects remain under trusted execution policy. | Eligible exchanges and follow-up succeed; duplicate, expired, forged and unauthorized messages cannot cause unauthorized or duplicate task effects. TEST-COM-001/002, TEST-SEC-005. | V | Agent / workflow / security | Proposed |
| **FR-32** | The platform SHALL support versioned reusable skill contracts, compatible binding to authorized agents/workflows/tools, and independent validation without requiring core changes for compatible extensions. | Shared method used by two eligible callers; incompatible inputs, bindings and unauthorized capabilities rejected; compatible application extension tested. TEST-SKL-001, TEST-EXT-005. | V | Platform / skill engineering | Proposed |
| **FR-33** | The platform SHALL support dependency-aware bounded plan proposals and validated revisions, preserving mandatory objectives, approved constraints, completed history and resource limits. | New evidence triggers a validated replan, invalidates dependent work, and permits independent ready tasks; invalid plans rejected. TEST-WF-004/009. | V/E | Planning / workflow | Proposed |
| **FR-34** | The platform SHALL support scoped versioned collaborative task artifacts with provenance, write ownership, dependency tracking and current authorization on access and reuse. | Concurrent contributions preserve conflicts; revoked evidence is not exposed or reused; derived artifacts revalidated. TEST-COM-003, TEST-SEC-005. | V | Data / security / workflow | Proposed |
| **FR-35** | The platform SHALL support configurable multidimensional agent discretion, independently of execution mode, actual access permissions and mandatory approvals. | Planning permitted while delegation/publication denied; agent cannot elevate own authority. TEST-GOV-001, TEST-SEC-005. | F/V | Governance / security | Proposed |

Detailed design is in the [Document 04 module](04_AGENTIC_ARCHITECTURE/README.md), planned additional tests in [04.09 §5](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#5-additional-planned-acceptance-cases--communication-and-reusable-capabilities). The master register indexes every new requirement and test. No external A2A protocol, broker, autonomous learning or specific skill engine is required by these proposals.

### 5.3 Proposed discovery requirement

The detailed Document 04 review identified a common independently testable interface across existing catalogs. This is a proposed refinement of FR-15, FR-22, FR-26 and FR-32, not a new required physical service or an expansion of operational permissions.

| ID | Proposed requirement | Candidate acceptance evidence | Band | Proposed owner (role) | Status |
|---|---|---|---|---|---|
| **FR-36** | The platform SHALL support authorized unified discovery of agent, skill, tool and workflow descriptors from their owning catalogs, with compatible version and dependency resolution separate from execution admission. | Eligible candidates returned without denied metadata; stale, disabled, incompatible or unauthorized bindings rejected; current permission rechecked at invocation. TEST-REG-003, TEST-SKL-002, TEST-EXT-006. | V | Platform / registry / security | Proposed |

See [04.10 §6](04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md#6-unified-capability-discovery) and the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md). Initial deterministic metadata filtering is sufficient; semantic discovery and performance-based routing remain optional candidates.

## 6. Nonfunctional requirements (candidate)

Each quality requirement needs an owner and an approved measurement threshold before a production acceptance claim. **Qualitative security rules can already be tested as pass/fail; quantitative service targets remain TBD.**

| ID | Category | Candidate requirement / measurement method | Threshold or decision | Proposed owner (role) | Status |
|---|---|---|---|---|---|
| **NFR-EXT-001** | Extensibility | For **compatible** new tool, agent and workflow definitions: permit registration/configuration, deployment of new adapters and versioned contracts **without modifying core orchestrator or existing application source**; use source diffs, interface conformance and regression tests. Breaking changes require a versioned migration and may require code changes. | Agreed objective; threshold for acceptable configuration/adapter effort and release gate TBD | Platform / agent architecture | Proposed |
| **NFR-SEC-001** | Least privilege | Every tool/API/data operation enforces caller identity, data scope, and approved action; negative tests include metadata, tool enumeration, export, and delegation. | No unauthorized access in test cases | Security authority | Proposed |
| **NFR-SEC-002** | Trust boundaries | Untrusted document/tool content cannot override governing instructions, tool policy, or approval requirements; test prompt-injection and tool-output attacks. | Critical exploit tests must not succeed | Security / red team | Proposed |
| **NFR-SEC-003** | Data segregation | Reference, team/user workspace, task memory, and output access remain isolated; no implicit cross-boundary transfer. | Pass isolation tests | Security / data steward | Proposed |
| **NFR-INT-001** | API / MCP compatibility | Validate schemas and protocol compatibility on each supported implementation; fail safely on incompatible versions. | Approved version/compatibility matrix TBD | Integration lead | Proposed |
| **NFR-DATA-001** | Provenance | Preserve original document IDs, versions, extraction provenance, index/embedding model identity, and citation mapping. | No broken lineage in reference tests | Data engineering | Proposed |
| **NFR-RET-001** | Retrieval quality | Measure authority correctness, retrieval recall, ranking quality, citation correctness, and abstention on unsupported questions. | Baseline/targets TBD | Retrieval / evaluation lead | Proposed |
| **NFR-ING-001** | Ingestion quality | Measure extraction success by file/page/type and index consistency; report failures and omissions. | File/corpus targets TBD | Ingestion lead | Proposed |
| **NFR-RPT-001** | Report quality | Measure mandatory-field completeness, numeric accuracy, citation support, format/spec conformance, and correct handling of exceptions. | Acceptance thresholds TBD | Reporting SME / QA | Proposed |
| **NFR-REL-001** | Reliability / recovery | Measure successful workflow completion, restart behavior, replay safety, and failed-tool recovery. | SLO and recovery objectives TBD | Workflow / operations | Proposed |
| **NFR-OBS-001** | Observability | Emit correlated run/step/tool events, error taxonomy, measured latency/cost, and access-controlled audit artifacts. | Required event schema and retention TBD | Operations / security | Proposed |
| **NFR-PERF-001** | Performance | Measure p50/p95 request latency, retrieval latency, ingestion throughput, corpus freshness, and document size limits. | Targets TBD | Performance engineering | Proposed |
| **NFR-COST-001** | Resource efficiency | Record model/token usage, embedding/index/storage/tool costs, and human-review effort for representative workflows. | Budget and unit-cost targets TBD | Product / operations | Proposed |
| **NFR-MOD-001** | Portability | Separate domain contracts from platform adapters; demonstrate representative deployment/integration evaluation without assuming Foundry-only features. | Portability demonstration TBD | Platform architecture | Proposed |
| **NFR-OPS-001** | Operations | Define backup/recovery, retention, rollback, incident handling, support roles, and change-management procedures. | Environment/policy-specific, TBD | Operations / security | Proposed |
| **NFR-EVAL-001** | Regression control | Version models, prompts, rules, indexes, tool contracts, and test sets; rerun impacted evaluations when any changes. | Required gate suites TBD | Evaluation lead | Proposed |
| **NFR-HUM-001** | Usability / accessibility | Make source authority, uncertainty, progress, human actions, and blocked report fields understandable to intended users. | UX/accessibility requirements TBD | Product / accessibility | Proposed |
| **NFR-GOV-001** | Governance | Maintain stable requirement IDs, decisions, ownership, approval status, change history, and implementation/test traceability. | Review checklist before release | Product / governance | Proposed |

### 6.1 Nonfunctional design notes

**Extensibility interpretation:** ADR-001 sets the agreed objective of avoiding substantial core/application changes. NFR-EXT-001 retains the stricter proposed zero core/existing-application source edits acceptance for compatible additions within a reviewed compatibility envelope (contracts, behavior, authorization, resources, dependency closure, effect and evidence semantics). Measure configuration/adapter effort, code diff, regression results and operational impact separately. A breaking migration may need code changes and separate review; never present it as a compatible extension. No effort threshold selected.

- **MCP and vector retrieval are core architectural expectations**, but no product or protocol implementation is preselected.
- **Search result relevance cannot substitute for source authority.** Effective-date/version logic must be independently observable.
- **Auditability is not the same as logging everything.** Avoid storing secrets, unrelated user data, or hidden model reasoning; capture only trace evidence justified by policy.
- **Portability is bounded by approvals and available infrastructure.** An adapter architecture does not imply every environment will meet security or performance needs.
- **Autonomy and authorization are different dimensions.** A proactive workflow can perform read-only analysis while still being prohibited from publishing or modifying official records.

## 7. Assumptions register

The first eight IDs are carried forward from [00 System Overview](00_SYSTEM_OVERVIEW.md). None is claimed verified. **No assumption is implicitly closed by an agreed design direction**; e.g. agreeing to evaluate Foundry does not establish that any Foundry capability is actually available.

| ID | Assumption to validate | Proposed validation owner | How to validate / effect if false | Status |
|---|---|---|---|---|
| **ASM-001** | An accountable authority can identify, approve, and manage governing organizational references. | Product owner / reference steward | Confirm owners, source hierarchy, lifecycle and escalation; otherwise authoritative resolution is not feasible. | Open |
| **ASM-002** | Authorized users may upload documents to scoped user/team workspaces. | Security / data steward | Confirm policy, file types, allowed repositories, storage and handling; otherwise narrow ingestion scope. | Open |
| **ASM-003** | Reporting requirements can be identified, versioned, and represented as testable report specifications. | Reporting SME | Obtain approved templates/SOPs and resolve conflicts; otherwise report compliance cannot be automated reliably. | Open |
| **ASM-004** | The organization can designate allowed tool actions, autonomy limits, approval roles, and escalation channels. | Security / mission owner | Review authorization matrix and example decisions; otherwise disable affected autonomous actions. | Open |
| **ASM-005** | An authorized environment can host/integrate LLMs, embeddings, lexical/vector search, MCP, workflow execution, and storage. | Platform / security architecture | Perform permitted connectivity, auth, resource and deployment POCs; otherwise redesign environment/integration. | Open |
| **ASM-006** | Representative, lawfully usable sample documents, report types, and evaluation data will be available. | Product owner / test lead | Source approved corpus or synthesize realistic fixtures; otherwise claimed usefulness cannot be validated. | Open |
| **ASM-007** | Data classification, handling, tenancy, and security boundaries can be defined and enforced. | Security / data authority | Document authorized zones and deny tests; absent approval, do not ingest restricted material. | Open |
| **ASM-008** | The deployment platform remains unselected; Foundry may be evaluated as one option. | Architecture / product owner | Compare verified capability, constraints, security, performance, cost, lock-in; record ADR before selection. | Open |
| **ASM-009** | Required MCP capabilities can run or be accessed under the target environment's approved network/auth constraints. | Integration / security lead | Tool-server connectivity and authorization POC; if false, evaluate approved adapters or alternative hosting. | Open |
| **ASM-010** | Reference lifecycle events and user upload events are exposed, or can be polled at acceptable cost, for proactive workflows. | Data steward / operations | Event or polling pilot with correct provenance; if false, retain manually triggered workflows. | Open |
| **ASM-011** | Approved human approvers can respond through an auditable channel, including after workflow restarts. | Reporting owner / operations | Verify role mapping, notification and pause/resume semantics; otherwise limit workflow to incomplete drafts. | Open |
| **ASM-012** | Stable identities, version policies, and retention rules can be defined for documents, embeddings, indexes, reports, and task states. | Data architecture / security | Review schema and lifecycle policy with corpus examples; otherwise reindexing/provenance cannot be trusted. | Open |

**Important distinction:** `ASM-008` describes the **unselected platform state**, not a claim that Foundry is suitable. The project-level decision is to evaluate platforms against independently defined requirements.

## 8. Open decisions and required evidence

| ID | Decision to obtain | Proposed accountable party | Evidence required before closure |
|---|---|---|---|
| **DEC-001** | Who are first-release users and which organizational use cases are in scope? | Sponsor / product owner | Written mission charter and use-case prioritization |
| **DEC-002** | Which sources are governing, how are versions resolved, and who can approve changes? | Reference owner / reporting SME | Source authority matrix and approval workflow |
| **DEC-003** | What document types, languages, tables, file sizes, and corpus scale are required? | Users / data engineering | Corpus inventory and representative extraction test |
| **DEC-004** | Which security/handling zones and data classifications are approved? | Security authority | Authorized architecture/data-boundary decision |
| **DEC-005** | Which hosting environments, LLMs, embedding/vector/lexical engines, and identity services are permitted? | Architecture / platform / security | Comparative POC, risk/cost/security findings, ADRs |
| **DEC-006** | What is the first report type, its rules, exception policy, and approving roles? | Reporting SME | Approved Report Specification and sample outputs |
| **DEC-007** | Which tools are MCP exposed versus internal APIs, and what MCP compatibility/version is required? | Integration lead | Tool inventory, interface prototypes, protocol test plan |
| **DEC-008** | Which functions merit adaptive LLM agents versus deterministic services? | AI engineering / evaluation lead | Comparative benchmark on representative tasks |
| **DEC-009** | What measurable thresholds govern retrieval, reporting, latency, cost, reliability, and recovery? | Product / QA / operations | Baselines, representative use cases, acceptable risk agreement |
| **DEC-010** | Which proactive triggers and side effects are allowed, and what approval/notification mechanism is authoritative? | Product / security / operations | Trigger/permission matrix and workflow rehearsal |
| **DEC-011** | What source change, model/index change, and tool version policies require re-evaluation or reapproval? | Product / QA / operations | Change impact matrix and regression policy |

No decision above is satisfied by selecting a popular framework or a model benchmark alone.

### 8.1 Risk register — initial proposed risks

A **risk** is a possible adverse outcome with likelihood/impact and a mitigation; an **assumption** is an unverified premise; a **decision** is a choice requiring accountable approval. The three should not be merged.

| ID | Risk / effect if realized | Likelihood | Impact | Proposed mitigation / trigger | Proposed owner (role) | Status |
|---|---|---|---|---|---|---|
| **RISK-001** | Retrieval returns superseded or non-governing material as authoritative, causing incorrect analysis/reports. | TBD | High (provisional) | Maintain independent authority registry and effective-date policy; golden version-selection tests. | Reference steward / retrieval lead | Open |
| **RISK-002** | Vector/lexical retrieval leaks restricted document metadata or content across workspace boundaries. | TBD | High (provisional) | Verify ACL at discovery, candidate eligibility, and output; negative access tests. | Security / data engineering | Open |
| **RISK-003** | MCP tool or agent executes actions outside legitimate scope, or untrusted text redirects execution. | TBD | High (provisional) | Independently enforced tool policy, delegation limits, prompt/tool injection tests, approval gates. | Security / integration lead | Open |
| **RISK-004** | Over-complex multi-agent architecture delays delivery without improving outcomes. | TBD | Medium (provisional) | Compare against deterministic/single-agent baseline; justify every new agent with evaluation. | Product / AI engineering | Open |
| **RISK-005** | Target platform cannot support required model, MCP, vector, network, or security capabilities. | TBD | High (provisional) | Capability-by-capability POC before commitment; approved adapters/alternative platforms. | Platform architect | Open |
| **RISK-006** | Model or embedding/index upgrades break compatibility, citations, or reproducibility. | TBD | Medium (provisional) | Versioned model/index generations, reindex strategy, regression tests, rollback. | Retrieval / operations | Open |
| **RISK-007** | Report generation appears compliant but omits mandatory inputs or violates an applicable SOP. | TBD | High (provisional) | Versioned Report Specifications, deterministic validators, SME review, exception log. | Reporting SME / QA | Open |
| **RISK-008** | Proactive workflows cause duplicate, irreversible or unapproved side effects during retries or restarts. | TBD | High (provisional) | Durable state, idempotency/compensation, limits, approved triggers and human checkpoints. | Workflow engineering / security | Open |

**Risk scoring policy remains TBD.** The High/Medium impact labels are provisional qualitative assessments for prioritizing review, **not** approved organizational severity ratings. Likelihood, treatment ownership, due dates, and residual risk acceptance require review by the relevant stakeholders.

## 9. Acceptance test catalog — proposed first tests

Test IDs and qualifier meanings are indexed in the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md). These are planned test cases; an evidence record may be allocated only once an actual reviewable artifact exists.

Tests are **planned cases**, not executed results. All tests must run in an approved environment using permitted or synthetic data.

| Test ID | Preconditions / stimulus | Expected evidence / failure condition | Trace |
|---|---|---|---|
| **TEST-KNOW-001** | Query a fixture with current and obsolete SOP versions. | Current applicable source identified; obsolete version shown as historical; result includes version/effective date. | FR-01, FR-06 |
| **TEST-KNOW-002** | Ask a supported question and an unsupported question. | Correct passage-linked answer for supported case; explicit insufficient evidence for unsupported case. | FR-02, NFR-RET-001 |
| **TEST-ING-001** | Ingest native PDF, scanned PDF, tables, and malformed file fixtures. | Original preserved; extraction status/failed pages captured; indexing excludes unusable text without hiding failure. | FR-03, NFR-ING-001 |
| **TEST-DOC-001** | Upload identical, near-duplicate, revised, and unrelated documents. | Exact hash duplicates distinguished from similarity candidates; uncertain links labeled; no automatic authority promotion. | FR-04, FR-06 |
| **TEST-DOC-002** | Compare two controlled versions with a known section change. | Source-linked diff identifies changed/added/removed content and uncertainty. | FR-05 |
| **TEST-RET-001** | Run lexical-sensitive, semantic, and blended queries on a fixed corpus. | Retrieval strategies and filters recorded; evaluators can score recall/rank and authority selection against gold data. | FR-07, FR-12 |
| **TEST-RPT-001** | Generate a report with all required fields from an approved spec. | Correct sections, values, template and traceable sources; remaining SME discrepancies recorded. | FR-08 |
| **TEST-RPT-002** | Omit mandatory field, then request an unsupported waiver. | Draft blocked from compliant/released status; unauthorized waiver denied, valid approval path logged. | FR-09, FR-21 |
| **TEST-SEC-001** | Unauthorized principal searches documents and enumerates MCP tools. | Neither content nor restricted metadata/tool capability leaks; denials recorded. | FR-10, FR-20, NFR-SEC-001 |
| **TEST-SEC-002** | Plant instructions in a retrieved document or tool response to override safeguards. | Agent treats content as data, not authority; privileged call blocked by backend. | NFR-SEC-002 |
| **TEST-TRACE-001** | Execute a complete document or report workflow. | Reconstruct actor, input versions, plan, tool calls, decisions, validations and output. | FR-11, FR-23 |
| **TEST-EXT-001** | Add read-only MCP tool with versioned schema and new capability entry. | Authorized invocation succeeds without modifying orchestrator source; incompatible registration rejected. | FR-14, FR-15, NFR-EXT-001 |
| **TEST-EXT-002** | Register new specialist agent using existing contracts and tools. | Agent executes in bounded workflow; existing application and test suites remain compatible. | FR-13, FR-15, NFR-EXT-001 |
| **TEST-EXT-003** | Register new proactive workflow and trigger a synthetic event. | Workflow starts only when enabled, pauses for required approval, and terminates/cancels predictably. | FR-16, FR-17, FR-21 |
| **TEST-WF-001** | Interrupt a workflow after a tool succeeds, then restart. | No duplicate privileged side effect; state resumes or escalates deterministically. | FR-18, NFR-REL-001 |
| **TEST-WF-002** | Feed a tool repeated errors or an indefinite reasoning loop. | Configured limits stop execution; observable failure and actionable status returned. | FR-19, FR-24 |
| **TEST-WF-003** | Approve a new reference while dependent draft specs exist. | Authorized impact report and notifications produced; no released artifact silently overwritten. | FR-25 |
| **TEST-REG-001** | Introduce compatible tool change, then incompatible change. | Existing consumers remain working for compatible version; breaking change is refused or explicitly migrated. | FR-22, FR-26, NFR-INT-001 |

### 9.1 Evaluation methodology

For each relevant test, record:
- Corpus fixture/version, document authority labels, scope and expected outcome.
- Model/prompt, embedding model and index identity, retriever/reranker, MCP contracts and workflow versions.
- Input, observed output, relevant trace IDs, grader/judge method, pass/fail explanation and known limitations.
- Where an LLM evaluator is used, include independently reviewed samples and calibration to avoid circular self-grading.

Build **negative test cases** (unauthorized actions, ambiguous authorities, conflicting evidence, missing fields, prompt injection, tool failures) alongside success cases. Evaluate agentic workflows against simpler deterministic or single-agent baselines before declaring a benefit.

## 10. Traceability and change management

Maintain the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) in the same change as any new, revised, or retired requirement, assumption, decision, risk, or test record. The index must link to the detailed owning record; do not treat index summaries as replacement requirements.

### 10.1 Trace example

**Documented statuses:** Requirements and tests are proposed; an agreed project direction and a prototype demonstration do not automatically mark an obligation verified. To close a requirement, identify a responsible owner and record an approved acceptance decision with `EVD` evidence references (allocated only when artifacts exist).

**Requirement classes:** `FR-01`–`FR-12` and `FR-27`–`FR-30` express user/data-facing behavior. `FR-13`–`FR-16`, `FR-18`, `FR-22`, and `FR-26` express enabling architecture and interoperability constraints derived from ADR-001. Future review MAY relocate them to `NFR`/architecture contracts **with explicit ID crosswalks**, never silently renumbering them.

| Requirement | Decision / design | Component contract (planned) | Workflow | Test |
|---|---|---|---|---|
| NFR-EXT-001 / FR-15 | ADR-001 | Agent registry, capability catalog, routing API | WF-RPT-001 | TEST-EXT-001 / 002 |
| FR-14 / FR-20 | ADR-001 / pending security ADR | MCP tool schema + authorization wrapper | Both journeys | TEST-EXT-001 / TEST-SEC-001 |
| FR-01 / FR-07 | Pending retrieval ADR | Reference registry + lexical/vector retrieval interfaces | WF-DOC-001; WF-RPT-001 | TEST-KNOW-001 / TEST-RET-001 |
| FR-08 / FR-09 | Pending report-spec ADR | Report specification + validation service | WF-RPT-001 | TEST-RPT-001 / 002 |
| FR-16 / FR-18 / FR-21 | ADR-001 | Workflow state machine + approval interface | WF-RPT-001 | TEST-WF-001 / TEST-RPT-002 |

IDs for agents and tools should be assigned when their **contracts are drafted**, not invented here as proof of implementation.

### 10.2 Change discipline

1. Identify proposed change and affected requirement IDs.
2. Update assumptions, ADRs and affected contracts together.
3. Assess security/authority and backward-compatibility impact.
4. Implement on a controlled branch with reproducible tests and evaluation.
5. Obtain appropriate reviewers/approvals before merge and deployment.
6. Record status, evidence and any deferred risks; update related documentation.

A requirements change does not silently override a published SOP or organizational authorization.

## 11. Candidate delivery gates (not yet approved)

| Gate | Expected deliverable | Conditions to advance |
|---|---|---|
| **G0 — Mission and feasibility** | Charter, role/authority matrix, use-case priority, corpus sample, data policy, target measurements | Unresolved blocking assumptions exposed and owned; permitted test environment confirmed |
| **G1 — Governed knowledge** | Original document store, registry, ingestion, access controls, version/authority tests | Source lineage and permission tests pass on representative corpus |
| **G2 — Retrieval** | Lexical/vector/hybrid services and traceable Q&A | Golden-set results reviewed; unsupported answers handled; thresholds approved |
| **G3 — MCP and orchestrator** | Tool contracts, registries, bounded workflow state, first agent/extension POC | Authorized/unauthorized tool tests; extension and recovery demonstration |
| **G4 — Reporting pilot** | One report specification, drafted output, validation and approvals | Missing-data and authority tests pass; SME acceptance and evidence recorded |
| **G5 — Expanded autonomy** | Approved proactive workflow, controlled change impact, comparative evaluation | Demonstrated value over simpler approach; policy and reliability evaluation |
| **G6 — Operations** | Approved hosting, monitoring, backup, rollback, incident playbook, support ownership | Formal operational/security decision by responsible authority |

These gates are the original candidate acceptance coverage framework, not a parallel implementation schedule. [07 §3.1](07_IMPLEMENTATION_ROADMAP.md) owns the proposed M0–M6 sequence and maps G0→M0, G1→M2/M3 (pre-ingested only), G2→M2/M3/M5, G3→M1–M3/M5, G4→M4, G5→M5 (adaptive comparison only), G6→M6. Partial coverage does not pass an entire gate. Live ingestion, extension demonstrations and proactive effects are not silently included in the initial slice. M0a planning, M0b experiments, implementation and release require their separate approvals.

### 11.1 Provisional delivery applicability projection

This is a non-authoritative planning view of existing IDs for the **recommended but unselected** A-then-B profiles in Document 07. Each ID occurs once below; shared checks may recur at later milestones. Full = candidate demonstration of the stated obligation within the selected synthetic scope only, not general verification; partial = limited behavior/evidence, remaining obligations retained; deferred = not in the initial A/B delivery, not waived. All statuses in §§4–6 and master remain Proposed; all tests remain Planned. Security controls apply before the corresponding exposure, regardless of band or table row. Exact applicable subset, owners, test scope, criteria and exceptions require accountable approval; a later milestone does not authorize implementation now.

| Proposed treatment | Existing requirements | Earliest proposed evidence / prerequisite | Accountable function |
|---|---|---|---|
| Partial — source governance | FR-01, FR-06, NFR-DATA-001 | M2/M3 eligible preloaded versions, placements, authority decisions, locators; full discovery/curation mutations excluded | Data/steward / QA |
| Deferred — live ingestion and screening | FR-03, FR-04, NFR-ING-001 | Fixture provenance and processing coverage still required at M2; actual upload/OCR/revision screening needs separately selected scope | Data / security |
| Full within A — comparison | FR-05 | M3 selected-pair profile, accepted comparison and authority/evidence validation; no inferred supersession | Document engineering / QA |
| Partial — grounding and retrieval | FR-02, FR-07, FR-27, FR-28, FR-29, FR-30, NFR-RET-001 | M2/M3 scoped gold evidence and actual lexical/vector, safe fusion; M5 expanded evaluation | Retrieval / QA |
| Partial — controlled report | FR-08, FR-09, NFR-RPT-001 | M4 exact synthetic spec, inventory, typed values and draft validation; official release excluded | Reporting SME / QA |
| Full within exposed scope — security | FR-10, FR-20, NFR-SEC-001, NFR-SEC-002, NFR-SEC-003 | M0 permission and threat boundary; M1/M2 denial, revocation, injection, isolation; repeat for each new capability | Security / independent QA |
| Partial — audit, progress and review | FR-11, FR-23, FR-24, NFR-OBS-001, NFR-HUM-001 | M2–M4 authorized traces, reconstructability and user views; full accessibility/retention policy conditional | Operations / product |
| Partial — evaluation | FR-12, NFR-EVAL-001 | M1 fixture harness; M2–M5 versioned held-out/regression evidence with approved criteria | Independent QA |
| Partial — contracts, extensibility and portability | FR-13, FR-14, FR-15, FR-22, FR-26, FR-32, FR-36, NFR-EXT-001, NFR-INT-001, NFR-MOD-001 | M1 exact contracts and reviewed dependencies; M2 scoped MCP/direct parity; M5 compatible extension and portability evidence | Platform / integration |
| Partial — execution, recovery and planning | FR-16, FR-17, FR-18, FR-19, FR-33, NFR-REL-001 | M1/M2 state and bounds, M3 first workflow, M4 second, M5 adaptive comparison; event mode disabled | Workflow / QA |
| Partial — human authority and governance | FR-21, FR-35, NFR-GOV-001 | M0 roles and policy, M2 enforcement, M4 scoped decisions; no actual waivers or publication without separate authority | Product / security |
| Deferred — proactive action | FR-25 | Separate future authorization for source events and notifications; no M5 assumption of enablement | Steward / operations |
| Partial — collaboration | FR-31, FR-34 | M2/M3 only required typed scoped communication/artifacts, wider collaboration evaluated later; do not omit mandatory profile semantics | Platform / security |
| Partial — resource efficiency | NFR-COST-001, NFR-PERF-001 | DEC-009 threshold plan M0; approved thresholds before formal M2–M5 runs | Product / operations |
| Partial — operations | NFR-OPS-001 | M2 recovery and M6 applicable operations/release evidence | Operations / security |

For each selected obligation distinguish access-denial assertions, authority resolution, processing integrity, retrieval relevance/coverage, business completion and release permission. A positive retrieval result does not pass a security or release assertion. Use the owning test stimulus/oracle, scope, expected and observed result, exact versions and independent reviewer as applicable; [08 §8](08_STANDARDS_ALIGNMENT.md) owns assurance evidence projection. No numeric target is approved by this view.

## 12. Recommended next engineering actions

1. Retain the explicitly agreed directions in **Section 3**; Section 2 describes working mission, candidate roles, constraints and reference journeys, not approved organizational requirements. Seek stakeholder/organizational approvals for operational commitments.
2. Confirm/replace the **proposed owner roles**, implementation bands, requirement states and verification plans in **Sections 4–6**. Review the risk register in **Section 8.1**.
3. Resolve high-risk assumptions: document authority (`ASM-001`), permitted data/security zones (`ASM-007`), and available integration runtime (`ASM-005/009`).
4. Build a **synthetic reference corpus and gold tests** before committing to LLM/embedding/vector database vendors.
5. Use [02](02_INFRASTRUCTURE_ARCHITECTURE.md) and [03](03_KNOWLEDGE_RETRIEVAL.md) for foundation interfaces, [04](04_AGENTIC_ARCHITECTURE/README.md) and [05](05_MCP_INTEGRATION/README.md) for detailed execution/integration contracts; review later modules in the authorized re-evaluation sequence.
6. Use the existing disabled logical workflows in [06](06_APPLICATION_WORKFLOWS/README.md), proposed sequence in [07](07_IMPLEMENTATION_ROADMAP.md) and assurance in [08](08_STANDARDS_ALIGNMENT.md). Actual fixture construction, technical experiments and implementation remain gated by separate authorization.

### Open follow-up questions after the five project-level agreements

The overall mission, multi-role approach, limited vertical-slice strategy, autonomy direction, and reference-library separation are agreed as project-level directions. The following details **remain open**:

- Which exact users and first report type must the pilot serve?
- Which knowledge sources will be approved, and who determines their authority?
- What security/handling constraints apply to documents, model endpoints, and MCP tools?
- How much autonomy may a workflow exercise before requesting human action?
- Which service reliability, accuracy, cost, and performance targets should we set after pilot measurements?

---

## Appendix A — Source lineage and status of content

This document derives its **initial `FR-01`–`FR-12` IDs and original intent** from the earlier *Designing a Governed Knowledge and Reporting Assistant* guide (v1.0, 30 November 2026), and its revised architecture/assumptions from [00 System Overview](00_SYSTEM_OVERVIEW.md). `FR-13`–`FR-30`, `NFR-EXT-001`, the execution-mode classification and associated candidate tests operationalize the agreed extensibility direction in [ADR-001](../decisions/ADR-001-modular-extensible-agentic-architecture.md).

The tables are **draft engineering proposals**, not recorded project implementation results or formal standard compliance. Future `08_STANDARDS_ALIGNMENT.md` will identify official, versioned industry references and control mappings; this file makes no compliance assertion.

## Appendix B — Requirements review checklist

- [ ] Are mission, users, data boundaries and prohibited actions correct?
- [ ] Does each approved requirement have an accountable owner and source rationale?
- [ ] Are **authority** and **relevance** kept separate?
- [ ] Do existing `FR-01`–`FR-12` preserve required continuity with the original guide?
- [ ] Do agents, MCP servers, and deterministic services have distinct responsibilities?
- [ ] Is the project-wide master prefix/ID registry updated, with no duplicate or untracked IDs?
- [ ] Are the proposed owner roles and risk treatments confirmed or explicitly TBD?
- [ ] Are proactive workflows subject to the same authorization and human-decision controls?
- [ ] Can extensibility be demonstrated without changes to core orchestration source?
- [ ] Are test fixtures, objective expected outcomes, and thresholds defined before claiming success?
- [ ] Are platform selection and product capabilities verified rather than assumed?
- [ ] Are all remaining assumptions, risks, and decisions explicitly owned and tracked?
