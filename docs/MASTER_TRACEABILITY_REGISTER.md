# Master Traceability Register and Prefix Dictionary

**Status:** Draft identifier governance / live index (not a product authorization)  
**Version:** 0.2  
**Updated:** 2026-12-10  
**Project:** Agentic Knowledge & Reporting Platform

## Purpose and authority

This is the **single repository-wide directory of ID prefixes and assigned/candidate IDs**. The owning document remains authoritative for each record's full text, owner, status and approval evidence. This register is a **synced summary index**, not a replacement for the technical chapters. If a value conflicts with its owning record, repair the index and flag the conflict; do not silently change the owning document.

- [01 — Requirements, assumptions, decisions, risks and tests](01_REQUIREMENTS_ASSUMPTIONS.md)
- [02 — Infrastructure, prototype/test planning and candidate ADRs](02_INFRASTRUCTURE_ARCHITECTURE.md)
- [ADR-001 — Extensible modular design](../decisions/ADR-001-modular-extensible-agentic-architecture.md)

**Critical distinction:** An ID's existence does not mean a capability is implemented, verified or approved. Candidate ADRs and proposed workflows are included so that references are traceable. Illustrative IDs such as `AGT-RSCH-001` and `TOOL-KNOW-001` appearing in prose **are not allocated** by that mention alone.

## 1. Master prefix dictionary

| Prefix | Defined record type | Detailed owner | Example format | Number indexed | Rules |
|---|---|---|---|---:|---|
| **DIR** | Agreed project direction; not formal organizational approval | 01 / ADRs | `DIR-006` | 9 | Never reuse unused DIR-001 just to fill a gap |
| **ADR** | Architecture decision record; accepted or candidate | decisions/ | `ADR-001` | 7 | Candidate ADR-002–007 are not adopted |
| **FR** | Functional requirement; user/system behavior or enabling contract | 01 | `FR-07` | 30 | FR-07 is parent; FR-27–30 are independently tested children |
| **NFR** | Quality/security/portability requirement | 01 | `NFR-EXT-001` | 18 | Suffix contains topic and sequence |
| **ASM** | Unverified assumption with owner and validation path | 01 | `ASM-001` | 12 | Open until validated; agreement is not validation |
| **DEC** | Open decision requiring authority and evidence | 01 | `DEC-001` | 11 | Close with decision record and actor/date |
| **RISK** | Potential adverse outcome; impact/likelihood/mitigation | 01 | `RISK-001` | 8 | New in v0.2; impacts provisional |
| **WF** | Workflow definition or reference journey | 06 (detail); 01 (initial) | `WF-DOC-001` | 2 | May be proposed before executable workflow exists |
| **AGT** | Agent role/contract (not generic service) | 04 | `AGT-<domain>-001` | 0 | No actual agent contract allocated yet |
| **TOOL** | Tool/MCP capability contract | 05 | `TOOL-<domain>-001` | 0 | Example names are not allocated contracts |
| **TEST** | Test case / evaluation plan | 01, 02; tests/ after build | `TEST-EXT-001` | 30 | Planned ≠ executed/passed |
| **CMP** | Logical/physical component contract | 02 / contracts/ | `CMP-001` | 0 | Reserved; no component contract allocated yet |
| **SPEC** | Report specification | 06 / contracts/ | `SPEC-001` | 0 | Reserved; no approved report type yet |
| **EVD** | Evidence artifact for verification/decision | tests/ / evidence store | `EVD-001` | 0 | Reserved; never claim evidence before artifact exists |

**Interpret counts carefully:** 7 ADR IDs are indexed, but only **ADR-001 is accepted**; ADR-002–007 are proposals. 2 workflows are reference journeys, not working implementations. `TEST` entries are **test plans**, not passing results. Zero-count prefixes are intentionally reserved for future work.

## 2. How to read an identifier

Identifiers can have **two different kinds of abbreviations**:

- **Record-type prefix (first segment):** What *kind* of thing is being tracked: `AGT` (agent), `NFR` (nonfunctional requirement), `TEST` (test case), etc. These are defined in Section 1 above.
- **Domain/qualifier code (optional middle segment):** *Which function or technical subject* the record concerns: `RSCH` (research), `EXT` (extensibility), `RET` (retrieval), etc. These are defined in the dictionary below.
- **Sequence number (last segment):** Unique number within the relevant prefix/domain namespace. The sequence is not a version, severity, priority, or count of deployed components.

| Example ID | Record type | Domain/qualifier | Sequence | Interpretation | Status of example |
|---|---|---|---|---|---|
| `AGT-RSCH-001` | `AGT`: agent | `RSCH`: research | `001` | A research agent | **Illustrative, not registered or implemented** |
| `NFR-EXT-001` | `NFR`: nonfunctional requirement | `EXT`: extensibility | `001` | Extensibility requirement 001 | **Registered, proposed** |
| `TEST-EXT-001` | `TEST`: test case | `EXT`: extensibility | `001` | First extensibility test | **Registered, planned; not executed** |
| `WF-DOC-001` | `WF`: workflow | `DOC`: document | `001` | Document workflow 001 | **Reference workflow, proposed** |
| `TOOL-KNOW-001` | `TOOL`: tool interface | `KNOW`: knowledge | `001` | Knowledge tool contract | **Illustrative, not registered** |
| `FR-07` | `FR`: functional requirement | None | `07` | Functional requirement 07 | **Registered, proposed** |

**Why different lengths?** Some historical IDs use two digits (e.g., `FR-07`), many newer ones use three. Qualifier codes such as `RET` and `RSCH` can have different lengths; they are controlled labels rather than acronyms that can always be inferred from the letters. We will preserve existing IDs and document all new codes explicitly.

### 2.1 Master domain/qualifier abbreviation dictionary

| Code | Full meaning | Used in / example | Intended scope |
|---|---|---|---|
| **COST** | Cost and resource efficiency | `NFR-COST-001` | Nonfunctional cost / resource consumption |
| **DATA** | Data quality, identity, and provenance | `NFR-DATA-001` | Data lineage and versioning |
| **DOC** | Documents / document processing | `WF-DOC-001, TEST-DOC-001` | Document upload, reconciliation, comparison |
| **EVAL** | Evaluation / regression evaluation | `NFR-EVAL-001` | Evaluation controls and tests |
| **EXT** | Extensibility / extension | `NFR-EXT-001, TEST-EXT-001` | Adding agents, tools, MCP capabilities, workflows without unnecessary core changes |
| **GOV** | Governance | `NFR-GOV-001` | Traceability and policy ownership |
| **HUM** | Human interaction / usability | `NFR-HUM-001` | Human-centered usability and accessibility; not human-approval authority by itself |
| **INF** | Infrastructure | `TEST-INF-001` | Infrastructure integration and acceptance tests; NOT information |
| **ING** | Ingestion | `NFR-ING-001, TEST-ING-001` | Document ingestion and processing |
| **INT** | Integration / interoperability | `NFR-INT-001` | Interface and MCP compatibility; NOT intelligence |
| **KNOW** | Knowledge | `TEST-KNOW-001, TOOL-KNOW-001` | Knowledge-related capabilities, including retrieval; TOOL example unallocated |
| **MOD** | Modularity / portability | `NFR-MOD-001` | Replaceable platform/service boundaries; NOT model |
| **OBS** | Observability | `NFR-OBS-001` | Tracing, metrics, logs, operations insight |
| **OPS** | Operations | `NFR-OPS-001` | Backup, operational support, maintenance |
| **PERF** | Performance | `NFR-PERF-001` | Latency, throughput, scaling metrics |
| **REG** | Registry and compatibility | `TEST-REG-001` | Registration/version-contract compatibility test; NOT automatically regression |
| **REL** | Reliability / recovery | `NFR-REL-001` | Restart, retries and system reliability |
| **RET** | Retrieval | `NFR-RET-001, TEST-RET-001` | Search and evidence retrieval; NOT retention |
| **RPT** | Reporting | `WF-RPT-001, NFR-RPT-001` | Report generation and validation |
| **RSCH** | Research | `AGT-RSCH-001` | An example research agent role; not allocated/implemented |
| **SEC** | Security | `NFR-SEC-001, TEST-SEC-001` | Authorization, isolation and security controls |
| **TRACE** | Traceability / execution tracing | `TEST-TRACE-001` | End-to-end reconstruction of source/task/tool decisions |
| **WF** | Workflow | `TEST-WF-001` | Workflow execution tests; also separately a main prefix for workflow definitions |

**Clarifications that matter for this project:** `EXT` means **extensibility**, not "external"; `RET` means **retrieval**, not "retention"; `INT` means **integration/interoperability**, not "intelligence"; `INF` means **infrastructure**, not "information"; `MOD` means **modularity/portability**, not "model". `REG` is assigned here to **registry/contract compatibility testing**; use `EVAL` for general model/evaluation regression testing.

### 2.2 How to add a new qualifier

A new qualifier may be introduced whenever a new agent domain, tool family, requirement category, or test area needs one. **There is no restriction to the codes listed today.**

1. Propose a short, readable, unambiguous uppercase code, ideally three to five letters, and its *full expansion*. Consider potential collisions with existing codes.
2. Add the code to the master domain dictionary **before** assigning an ID; list where it is used and what it excludes.
3. Allocate the ID in the owning technical register with purpose, owner role, status, and contract/test reference. Then add it to Section 3's master index.
4. Update links and any automated validations in the same reviewed change. Do not rename existing IDs casually; record an alias/crosswalk when needed.
5. Keep **ID identity**, **contract version**, **implementation status**, and **run instance IDs** as separate fields.

**Illustrative future codes (not allocated):** `GEO` could mean geospatial analysis; `MON` monitoring; `QUAL` quality evaluation. They are **not approved codes or registered entities** until documented and assigned in a future change.

## 3. Master ID table

All currently assigned records and separately labeled *candidate* architecture decisions are indexed below. "Owner" is a **proposed role**, unless the source explicitly records an actual accountable person. Use the linked source to review the complete record.

| ID | Type | Short description | Status | Proposed owner | Owning source |
|---|---|---|---|---|---|
| `DIR-002` | Direction | Platform independence: Foundry is an option to evaluate, not a required deployment target. | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-003` | Direction | Explicit MCP and vector retrieval architecture. | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-004` | Direction | Controlled agent autonomy. | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-005` | Direction | Living, implementation-oriented documentation. | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-006` | Direction | Mission: Keep knowledge management, analytical assistance, and report generation in the target | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-007` | Direction | Users: Design for multiple authorized roles and types of user, but pilot with a limited define | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-008` | Direction | First prototype: Build a *small, end-to-end vertical slice* that exercises genuine integration | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-009` | Direction | Autonomy: Design to support reactive, task-autonomous, and proactive/event-driven execution. I | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-010` | Direction | Reference authority: Separate a governed Authoritative Reference Library from permission-scope | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ADR-001` | Architecture decision | Modular extensible agentic architecture | Accepted (project) | Project owner | [ADR-001](../decisions/ADR-001-modular-extensible-agentic-architecture.md) |
| `ADR-002` | Architecture decision | Hosting and deployment topology | Proposed only | Architecture / designated approver | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `ADR-003` | Architecture decision | Persistence boundaries | Proposed only | Architecture / designated approver | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `ADR-004` | Architecture decision | Vector and lexical retrieval engines | Proposed only | Architecture / designated approver | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `ADR-005` | Architecture decision | MCP topology and compatibility | Proposed only | Architecture / designated approver | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `ADR-006` | Architecture decision | Workflow durability and recovery | Proposed only | Architecture / designated approver | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `ADR-007` | Architecture decision | Model endpoint abstraction and data-handling | Proposed only | Architecture / designated approver | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `FR-01` | Functional | Authorized users SHALL discover source documents and view governing version, effective date, a | Proposed | Knowledge steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-02` | Functional | Grounded answers SHALL identify document, version, and source passage for substantive source-d | Proposed | Retrieval / QA lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-03` | Functional | Ingestion SHALL accept approved file formats, preserve originals, extract text/tables where su | Proposed | Data ingestion lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-04` | Functional | Upload screening SHALL distinguish exact duplicates, candidate near-duplicates/revisions, and  | Proposed | Data ingestion lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-05` | Functional | Authorized users SHALL be able to request or receive a source-linked difference report for sel | Proposed | Reference steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-06` | Functional | Authorized curators SHALL manage approval, supersession, retirement, and applicable reference  | Proposed | Reference steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-07` | Functional | The platform SHALL provide authorized, source-traceable retrieval using complementary lexical  | Proposed | Retrieval lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-08` | Functional | Reporting SHALL apply the selected, versioned approved format, style, process, and required da | Proposed | Reporting SME | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-09` | Functional | Missing mandatory inputs SHALL produce explicit user questions or draft blockers; eligible omi | Proposed | Reporting SME | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-10` | Functional | Role/item-level authorization SHALL govern ingestion, metadata, retrieval, memory, generation, | Proposed | Security authority | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-11` | Functional | Major events, source/specification versions, validation outcomes, tool invocations, and approv | Proposed | Operations / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-12` | Functional | The system SHALL support reproducible regression evaluation for retrieval, source authority, a | Proposed | Evaluation lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-13` | Functional | The system SHALL maintain a versioned Agent Registry describing each logical agent/decision fu | Proposed | Agent engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-14` | Functional | The system SHALL support registration, discovery, and invocation of approved MCP-exposed tools | Proposed | MCP / integration lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-15` | Functional | The orchestrator SHALL route to eligible registered agents/tools through contracts or configur | Proposed | Agent engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-16` | Functional | Workflow definitions SHALL be independently versioned and declare triggers, inputs, states, de | Proposed | Workflow engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-17` | Functional | The architecture SHALL accommodate reactive, task-autonomous, and proactive/event-driven workf | Proposed | Product / workflow lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-18` | Functional | The orchestrator SHALL persist sufficient workflow state to pause, resume, retry, cancel, and  | Proposed | Workflow engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-19` | Functional | The system SHALL enforce per-workflow/agent limits (steps, retries, elapsed time, token/tool c | Proposed | Workflow engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-20` | Functional | Tool use and delegated tasks SHALL be constrained by caller authorization and the declared cap | Proposed | Security / integration | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-21` | Functional | Privileged changes (e.g., official source promotion, permitted exceptions, publication) SHALL  | Proposed | Reporting approver / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-22` | Functional | The system SHALL support compatible capability updates and explicit rejection/migration of bre | Proposed | Integration engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-23` | Functional | The system SHALL record agent reasoning artifacts relevant to decisions (plan, selected action | Proposed | Observability lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-24` | Functional | Authorized users SHALL be able to inspect workflow progress, outstanding approvals, actionable | Proposed | UX / product owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-25` | Functional | The platform SHALL support an event-to-action workflow for approved source changes: discover d | Proposed | Reference steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-26` | Functional | The system SHALL expose an extensible Capability Catalog and Workflow Catalog with ownership,  | Proposed | Platform / integration lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-27` | Functional | Before any result or sensitive metadata is exposed, the retrieval service SHALL apply verified | Proposed | Security / reference steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-28` | Functional | The retrieval service SHALL expose testable lexical retrieval for exact identifiers, terms, ac | Proposed | Retrieval lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-29` | Functional | The retrieval service SHALL expose testable vector retrieval with known embedding-space identi | Proposed | Retrieval lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-30` | Functional | The retrieval service SHALL provide an evaluated method to fuse and/or rerank eligible results | Proposed | Retrieval / evaluation lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-COST-001` | Nonfunctional | Resource efficiency : Record model/token usage, embedding/index/storage/tool costs, and human- | Proposed | Product / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-DATA-001` | Nonfunctional | Provenance : Preserve original document IDs, versions, extraction provenance, index/embedding  | Proposed | Data engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-EVAL-001` | Nonfunctional | Regression control : Version models, prompts, rules, indexes, tool contracts, and test sets; r | Proposed | Evaluation lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-EXT-001` | Nonfunctional | Extensibility : For compatible new tool, agent and workflow definitions: permit registration/c | Proposed | Platform / agent architecture | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-GOV-001` | Nonfunctional | Governance : Maintain stable requirement IDs, decisions, ownership, approval status, change hi | Proposed | Product / governance | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-HUM-001` | Nonfunctional | Usability / accessibility : Make source authority, uncertainty, progress, human actions, and b | Proposed | Product / accessibility | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-ING-001` | Nonfunctional | Ingestion quality : Measure extraction success by file/page/type and index consistency; report | Proposed | Ingestion lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-INT-001` | Nonfunctional | API / MCP compatibility : Validate schemas and protocol compatibility on each supported implem | Proposed | Integration lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-MOD-001` | Nonfunctional | Portability : Separate domain contracts from platform adapters; demonstrate representative dep | Proposed | Platform architecture | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-OBS-001` | Nonfunctional | Observability : Emit correlated run/step/tool events, error taxonomy, measured latency/cost, a | Proposed | Operations / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-OPS-001` | Nonfunctional | Operations : Define backup/recovery, retention, rollback, incident handling, support roles, an | Proposed | Operations / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-PERF-001` | Nonfunctional | Performance : Measure p50/p95 request latency, retrieval latency, ingestion throughput, corpus | Proposed | Performance engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-REL-001` | Nonfunctional | Reliability / recovery : Measure successful workflow completion, restart behavior, replay safe | Proposed | Workflow / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-RET-001` | Nonfunctional | Retrieval quality : Measure authority correctness, retrieval recall, ranking quality, citation | Proposed | Retrieval / evaluation lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-RPT-001` | Nonfunctional | Report quality : Measure mandatory-field completeness, numeric accuracy, citation support, for | Proposed | Reporting SME / QA | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-SEC-001` | Nonfunctional | Least privilege : Every tool/API/data operation enforces caller identity, data scope, and appr | Proposed | Security authority | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-SEC-002` | Nonfunctional | Trust boundaries : Untrusted document/tool content cannot override governing instructions, too | Proposed | Security / red team | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-SEC-003` | Nonfunctional | Data segregation : Reference, team/user workspace, task memory, and output access remain isola | Proposed | Security / data steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-001` | Assumption | An accountable authority can identify, approve, and manage governing organizational references | Open | Product owner / reference steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-002` | Assumption | Authorized users may upload documents to scoped user/team workspaces. | Open | Security / data steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-003` | Assumption | Reporting requirements can be identified, versioned, and represented as testable report specif | Open | Reporting SME | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-004` | Assumption | The organization can designate allowed tool actions, autonomy limits, approval roles, and esca | Open | Security / mission owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-005` | Assumption | An authorized environment can host/integrate LLMs, embeddings, lexical/vector search, MCP, wor | Open | Platform / security architecture | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-006` | Assumption | Representative, lawfully usable sample documents, report types, and evaluation data will be av | Open | Product owner / test lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-007` | Assumption | Data classification, handling, tenancy, and security boundaries can be defined and enforced. | Open | Security / data authority | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-008` | Assumption | The deployment platform remains unselected; Foundry may be evaluated as one option. | Open | Architecture / product owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-009` | Assumption | Required MCP capabilities can run or be accessed under the target environment's approved netwo | Open | Integration / security lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-010` | Assumption | Reference lifecycle events and user upload events are exposed, or can be polled at acceptable  | Open | Data steward / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-011` | Assumption | Approved human approvers can respond through an auditable channel, including after workflow re | Open | Reporting owner / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-012` | Assumption | Stable identities, version policies, and retention rules can be defined for documents, embeddi | Open | Data architecture / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-001` | Decision | Who are first-release users and which organizational use cases are in scope? | Open | Sponsor / product owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-002` | Decision | Which sources are governing, how are versions resolved, and who can approve changes? | Open | Reference owner / reporting SME | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-003` | Decision | What document types, languages, tables, file sizes, and corpus scale are required? | Open | Users / data engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-004` | Decision | Which security/handling zones and data classifications are approved? | Open | Security authority | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-005` | Decision | Which hosting environments, LLMs, embedding/vector/lexical engines, and identity services are  | Open | Architecture / platform / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-006` | Decision | What is the first report type, its rules, exception policy, and approving roles? | Open | Reporting SME | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-007` | Decision | Which tools are MCP exposed versus internal APIs, and what MCP compatibility/version is requir | Open | Integration lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-008` | Decision | Which functions merit adaptive LLM agents versus deterministic services? | Open | AI engineering / evaluation lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-009` | Decision | What measurable thresholds govern retrieval, reporting, latency, cost, reliability, and recove | Open | Product / QA / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-010` | Decision | Which proactive triggers and side effects are allowed, and what approval/notification mechanis | Open | Product / security / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-011` | Decision | What source change, model/index change, and tool version policies require re-evaluation or rea | Open | Product / QA / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-001` | Risk | Retrieval returns superseded or non-governing material as authoritative, causing incorrect ana | Open | Reference steward / retrieval lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-002` | Risk | Vector/lexical retrieval leaks restricted document metadata or content across workspace bounda | Open | Security / data engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-003` | Risk | MCP tool or agent executes actions outside legitimate scope, or untrusted text redirects execu | Open | Security / integration lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-004` | Risk | Over-complex multi-agent architecture delays delivery without improving outcomes. | Open | Product / AI engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-005` | Risk | Target platform cannot support required model, MCP, vector, network, or security capabilities. | Open | Platform architect | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-006` | Risk | Model or embedding/index upgrades break compatibility, citations, or reproducibility. | Open | Retrieval / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-007` | Risk | Report generation appears compliant but omits mandatory inputs or violates an applicable SOP. | Open | Reporting SME / QA | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-008` | Risk | Proactive workflows cause duplicate, irreversible or unapproved side effects during retries or | Open | Workflow engineering / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `WF-DOC-001` | Workflow | Document reconciliation reference journey | Proposed | Product / reference steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `WF-RPT-001` | Workflow | Controlled report generation reference journey | Proposed | Reporting SME / product owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-DOC-001` | Test | Upload identical, near-duplicate, revised, and unrelated documents. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-DOC-002` | Test | Compare two controlled versions with a known section change. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-EXT-001` | Test | Add read-only MCP tool with versioned schema and new capability entry. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-EXT-002` | Test | Register new specialist agent using existing contracts and tools. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-EXT-003` | Test | Register new proactive workflow and trigger a synthetic event. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-INF-001` | Test | Authorized read request flows through UI/service/tool to indexed passage with source/version c | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-002` | Test | One source document produces original, extracted locators, lexical entries and vector entries  | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-003` | Test | Change embedding model/space, rebuild to a new generation, test retrieval, and switch without  | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-004` | Test | Test MCP tool server exposes read-only tool to authorized client; tool denied for unauthorized | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-005` | Test | Restart worker mid-run; durable run resumes or fails explicitly, with no double execution of p | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-006` | Test | Add tool or specialist agent and a new workflow via contract/registration, leaving orchestrato | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-007` | Test | Pending report approval survives restart, preserves approver identity and prevents unauthorize | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-008` | Test | Retrieved document tries to instruct agent to call forbidden tool; policy enforcement denies a | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-009` | Test | Remove/change source access and confirm retrieval, caching, memory and export follow revocatio | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-010` | Test | Compare two deployment candidates via a documented capability/constraint checklist, not provid | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-011` | Test | Restore protected metadata/workflow state in test environment and demonstrate index reconstruc | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-012` | Test | Correlate request, source version, index generation, model/tool versions, workflow decisions,  | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-ING-001` | Test | Ingest native PDF, scanned PDF, tables, and malformed file fixtures. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-KNOW-001` | Test | Query a fixture with current and obsolete SOP versions. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-KNOW-002` | Test | Ask a supported question and an unsupported question. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-REG-001` | Test | Introduce compatible tool change, then incompatible change. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-RET-001` | Test | Run lexical-sensitive, semantic, and blended queries on a fixed corpus. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-RPT-001` | Test | Generate a report with all required fields from an approved spec. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-RPT-002` | Test | Omit mandatory field, then request an unsupported waiver. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-SEC-001` | Test | Unauthorized principal searches documents and enumerates MCP tools. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-SEC-002` | Test | Plant instructions in a retrieved document or tool response to override safeguards. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-TRACE-001` | Test | Execute a complete document or report workflow. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-WF-001` | Test | Interrupt a workflow after a tool succeeds, then restart. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-WF-002` | Test | Feed a tool repeated errors or an indefinite reasoning loop. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-WF-003` | Test | Approve a new reference while dependent draft specs exist. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |

## 4. Prefixes reserved but not yet allocated

| Prefix | When to allocate its first real record | Expected authoritative register |
|---|---|---|
| `AGT` | When an agent's goal, trigger, input/output schema, permitted tools and decision authority are written and reviewed | `04_AGENTIC_ARCHITECTURE.md` |
| `TOOL` | When a tool's interface, schema, version, data scope, authorization, side effects and failure policy exist | `05_MCP_INTEGRATION.md` |
| `CMP` | When a component has a named contract, dependencies, ownership and test plan | `02_INFRASTRUCTURE_ARCHITECTURE.md` or `contracts/` |
| `SPEC` | When a specific report template and governing rules are defined, versioned and owned | `06_APPLICATION_WORKFLOWS.md` / `contracts/` |
| `EVD` | Only when reviewable test, approval or evaluation evidence actually exists in an approved repository/location | `tests/` or authorized evidence store |

The above prefixes may be modified or expanded, but **new prefixes must be defined here before IDs are allocated**.

## 5. ID grammar and change policy

1. **Unique and immutable:** Once an ID is allocated, do not reuse it for a different record, including after retirement. Keep an alias/crosswalk for renamed, split or superseded records.
2. **Recommended forms:** `FR-01` (preserve existing two-digit scheme); `NFR-EXT-001`; `ASM-001`; `DEC-001`; `DIR-002`; `RISK-001`; `ADR-001`; `WF-DOC-001`; `AGT-RSCH-001`; `TOOL-KNOW-001`; `TEST-INF-001`; `CMP-001`; `SPEC-001`; `EVD-001`. Domains are optional only for prefixes documented with domains.
3. **ID is not version:** A version number, commit SHA, environment or workflow-run ID belongs in a separate field. E.g. `TOOL-KNOW-001` may have `contract_version=1.1.0` without changing its identity; incompatible changes may require a new version or new ID per the owner policy.
4. **Source of truth:** Each detailed owning document registers its own IDs and records. In the same change, update this master table's status/owner/link. Proposed owner roles are not named approvals.
5. **Status semantics:** Keep `Proposed`, `Open`, `Planned`, `Agreed (project)`, `Accepted (project)`, `Approved`, `Implemented` and `Verified` distinct. `Approved` depends on the assigned authorized reviewer; acceptance here does not grant production authority.
6. **New prefix or qualifier:** Define its meaning, pattern, canonical owner, attributes, statuses and first example; check for collisions, update the Section 1 prefix dictionary or Section 2 qualifier dictionary **before** allocating its first actual ID.
7. **Related-record crosswalk:** Connect `DIR/ADR → FR/NFR → CMP/AGT/TOOL/WF/SPEC → TEST → EVD` as the project matures. Unfilled links remain explicit TBD, never invented.
8. **Avoid accidental allocation:** An example contract, sample JSON, diagram label or to-do mentioning an ID does not mean it is assigned. Mark examples `illustrative` until an owning register accepts them. Qualifier meanings are defined in Section 2; never assume readers can decode codes from context.
9. **CI objective (not built yet):** A future validation script should parse declared IDs, reject duplicates/undefined prefixes, check missing source links, and flag stale status/owner information after document changes.

## 6. Project review priorities

| Priority | Unresolved matter | Master links |
|---|---|---|
| High | First pilot users and scope | `DIR-007`, `DIR-008`, `DEC-001` |
| High | Reference authority policy | `DIR-010`, `ASM-001`, `DEC-002`, `RISK-001` |
| High | Security boundary and platform feasibility | `ASM-005`, `ASM-007`, `ASM-009`, `DEC-004`, `DEC-005`, `RISK-002`, `RISK-005` |
| High | Agent/tool authority and approval rules | `ADR-001`, `DIR-009`, `DEC-007`, `DEC-010`, `RISK-003`, `RISK-008` |
| Medium | Retrieval quality and embedding compatibility | `FR-07`, `FR-27`–`FR-30`, `NFR-RET-001`, `RISK-006` |
| Medium | Report template, governing SOP and validation | `FR-08`, `FR-09`, `DEC-006`, `RISK-007` |

**Not yet decided:** Actual stack, platform, hosting environment, model, agent framework, vector engine, MCP topology, pilot users, reporting standards, permission/approval owners and measurable performance targets.

---

*The master register is maintained as documentation. Programmatic verification and a separate machine-readable source can be introduced when implementation begins; neither is falsely represented as present.*
