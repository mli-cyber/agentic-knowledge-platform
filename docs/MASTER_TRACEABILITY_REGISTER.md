# Master Traceability Register and Prefix Dictionary

**Status:** Draft identifier governance / live index (not a product authorization)  
**Version:** 0.9.5  
**Updated:** 2026-12-10  
**Project:** Agentic Knowledge & Reporting Platform

## Purpose and authority

This is the **single repository-wide directory of ID prefixes and assigned/candidate IDs**. The owning document remains authoritative for each record's full text, owner, status and approval evidence. This register is a **synced summary index**, not a replacement for the technical chapters. If a value conflicts with its owning record, repair the index and flag the conflict; do not silently change the owning document.

- [01 — Requirements, assumptions, decisions, risks and tests](01_REQUIREMENTS_ASSUMPTIONS.md)
- [02 — Infrastructure, prototype/test planning and candidate ADRs](02_INFRASTRUCTURE_ARCHITECTURE.md)
- [ADR-001 — Extensible modular design](../decisions/ADR-001-modular-extensible-agentic-architecture.md)

**Critical distinction:** An ID's existence does not mean a capability is implemented, verified or approved. Candidate ADRs and proposed workflows are included so that references are traceable. Illustrative IDs appearing in prose are not allocated by that mention alone. `AGT-RSCH-001` and `TOOL-KNOW-001` were formerly illustrative and are now explicitly allocated as proposed contracts by Documents 04 and 05 respectively; no implementation is implied.

## Reader's guide — start here

Every identifier has a **record type**, an optional **domain code**, and an **individual sequence number**. **The abbreviation dictionary is authoritative for meanings; the master ID table tells whether a specific record exists.** The document numbers and section numbers are different kinds of labels.

### A. Identifier examples, decoded one part at a time

| ID or label | Exact reading | What it does **not** mean |
|---|---|---|
| `AGT-RSCH-001` | `AGT` = Agent; `RSCH` = Research; `001` = first unique research-agent identity in its namespace. **Registered, proposed; not implemented.** | Not proof that an agent exists; `001` is not its software version. |
| `NFR-EXT-001` | `NFR` = Nonfunctional Requirement; `EXT` = Extensibility; `001` = requirement sequence within that category. **Registered, proposed.** | Not a tool name or a deployed feature. |
| `TEST-INF-004` | `TEST` = Test Case; `INF` = Infrastructure; `004` = fourth infrastructure-test ID. **Registered, planned.** | Not proof that the test passed. |
| `WF-DOC-001` | `WF` = Workflow; `DOC` = Document; `001` = workflow identity. **Proposed reference journey.** | Not a running workflow. |
| `FR-07` | `FR` = Functional Requirement; `07` = inherited requirement sequence. **Registered, proposed.** | No middle domain code; `07` does not mean chapter 7. |
| `ADR-001` | `ADR` = Architecture Decision Record; `001` = decision record number. **Accepted project direction.** | Does not imply formal organizational approval. |
| `DIR-010` | `DIR` = agreed project Direction; `010` = stable direction number. | `010` does not mean level 10 priority or release 10. |
| `EVD-001` | `EVD` = Evidence record; `001` = future record sequence. **Reserved example, not allocated.** | No evidence artifact is claimed to exist. |

### B. Numbers that are *not* record IDs

| Example | Meaning |
|---|---|
| `00_SYSTEM_OVERVIEW.md`, `01_REQUIREMENTS_ASSUMPTIONS.md`, `02_INFRASTRUCTURE_ARCHITECTURE.md` | **Document order** in the guide, not requirement IDs or release numbers. `03`–`08` identify subsequent chapters, some available and others planned. |
| `2.1`, `6.1`, `8.3` | **Section/subsection numbers** local to a document. They can change if sections are reorganized. |
| `v0.2`, `Version: 0.2.1` | **Document revision**, not deployment version, ID sequence or model version. |
| `contract_version=1.1.0` | **A particular tool/agent interface's compatibility version**, independent of the stable identity `TOOL-KNOW-001`. |
| `G0`–`G6` | **Proposed delivery/acceptance gates**, G = Gate and digit = stage order, defined in Document 01 §11; not requirements or formal authorization milestones. |
| `Profile A` / `Profile B` | Infrastructure **feasibility prototype** versus **production-capable deployment candidate** in Document 02 §4.2; letters are illustrative profile labels. |
| `p50`, `p95`, `p99` | 50th, 95th and 99th **percentiles** for measured distributions such as latency; not performance targets themselves. |
| `2026-12-10` | **Calendar date** in ISO year-month-day form, not an ID or approval number. |
| `commit SHA` | **Git content/commit hash** identifying a repository revision, not an architecture ID. |
| `RECEIVED`, `INDEXED`, `SUPERSEDED` | **Example machine-readable lifecycle states**, not acronym codes; meanings and independent dimensions are in Document 02 §6.1. |

**Namespace and numbering policy:** Sequence numbers are unique **within the complete ID namespace** (for example, `TEST-INF-001` and `TEST-RET-001` are different test records; `FR-01` and `ADR-001` are unrelated). Never derive priority, status, creation date, release, or approval from the numeric suffix. Existing IDs may have gaps; do not fill those merely to make numbering consecutive. The existing `DIR` series begins at `DIR-002`; `DIR-001` is not currently an allocated record. Maintain the existing two-digit `FR` scheme for continuity and three-digit sequences in other listed families.

### C. Record status is independent of identifier format

| Status | Meaning |
|---|---|
| **Illustrative / Reserved** | Example pattern only; no official record or implementation is claimed. |
| **Proposed** | An actual record exists for consideration, not yet approved as a requirement/decision. |
| **Open / TBD** | An assumption, risk, or decision still needs evidence or accountable resolution; TBD = To Be Determined. |
| **Planned** | Test/work planned; no execution evidence yet. |
| **Agreed (project)** | Accepted as a design direction in project discussion; organizational authorization not implied. |
| **Accepted (project)** | Project-level ADR adopted; technical validation and organizational approval may still be pending. |
| **Approved** | Authorized owner explicitly approved the particular record within their scope. |
| **Implemented** | Corresponding code/configuration exists; functional verification may still be pending. |
| **Verified** | Reviewable evidence supports the relevant test or requirement; not by itself deployment authorization. |
| **Retired / Superseded / Rejected / Deferred** | No longer active, replaced, declined, or intentionally postponed as documented. |

**Reading rule:** `TEST` can mean a defined *test case*, while `TEST-...` with status *Planned* means that test has not run. Similarly, `AGT` describes an *agent record type*, not proof of deployed agents.

## 1. Master prefix dictionary

| Prefix | Defined record type | Detailed owner | Example format | Number indexed | Rules |
|---|---|---|---|---:|---|
| **DIR** | Agreed project direction; not formal organizational approval | 01 / ADRs | `DIR-006` | 10 | Never reuse unused DIR-001 just to fill a gap |
| **ADR** | Architecture decision record; accepted or candidate | decisions/ | `ADR-001` | 7 | Candidate ADR-002–007 are not adopted |
| **FR** | Functional requirement; user/system behavior or enabling contract | 01 | `FR-07` | 36 | FR-07 is parent; FR-27–30 are independently tested children |
| **NFR** | Quality/security/portability requirement | 01 | `NFR-EXT-001` | 18 | Suffix contains topic and sequence |
| **ASM** | Unverified assumption with owner and validation path | 01 | `ASM-001` | 12 | Open until validated; agreement is not validation |
| **DEC** | Open decision requiring authority and evidence | 01 | `DEC-001` | 11 | Close with decision record and actor/date |
| **RISK** | Potential adverse outcome; impact/likelihood/mitigation | 01 | `RISK-001` | 8 | New in v0.2; impacts provisional |
| **WF** | Workflow definition or reference journey | 06 (detail); 01 (initial) | `WF-DOC-001` | 2 | May be proposed before executable workflow exists |
| **AGT** | Agent role/contract (not generic service) | 04 | `AGT-<domain>-001` | 7 | Proposed contracts; no deployed agents |
| **SKL** | Reusable skill contract | 04.02 | `SKL-KNOW-001` | 3 | Proposed; not executable or enabled |
| **TOOL** | Tool/MCP capability contract | 05 | `TOOL-KNOW-001` | 7 | Proposed contracts; not implemented or enabled |
| **TEST** | Test case / evaluation plan | 01, 02, 03, 04, 05; tests/ after build | `TEST-EXT-001` | 99 | Planned ≠ executed/passed |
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
| `AGT-RSCH-001` | `AGT`: agent | `RSCH`: research | `001` | A research agent | **Registered, proposed; not implemented** |
| `NFR-EXT-001` | `NFR`: nonfunctional requirement | `EXT`: extensibility | `001` | Extensibility requirement 001 | **Registered, proposed** |
| `TEST-EXT-001` | `TEST`: test case | `EXT`: extensibility | `001` | First extensibility test | **Registered, planned; not executed** |
| `WF-DOC-001` | `WF`: workflow | `DOC`: document | `001` | Document workflow 001 | **Reference workflow, proposed** |
| `TOOL-KNOW-001` | `TOOL`: tool interface | `KNOW`: knowledge | `001` | Retrieve eligible evidence | **Registered, proposed; not implemented** |
| `FR-07` | `FR`: functional requirement | None | `07` | Functional requirement 07 | **Registered, proposed** |

**Why different lengths?** Some historical IDs use two digits (e.g., `FR-07`), many newer ones use three. Qualifier codes such as `RET` and `RSCH` can have different lengths; they are controlled labels rather than acronyms that can always be inferred from the letters. We will preserve existing IDs and document all new codes explicitly.

### 2.1 Master domain/qualifier abbreviation dictionary

| Code | Full meaning | Used in / example | Intended scope |
|---|---|---|---|
| **ANL** | Analysis | `AGT-ANL-001` | Evidence synthesis, analytical findings and uncertainty |
| **CHG** | Change impact | `AGT-CHG-001` | Interpretation of source changes and affected dependencies |
| **COM** | Communication | `TEST-COM-001` | Typed agent messages, routing, collaboration, delivery and deduplication |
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
| **KNOW** | Knowledge | `TEST-KNOW-001, TOOL-KNOW-001` | Knowledge-related capabilities, including retrieval; proposed TOOL contracts in 05 |
| **MOD** | Modularity / portability | `NFR-MOD-001` | Replaceable platform/service boundaries; NOT model |
| **OBS** | Observability | `NFR-OBS-001` | Tracing, metrics, logs, operations insight |
| **OPS** | Operations | `NFR-OPS-001` | Backup, operational support, maintenance |
| **PERF** | Performance | `NFR-PERF-001` | Latency, throughput, scaling metrics |
| **PLAN** | Planning | `AGT-PLAN-001` | Bounded goal decomposition and proposed execution plans |
| **REG** | Registry and compatibility | `TEST-REG-001` | Registration/version-contract compatibility test; NOT automatically regression |
| **REL** | Reliability / recovery | `NFR-REL-001` | Restart, retries and system reliability |
| **RET** | Retrieval | `NFR-RET-001, TEST-RET-001` | Search and evidence retrieval; NOT retention |
| **RPT** | Reporting | `WF-RPT-001, NFR-RPT-001` | Report generation and validation |
| **RSCH** | Research | `AGT-RSCH-001` | Research and evidence-seeking agent role; proposed, not implemented |
| **SEC** | Security | `NFR-SEC-001, TEST-SEC-001` | Authorization, isolation and security controls |
| **SKL** | Skill (test domain; also a record prefix) | `TEST-SKL-001` | Reusable procedure contract and compatible skill binding |
| **TRACE** | Traceability / execution tracing | `TEST-TRACE-001` | End-to-end reconstruction of source/task/tool decisions |
| **WF** | Workflow | `TEST-WF-001` | Workflow execution tests; also separately a main prefix for workflow definitions |

**Clarifications that matter for this project:** `EXT` means **extensibility**, not "external"; `RET` means **retrieval**, not "retention"; `INT` means **integration/interoperability**, not "intelligence"; `INF` means **infrastructure**, not "information"; `MOD` means **modularity/portability**, not "model". `REG` is assigned here to **registry/contract compatibility testing**; use `EVAL` for general model/evaluation regression testing.

### 2.2 How to add a new qualifier

A new qualifier may be introduced whenever a new agent domain, tool family, requirement category, or test area needs one. **There is no restriction to the codes listed today.**

1. Propose a short, readable, unambiguous uppercase code, ideally three to five letters, and its *full expansion*. Consider potential collisions with existing codes.
2. Add the code to the master domain dictionary (§2.1) **before** assigning an ID; list where it is used and what it excludes.
3. Allocate the ID in the owning technical register with purpose, owner role, status, and contract/test reference. Then add it to Section 4's master ID table.
4. Update links and any automated validations in the same reviewed change. Do not rename existing IDs casually; record an alias/crosswalk when needed.
5. Keep **ID identity**, **contract version**, **implementation status**, and **run instance IDs** as separate fields.

**Illustrative future codes (not allocated):** `GEO` could mean geospatial analysis; `MON` monitoring; `QUAL` quality evaluation. They are **not approved codes or registered entities** until documented and assigned in a future change.

## 3. General technical acronym glossary

These are **ordinary technical abbreviations**, separate from the project ID prefixes in §1 and domain qualifier codes in §2. Where an acronym has multiple meanings in other disciplines, the meaning below applies **in this project**.

| Acronym/term | Expansion and meaning in these documents |
|---|---|
| **ACL** | **Access Control List** — rules identifying which principals may access resources. |
| **AI** | **Artificial Intelligence** — software methods for tasks such as language understanding and reasoning. |
| **API** | **Application Programming Interface** — an interface for software services to communicate. |
| **ATO** | **Authorization to Operate** — formal permission to operate a system in its governed environment; not implied by a project design decision. |
| **AWS** | **Amazon Web Services** — one cloud-provider implementation option. |
| **CI** | **Continuous Integration** — automated checks executed as code or documentation changes. |
| **CPU** | **Central Processing Unit** — general-purpose compute processor. |
| **CUI** | **Controlled Unclassified Information** — information requiring mandated safeguarding under applicable policy. |
| **DB** | **Database** — organized persistent data storage. |
| **HA** | **High Availability** — deployment design intended to reduce service disruption. |
| **HTTP** | **Hypertext Transfer Protocol** — application-layer network request/response protocol. `GET` and `POST` are HTTP request methods, not project prefixes. |
| **IaC** | **Infrastructure as Code** — versioned machine-defined infrastructure configuration. |
| **ID** | **Identifier** — stable name for a record, component, user, source or artifact as qualified by its context. |
| **ISO / IEC** | **International Organization for Standardization / International Electrotechnical Commission** — standards organizations; `ISO/IEC` denotes jointly published standards. |
| **JSON** | **JavaScript Object Notation** — structured data interchange format; JSON Schema defines validation rules for JSON structures. |
| **LLM** | **Large Language Model** — language-capable machine-learning model. |
| **MCP** | **Model Context Protocol** — interface protocol between host/client and tool/resource/prompt servers. |
| **NIST** | **National Institute of Standards and Technology** — U.S. standards and guidance agency. |
| **OCR** | **Optical Character Recognition** — extraction of machine-readable characters from scanned images/pages. |
| **OWASP** | **Open Worldwide Application Security Project** — software security guidance organization. |
| **PDF** | **Portable Document Format** — document file format. |
| **POC** | **Proof of Concept** — limited experiment to establish technical feasibility, not production readiness. |
| **QA** | **Quality Assurance** — practices and testing used to assess product quality. |
| **RAG** | **Retrieval-Augmented Generation** — supplying retrieved source content to a model during generation. |
| **AI RMF** | **Artificial Intelligence Risk Management Framework** — the NIST framework referred to when the guide says *NIST AI RMF*; distinguish from other uses of RMF in security programs. |
| **RPO / RTO** | **Recovery Point Objective / Recovery Time Objective** — maximum acceptable recoverable-data gap / target restoration time, respectively. Neither value is currently selected. |
| **SDK** | **Software Development Kit** — libraries and tools that assist developers with integration. |
| **SHA** | **Secure Hash Algorithm**; Git labels its content-addressed identifiers as object hashes/SHAs. |
| **SLO** | **Service Level Objective** — measurable service target (currently TBD for this project). |
| **SME** | **Subject Matter Expert** — a designated knowledgeable reviewer or stakeholder. |
| **SOP** | **Standard Operating Procedure** — applicable procedural guidance for an activity or report. |
| **SP** | **Special Publication** — NIST document series, e.g. `NIST SP 800-207`; this is a source document number, not a project ID. |
| **SQL** | **Structured Query Language** — relational database query language. |
| **TBD** | **To Be Determined** — a decision or value not yet established. |
| **TLS** | **Transport Layer Security** — cryptographic protection for data in transit. |
| **UI / UX** | **User Interface / User Experience** — interaction surface / overall usability. |
| **WAL** | **Write-Ahead Log** — database recovery and durability mechanism. |

| `ANN` | **Approximate Nearest Neighbor** — Search method that trades exactness for measured retrieval efficiency. |
| `BM25` | **Best Matching 25 (Okapi BM25)** — Lexical ranking family that considers term frequency, rarity and length. |
| `IDF` | **Inverse Document Frequency** — Term rarity weighting used in lexical retrieval. |
| `MRR` | **Mean Reciprocal Rank** — Average reciprocal position of the first relevant result; no match contributes zero. |
| `nDCG` | **Normalized Discounted Cumulative Gain** — Rank-sensitive graded relevance measure normalized against the ideal ranking. |
| `RRF` | **Reciprocal Rank Fusion** — Combines ranked lists using reciprocal rank contributions; not a probability or authority score. |

### 3.1 Knowledge-design terminology

| Term or notation | Meaning |
|---|---|
| **Bitemporal** | Tracks effective/valid time separately from recorded/known time; historical selection never restores old access permissions. |
| **Primary key / foreign key** | A record's unique identity / a reference to another record. |
| **One-to-many cardinality** | One parent may relate to multiple children; in the Document 03 entity relationship diagram, a double bar denotes exactly one and a circle with crow's foot denotes zero or more. |
| **Retrieval Controller** | Proposed bounded knowledge-side coordination function selecting authorized retrieval actions; not an allocated agent or component ID. |
| **Evidence Sufficiency Assessment** | Structured evaluation of support for known evidence needs; not proof of complete knowledge or report approval. |
| **Retrieval snapshot manifest** | Versioned selection of compatible index generations, source/extraction identities and configuration. It does not freeze or grant access rights. |
| **Runtime record ID** | Identity generated for a document, version, passage, claim or task record, distinct from project engineering IDs such as FR and TEST. |
| **v1, v2, v3 in synthetic sources** | Illustrative document version labels, not engineering ID numbers or actual organizational policy. |

### 3.2 Agentic execution terminology

| Term | Meaning |
|---|---|
| **Agent contract** | Versioned logical decision-making role with goal, allowed actions, typed inputs/results and bounded execution; not necessarily a separate model or process. |
| **Orchestrator / workflow engine** | Coordinates and routes eligible work / persists authoritative execution transitions and recovery, respectively. |
| **Maturity / enablement** | Contract implementation and validation status / environment-specific permission to execute. Independent fields. |
| **Experimental / Validated / Production-approved** | Limited test implementation / reviewed validation evidence / explicit operating authorization within defined scope. These agent lifecycle terms do not claim present implementation. |
| **Idempotency key** | Stable logical action identity used to prevent accidental repetition of an intended effect, subject to backend guarantees. |
| **Lease / fencing value** | Time-bounded worker ownership / guard that prevents a stale worker from committing obsolete state. |
| **Outbox** | Durable record of dispatch intent used to coordinate committed state and recoverable message delivery. |
| **Compare-and-set** | Conditional state update that succeeds only when the expected revision still matches. |
| **Replan** | Proposed new version of an execution plan; preserves prior recorded actions and outcomes. |
| **Side effect** | A change outside the model invocation, including draft persistence, official mutation or notification. |
| **Run / step / invocation ID** | Runtime identities of a workflow execution, logical step and individual attempt; not new project prefixes. |

**Do not confuse ordinary terms and ID segments:** `MCP`, `LLM`, `OCR`, and `SOP` are technical acronyms; `NFR`, `AGT`, and `TEST` are project record prefixes; `RSCH`, `RET`, and `EXT` are project domain codes. A document can use all three categories, but each is explained separately here.

## 4. Master ID table

All currently assigned records and separately labeled *candidate* architecture decisions are indexed below. "Owner" is a **proposed role**, unless the source explicitly records an actual accountable person. Use the linked source to review the complete record.

| ID | Type | Short description | Status | Proposed owner | Owning source |
|---|---|---|---|---|---|
| `DIR-002` | Direction | Platform independence: Foundry is an option to evaluate, not a required deployment target. | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-003` | Direction | Explicit MCP and vector retrieval architecture. | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-004` | Direction | Controlled agent autonomy. | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-005` | Direction | Living, implementation-oriented documentation. | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-006` | Direction | Mission: Keep knowledge management, analytical assistance, and report generation in the… | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-007` | Direction | Users: Design for multiple authorized roles and types of user, but pilot with a limited… | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-008` | Direction | First prototype: Build a *small, end-to-end vertical slice* that exercises genuine… | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-009` | Direction | Autonomy: Design to support reactive, task-autonomous, and proactive/event-driven… | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-010` | Direction | Reference authority: Separate a governed Authoritative Reference Library from… | Agreed (project) | Project owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DIR-011` | Direction | Controlled agent communication; design for reusable skills, application composition, adaptive planning, shared artifacts and configurable discretion | Agreed project direction | Project owner | [01 §3.3](01_REQUIREMENTS_ASSUMPTIONS.md#33-project-owner-review--expanded-agentic-architecture) |
| `ADR-001` | Architecture decision | Modular extensible agentic architecture | Accepted (project) | Project owner | [ADR-001](../decisions/ADR-001-modular-extensible-agentic-architecture.md) |
| `ADR-002` | Architecture decision | Hosting and deployment topology | Proposed only | Architecture / designated approver | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `ADR-003` | Architecture decision | Persistence boundaries | Proposed only | Architecture / designated approver | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `ADR-004` | Architecture decision | Vector and lexical retrieval engines | Proposed only | Architecture / designated approver | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `ADR-005` | Architecture decision | MCP topology and compatibility | Proposed only | Architecture / designated approver | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `ADR-006` | Architecture decision | Workflow durability and recovery | Proposed only | Architecture / designated approver | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `ADR-007` | Architecture decision | Model endpoint abstraction and data-handling | Proposed only | Architecture / designated approver | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `FR-01` | Functional | Authorized users SHALL discover source documents and view governing version, effective… | Proposed | Knowledge steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-02` | Functional | Grounded answers SHALL identify document, version, and source passage for substantive… | Proposed | Retrieval / QA lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-03` | Functional | Ingestion SHALL accept approved file formats, preserve originals, extract text/tables… | Proposed | Data ingestion lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-04` | Functional | Upload screening SHALL distinguish exact duplicates, candidate near-duplicates/revisions,… | Proposed | Data ingestion lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-05` | Functional | Authorized users SHALL be able to request or receive a source-linked difference report… | Proposed | Reference steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-06` | Functional | Authorized curators SHALL manage approval, supersession, retirement, and applicable… | Proposed | Reference steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-07` | Functional | The platform SHALL provide authorized, source-traceable retrieval using complementary… | Proposed | Retrieval lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-08` | Functional | Reporting SHALL apply the selected, versioned approved format, style, process, and… | Proposed | Reporting SME | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-09` | Functional | Missing mandatory inputs SHALL produce explicit user questions or draft blockers;… | Proposed | Reporting SME | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-10` | Functional | Role/item-level authorization SHALL govern ingestion, metadata, retrieval, memory,… | Proposed | Security authority | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-11` | Functional | Major events, source/specification versions, validation outcomes, tool invocations, and… | Proposed | Operations / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-12` | Functional | The system SHALL support reproducible regression evaluation for retrieval, source… | Proposed | Evaluation lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-13` | Functional | The system SHALL maintain a versioned Agent Registry describing each logical… | Proposed | Agent engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-14` | Functional | The system SHALL support registration, discovery, and invocation of approved MCP-exposed… | Proposed | MCP / integration lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-15` | Functional | The orchestrator SHALL route to eligible registered agents/tools through contracts or… | Proposed | Agent engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-16` | Functional | Workflow definitions SHALL be independently versioned and declare triggers, inputs,… | Proposed | Workflow engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-17` | Functional | The architecture SHALL accommodate reactive, task-autonomous, and proactive/event-driven… | Proposed | Product / workflow lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-18` | Functional | The orchestrator SHALL persist sufficient workflow state to pause, resume, retry, cancel,… | Proposed | Workflow engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-19` | Functional | The system SHALL enforce per-workflow/agent limits (steps, retries, elapsed time,… | Proposed | Workflow engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-20` | Functional | Tool use and delegated tasks SHALL be constrained by caller authorization and the… | Proposed | Security / integration | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-21` | Functional | Privileged changes (e.g., official source promotion, permitted exceptions, publication)… | Proposed | Reporting approver / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-22` | Functional | The system SHALL support compatible capability updates and explicit rejection/migration… | Proposed | Integration engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-23` | Functional | The system SHALL record agent reasoning artifacts relevant to decisions (plan, selected… | Proposed | Observability lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-24` | Functional | Authorized users SHALL be able to inspect workflow progress, outstanding approvals,… | Proposed | UX / product owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-25` | Functional | The platform SHALL support an event-to-action workflow for approved source changes:… | Proposed | Reference steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-26` | Functional | The system SHALL expose an extensible Capability Catalog and Workflow Catalog with… | Proposed | Platform / integration lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-27` | Functional | Before any result or sensitive metadata is exposed, the retrieval service SHALL apply… | Proposed | Security / reference steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-28` | Functional | The retrieval service SHALL expose testable lexical retrieval for exact identifiers,… | Proposed | Retrieval lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-29` | Functional | The retrieval service SHALL expose testable vector retrieval with known embedding-space… | Proposed | Retrieval lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-30` | Functional | The retrieval service SHALL provide an evaluated method to fuse and/or rerank eligible… | Proposed | Retrieval / evaluation lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `FR-31` | Functional | support typed, authenticated and permission-scoped agent requests, findings, evidence references, challenges and results through controlled communication interfaces; accepted work  | Proposed | Agent / workflow / security | [01 §5.2](01_REQUIREMENTS_ASSUMPTIONS.md#52-proposed-requirements--communication-and-reusable-agentic-capabilities) |
| `FR-32` | Functional | support versioned reusable skill contracts, compatible binding to authorized agents/workflows/tools, and independent validation without requiring core changes for compatible extens | Proposed | Platform / skill engineering | [01 §5.2](01_REQUIREMENTS_ASSUMPTIONS.md#52-proposed-requirements--communication-and-reusable-agentic-capabilities) |
| `FR-33` | Functional | support dependency-aware bounded plan proposals and validated revisions, preserving mandatory objectives, approved constraints, completed history and resource limits. | Proposed | Planning / workflow | [01 §5.2](01_REQUIREMENTS_ASSUMPTIONS.md#52-proposed-requirements--communication-and-reusable-agentic-capabilities) |
| `FR-34` | Functional | support scoped versioned collaborative task artifacts with provenance, write ownership, dependency tracking and current authorization on access and reuse. | Proposed | Data / security / workflow | [01 §5.2](01_REQUIREMENTS_ASSUMPTIONS.md#52-proposed-requirements--communication-and-reusable-agentic-capabilities) |
| `FR-35` | Functional | support configurable multidimensional agent discretion, independently of execution mode, actual access permissions and mandatory approvals. | Proposed | Governance / security | [01 §5.2](01_REQUIREMENTS_ASSUMPTIONS.md#52-proposed-requirements--communication-and-reusable-agentic-capabilities) |
| `FR-36` | Functional | Authorized unified capability discovery and compatible binding distinct from execution admission | Proposed | Platform / registry / security | [01 §5.3](01_REQUIREMENTS_ASSUMPTIONS.md#53-proposed-discovery-requirement) |
| `NFR-COST-001` | Nonfunctional | Resource efficiency : Record model/token usage, embedding/index/storage/tool costs, and… | Proposed | Product / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-DATA-001` | Nonfunctional | Provenance : Preserve original document IDs, versions, extraction provenance,… | Proposed | Data engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-EVAL-001` | Nonfunctional | Regression control : Version models, prompts, rules, indexes, tool contracts, and test… | Proposed | Evaluation lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-EXT-001` | Nonfunctional | Extensibility : For compatible new tool, agent and workflow definitions: permit… | Proposed | Platform / agent architecture | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-GOV-001` | Nonfunctional | Governance : Maintain stable requirement IDs, decisions, ownership, approval status,… | Proposed | Product / governance | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-HUM-001` | Nonfunctional | Usability / accessibility : Make source authority, uncertainty, progress, human actions,… | Proposed | Product / accessibility | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-ING-001` | Nonfunctional | Ingestion quality : Measure extraction success by file/page/type and index consistency;… | Proposed | Ingestion lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-INT-001` | Nonfunctional | API / MCP compatibility : Validate schemas and protocol compatibility on each supported… | Proposed | Integration lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-MOD-001` | Nonfunctional | Portability : Separate domain contracts from platform adapters; demonstrate… | Proposed | Platform architecture | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-OBS-001` | Nonfunctional | Observability : Emit correlated run/step/tool events, error taxonomy, measured… | Proposed | Operations / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-OPS-001` | Nonfunctional | Operations : Define backup/recovery, retention, rollback, incident handling, support… | Proposed | Operations / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-PERF-001` | Nonfunctional | Performance : Measure p50/p95 request latency, retrieval latency, ingestion throughput,… | Proposed | Performance engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-REL-001` | Nonfunctional | Reliability / recovery : Measure successful workflow completion, restart behavior, replay… | Proposed | Workflow / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-RET-001` | Nonfunctional | Retrieval quality : Measure authority correctness, retrieval recall, ranking quality,… | Proposed | Retrieval / evaluation lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-RPT-001` | Nonfunctional | Report quality : Measure mandatory-field completeness, numeric accuracy, citation… | Proposed | Reporting SME / QA | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-SEC-001` | Nonfunctional | Least privilege : Every tool/API/data operation enforces caller identity, data scope, and… | Proposed | Security authority | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-SEC-002` | Nonfunctional | Trust boundaries : Untrusted document/tool content cannot override governing… | Proposed | Security / red team | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `NFR-SEC-003` | Nonfunctional | Data segregation : Reference, team/user workspace, task memory, and output access remain… | Proposed | Security / data steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-001` | Assumption | An accountable authority can identify, approve, and manage governing organizational… | Open | Product owner / reference steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-002` | Assumption | Authorized users may upload documents to scoped user/team workspaces. | Open | Security / data steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-003` | Assumption | Reporting requirements can be identified, versioned, and represented as testable report… | Open | Reporting SME | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-004` | Assumption | The organization can designate allowed tool actions, autonomy limits, approval roles, and… | Open | Security / mission owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-005` | Assumption | An authorized environment can host/integrate LLMs, embeddings, lexical/vector search,… | Open | Platform / security architecture | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-006` | Assumption | Representative, lawfully usable sample documents, report types, and evaluation data will… | Open | Product owner / test lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-007` | Assumption | Data classification, handling, tenancy, and security boundaries can be defined and enforced. | Open | Security / data authority | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-008` | Assumption | The deployment platform remains unselected; Foundry may be evaluated as one option. | Open | Architecture / product owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-009` | Assumption | Required MCP capabilities can run or be accessed under the target environment's approved… | Open | Integration / security lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-010` | Assumption | Reference lifecycle events and user upload events are exposed, or can be polled at… | Open | Data steward / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-011` | Assumption | Approved human approvers can respond through an auditable channel, including after… | Open | Reporting owner / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `ASM-012` | Assumption | Stable identities, version policies, and retention rules can be defined for documents,… | Open | Data architecture / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-001` | Decision | Who are first-release users and which organizational use cases are in scope? | Open | Sponsor / product owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-002` | Decision | Which sources are governing, how are versions resolved, and who can approve changes? | Open | Reference owner / reporting SME | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-003` | Decision | What document types, languages, tables, file sizes, and corpus scale are required? | Open | Users / data engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-004` | Decision | Which security/handling zones and data classifications are approved? | Open | Security authority | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-005` | Decision | Which hosting environments, LLMs, embedding/vector/lexical engines, and identity services… | Open | Architecture / platform / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-006` | Decision | What is the first report type, its rules, exception policy, and approving roles? | Open | Reporting SME | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-007` | Decision | Which tools are MCP exposed versus internal APIs, and what MCP compatibility/version is… | Open | Integration lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-008` | Decision | Which functions merit adaptive LLM agents versus deterministic services? | Open | AI engineering / evaluation lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-009` | Decision | What measurable thresholds govern retrieval, reporting, latency, cost, reliability, and… | Open | Product / QA / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-010` | Decision | Which proactive triggers and side effects are allowed, and what approval/notification… | Open | Product / security / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `DEC-011` | Decision | What source change, model/index change, and tool version policies require re-evaluation… | Open | Product / QA / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-001` | Risk | Retrieval returns superseded or non-governing material as authoritative, causing… | Open | Reference steward / retrieval lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-002` | Risk | Vector/lexical retrieval leaks restricted document metadata or content across workspace… | Open | Security / data engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-003` | Risk | MCP tool or agent executes actions outside legitimate scope, or untrusted text redirects… | Open | Security / integration lead | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-004` | Risk | Over-complex multi-agent architecture delays delivery without improving outcomes. | Open | Product / AI engineering | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-005` | Risk | Target platform cannot support required model, MCP, vector, network, or security capabilities. | Open | Platform architect | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-006` | Risk | Model or embedding/index upgrades break compatibility, citations, or reproducibility. | Open | Retrieval / operations | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-007` | Risk | Report generation appears compliant but omits mandatory inputs or violates an applicable SOP. | Open | Reporting SME / QA | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `RISK-008` | Risk | Proactive workflows cause duplicate, irreversible or unapproved side effects during… | Open | Workflow engineering / security | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `WF-DOC-001` | Workflow | Document reconciliation reference journey; candidate definition 0.1.0, disabled | Proposed | Product / reference steward | [01](01_REQUIREMENTS_ASSUMPTIONS.md), [06.04](06_APPLICATION_WORKFLOWS/06.04_DOCUMENT_RECONCILIATION.md) |
| `WF-RPT-001` | Workflow | Controlled report generation reference journey; candidate logical definition 0.1.0, disabled | Proposed | Reporting SME / product owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md), [06.07](06_APPLICATION_WORKFLOWS/06.07_CONTROLLED_REPORT_WORKFLOW.md) |
| `TEST-DOC-001` | Test | Upload identical, near-duplicate, revised, and unrelated documents. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-DOC-002` | Test | Compare two controlled versions with a known section change. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-EXT-001` | Test | Add read-only MCP tool with versioned schema and new capability entry. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-EXT-002` | Test | Register new specialist agent using existing contracts and tools. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-EXT-003` | Test | Register new proactive workflow and trigger a synthetic event. | Planned | QA / listed requirement owner | [01](01_REQUIREMENTS_ASSUMPTIONS.md) |
| `TEST-INF-001` | Test | Authorized read request flows through UI/service/tool to indexed passage with… | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-002` | Test | One source document produces original, extracted locators, lexical entries and vector… | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-003` | Test | Change embedding model/space, rebuild to a new generation, test retrieval, and switch… | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-004` | Test | Test MCP tool server exposes read-only tool to authorized client; tool denied for… | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-005` | Test | Restart worker mid-run; durable run resumes or fails explicitly, with no double execution… | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-006` | Test | Add tool or specialist agent and a new workflow via contract/registration, leaving… | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-007` | Test | Pending report approval survives restart, preserves approver identity and prevents… | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-008` | Test | Retrieved document tries to instruct agent to call forbidden tool; policy enforcement… | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-009` | Test | Remove/change source access and confirm retrieval, caching, memory and export follow… | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-010` | Test | Compare two deployment candidates via a documented capability/constraint checklist, not… | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-011` | Test | Restore protected metadata/workflow state in test environment and demonstrate index… | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
| `TEST-INF-012` | Test | Correlate request, source version, index generation, model/tool versions, workflow… | Planned | Infrastructure / QA | [02](02_INFRASTRUCTURE_ARCHITECTURE.md) |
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
| `TEST-KNOW-003` | Test | Synthetic backdated and late-recorded authority decisions | Planned | Reference steward / QA | [03](03_KNOWLEDGE_RETRIEVAL.md) |
| `TEST-KNOW-004` | Test | Governing reference and relevant conflicting workspace note | Planned | Reference steward / QA | [03](03_KNOWLEDGE_RETRIEVAL.md) |
| `TEST-DOC-003` | Test | Identical bytes uploaded in two different permission scopes | Planned | Data engineering / security | [03](03_KNOWLEDGE_RETRIEVAL.md) |
| `TEST-ING-002` | Test | Mixed native text, scanned page, missing table cells, and unreadable exception clause | Planned | Ingestion / QA | [03](03_KNOWLEDGE_RETRIEVAL.md) |
| `TEST-RET-002` | Test | Exact identifiers, acronyms and numeric strings | Planned | Retrieval / QA | [03](03_KNOWLEDGE_RETRIEVAL.md) |
| `TEST-RET-003` | Test | Semantic paraphrases plus incompatible embedding-space query | Planned | Retrieval / QA | [03](03_KNOWLEDGE_RETRIEVAL.md) |
| `TEST-RET-004` | Test | Eligible lexical/vector ranked lists plus a highly similar inapplicable source | Planned | Retrieval / QA | [03](03_KNOWLEDGE_RETRIEVAL.md) |
| `TEST-RET-005` | Test | Long procedure with a rule and distant exception; table/header evidence | Planned | Retrieval / QA | [03](03_KNOWLEDGE_RETRIEVAL.md) |
| `TEST-RET-006` | Test | One retriever fails or index generation is partial/stale | Planned | Retrieval / operations | [03](03_KNOWLEDGE_RETRIEVAL.md) |
| `TEST-DATA-001` | Test | Re-extract a document with changed chunk boundaries | Planned | Data engineering / QA | [03](03_KNOWLEDGE_RETRIEVAL.md) |
| `TEST-SEC-003` | Test | Revoke source access while an authorized task has cached evidence and memory | Planned | Security / QA | [03](03_KNOWLEDGE_RETRIEVAL.md) |
| `TEST-KNOW-005` | Test | Gold supported, unsupported and conflicting claims with deliberately invalid citations | Planned | Evaluation lead / SME | [03](03_KNOWLEDGE_RETRIEVAL.md) |
| `TEST-KNOW-006` | Test | Overlapping authority scopes, future-effective versions, unknown dates, and historical correction | Planned | Reference steward / security / QA | [03](03_KNOWLEDGE_RETRIEVAL.md#153-additional-test-plans-introduced-in-revision-02) |
| `TEST-DATA-002` | Test | Attempt inconsistent placement/chunk/version relations and orphaned index entries | Planned | Data engineering / QA | [03](03_KNOWLEDGE_RETRIEVAL.md#153-additional-test-plans-introduced-in-revision-02) |
| `TEST-DATA-003` | Test | Lexical generation succeeds while vector build fails; concurrent authority or access change | Planned | Retrieval / operations / security | [03](03_KNOWLEDGE_RETRIEVAL.md#153-additional-test-plans-introduced-in-revision-02) |
| `TEST-RET-007` | Test | First retrieval misses a mandatory exception; repeat query yields no new evidence | Planned | Retrieval / workflow / QA | [03](03_KNOWLEDGE_RETRIEVAL.md#153-additional-test-plans-introduced-in-revision-02) |
| `TEST-RET-008` | Test | All top-ranked passages look relevant but one mandatory field is absent or conflicted | Planned | Retrieval / reporting SME / QA | [03](03_KNOWLEDGE_RETRIEVAL.md#153-additional-test-plans-introduced-in-revision-02) |
| `TEST-KNOW-007` | Test | Valid document citation attached to an unsupported claim; source later revoked | Planned | Evaluation / security / QA | [03](03_KNOWLEDGE_RETRIEVAL.md#153-additional-test-plans-introduced-in-revision-02) |
| `TEST-RPT-003` | Test | Synthetic equipment report journey in §14.2 | Planned | Reporting SME / QA | [03](03_KNOWLEDGE_RETRIEVAL.md#153-additional-test-plans-introduced-in-revision-02) |
| `AGT-PLAN-001` | Agent contract | Task Planning Agent — decompose goal and propose bounded steps | Proposed | Agent engineering / product | [04.01](04_AGENTIC_ARCHITECTURE/04.01_AGENT_DESIGN.md#24-proposed-role-contracts) |
| `AGT-RSCH-001` | Agent contract | Research Agent — seek eligible evidence and investigate gaps | Proposed | Retrieval / analytical lead | [04.01](04_AGENTIC_ARCHITECTURE/04.01_AGENT_DESIGN.md#24-proposed-role-contracts) |
| `AGT-DOC-001` | Agent contract | Document Reconciliation Agent — interpret candidate version relationships and differences | Proposed | Reference steward / data engineering | [04.01](04_AGENTIC_ARCHITECTURE/04.01_AGENT_DESIGN.md#24-proposed-role-contracts) |
| `AGT-ANL-001` | Agent contract | Evidence Analysis Agent — synthesize supported findings, contradictions and questions | Proposed | Analytical lead | [04.01](04_AGENTIC_ARCHITECTURE/04.01_AGENT_DESIGN.md#24-proposed-role-contracts) |
| `AGT-RPT-001` | Agent contract | Report Composition Agent — prepare source-linked draft within report specification | Proposed | Reporting subject matter expert (SME) / engineering | [04.01](04_AGENTIC_ARCHITECTURE/04.01_AGENT_DESIGN.md#24-proposed-role-contracts) |
| `AGT-EVAL-001` | Agent contract | Quality Review Agent — propose issues with grounding, completeness and interpretation | Proposed | Evaluation lead / SME | [04.01](04_AGENTIC_ARCHITECTURE/04.01_AGENT_DESIGN.md#24-proposed-role-contracts) |
| `AGT-CHG-001` | Agent contract | Change Impact Agent — interpret affected references, dependencies and draft implications | Proposed | Reference steward / operations | [04.01](04_AGENTIC_ARCHITECTURE/04.01_AGENT_DESIGN.md#24-proposed-role-contracts) |
| `SKL-KNOW-001` | Skill contract | Resolve applicable guidance and locate evidence | Proposed | Retrieval / reference steward | [04.02 §6](04_AGENTIC_ARCHITECTURE/04.02_SKILL_ARCHITECTURE.md#6-representative-proposed-skill-contracts) |
| `SKL-DOC-001` | Skill contract | Compare authorized document versions | Proposed | Data engineering / reference steward | [04.02 §6](04_AGENTIC_ARCHITECTURE/04.02_SKILL_ARCHITECTURE.md#6-representative-proposed-skill-contracts) |
| `SKL-RPT-001` | Skill contract | Validate report evidence and required fields | Proposed | Reporting subject matter expert / evaluation | [04.02 §6](04_AGENTIC_ARCHITECTURE/04.02_SKILL_ARCHITECTURE.md#6-representative-proposed-skill-contracts) |
| `TOOL-KNOW-001` | Tool contract | Retrieve eligible evidence for declared needs | Proposed | Knowledge / retrieval | [05.02 §2](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md#2-initial-proposed-tool-registry--seven-contracts) |
| `TOOL-KNOW-002` | Tool contract | Resolve applicable governing sources | Proposed | Reference steward / knowledge | [05.02 §2](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md#2-initial-proposed-tool-registry--seven-contracts) |
| `TOOL-KNOW-003` | Tool contract | Read an authorized exact passage/span | Proposed | Knowledge / security | [05.02 §2](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md#2-initial-proposed-tool-registry--seven-contracts) |
| `TOOL-DOC-001` | Tool contract | Compare two authorized document versions | Proposed | Document engineering / reference steward | [05.02 §2](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md#2-initial-proposed-tool-registry--seven-contracts) |
| `TOOL-DOC-002` | Tool contract | Inspect authorized processing coverage | Proposed | Ingestion / data engineering | [05.02 §2](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md#2-initial-proposed-tool-registry--seven-contracts) |
| `TOOL-DATA-001` | Tool contract | Compute a bounded percentage with explicit input provenance | Proposed | Data engineering / evaluation | [05.02 §2](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md#2-initial-proposed-tool-registry--seven-contracts) |
| `TOOL-RPT-001` | Tool contract | Resolve applicable approved report specification | Proposed | Reporting SME / reference steward | [05.02 §2](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md#2-initial-proposed-tool-registry--seven-contracts) |
| `TEST-WF-004` | Test | Planner proposes unknown capability, invalid dependency cycle and unauthorized action | Planned | Workflow / agent engineering | [04.09](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#22-additional-proposed-agentic-acceptance-cases) |
| `TEST-WF-005` | Test | Nested retrieval/delegation, concurrent attempts, repeated no-progress results | Planned | Workflow / retrieval / QA | [04.09](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#22-additional-proposed-agentic-acceptance-cases) |
| `TEST-WF-006` | Test | Missing report inputs; later approval bound to old draft revision | Planned | Reporting SME / security / QA | [04.09](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#22-additional-proposed-agentic-acceptance-cases) |
| `TEST-WF-007` | Test | Worker crashes after external side effect but before success commit; old worker returns late | Planned | Workflow / operations | [04.09](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#22-additional-proposed-agentic-acceptance-cases) |
| `TEST-WF-008` | Test | Duplicate or unapproved source-change events and disabled proactive mode | Planned | Integration / security / QA | [04.09](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#22-additional-proposed-agentic-acceptance-cases) |
| `TEST-SEC-004` | Test | Agent delegates to more privileged role or follows tool-result instruction impersonating approval | Planned | Security / QA | [04.09](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#22-additional-proposed-agentic-acceptance-cases) |
| `TEST-REG-002` | Test | Missing contract fields, incompatible agent output and emergency disablement during a run | Planned | Agent / integration engineering | [04.09](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#22-additional-proposed-agentic-acceptance-cases) |
| `TEST-EXT-004` | Test | Add compatible specialist role and route using registry/configuration; execute existing workflows | Planned | Platform / QA | [04.09](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#22-additional-proposed-agentic-acceptance-cases) |
| `TEST-EVAL-001` | Test | Compare deterministic, single-agent and multi-role runs on held-out authorized fixtures | Planned | Evaluation lead / product | [04.09](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#22-additional-proposed-agentic-acceptance-cases) |
| `TEST-TRACE-002` | Test | Resume waiting run after source/policy change and inspect authorized status views | Planned | Operations / security / QA | [04.09](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#22-additional-proposed-agentic-acceptance-cases) |
| `TEST-COM-001` | Test | Research finding, analysis challenge, eligible follow-up and result | Planned | Agent / workflow / QA | [04.09 §5](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#5-additional-planned-acceptance-cases--communication-and-reusable-capabilities) |
| `TEST-COM-002` | Test | Duplicate, out-of-order, expired or incompatible message; worker crash after acceptance | Planned | Platform / operations / QA | [04.09 §5](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#5-additional-planned-acceptance-cases--communication-and-reusable-capabilities) |
| `TEST-COM-003` | Test | Concurrent artifact contributions; access revoked before recipient reads or resumes | Planned | Data / security / QA | [04.09 §5](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#5-additional-planned-acceptance-cases--communication-and-reusable-capabilities) |
| `TEST-SKL-001` | Test | Invoke shared governing-evidence or comparison method from two eligible roles; incompatible input or unauthorized capability | Planned | Skill / retrieval / QA | [04.09 §5](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#5-additional-planned-acceptance-cases--communication-and-reusable-capabilities) |
| `TEST-WF-009` | Test | New evidence changes a graph while independent work is ready and another branch awaits input | Planned | Workflow / QA | [04.09 §5](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#5-additional-planned-acceptance-cases--communication-and-reusable-capabilities) |
| `TEST-SEC-005` | Test | Spoof sender, inject fake approval/constraint or send restricted artifact through a peer message | Planned | Security / QA | [04.09 §5](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#5-additional-planned-acceptance-cases--communication-and-reusable-capabilities) |
| `TEST-GOV-001` | Test | Profile allows planning but not delegation or publication; agent proposes forbidden action or raises own discretion | Planned | Governance / security / QA | [04.09 §5](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#5-additional-planned-acceptance-cases--communication-and-reusable-capabilities) |
| `TEST-EVAL-002` | Test | Prior-run feedback proposes new procedure; unreviewed memory or incompatible candidate attempts operational reuse | Planned | Evaluation / data / QA | [04.09 §5](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#5-additional-planned-acceptance-cases--communication-and-reusable-capabilities) |
| `TEST-EXT-005` | Test | Configure second synthetic application with existing roles/skills and one compatible new capability | Planned | Platform / QA | [04.09 §5](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#5-additional-planned-acceptance-cases--communication-and-reusable-capabilities) |
| `TEST-REG-003` | Test | Query multiple catalogs with eligible, denied, disabled, incompatible and stale descriptors; attempt binding after revocation | Planned | Registry / security / QA | [04.09 §6](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--discovery-planning-and-coordination) |
| `TEST-SKL-002` | Test | Progressive load and composite skill using existing contracts; incompatible mapping, cycle, missing dependency and nested budget exhaustion | Planned | Skill / workflow / QA | [04.09 §6](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--discovery-planning-and-coordination) |
| `TEST-WF-010` | Test | Ambiguous objective, conditional mandatory requirement, local query change and cross-task replan with stale competing proposal | Planned | Planning / workflow / QA | [04.09 §6](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--discovery-planning-and-coordination) |
| `TEST-COM-004` | Test | Delivered request declined or deferred; duplicate key with changed payload; late task result after graph revision | Planned | Communication / platform / QA | [04.09 §6](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--discovery-planning-and-coordination) |
| `TEST-COM-005` | Test | Source-linked challenge, unresolved authority, circular blocking requests and unavailable recipient | Planned | Agent / workflow / security / QA | [04.09 §6](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--discovery-planning-and-coordination) |
| `TEST-EXT-006` | Test | Second manifest has unbound objective, unpinned workflow, incompatible or disabled dependency, unauthorized source and missing checkpoint; then a valid compatible fixture | Planned | Platform / integration / QA | [04.09 §6](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--discovery-planning-and-coordination) |
| `TEST-INT-001` | Test | Exercise approved modern and legacy MCP protocol paths, unsupported revision and missing optional extension | Planned | Integration / QA | [05.08 §2](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#2-acceptance-tests-and-traceability) |
| `TEST-INT-002` | Test | Discover a server with unknown, changed, duplicated or malicious tool descriptors; register approved compatible version | Planned | Registry / security / QA | [05.08 §2](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#2-acceptance-tests-and-traceability) |
| `TEST-INT-003` | Test | Use synthetic governing evidence, version comparison and missing report specification cases through MCP and direct adapter | Planned | Knowledge / integration / QA | [05.08 §2](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#2-acceptance-tests-and-traceability) |
| `TEST-INT-004` | Test | Enumerate or read restricted tool/resource/placement, replay stale reference after revocation, pass forged identity or wrong-audience token | Planned | Security / integration / QA | [05.08 §2](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#2-acceptance-tests-and-traceability) |
| `TEST-INT-005` | Test | Send malformed, oversized or semantically invalid parameters/output, external schema reference and injected result instructions | Planned | Integration / security / QA | [05.08 §2](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#2-acceptance-tests-and-traceability) |
| `TEST-INT-006` | Test | Timeout, cancel, disconnect or crash after an approved synthetic side effect but before recording outcome | Planned | Workflow / operations / QA | [05.08 §2](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#2-acceptance-tests-and-traceability) |
| `TEST-INT-007` | Test | Change tool schema or disable implementation between discovery and call; use old cache or stale approved payload | Planned | Registry / integration / QA | [05.08 §2](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#2-acceptance-tests-and-traceability) |
| `TEST-INT-008` | Test | Optional resource, prompt, elicitation or long-running task feature requested without approved support; server returns unexpected content | Planned | Integration / governance / QA | [05.08 §2](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#2-acceptance-tests-and-traceability) |
| `TEST-INT-009` | Test | Add compatible MCP tool and conventional adapter through catalog/configuration; run existing workflow and second application fixture | Planned | Platform / QA | [05.08 §2](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#2-acceptance-tests-and-traceability) |
| `TEST-INT-010` | Test | Nested tool calls exhaust parent resource reservation or return partial results after provider failure | Planned | Operations / evaluation / QA | [05.08 §2](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#2-acceptance-tests-and-traceability) |
| `TEST-INT-011` | Test | Modern required metadata omitted or header mismatch; unsupported version, unknown result discriminator and negotiated optional feature; legacy initialization fixture | Planned | Integration / QA | [05.08 §3](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#3-additional-planned-cases--expanded-integration) |
| `TEST-INT-012` | Test | Exercise seven selected schema pairs with valid input/result, unknown fields, malformed payload, missing required provenance, invalid failure branch and unknown need set | Planned | Integration / data / QA | [05.08 §3](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#3-additional-planned-cases--expanded-integration) |
| `TEST-INT-013` | Test | Passage half-open span invalid or source mapping mismatched; ratio supplied operands disagree with source or units/subset relation | Planned | Data / knowledge / QA | [05.08 §3](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#3-additional-planned-cases--expanded-integration) |
| `TEST-INT-014` | Test | Two server bindings expose same wire name; progressive discovery with disabled, denied or stale descriptor; changed schema or dependency | Planned | Registry / security / QA | [05.08 §3](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#3-additional-planned-cases--expanded-integration) |
| `TEST-INT-015` | Test | Third-party server onboarding with unreviewed implementation, hostile descriptor, unapproved egress or provider data-retention mismatch | Planned | Security / integration / QA | [05.08 §3](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#3-additional-planned-cases--expanded-integration) |
| `TEST-INT-016` | Test | Primary tool unavailable; compatible alternate adapter and incompatible lexical-only fallback; ambiguous prior mutation | Planned | Platform / retrieval / QA | [05.08 §3](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#3-additional-planned-cases--expanded-integration) |
| `TEST-INT-017` | Test | Asynchronous handle accepted, worker restarts, input checkpoint, cancellation race, late result after graph change and revoked access | Planned | Workflow / integration / QA | [05.08 §3](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#3-additional-planned-cases--expanded-integration) |
| `TEST-INT-018` | Test | Composite skill invokes authorized tools with nested reservation; batch has mixed outcomes and one committed item | Planned | Skill / integration / QA | [05.08 §3](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#3-additional-planned-cases--expanded-integration) |
| `TEST-INT-019` | Test | User consent revoked after discovery; valid authentication but denied item scope; forged approval; wrong-audience token | Planned | Security / governance / QA | [05.08 §3](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#3-additional-planned-cases--expanded-integration) |
| `TEST-INT-020` | Test | Compile normalized read and common record schemas; exercise state combinations, unknown coverage, missing specification, range and closed fields | Planned | Integration / QA | [05.08 §6](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--contract-conformance) |
| `TEST-INT-021` | Test | Cross-field need counts and coverage, locator mapping/span bounds, value reference and rounding, eligibility and specification completeness | Planned | Knowledge / data / QA | [05.08 §6](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--contract-conformance) |
| `TEST-INT-022` | Test | Register reviewed candidate contract and multiple bindings; inject unresolved closure, stale compatibility/health, duplicate check or NOT_RUN; then supply valid evidence | Planned | Registry / evaluation / QA | [05.08 §6](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--contract-conformance) |
| `TEST-INT-023` | Test | Track logical operation and attempts, checkpoint/handle revisions, cancellation race, unknown effect and late result | Planned | Workflow / operations / QA | [05.08 §6](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--contract-conformance) |
| `TEST-INT-024` | Test | Forged authorization decision, expired proof, mismatched digest/destination/graph, delegated scope widening or revocation during execution | Planned | Security / governance / QA | [05.08 §6](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--contract-conformance) |
| `TEST-INT-025` | Test | Independent developer uses passage reference package and introduces a compatible new capability; invalid placeholder configuration and missing dependencies | Planned | Platform / integration / QA | [05.08 §6](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--contract-conformance) |

## 5. Prefixes reserved but not yet allocated

| Prefix | When to allocate its first real record | Expected authoritative register |
|---|---|---|
| `CMP` | When a component has a named contract, dependencies, ownership and test plan | `02_INFRASTRUCTURE_ARCHITECTURE.md` or `contracts/` |
| `SPEC` | When a specific report template and governing rules are defined, versioned and owned | `06_APPLICATION_WORKFLOWS.md` / `contracts/` |
| `EVD` | Only when reviewable test, approval or evaluation evidence actually exists in an approved repository/location | `tests/` or authorized evidence store |

The above prefixes may be modified or expanded, but **new prefixes must be defined here before IDs are allocated**.

## 6. ID grammar and change policy

1. **Unique and immutable:** Once an ID is allocated, do not reuse it for a different record, including after retirement. Keep an alias/crosswalk for renamed, split or superseded records.
2. **Recommended forms:** `FR-01` (preserve existing two-digit scheme); `NFR-EXT-001`; `ASM-001`; `DEC-001`; `DIR-002`; `RISK-001`; `ADR-001`; `WF-DOC-001`; `AGT-RSCH-001`; `SKL-KNOW-001`; `TOOL-KNOW-001`; `TEST-INF-001`; `CMP-001`; `SPEC-001`; `EVD-001`. Domains are optional only for prefixes documented with domains.
3. **ID is not version:** A version number, commit SHA, environment or workflow-run ID belongs in a separate field. E.g. `TOOL-KNOW-001` may have `contract_version=1.1.0` without changing its identity; incompatible changes may require a new version or new ID per the owner policy.
4. **Source of truth:** Each detailed owning document registers its own IDs and records. In the same change, update the master ID table (§4) status/owner/link. Proposed owner roles are not named approvals.
5. **Status semantics:** Keep `Proposed`, `Open`, `Planned`, `Agreed (project)`, `Accepted (project)`, `Approved`, `Implemented` and `Verified` distinct. `Approved` depends on the assigned authorized reviewer; acceptance here does not grant production authority.
6. **New prefix or qualifier:** Define its meaning, pattern, canonical owner, attributes, statuses and first example; check for collisions, update the §1 prefix dictionary or §2 qualifier dictionary **before** allocating its first actual ID. Expand the general acronym glossary (§3) whenever a new technical acronym appears.
7. **Related-record crosswalk:** Connect `DIR/ADR → FR/NFR → CMP/AGT/TOOL/WF/SPEC → TEST → EVD` as the project matures. Unfilled links remain explicit TBD, never invented.
8. **Avoid accidental allocation:** An example contract, sample JSON, diagram label or to-do mentioning an ID does not mean it is assigned. Mark examples `illustrative` until an owning register accepts them. Qualifier meanings are defined in Section 2; never assume readers can decode codes from context.
9. **CI objective (not built yet):** A future validation script should parse declared IDs, reject duplicates/undefined prefixes or domain qualifiers, check missing source links, and flag stale status/owner information after document changes. Human editorial review must still verify first-use explanations and correct meanings.

### 6.1 Required references across all project documents

Every project specification, architecture decision record, contract catalog, workflow guide, and acceptance-test document must:

- Include a relative link to this **Master Traceability Register** near the beginning.
- Refer to this register at relevant identifier, requirements-to-design mapping, catalog, and verification sections; use concise local expansions on first use for unfamiliar codes.
- Use this register for the shared prefix/domain/technical acronym dictionary instead of copying the full table into each document.
- Define new prefixes or domain codes before assigning them; link all new or changed record IDs to their owning detailed records in the same reviewed change.
- Keep record identity, delivery phase, relative priority, revision, and status separate. Document 01 §1.2 defines the proposed delivery and priority conventions; a band is not a priority, and an unassigned priority is TBD (To Be Determined).
- Review links and terminology whenever a document is revised. Future automated checks are planned, not implemented.

### 6.2 Knowledge retrieval test crosswalk

[Document 03 §15.2](03_KNOWLEDGE_RETRIEVAL.md#152-additional-planned-knowledge-specific-tests) retains 12 test plans introduced in revision 0.1. [Document 03 §15.3](03_KNOWLEDGE_RETRIEVAL.md#153-additional-test-plans-introduced-in-revision-02) adds seven test plans covering deterministic authority resolution, data relationship integrity, index publication and revocation, bounded adaptive retrieval, evidence sufficiency, claim-level grounding and the synthetic reporting journey. All 19 knowledge-guide cases remain planned. Existing tests in Documents 01 and 02 are reused without renumbering; no result, acceptance threshold, or new component implementation is claimed.

### 6.3 Agentic architecture crosswalk

[Document 04.01 §2.3–2.4](04_AGENTIC_ARCHITECTURE/04.01_AGENT_DESIGN.md#23-initial-proposed-agent-catalog) allocates seven proposed logical agent contracts. Their initial contract version is 0.1.0; no execution is enabled or implemented. Model/worker count, tool bindings and production authorization remain open. [Document 04.09 §2.2](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#22-additional-proposed-agentic-acceptance-cases) allocates ten planned tests for plan validation, nested budgets, approval/recovery, proactive trigger control, delegation security, registry compatibility, extension, comparative evaluation and traceability. No test result or EVD record is claimed.

The earlier illustrative research-agent ID is now formally allocated to the matching proposed role. All prior requirement, decision and test IDs remain unchanged.

### 6.4 Documentation module convention

[Document 04 module](04_AGENTIC_ARCHITECTURE/README.md) is organized into 13 topic specifications, 04.00–04.12, plus navigation and a reusable specification template. Chapter/topic numbers express document organization, not priorities, versions or implementation order. Individual specifications have local section numbering and independent revisions. The stable Document 04 entry point remains available.

Canonical agent contracts now reside in [04.01](04_AGENTIC_ARCHITECTURE/04.01_AGENT_DESIGN.md); planned agentic acceptance tests reside in [04.09](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md). This reorganization preserves all 163 registered identifiers, including seven proposed agent contracts and 59 planned tests. Candidate skill, collaboration, memory, autonomy and learning concepts are not new allocated records or approved requirements. If a topic warrants a new prefix or test, define it and register it in the owning specification before allocation.

### 6.5 Expanded agentic module crosswalk

Module revision 0.3 expands all 13 topic specifications. DIR-011 records the agreed project-level design direction; FR-31–FR-35 are proposed requirements; three SKL contracts and nine additional test plans are proposed/planned. No operational authorization or implementation is asserted. The original 163 records are retained; the updated register has 181 unique records, including 7 proposed agents, 3 proposed skills, 35 functional requirements and 68 planned tests. The prior §6.4 counts describe the historical restructuring baseline.

| Term | Meaning |
|---|---|
| A2A | Agent-to-Agent interoperability; external protocol adapter is optional and unselected |
| COM | Communication domain qualifier; e.g. TEST-COM-001 means Test / Communication / sequence 001 |
| SKL | Skill record prefix and skill test qualifier; SKL-KNOW-001 means Skill / Knowledge / sequence 001 |
| DAG | Directed acyclic graph, representing dependencies without cycles |
| YAML | YAML Ain't Markup Language; declarative configuration notation |
| Skill | Versioned reusable bounded procedure with explicit result, dependencies and validation; not an authorization grant |
| Application manifest | Versioned declarative bindings of approved workflow, agent, skill and policy configuration; not permission |
| Shared Task Workspace | Scoped versioned collaborative artifacts and references; not a governing library |
| Message correlation / causation | Links related messages to their task/run and triggering event; not authorization |
| Discretion profile | Independently configurable allowed actions/decisions; distinct from execution mode, access and approvals |
| Delivery acknowledgement | Receipt of a message, distinct from validated result or authorized task effect |

New terms and codes are owned by the linked module specifications and indexed here. Sequence suffixes identify records, not priority, version or execution order. Candidate external interoperability, dynamic team formation, and controlled learning remain subject to evaluation and independent authorization.

### 6.6 Capability discovery and coordination refinement

Module revision 0.4 revises 04.02, 04.03, 04.05 and 04.10 to v0.3 and aligns related specifications. Proposed FR-36 and six planned tests supplement the prior 181 records without changing their identifiers or definitions. The register now contains 188 unique records, including 36 functional requirements, seven proposed agents, three proposed skills and 74 planned tests. Earlier counts are historical baselines. No new agent, skill, workflow, application, component or tool ID is allocated in this revision.

| Term | Meaning |
|---|---|
| Unified Capability Discovery | Authorized descriptor projection over owning catalogs; discovery is distinct from binding and execution |
| Progressive loading | Load compact eligible descriptors first, then exact reviewed procedure/schema details for selected skills |
| Dependency closure | Complete compatible set of required versioned dependencies for a selected binding |
| Objective interpretation | Versioned proposed representation of user goal, requirements, constraints, evidence needs and completion conditions |
| Local planning | Bounded decisions within assigned task; cross-task changes require trusted validation |
| Request disposition | Admission, refusal, deferral or closure of a request, distinct from message delivery and task execution |
| Wait-for graph | Blocking relationships between tasks/requests used to detect cycles |
| Disagreement record | Versioned challenge to a claim/decision with evidence, owner, resolution criteria and bounded disposition |
| Composition root | Versioned application manifest binding independently owned contracts and policies |

See [04.02](04_AGENTIC_ARCHITECTURE/04.02_SKILL_ARCHITECTURE.md), [04.03](04_AGENTIC_ARCHITECTURE/04.03_PLANNING_AND_REASONING.md), [04.05](04_AGENTIC_ARCHITECTURE/04.05_AGENT_COLLABORATION.md), [04.10](04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md) and [04.09 §6](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--discovery-planning-and-coordination). The common descriptor and manifest are proposed interfaces, not executable schemas. Semantic discovery, advanced negotiation, dynamic team formation and external interoperability remain candidate expansions. No test has been executed.

### 6.7 MCP and tool integration crosswalk

[Document 05 §8](05_MCP_INTEGRATION.md#8-initial-proposed-tool-registry--seven-contracts) allocates seven proposed TOOL contracts; [§16](05_MCP_INTEGRATION.md#16-acceptance-tests-and-traceability) allocates ten planned TEST-INT cases. The earlier 188 records remain unchanged. At module v0.1 the totals were 205 records, including 7 agents, 3 skills, 7 tools and 84 planned tests. All TOOL contracts are disabled, not implemented; no new requirements, components, workflows or approved report specifications are allocated. INT = integration/interoperability, not intelligence.

| Term | Meaning |
|---|---|
| JSON-RPC | JSON Remote Procedure Call; protocol message format used by MCP |
| stdio | Standard input/output; local process transport |
| HTTP / SSE | Hypertext Transfer Protocol / Server-Sent Events |
| URI | Uniform Resource Identifier; identifies a resource, not an access grant |
| OAuth | Token-based delegated authorization framework; transport authorization does not replace item-level policy |
| SDK | Software development kit; library release independent of protocol revision |
| MCP host / client / server | Application runtime / protocol connector / capability provider |
| Tool Registry | Canonical reviewed project tool contracts; not automatic registration from server-advertised metadata |
| Adapter | Maps an approved project contract to MCP or a conventional interface |
| Schema digest | Integrity reference for reviewed schema; not semantic validation |
| Unknown effect | Outcome of a possibly committed action is uncertain; reconcile before retry |
| Protocol revision | Version of MCP wire behavior, separate from contract, implementation, document and runtime IDs |

The 2026-07-28 and 2025-11-25 MCP revisions are verified reference versions in Document 05, not selected deployment baselines. Existing ADR-005 and DEC-007 remain open. The v0.1 passage example had illustrative schemas; module v0.2 supplies candidate schemas for all seven tools (see §6.8). No protocol or runtime test has been performed.

### 6.8 Modular MCP and tool integration

[Document 05 module v0.2](05_MCP_INTEGRATION/README.md) follows the Document 04 modular convention. Topics 05.00–05.10 are navigation identifiers. The seven original TOOL records and ten original integration tests retain their IDs, definitions and statuses; canonical links now point to [05.02](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md) and [05.08](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md). Nine additional TEST-INT cases are planned (011–019). At module v0.2 the register contained 214 unique records, including seven agents, three skills, seven tools and 93 planned tests. No new functional requirement, agent, skill, tool or component is allocated.

| Term | Meaning |
|---|---|
| Implementation binding | Reviewed mapping of one contract revision to a compatible implementation and environment; multiple compatible bindings may exist |
| Progressive tool loading | Discover compact eligible descriptors, then load exact reviewed schema/contract only for selected tools |
| Tool substitution | Trusted selection of compatible alternate binding; preserve meaning, permissions, effects and evidence |
| Execution handle | Scoped reference to externally running work; not authority or workflow state |
| Business outcome | Completeness or gaps in the requested operation, independent of execution success |
| Effect state | Whether a durable effect was committed, absent or uncertain |
| Half-open span | Start inclusive, end exclusive; validate against original extraction and mapping |
| JSON Schema | Machine-readable shape constraints; not proof of semantic correctness or authorization |
| Egress | Outbound data/network transfer to a permitted destination |
| Consent | Informed agreement to authorized purpose/action; distinct from authentication, authorization, approval and discretion |

The [schema bundle](05_MCP_INTEGRATION/schemas/tool_contracts.schema.json) contains draft normalized input/result shapes for all seven tools. The [binding map](05_MCP_INTEGRATION/schemas/candidate_bindings.json) lists candidate disabled agent/skill bindings. These are not tested runtime configurations, verified MCP wire schemas, or deployment approvals. Actual compatibility, runtime fixtures, security and semantic checks remain pending. Earlier module counts and version statements are historical.

### 6.9 Tool contract and shared conformance refinement

[Document 05 module v0.3](05_MCP_INTEGRATION/README.md) refines all eleven topics and adds candidate machine-readable integration records, a disabled passage reference package and synthetic fixtures. Six new planned integration tests (TEST-INT-020 through TEST-INT-025) are owned by [05.08 §6](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#6-additional-planned-acceptance-cases--contract-conformance). Current totals: 220 unique records, including 36 functional and 18 nonfunctional requirements, seven agents, three skills, seven tools and 99 planned tests. Previous 214 record rows remain unchanged. No new agent, skill, tool, requirement or component ID allocated.

| Term | Meaning |
|---|---|
| Capability conformance | Shared reviewed engineering checks across agents, skills, tools and workflows; not runtime permission or a new service |
| Semantic validation | Verify cross-field invariants, actual source/authority, provenance, effects and dependencies beyond schema shape |
| Logical operation | Intended bounded work across multiple invocation attempts |
| Invocation attempt | Exact tool, binding, graph/task and authorization revision with reserved resources |
| Result acceptance | Trusted engine decision on use of validated output in current task |
| Authorization decision | Scoped trusted disposition bound to principal, resource, destination, action, digest, versions and obligations; not a bearer credential |
| Health record | Advisory, expiring status of exact binding; independent of enablement |
| Conformance record | Exact contract/artifact, applicable checks, evidence and review disposition; not self-approval |

The [schema bundle](05_MCP_INTEGRATION/schemas/tool_contracts.schema.json) tightens seven read-tool shapes; [integration records](05_MCP_INTEGRATION/schemas/integration_records.schema.json) supplies fourteen candidate record types. All existing tool IDs and proposed 0.1.0 contract revisions remain disabled; the exact schema digest is required and old draft shapes are not interchangeable. The [schema fixtures](05_MCP_INTEGRATION/schemas/schema_fixtures.json) matched 64/64 expectations in a restricted local keyword check, not general standards validation. Full offline Draft 2020-12 runner was subsequently executed at the integrated-review checkpoint (see §6.10); actual data/policy semantics, SDK interoperability and runtime acceptance remain pending. All TEST records remain Planned.

### 6.10 Integrated review and structural validation

[Document 05 review record](05_MCP_INTEGRATION/INTEGRATED_REVIEW_2026-12-11.md) records the candidate v0.3.1 corrections and observed 64/64 baseline and 122/122 corrected structural fixture expectations, with all 28 input/result/common record definitions covered by positive/negative cases. The original 64 fixtures are preserved and 58 review cases added separately. All 220 existing master records and test definitions remain unchanged: 36 FR, 18 NFR, 7 AGT, 3 SKL, 7 TOOL and 99 planned TEST records. No new identifier is allocated. The run exercises part of TEST-INT-020; no registered acceptance plan has been passed or marked executed. All candidate bindings disabled. The authorizing decision now binds immutable run, step, logical operation and invocation identity; conformance includes exact binding revision/reviewer and structurally complete applicable checks, with enablement a separate decision. The exact candidate schema digests change, not existing identities or operational approval. Recommend Document 06 after review approval.

### 6.11 Application and workflow foundation / Phase 2

[Document 06 module](06_APPLICATION_WORKFLOWS/README.md) follows the approved outline (PR #3) and reviewed common contracts (PR #4). [06.04](06_APPLICATION_WORKFLOWS/06.04_DOCUMENT_RECONCILIATION.md) owns the first proposed WF-DOC-001 logical definition revision 0.1.0, with selected-pair assessment and deferred candidate-discovery variant. [06.05](06_APPLICATION_WORKFLOWS/06.05_RESEARCH_AND_ANALYSIS.md) owns the shared bounded research/analysis procedure; no additional workflow identity. Phase 2 v0.1.1 corrections and design walkthroughs are recorded in [review record](06_APPLICATION_WORKFLOWS/PHASE2_REVIEW_2026-12-11.md). Only the existing WF-DOC-001 row is enriched; all 220 identities, other record rows and 99 planned tests preserved. WF-RPT-001 remains a proposed reference journey without a detailed revision. Both workflow and tool enablement remain disabled; exact runtime dependency closure, schema encoding, business policy and semantic acceptance pending. No new test execution or passed acceptance plan.

### 6.12 Report specification, workflow and decision lifecycle — Phase 3 candidate

[PR #5](https://github.com/mli-cyber/agentic-knowledge-platform/pull/5) verified merged at 342361102aa5a5b328038481b3bdb40ca06d265114a9f7d324bc75a935ef6fa0. [06.06](06_APPLICATION_WORKFLOWS/06.06_REPORT_SPECIFICATIONS.md) defines logical report specification and rule contracts; [06.07](06_APPLICATION_WORKFLOWS/06.07_CONTROLLED_REPORT_WORKFLOW.md) refines existing WF-RPT-001 to proposed logical revision 0.1.0; [06.08](06_APPLICATION_WORKFLOWS/06.08_HUMAN_DECISIONS_AND_OUTPUT_LIFECYCLE.md) separates human input, exceptions, exact-action decisions and artifact/effect status. No new SPEC, agent, skill, tool or test identity. [Phase 3 review](06_APPLICATION_WORKFLOWS/PHASE3_REVIEW_2026-12-11.md) records the v0.1.1 corrections. Only WF-RPT-001 row enriched in this revision; 220 identities and 99 Planned tests unchanged. Both workflow definitions remain disabled, no governing report specification approved, all runtime bindings/dependencies unresolved. No new test execution.

### 6.13 Workflow integration, evaluation and expansion — Phase 4 candidate

[PR #6](https://github.com/mli-cyber/agentic-knowledge-platform/pull/6) verified merged at 47ead0f23582f940c86ab02025329969af2129556d28e397d58cd4a1b7538825. [06.09](06_APPLICATION_WORKFLOWS/06.09_ADAPTIVE_AND_EVENT_WORKFLOWS.md) specifies bounded adaptation, event intake and deferred FR-25 impact pattern; [06.10](06_APPLICATION_WORKFLOWS/06.10_EVALUATION_AND_DEVELOPER_GUIDE.md) maps common conformance checks to workflow-specific evidence and existing test plans; [06.11](06_APPLICATION_WORKFLOWS/06.11_REFERENCE_SCENARIOS.md) contains five hypothetical end-to-end reference traces; [06.12](06_APPLICATION_WORKFLOWS/06.12_FUTURE_EXPLORATION.md) records expansion options and gates. No new technical ID, no master record row changes; all 220 records and 99 Planned acceptance tests unchanged. No third workflow or enabled trigger, no executable fixture or runtime evidence. [Phase 4 review](06_APPLICATION_WORKFLOWS/PHASE4_REVIEW_2026-12-11.md) records topic v0.1.1 corrections. Verify PR #7 merge; integrated Document 06 review and relevant validation remain required before Document 07.

### 6.14 Final Document 06 integrated review candidate

[PR #7](https://github.com/mli-cyber/agentic-knowledge-platform/pull/7) merged at 8bd8e391ab6a3f22f0524e2125e54f3344a216d406dfbc5d2596d18b533a97c3. [Final integrated review](06_APPLICATION_WORKFLOWS/INTEGRATED_REVIEW_2026-12-11.md) records all 13 topics, six targeted topic clarifications, unresolved dependency and prototype gates, proposed minimum executable contracts and actual limited checks. 27/27 independent synthetic logic/arithmetic reference cases matched; no workflow implementation or full acceptance test executed. No new or changed master ID row; 220 records and 99 Planned tests unchanged. Both workflow logical revisions 0.1.0 remain disabled. Owner disposition/merge required before Document 07; no pilot, stack, runtime binding or authorization selected.

## 7. Project review priorities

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
