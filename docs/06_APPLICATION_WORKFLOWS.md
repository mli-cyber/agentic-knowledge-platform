# 06 — Application and Workflow Architecture

**Version:** 0.5 — final integrated review candidate, 2026-12-11  
**Task:** doc06-specifications / Final integrated review · owner disposition pending  
**Source baseline:** [main faca306434fab2f4f3607225d8bf7dd721acf8f4d6585bb43815671ac9a6a72f](https://github.com/mli-cyber/agentic-knowledge-platform/commit/faca306434fab2f4f3607225d8bf7dd721acf8f4d6585bb43815671ac9a6a72f)  
**Navigation:** [Project state](../PROJECT_STATE.md) · [Task register](../TASK_REGISTER.md) · [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) · [Project README](../README.md)  
**Status:** Outline approved as design direction via [PR #3](https://github.com/mli-cyber/agentic-knowledge-platform/pull/3); Phase 1 detailed contracts refined in [integrated review](06_APPLICATION_WORKFLOWS/PHASE1_REVIEW_2026-12-11.md) and merged in PR #4; Phase 2 contracts refined in [review record](06_APPLICATION_WORKFLOWS/PHASE2_REVIEW_2026-12-11.md); merged PR #5; Phase 3 contracts refined in [review record](06_APPLICATION_WORKFLOWS/PHASE3_REVIEW_2026-12-11.md); merged PR #6; Phase 4 contracts refined in [review record](06_APPLICATION_WORKFLOWS/PHASE4_REVIEW_2026-12-11.md); PR #7 verified merged; [final integrated review](06_APPLICATION_WORKFLOWS/INTEGRATED_REVIEW_2026-12-11.md) candidate recommends design closure. No executable workflow, enabled binding, pilot selection or operational authorization.

**Current module:** [Document 06 module guide](06_APPLICATION_WORKFLOWS/README.md) · [06.00 Overview](06_APPLICATION_WORKFLOWS/06.00_APPLICATION_OVERVIEW.md) · [06.01 Composition](06_APPLICATION_WORKFLOWS/06.01_APPLICATION_COMPOSITION.md) · [06.02 Workflow Contracts](06_APPLICATION_WORKFLOWS/06.02_WORKFLOW_CONTRACTS.md) · [06.03 Interaction](06_APPLICATION_WORKFLOWS/06.03_REQUEST_AND_INTERACTION.md).

## 1. Purpose and ownership

Document 06 specifies the business-level composition of applications, workflows, governed knowledge, agent/skill/tool capabilities, human decisions and expected outputs. It answers what the application accepts, how it establishes a complete objective, how it coordinates the work and what makes the output acceptable. It does not create another orchestrator, evidence registry, authorization service, tool registry or deployment architecture.

| Existing canonical source | Responsibility retained | Document 06 handoff |
|---|---|---|
| [01 Requirements](01_REQUIREMENTS_ASSUMPTIONS.md) | Proposed functional/nonfunctional requirements (FR/NFR), agreed directions, open decisions, two reference journeys | Workflow-specific inputs, outcomes, conditions and traceability |
| [02 Infrastructure](02_INFRASTRUCTURE_ARCHITECTURE.md) | Infrastructure, isolation, persistence, deployment alternatives | Logical application/interaction boundaries and required services |
| [03 Knowledge](03_KNOWLEDGE_RETRIEVAL.md) §§5.5, 10.7, 11.2.1 | Authority, authorized evidence, need sufficiency, claim provenance | Report-field mapping, business validation, missing requirements, draft/release rules |
| [04 Agentic architecture](04_AGENTIC_ARCHITECTURE/README.md) | Agent, skill, planning, task graph, engine state, communication, artifacts, discretion, discovery | Reusable business workflow definitions, admissible application compositions, step-specific rules and completion predicates |
| [05 MCP and tool integration](05_MCP_INTEGRATION/README.md) | Model Context Protocol (MCP), tool contracts, exact binding, invocation, effect, acceptance, authorization and conformance | Candidate step bindings, missing business dependencies, business-level checkpoints and outcome mapping |

Use the accepted project-level direction [ADR-001](../decisions/ADR-001-modular-extensible-agentic-architecture.md) (Architecture Decision Record 001): compatible extensions should avoid substantial core changes, subject to verification. Keep the environment vendor independent and reuse existing roles; the number of logical roles is not a deployment count.

## 2. Scope and design alternatives

Existing reference journeys (Document 01 §2.4, master register) are **WF-DOC-001** (Workflow / Document / 001, document reconciliation) and **WF-RPT-001** (Workflow / Reporting / 001, controlled report creation). Both remain Proposed. WF-DOC-001 now has [candidate logical revision 0.1.0](06_APPLICATION_WORKFLOWS/06.04_DOCUMENT_RECONCILIATION.md), disabled; [WF-RPT-001 candidate logical revision 0.1.0](06_APPLICATION_WORKFLOWS/06.07_CONTROLLED_REPORT_WORKFLOW.md) is now proposed, disabled. Chapter/topic numbers are navigation, not versions or implementation priority. AGT = Agent, SKL = Skill, TOOL = tool contract; see master register for qualifiers and full identities.

| Pattern | Benefit | Limitation | Recommendation for initial design |
|---|---|---|---|
| Fixed deterministic workflow | Predictability, reproducibility, straightforward gates | Poor coverage of novel evidence gaps and uncertainty | Use for authority, deterministic validation, mandatory approval and state changes |
| Unrestricted model-directed execution | Flexible exploration | Unsafe/unclear completion, unbounded work, difficult reproducibility | Do not adopt |
| Constrained adaptive workflow | Stable mandatory milestones; bounded plans evolve with evidence | Requires typed graph validation, budgets and revalidation | Recommended; reuse 04.03/04.04, not a new engine |

Propose one reusable application composition model, two independent business workflow definitions, shared evidence/analysis procedures, report specifications and human review contracts. User-triggered read/propose and controlled draft preparation are candidate initial delivery scope per DIR-008/009. An upload is an authorized ingestion/write operation, not a read; start with authorized pre-ingested synthetic versions if needed for a read-only prototype. Promotion, waiver, official release, notification and proactive triggers remain separately controlled or disabled. General research and source-change impact are useful extensions (FR-25); do not allocate new workflow IDs at this outline gate. Exact pilot ordering remains DEC-001 and DIR-008, not selected.

## 3. Proposed modular document structure

Retain this stable entry point. The [module guide](06_APPLICATION_WORKFLOWS/README.md) and first four topics have been created using the [04 technical specification template](04_AGENTIC_ARCHITECTURE/SPECIFICATION_TEMPLATE.md). [06.04](06_APPLICATION_WORKFLOWS/06.04_DOCUMENT_RECONCILIATION.md) and [06.05](06_APPLICATION_WORKFLOWS/06.05_RESEARCH_AND_ANALYSIS.md) now drafted; [06.06](06_APPLICATION_WORKFLOWS/06.06_REPORT_SPECIFICATIONS.md), [06.07](06_APPLICATION_WORKFLOWS/06.07_CONTROLLED_REPORT_WORKFLOW.md) and [06.08](06_APPLICATION_WORKFLOWS/06.08_HUMAN_DECISIONS_AND_OUTPUT_LIFECYCLE.md) drafted; [06.09](06_APPLICATION_WORKFLOWS/06.09_ADAPTIVE_AND_EVENT_WORKFLOWS.md), [06.10](06_APPLICATION_WORKFLOWS/06.10_EVALUATION_AND_DEVELOPER_GUIDE.md), [06.11](06_APPLICATION_WORKFLOWS/06.11_REFERENCE_SCENARIOS.md) and [06.12](06_APPLICATION_WORKFLOWS/06.12_FUTURE_EXPLORATION.md) drafted. All thirteen topics now available. Do not duplicate previous canonical contracts.

| Topic / proposed filename | Owning purpose |
|---|---|
| 06.00_APPLICATION_OVERVIEW.md | Application boundaries, objectives, roles, architecture views, initial and expansion scope |
| 06.01_APPLICATION_COMPOSITION.md | Application manifest and objective routing, version resolution, workflow catalog admission; specialize 04.10 without replacing Unified Capability Discovery |
| 06.02_WORKFLOW_CONTRACTS.md | Versioned workflow definition and reusable step/fragment contracts, typed input/output mapping, triggers, dependency graph, mandatory outcomes, resource references, state and recovery mapping to 04.04 |
| 06.03_REQUEST_AND_INTERACTION.md | Structured request/goal, ambiguity, clarification, role-aware progress, questions, resumption, user-facing output and safe errors; reuse 04.03/04.07 |
| 06.04_DOCUMENT_RECONCILIATION.md | WF-DOC-001: ingestion/status, candidate identity/version match, exact differences, authority assessment, steward decision, incomplete results |
| 06.05_RESEARCH_AND_ANALYSIS.md | Shared research/analysis procedure: needs, bounded discovery, competing findings, numerical checks, claims, explicit gaps; not an allocated standalone workflow |
| 06.06_REPORT_SPECIFICATIONS.md | Versioned report specification (SPEC is reserved), authority/validity, field types and conditional applicability, source and evidence constraints, format/style/templates, exception eligibility, validation and version impact |
| 06.07_CONTROLLED_REPORT_WORKFLOW.md | WF-RPT-001: resolve spec, evidence, analysis, structured draft, validation, correction loop, review, approved output; pin revision and separate draft/release |
| 06.08_HUMAN_DECISIONS_AND_OUTPUT_LIFECYCLE.md | Business input vs steward determination vs permitted exception vs approval; artifact/review/release dimensions, decision scope and invalidation, export and audit; reuse trusted policy/effect contracts |
| 06.09_ADAPTIVE_AND_EVENT_WORKFLOWS.md | Business-level conditional planning, waits, failure/recovery and change-impact examples; reference existing engine and communication semantics; proactive expansion disabled pending approval |
| 06.10_EVALUATION_AND_DEVELOPER_GUIDE.md | Workflow conformance, fixture design, traceability, developer integration, second application reuse and migration; existing test plans first |
| 06.11_REFERENCE_SCENARIOS.md | End-to-end synthetic traces, alternative outcomes and cross-document dependencies; no execution claims |
| 06.12_FUTURE_EXPLORATION.md | Advanced report types, domain workflows, event automation and cross-application coordination as proposals only |

Review sequence: 06.00–06.03 common application/definition foundation; 06.04–06.05 document and research reuse; 06.06–06.08 report rules and lifecycle; 06.09–06.12 integration/verification and deferred topics. For readability, use small schemas/examples and cross-links in each owning topic, not one giant chapter. Machine-readable artifacts may follow in the detailed design: workflow definition and manifest schemas, report-spec and artifact/decision shapes, candidate binding map, synthetic graph/fixtures. These are proposals; do not create executable configurations or allocate versions now.

## 4. Two reference workflow blueprints

These are illustrative business-level traces with unallocated local step names. No actual data, enablement, execution or approval is implied. Candidate role/skill/tool links are from 04.01/04.02 and 05.02/05.09; every binding requires a compatible approved implementation, resolved dependency closure, environment enablement and current authorization. A missing required dependency blocks admission of an executable workflow; it is not repaired by inventing a tool.

### 4.1 WF-DOC-001 — document reconciliation

```mermaid
flowchart TD
  A[Authorized upload or selected pre-ingested document] --> B[Check processing coverage and identity]
  B --> C[Find eligible related versions]
  C --> D[Compare exact differences and evidence]
  D --> E[Resolve applicable authority]
  E --> F{Unresolved steward decision required?}
  F -->|Yes| G[Record question and await decision]
  G -->|Valid decision| E
  F -->|No| H[Validate source-linked reconciliation]
  H --> I[Return complete or qualified findings]
  B -->|Incomplete extraction| J[Explicit gap or wait]
  D -->|Inadequate comparison| J
```

| Step | Candidate capability | Required result |
|---|---|---|
| Identity/coverage | Deterministic ingestion/metadata services; TOOL-DOC-002 | Authorized versions, placements, extraction/index status and gaps |
| Candidate relation | AGT-DOC-001 with SKL-DOC-001; AGT-RSCH-001 with SKL-KNOW-001 as appropriate | Eligible candidate related versions, duplicate classification and uncertainty; no source identity assertion based only on similarity |
| Difference comparison | TOOL-DOC-001 and TOOL-KNOW-003 via eligible reconciliation skill/agent | Source-linked changes, exact original locators and coverage |
| Authority | SKL-KNOW-001 with TOOL-KNOW-002, governed resolution service | Applicable decision or explicit unresolved outcome; permission and historical date retained |
| Review | Designated steward for identity/authority decision where required; quality checks, scoped artifact store | Versioned reconciliation findings and unresolved questions; no automatic promotion |

Completion of a reconciliation assessment may legitimately identify no related version or unresolved lineage; define whether the requested objective is an assessment or an authorized official disposition. Do not claim a governing reference change merely because a comparison completed. Actual promotion is separately authorized, requires a reviewed mutation contract, and is outside initial read/propose design.

### 4.2 WF-RPT-001 — controlled report creation

```mermaid
flowchart TD
  A[Authorized report request] --> B[Resolve applicable approved specification]
  B -->|Unresolved| X[Clarify or blocked qualified draft]
  B -->|Resolved| C[Derive field and evidence needs]
  C --> D[Research and analyze eligible evidence]
  D --> E[Evaluate conditions and typed values]
  E --> F[Compose source-linked draft]
  F --> G{Validate requirements and claims}
  G -->|Recoverable gap| D
  G -->|Required human input or exception| H[Wait for authorized decision]
  H -->|Valid input or eligible decision| C
  H -->|Denied or expired| X
  G -->|Valid| I[Review exact artifact revision]
  I --> J{Requested outcome and policy}
  J -->|Draft only| K[Return qualified or validated draft]
  J -->|Authorized release requested| L[Independent approval and current effect gate]
  L -->|Approved and verified| M[Release through approved service]
  L -->|Denied or stale| X
```

| Step | Candidate capability | Required result |
|---|---|---|
| Interpret request | AGT-PLAN-001 + trusted graph validation | Interpreted objective, mandatory outcomes, scope and limits; clarify ambiguity |
| Resolve spec | TOOL-RPT-001 via eligible AGT-RPT-001; SKL-KNOW-001 / authority resolver as appropriate | Applicable approved specification or explicit gap; no invented rules |
| Evidence | AGT-RSCH-001 / SKL-KNOW-001; TOOL-KNOW-001/002/003 through eligible bindings | Need records, evidence refs, authority, gaps and dependency snapshot |
| Analysis | AGT-ANL-001; TOOL-DATA-001 for reviewed ratio; deterministic structured-value/date operations unresolved | Verified values, claims, calculation provenance, contradictory findings |
| Draft and check | AGT-RPT-001; SKL-RPT-001; AGT-EVAL-001; deterministic validation/rendering service unresolved | Versioned draft, field dispositions, claim validation and required questions |
| Decision and output | Trusted human checkpoint/authorization/engine and approved export service | Applicable decision bound to draft, evidence and scope; independent release gate if requested |

A verified report specification defines all applicable mandatory needs, conditional dependencies and eligible omissions. A model may propose provisional needs, never establish governing requirements. Known-empty or unknown mandatory set does not establish a coverage percentage; use Document 03's separate coverage and sufficiency semantics. Preserve the existing synthetic equipment example: 85 of 100 serviceable (85%), a below-90% narrative rule, six of eight known needs supported, missing narrative and reviewer. The known subset ratio is 75%; if the complete requirement set is unknown formal coverage is not established. No release; a qualified incomplete draft may satisfy a specifically scoped draft objective, not a compliant-publication objective.

## 5. Architectural gap and dependency review

Sources: 01 FR-03–09, FR-16–26 and FR-31–36; 03 §10.7/11.2.1; 04.03–04.07/04.10; 05.02 §4.1, 05.09 and candidate binding map. These are proposed gaps or decisions to resolve, not new requirements or discovered runtime defects.

| Gap | Why it matters | Proposed owner/next action |
|---|---|---|
| Application and workflow definition schema/catalog | Manifest points to unallocated workflow versions; no concrete step outcome or version closure | 06.01/06.02 specialize 04.10, declare typed contracts and admission; choose smallest definition model |
| Request and objective mapping | Distinguish draft, research, comparison, official change; preserve mandatory goal and constraints | 06.03 defines request/checkpoints using 04.03 objective record |
| Document metadata/candidate selection, ingestion and authorized draft storage | compare_versions needs known version/placement; extraction status cannot ingest; uploads are effects | 06.04 map 03 backend operations, propose separately scoped service contracts if needed |
| Approved report specification and conditional rules | get_report_spec cannot establish an unknown rule set; SPEC IDs reserved; missing requirement semantics | 06.06 define versioned spec, field/condition/waiver policy, authority and evidence binding; no actual approved spec yet |
| Structured values, date computation and citation validation | calculate_ratio needs referenced operands; citation existence not semantic support | 06.05/06.07 propose typed value/date/validator interfaces; prefer deterministic services; only expose as tool if justified |
| Field validator and rendering | review agent's finding is not deterministic conformance; format and template version must be verified | 06.06/06.07 define draft and validation/render outputs; separate report spec from template |
| Decision and artifact lifecycle | Input, waiver, steward decision, approval and release not interchangeable; version/expiry/current access | 06.08 specify business decision and draft/release transitions using 04.07 and 05.06; no mutation authorization implied |
| Completion, wait, retry and compensation | Tool execution/business outcome/effect/validation differ from workflow acceptance and release; unknown external effect blocks retry | 06.02/06.09 map to 04.04 and 05.05; define objective-specific stop/partial/recovery and stale-result behavior |
| Change-impact and notification | FR-25 expansion depends on dependency lookup and independently authorized outbound actions | 06.09/06.12 design placeholders only; not first pilot by default |
| Application-level conformance and observability | Existing shape fixtures do not exercise whole workflows or business compliance | 06.10/06.11 map existing tests, actual workflow fixtures and independent evidence; no new test IDs until defined |

Do not require a new MCP tool for every dependency. Use trusted deterministic services for parsing, identity, calculations, state, validation and approvals; expose independently bounded reusable operations only when caller and interoperability needs justify them. Any resulting change to 03–05 must be linked to a concrete workflow gap, reviewed with affected owners and versioned; no silent contract mutation.

## 6. Traceability and design review gates

| Focus | Existing proposed requirements | Representative existing planned tests |
|---|---|---|
| Reconciliation and scope | FR-01–07, FR-10, FR-27–30 | TEST-DOC-001/002/003, TEST-ING-001/002 |
| Report and evidence | FR-02, FR-08/09, FR-11/12, FR-21 | TEST-RPT-001/002/003, TEST-WF-006 |
| Workflow definition and bounded execution | FR-16–19, FR-23/24, FR-33 | TEST-WF-001/002/004/005/007/009/010 |
| Composition and communication | FR-13–15, FR-22/26, FR-31/32/34–36, NFR-EXT-001 | TEST-EXT-001/002/005/006, TEST-COM-001/003/004/005, TEST-GOV-001, TEST-INT-025 |
| Authorization, effect and change impact | FR-10/20/21/25, FR-17, NFR-SEC-001/002/003 | TEST-SEC-001/002/003/004/005, TEST-WF-003/008, TEST-INT-023/024 |

Slash abbreviations expand within the preceding prefix/domain (e.g., TEST-DOC-001/002 means TEST-DOC-001 and TEST-DOC-002); numeric ranges are inclusive. All listed identifiers already exist; source documents retain original definitions/status. Master v0.9.1 has 220 IDs and 99 planned tests. No new technical IDs at outline review. No acceptance test executed in this task. Reuse common Capability Conformance Framework in 05.08 §5: schema, dependencies, compatibility, policy, behavior, regression, traceability; enablement remains separate. Build workflow-specific fixtures and plan new cases only if existing tests leave material uncovered behaviors.

## 7. Design directions accepted at outline gate (historical proposal)

The following outline proposals were accepted by the user and merged in PR #3; detailed contract choices and operational authorization remain separate:
1. Adopt the modular 06.00–06.12 structure and phased review sequence.
2. Use constrained adaptive workflows with deterministic mandatory gates, not a second execution engine.
3. Develop the two existing reference journeys independently, sharing research/analysis and report-field procedures; defer standalone research workflow identity and proactive expansion until justified.
4. Define report specification separately from report template, structured draft, validation evidence and release approval. Keep an unknown mandatory set explicitly unresolved.
5. Initially target an illustrative read/propose and controlled draft path, with pre-ingested synthetic inputs where appropriate. Compare small pilot alternatives in Document 07; actual selection and write/approval policy remain open (DEC-001/004/005/006/007/009/010/011). Do not enable candidates or invent organizational roles.

Alternative first slice: (a) pre-ingested document reconciliation, lower report-rule complexity; (b) one synthetic report against a reviewed fixture specification, demonstrates the cross-document integration; (c) combined sequence, higher dependency cost. Recommend designing both, selecting one bounded initial implementation after reviewing dependencies. Do not decide the actual pilot now.

## 8. Handoff and review disposition

The prior Document 05 review is closed through PR #2. Main includes continuity PR #1. This outline task reviews the relevant source sections, existing IDs and disabled binding map; does not execute the 05 validator again or claim runtime conformance. All seven tool bindings remain disabled; no source evidence, report spec, actual authority, technology stack or pilot selected. The 21 semantic reference vectors remain unexecuted as backend tests. Any unresolved dependency required for an executable workflow remains a blocker to that execution, not to the outline.

Outline disposition: PR #3 merged at 91669a10153ede1c2afa8702e0a25712abbaf340500799b69169ba0136c73c1d. Phase 1 (06.00–06.03) is now drafted on the review branch; see the module guide for exact files and limitations. PR #4 verified merged at e3fb382c6e5230bc652ff44e81b820449750dbd4ab77e276ef4c0bb3664a0f3d. Phase 2 candidate contains the first disabled logical reconciliation definition and shared research procedure. PR #5 verified merged at 342361102aa5a5b328038481b3bdb40ca06d265114a9f7d324bc75a935ef6fa0. PR #6 verified merged at 47ead0f23582f940c86ab02025329969af2129556d28e397d58cd4a1b7538825. Phase 4 reviewed and corrected to v0.1.1. PR #7 verified merged at 8bd8e391ab6a3f22f0524e2125e54f3344a216d406dfbc5d2596d18b533a97c3. Final integrated review completed on review branch; see [review record](06_APPLICATION_WORKFLOWS/INTEGRATED_REVIEW_2026-12-11.md). Obtain owner disposition/merge before Document 07. The original outline blueprints remain illustrative, not executable definitions. No new technical IDs or runtime test claims.
