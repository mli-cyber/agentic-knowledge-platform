# 03 — Knowledge Governance and Retrieval

**Project:** Agentic Knowledge & Reporting Platform  
**Status:** Draft for technical and stakeholder review — proposed design, not implemented  
**Version:** 0.4  
**Date:** 2026-12-11  
**Master Traceability Register:** [Identifier definitions, terminology, and record index](MASTER_TRACEABILITY_REGISTER.md)  
**Related:** [00 System Overview](00_SYSTEM_OVERVIEW.md) · [01 Requirements and Assumptions](01_REQUIREMENTS_ASSUMPTIONS.md) · [02 Infrastructure Architecture](02_INFRASTRUCTURE_ARCHITECTURE.md) · [ADR-001 Modular Extensibility](../decisions/ADR-001-modular-extensible-agentic-architecture.md)

> **Scope:** This chapter owns the proposed logical knowledge model, source governance, ingestion, evidence preservation, retrieval strategies, and evaluation design. Document 02 owns deployment and infrastructure. The Document 04 module owns agents and durable task execution; Document 05 owns Model Context Protocol (MCP) interfaces; Document 06 owns end-to-end workflows and report specifications. No product, database, embedding model, corpus size, organizational authority hierarchy, or performance target is selected here. Use only synthetic or explicitly approved data.

**Revision 0.2:** Refines the knowledge organization model, deterministic authority resolution, database-independent data relationships, synchronized index publication, bounded retrieval controller, evidence sufficiency, and evaluation. Section 14.2 adds a reusable synthetic worked example. Existing engineering IDs are unchanged; new tests are proposed, not executed.

## Reader guide

The [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) explains each identifier prefix, middle domain code, sequence number, and status. Examples: `FR-27` is Functional Requirement 27; `NFR-RET-001` is Nonfunctional Requirement / Retrieval / 001; `TEST-RET-002` is Test / Retrieval / sequence 002. A registered test is a **plan**, not a passing result. The 03 in the filename is a chapter number; v0.2 is a document revision.

**Terminology:** Retrieval-augmented generation (RAG), large language model (LLM), optical character recognition (OCR), access control list (ACL), and other shared acronyms are expanded in the master glossary. New algorithm abbreviations are explained at their first use here and in the master glossary.

## 1. What problem are we solving?

A user needs the **right authorized information** from potentially large, changing document collections, not simply the closest matching text. For a report, the user may also need applicable instructions, a template, and evidence describing the relevant situation.

Four questions must be answered independently:

| Dimension | Question | Responsible subsystem |
|---|---|---|
| Authorization | May this caller discover, read, or use the material for this task? | Verified identity and backend policy |
| Authority | Does this source govern this requirement, organization, and effective date? | Reference registry and approved resolution rules |
| Processing integrity | Did ingestion preserve and extract the necessary evidence correctly? | Ingestion pipeline and index reconciliation |
| Relevance | How useful is this evidence for the question? | Retrieval and ranking |

**Invariant:** Relevance never confers authorization or governing authority. A highly relevant draft can be useful evidence without being an approved instruction. An authoritative document can be poorly extracted or irrelevant to a particular question. A current document can be inappropriate for a historical question.

### 1.1 Requirements inherited from Document 01

| Requirement | Application in this chapter |
|---|---|
| FR-01, FR-06 | Source identity, versioning, effective dates, authority and human stewardship |
| FR-02, NFR-DATA-001 | Source-linked claims, passage locators, immutable lineage |
| FR-03, FR-04, FR-05, NFR-ING-001 | Ingestion quality, duplicate detection, controlled version comparison |
| FR-07, FR-27–FR-30 | Authorization-aware lexical, vector, and hybrid retrieval |
| FR-10, NFR-SEC-001–003 | Least privilege, untrusted text handling, workspace and memory isolation |
| FR-11, FR-12, NFR-RET-001 | Traceable runs, gold evaluation fixtures and regression tests |
| ADR-001, NFR-EXT-001 | Replaceable retrieval implementations and reusable capability interfaces |

Full requirement statements and their proposed owners/statuses remain in [Document 01](01_REQUIREMENTS_ASSUMPTIONS.md). The [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) is the common record index.

## 2. Where does knowledge actually live?

The platform deliberately separates knowledge representations from model weights.

| Representation | Where it lives | What it can do | Limitation |
|---|---|---|---|
| Original source | Controlled document/object store | Preserve exact evidence and original formatting | Needs parsing and discovery |
| Metadata and authority | Transactional registry | Identify source, version, dates, workspace and governance | Must be curated and validated |
| Extracted passages | Passage store linked to original source version | Supply readable text, table cells and precise locators | Extraction may be incomplete or wrong |
| Lexical index | Search index | Find words, identifiers, numbers, and exact terms | Synonyms and paraphrases may be missed |
| Embedding/vector index | Vector storage/index | Discover semantically similar text | Similarity is not proof of truth, authority, or exact value |
| Structured representation (optional) | Relational or graph data store | Filter facts, join records, traverse relationships | Derived claims require provenance and their own validation |
| Prompt context | Current model invocation | Provide authorized evidence for an answer | Temporary and limited by context budget |
| Task/conversation memory | Scoped, durable task/session store | Resume a task with prior decisions and evidence references | Can become stale; never silently becomes authoritative |
| Model parameters | Model weights | Learned linguistic and task capabilities | Not a trustworthy source/version/approval registry |

RAG supplies evidence at inference time rather than changing model weights. Fine-tuning may improve task behavior, but it is **not a substitute for updating a source library** or enforcing document-level permissions. A vector index is also not the original text: a retrieved vector must resolve back to the original passage and version.

## 3. Knowledge architecture and data flow

```mermaid
flowchart TB
    Source[Approved sources and scoped uploads] --> Intake[Validate / quarantine / preserve original]
    Intake --> Extract[Parse / OCR / extract tables and locators]
    Extract --> Passages[(Versioned passage store)]
    Intake --> Registry[(Identity, source and authority registry)]
    Extract --> Compare[Duplicate / version candidate comparison]
    Compare --> Review[Authorized curator review]
    Review --> Registry
    Passages --> Lexical[(Lexical index)]
    Passages --> Embed[Embedding pipeline]
    Embed --> Vector[(Vector index)]
    User[Authorized user or workflow] --> Policy[Verify access, purpose and requested date]
    Policy --> Resolve[Resolve eligible sources and versions]
    Registry --> Resolve
    Resolve --> Search[Retrieval planner / gateway]
    Search --> Lexical
    Search --> Vector
    Lexical --> Merge[Fuse / rerank / select evidence]
    Vector --> Merge
    Merge --> Evidence[Passage lookup and access recheck]
    Passages --> Evidence
    Evidence --> Sufficient{Evidence needs supported?}
    Sufficient -->|Yes| Context[Context assembly with stable evidence references]
    Sufficient -->|No, permitted follow-up| Search
    Sufficient -->|No, stop| Gap[Partial evidence and typed gaps]
    Context --> Generate[LLM response or analytical draft]
    Generate --> Verify[Claim / citation / required-field validation]
    Verify --> Output[Scoped answer, draft, or evidence gap]
```

Logical roles can share a physical database or runtime as long as ownership, authorization, lineage, and testability remain separate. **No Foundry, cloud, or database product is required by this diagram.**

## 4. Governed libraries, workspaces, and source roles

### 4.1 Logical source scopes

| Scope | Intended material | Who governs it? | Authority treatment |
|---|---|---|---|
| Authoritative Reference Library | Approved policies, procedures, standards, report guidance and templates | Designated reference stewards/owners | May govern an applicable task after effective-date and scope resolution |
| User workspace | Personal task documents, notes, drafts | Authorized user under data-owner policy | Working evidence only unless properly promoted |
| Team workspace | Shared working documents, datasets, team drafts | Authorized team/data steward | Working evidence, not automatically governing |
| Historical reference versions | Superseded or retired materials retained under policy | Reference steward | Eligible for authorized historical inquiries; not default current rules |
| External/connected sources (optional) | Explicitly approved source connectors | Assigned data/integration authority | Treat as unverified or designated evidence according to policy |
| System-generated artifacts | Comparisons, summaries, analyses, reports | Task owner and applicable reviewer | Derived outputs; not governing source text |

Storage location alone does not establish authority. A document in an approved repository is not automatically the governing version of every instruction within it. A working file may be factually useful for a report even if it has no procedural authority.

### 4.2 Source purpose and approved scope

A retrieval request should specify its **purpose**, such as:

- Current governing guidance.
- Historical guidance as of a date.
- Task-specific evidence from an authorized workspace.
- Version comparison.
- General discovery across permitted sources.

A report may require more than one purpose in the same run. Example: retrieve governing formatting rules from the Authoritative Reference Library, and task facts from the team workspace. Use separate evidence groups so a fact source cannot accidentally override a reporting rule.

**Policy questions remain open:** actual organizational precedence, authorized sources, designated approval roles, precedence between document types, and retention rules. See ASM-001/002/007/012 and DEC-002/003/004 in Document 01. No cross-domain data transfer is implied.

### 4.3 Knowledge classification is not a storage boundary

Represent the purpose of knowledge independently of the workspace holding it, its approval state, and its physical storage.

| Knowledge role (proposed) | Examples | Retrieval behavior |
|---|---|---|
| Governing | Approved procedures, policies, applicable report requirements | Resolve scope, effective time, and authority before using it as an instruction |
| Task-specific | Case files, task facts, observations, source datasets | Filter to the authorized task or workspace and preserve observation/source time |
| Supporting | Research literature, explanatory materials, historical background | Label supporting role; do not substitute for required governing rules |
| Derived | Summaries, analyses, extracted entities and relationships | Retain dependencies, generation method, validation and review state; revalidate before reuse |

These are **semantic roles**, not classification markings, security compartments, or four mandatory physical databases. Distinguish the requested evidence purpose, the semantic role, and the narrower candidate wire projection in 05.02. The latter does not redefine source authority. A source can have multiple roles in different tasks. A draft procedure may be supporting evidence about a proposal, but cannot govern a task merely because its metadata says "governing."

A **logical collection** is a named, permission-scoped selection of source placements, optionally filtered by purpose, document type, project, topic, or temporal scope. Membership may be explicitly managed or derived by a versioned query policy. Collection membership is not an access grant. A collection must be resolved under current caller permissions; collection names, counts and metadata may themselves be sensitive.

For a prototype, a shared metadata registry and shared lexical/vector engines may be evaluated with server-enforced scope filtering. Separate storage, indexes or deployment environments may be necessary for stronger isolation. This is an infrastructure decision under DEC-004/005 and candidate ADR-003/004, not an assumption that shared storage is suitable.

**Example:** A procedure and a task spreadsheet may both be available to a team, but a request for applicable rules searches the governing scope first, while the spreadsheet is searched only for factual inputs. A background research collection is not automatically included in either scope.

## 5. Canonical identity and version model

### 5.1 Conceptual records and identifiers

These are proposed **runtime data fields**, not newly assigned master engineering record prefixes. Internal identifiers may be implemented as opaque unique keys. Use descriptive field names; do not infer meaning from numeric values or filenames.

| Record | Grain / key | Core fields |
|---|---|---|
| Workspace | One permission scope; `workspace_id` | Owner, type, policy reference, retention class |
| Document | One logical source family; `document_id` | Canonical title, issuer, external source identifiers, owner |
| Document version | One immutable version of one source; `document_version_id` | Parent document, original artifact reference, content hash, issuer version label, issue date, recorded time |
| Source placement | One authorized association of a version with a library/workspace | Workspace, version, ACL/policy reference, acquisition provenance |
| Authority decision | One governed approval/applicability decision scoped to a placement | Placement reference (resolves exact version), governed scope and optional section locator, authority state, effective interval, recorded interval, reviewer, rationale, supersession relationship |
| Extraction run | One processing attempt; `extraction_run_id` | Version, parser/OCR versions, options, timestamps, coverage and errors |
| Passage | One addressable extraction unit; `passage_id` | Version, extraction run, source locator, normalized text, original text reference, content hash |
| Embedding space | One compatible representation definition; `embedding_space_id` | Model/revision, dimension, encoding and preprocessing, normalization, similarity metric, configuration hash |
| Index generation | One build of an index family | Index generation ID, lexical/vector type, source snapshot, passage/extraction versions, embedding-space reference if vector, build status |
| Retrieval run | One authorized evidence request | Caller scope, query/purpose, source/date snapshot, policy/ranking versions, candidate/selected references, failure/coverage indicators |
| Evidence item | One selected original-source passage or cell | Version/passage locator, extraction run, supporting text, role, retrieval trace |
| Claim record (where needed) | One substantive asserted proposition | Claim text or typed value, supporting/conflicting evidence, validation/review state |

**Separation of identifiers:** A document family remains stable when a new version arrives. A new extraction run or passage layout does not silently overwrite a cited historical extraction. The same byte hash is not proof that two access scopes or document families are identical. Shared blobs may be physically deduplicated only if the approved security/retention policy permits it; never share authorization by hash.

### 5.2 Source time and system time

Distinguish:

- **Issue/publication date:** When a source was issued, if known.
- **Valid/effective time:** When an authority decision says a version or rule applies to a defined scope.
- **Recorded time:** When the system learned or recorded that decision.
- **Ingestion/index time:** When software processed or indexed material.

A proposed bitemporal authority record supports both valid time and recorded time. Use half-open intervals `[from, to)` with explicit open-ended semantics. Keep unknown dates as unknown, not today. Authority is scope-specific and may differ across sections or organizations.

Example (synthetic only): an amended procedure becomes effective October 1 but is registered October 10. A question about which rule applies October 5 differs from asking what the system knew on October 5. A correction entered October 15 must not rewrite the previously recorded state without retaining history.

**Open design decision:** exact temporal granularity and precedence rules depend on the authoritative owners. If a date or scope cannot be resolved, return unresolved applicability rather than choosing solely by latest upload timestamp.

### 5.3 Independent lifecycle dimensions

Following Document 02 §6.1, do not merge authority with processing or index status.

| Dimension | Candidate states | Decision authority |
|---|---|---|
| Ingestion/extraction | RECEIVED, VALIDATED, EXTRACTING, EXTRACTED, PARTIAL, FAILED, QUARANTINED | Ingestion service, with controlled review for quarantine |
| Lexical index | NOT_INDEXED, INDEXING, INDEXED, PARTIAL, STALE, FAILED | Lexical index jobs |
| Vector index | NOT_INDEXED, INDEXING, INDEXED, PARTIAL, STALE, FAILED | Vector index jobs, per embedding space and generation |
| Reference authority | UNREVIEWED, PENDING_APPROVAL, APPROVED_CURRENT, SUPERSEDED, RETIRED, REJECTED | Designated reference authority |
| Access/retention | Independent policy fields, revocation/disposition events, hold flags | Authorized security/data owner |

A version can be EXTRACTED + INDEXED + SUPERSEDED and still be valid evidence for a historical request. Conversely, APPROVED_CURRENT + PARTIAL extraction is authoritative but insufficiently processed; surface the gap instead of claiming complete coverage.

**State transitions:** Receive → validate → extract → index; APPROVED_CURRENT describes an approved authority decision for its applicable scope/time, not a globally governing version; failure and partial states require an explicit recovery/retry policy. Reference approval is a separate authenticated decision. Supersession and retirement change applicability, not physical extraction success. Effective-date decisions, rather than a status label alone, determine authority for historical requests.

### 5.4 Logical relational data model

This is a **proposed technology-neutral relationship model**, not a selected relational database schema. A relational implementation is a useful baseline for transactional identity, permission and authority metadata; the passage content and indexes can live in other approved stores.

```mermaid
erDiagram
    WORKSPACE ||--o{ SOURCE_PLACEMENT : contains
    DOCUMENT ||--o{ DOCUMENT_VERSION : has
    DOCUMENT_VERSION ||--o{ SOURCE_PLACEMENT : placed_as
    SOURCE_PLACEMENT ||--o{ AUTHORITY_DECISION : scoped_by
    DOCUMENT_VERSION ||--o{ EXTRACTION_RUN : processed_by
    EXTRACTION_RUN ||--o{ PASSAGE : produces
    EXTRACTION_RUN ||--o{ RETRIEVAL_CHUNK : prepares
    RETRIEVAL_CHUNK ||--|{ CHUNK_SPAN : maps_to
    PASSAGE ||--o{ CHUNK_SPAN : referenced_by
    EMBEDDING_SPACE o|--o{ INDEX_GENERATION : configures
    INDEX_GENERATION ||--o{ INDEX_ENTRY : contains
    SOURCE_PLACEMENT ||--o{ INDEX_ENTRY : constrains
    RETRIEVAL_CHUNK ||--o{ INDEX_ENTRY : indexed_as
    RETRIEVAL_RUN ||--o{ EVIDENCE_ITEM : returns
    SOURCE_PLACEMENT ||--o{ EVIDENCE_ITEM : authorizes_scope
    PASSAGE ||--o{ EVIDENCE_ITEM : locates
    CLAIM ||--o{ CLAIM_EVIDENCE : linked_by
    EVIDENCE_ITEM ||--o{ CLAIM_EVIDENCE : supports_or_conflicts
```

**How to read the diagram:** one document has zero or more versions; one version may have multiple source placements and extraction runs. A placement is an association between one workspace and one version, not a copy of the file's authority. A chunk maps to one or more passage spans through a linking record. A claim can use several evidence items, and one evidence item can support or contradict several claims. An index generation is lexical or vector; only a vector generation requires an embedding space. These are logical cardinalities, not proof of a database implementation.

| Record | Primary key (unique record identity) | Foreign keys (references to related records) / important integrity rule |
|---|---|---|
| Workspace | workspace_id | Owner/policy reference; independent authorization scope |
| Document | document_id | Issuer and canonical source identity; title alone is not unique |
| Document version | document_version_id | document_id; immutable original artifact and hash, issuer revision label |
| Source placement | placement_id | workspace_id, document_version_id; independent access and provenance |
| Authority decision | authority_decision_id | placement_id; explicit governed scope and optional section locator; valid and recorded intervals, decision actor, supersession reference |
| Extraction run | extraction_run_id | document_version_id; processing manifest, per-page outcomes, parser/version |
| Passage | passage_id | extraction_run_id; source locator and original text mapping; never reuse an ID for a changed span |
| Retrieval chunk | chunk_id | extraction_run_id; chunking configuration/version and normalized search text |
| Chunk span | chunk_span_id | chunk_id, passage_id; source offsets/order, same source version and extraction run |
| Embedding space | embedding_space_id | Model/revision, encoding configuration, dimension and metric; immutable descriptor |
| Index generation | index_generation_id | Optional embedding_space_id (required for vector); source snapshot, configuration, coverage manifest |
| Index entry | index_entry_id | index_generation_id, placement_id, chunk_id; uniqueness on this combination, compatible version and extraction run |
| Retrieval run | retrieval_run_id | Verified caller context, purpose, policy and generation snapshots; authorized audit visibility |
| Evidence item | evidence_item_id | retrieval_run_id, placement_id, passage_id, optional authority_decision_id; all references must agree on document version and scope |
| Claim | claim_id | Task/draft revision reference; text or typed value and validation state |
| Claim evidence link | claim_evidence_id | claim_id, evidence_item_id; relation type (supports, contradicts, qualifies), verification state |

**Key rules:** all foreign references must resolve within the intended security boundary; association with a version never authorizes every placement of that version. A physical search implementation may store shared vector payloads separately to avoid duplication, but the logical entry-to-placement relationship and access checks must remain enforceable. Validate that linked extraction, chunk, placement, and passage refer to the same version. Use explicit join records for many-to-many relationships. No ordinary update should overwrite immutable historical bytes, passage identity, or recorded authority history; authorized disposal and legal retention rules still apply.

**Minimum relational integrity and authorization checks (candidate):**

| Relationship | Required invariant |
|---|---|
| Placement → workspace/version | Exact independent placement and current caller/action permission. A hash or version match grants no access to other placements. |
| Decision → placement | Governing scope, topic/section, valid/recorded intervals and authorized decision actor resolve consistently; supersession is scoped, not inferred from content similarity. |
| Extraction → version; passage/chunk/span → extraction | Immutable identity and pinned original bytes, extraction configuration and exact original mapping; reject mismatched versions, out-of-bounds or unmappable spans. |
| Index entry → generation/placement/chunk | Compatible extraction and embedding-space lineage; expected key set and current authorized placement; no orphan or duplicate key masquerading as additional evidence. |
| Evidence → placement/passage/decision/snapshot | Same version and eligible scope, exact original span, decision applies where governing; revalidate current policy and authority rather than relying on snapshot metadata. |
| Claim → evidence links | Preserve qualified/supporting/conflicting relationships and exact output revision; current access and validity on reuse. |

The owning records remain those above. Use database constraints where expressive and trusted cross-record validation otherwise. Deduplication and error/status projections must not disclose hidden duplicate placements or restricted source existence. Actual physical schema remains unselected.

**Runtime IDs versus engineering IDs:** These fields identify records created by the running system. They are not new prefixes in the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md). Example row labels in §14.2 are local synthetic labels, not globally allocated engineering IDs.

### 5.5 Authority-resolution contract

The resolver receives a verified caller, requested source purpose, applicable organizational/task scope, valid-time date, and optionally recorded-time cutoff. The current proposed 05.02 resolve_authority_input, retrieve_evidence_input and Authority projection require a valid date. If an essential applicable date is absent or invalid and no explicit reviewed default applies, trusted pre-admission requests clarification or blocks the affected work; do not invent today's date, use a sentinel, send null or issue a malformed invocation. An admitted valid date may still yield unresolved applicability. Record the selected date basis and committed recorded-time snapshot; omitted cutoff means current committed registry snapshot, not arbitrary wall-clock substitution. If a genuine unknown-date invocation is needed, review a compatible contract revision in Phase 3; none is adopted here. Its result is not simply the latest version. The following proposed procedure implements FR-01, FR-06 and FR-27:

1. Resolve **current** authorization to discover/read relevant source placements. Historical requests may select historical records, but never restore historical user privileges.
2. Resolve the target scope, required rule/topic or section, and explicit date/time basis. If essential scope/date is unknown and no approved default applies, return unresolved applicability.
3. Select approved authority decisions whose valid interval covers the task date and whose recorded interval covers the requested knowledge cutoff (normally the current committed registry snapshot).
4. Apply the approved precedence and supersession policy, including scope-specific and section-specific overrides only where authorized. Do not infer precedence from document type, issue date, issuer name, upload order or similarity.
5. Produce one of the resolution outcomes below, with the policy version and eligible decision IDs. Return non-governing materials only in their separate authorized evidence roles.
6. Check extraction and locator coverage for each applicable rule. Authority is independent of whether the evidence is available to the retriever.
7. Before use in generation, verification or export, recheck authorization and applicable freshness policy. If authority changes mid-task, preserve the prior decision snapshot for permitted audit and re-resolve or pause the draft according to policy.

| Resolution outcome | Meaning / action |
|---|---|
| RESOLVED | Applicable governing decision or compatible set established by approved policy; retrieve its clauses and exceptions |
| NO_APPLICABLE_AUTHORITY | No eligible governing decision found for the requested scope/date; do not invent one |
| AMBIGUOUS_AUTHORITY | Scope, date, precedence or decision history is insufficient; request clarification or steward review |
| CONFLICTING_AUTHORITY | Two or more applicable governing rules disagree without an approved precedence resolution; preserve the eligible conflict and escalate |
| AUTHORITY_EVIDENCE_INCOMPLETE | Applicable authority resolved, but relevant content or locator is missing/unreadable; block conclusions that depend on it |

These are **candidate machine-readable outcome names**; detailed policy and schema require review. An access denial must not disclose whether a restricted governing record exists. The resolver must not confuse lack of permission with absence of an actual source; user-visible outcomes must be safe for the caller.

**Temporal fixture:** A procedure v1 is effective January 1, 2025. Its successor v2 is effective October 1, 2026, with the change recorded October 10, 2026. Assume v1 was considered applicable indefinitely before that record arrived. A task effective October 5, viewed with knowledge as of October 11, resolves v2. The same task viewed as known on October 5 resolves v1. Current access policy applies to both. A future-effective approved version or an unapproved draft cannot automatically displace v2. These dates are synthetic, not project deadlines.

The actual authority hierarchy and time granularity remain open under DEC-002; no organization-specific precedence is prescribed.

## 6. Ingestion and extraction

### 6.1 Proposed pipeline

1. Verify user/source permissions, allowable type, size, malware policy and handling scope; quarantine unsafe inputs.
2. Preserve the exact accepted original bytes, compute a collision-resistant content hash, and record source and acquisition provenance.
3. Assign logical/version candidate identity; do not treat a matching filename or title as identity.
4. Parse each page/section; use native embedded text where reliable and OCR only when necessary and permitted.
5. Extract tables, form fields, headings, lists, page numbers, footnotes and images/figure references where supported.
6. Normalize text for retrieval while retaining originals and source-coordinate mappings. Never replace original extracted numeric values silently.
7. Generate versioned passages and per-page processing outcomes; flag unsupported, missing, or low-quality parts.
8. Build authorized lexical and vector entries; reconcile expected IDs against both indexes.
9. Publish an eligible index generation only after consistency and policy checks; keep failed or partially processed documents visible as such.
10. Route uncertain source/version relationships and authority decisions to the appropriate reviewer.

### 6.2 Extraction decision table

| Source type | Candidate approach | Expected evidence |
|---|---|---|
| Native Portable Document Format (PDF) | Parse text/layout; verify ordering and page mapping | Original page and section locators |
| Scanned PDF/images | OCR with page/image references and confidence/quality assessment | Page image and uncertain spans |
| Mixed text/image PDF | Per-page method selection; avoid duplicate text from overlapping methods | Method and outcome per page |
| Word-processing documents | Parse structure, headings, tables and lists; preserve original file | Section/paragraph locators; pages only if reliably rendered |
| Spreadsheets (if enabled) | Preserve cell range, sheet name, values/formulas and their distinction | Exact sheet/cell references and calculation provenance |
| Tabular data (if enabled) | Typed parsing with validation of schema, dates, units and missingness | Record/field identifiers |
| Unsupported or malformed files | Explicit reject, quarantine or partial status according to policy | Error and missing coverage; no invented text |

File-format support is a proposed roadmap, not a commitment to every format in the first prototype. Corpus inventory and extraction tooling remain open under DEC-003.

### 6.3 Quality gates

Track page-level extraction method and status, expected versus extracted pages, text coverage, table structure/cell accuracy, OCR character/word error on labeled fixtures, reading order, locator accuracy, and unsupported file/section flags. Never equate parser success with complete extraction. Do not expose raw malicious content to an agent as instructions.

A source with critical unreadable sections may still be indexed in partial mode for an approved use case, but cannot satisfy a governing evidence requirement whose relevant text is missing. Do not generate synthetic text to fill gaps.

## 7. Duplicate detection and reference reconciliation

| Relation | Evidence | Action |
|---|---|---|
| Exact byte duplicate | Matching strong content hash; confirm byte identity if necessary | Reuse storage only if allowed; preserve placement, ownership and provenance |
| Equivalent extracted content | Normalized text comparison, excluding known formatting differences | Candidate relationship; retain original variants |
| Probable new version | Source/issuer ID, document title, issue/revision metadata, text/section comparison | Present candidate lineage for authorized review |
| Near-duplicate or related reference | Lexical/semantic similarity and contextual attributes | Show relatedness; do not infer supersession |
| Conflicting authoritative rules | Independently approved applicable rules disagree | Surface conflict and request authorized resolution |

For section comparison, first align stable headings/section identifiers and normalized text. Then detect added, removed, moved and modified material; optionally use semantic matching to identify renumbered sections. Show actual source excerpts/locators and distinguish detected change from model interpretation of its impact.

**Candidate workflow:** `WF-DOC-001` (Workflow / Document / 001) in Document 01. An agent may propose which candidates to inspect and summarize changes. Hashing, structured diff, policy checks and actual authority changes remain deterministic or human-controlled.

A semantic match cannot promote a document, merge independent identities or delete content. Approval of a new version should produce an auditable source-lifecycle event and refresh affected retrieval metadata. Proactive impact analysis is a later policy-enabled workflow, not automatic publication of revised reports.

## 8. Passage representation and chunking

### 8.1 What is a passage?

A passage is a source-addressable unit of evidence. A retrieval chunk is text prepared for search/embedding. These may correspond one-to-one or be related by explicit mapping. Keep a stable reference from each retrieved chunk to its actual source span(s). Do not use only a chunk ordinal as a human citation.

Minimum proposed locator fields: document version, extraction run, page index where applicable (define zero-based versus one-based internally), displayed page label if present, section/paragraph, source character span or table cell range, and original artifact reference. If an original format has no stable page, use its reliable native locator rather than fabricating pagination.

### 8.2 Candidate chunking methods

| Method | Useful for | Limitation |
|---|---|---|
| Fixed token windows with overlap | Simple baseline and uniform processing | May cut a governing clause or table row |
| Structure-aware section/paragraph chunks | Policy, manuals, standard operating procedures | Requires reliable layout and hierarchy |
| Parent-child retrieval | Find a small passage, then retrieve authorized surrounding section | More context may exceed budget or include unrelated text |
| Table-aware units | Structured cells, rows and headers | Requires header/row/units mapping; flattening may distort meaning |
| Targeted full-document context | Specific authorized, reasonably sized documents or comprehensive extraction tasks | Long context is not guaranteed complete attention or correct extraction |

Start with a fixed-window baseline and a structure-aware variant; compare using labeled fixtures rather than assert an optimal size. Chunk length, overlap, parent retrieval, token budget and model tokenization are configuration values, versioned and tuned by task. Preserve section numbering, tables, units, negations and necessary headings. Do not cross document/version or permission boundaries while assembling a chunk.

### 8.3 Example (synthetic)

A procedure contains Section 4.2, stating a submission is required within five business days. A chunk can include the heading and clause, while its citation points to the actual Section 4.2 and original page. A table in Section 4.3 may define exceptions. Retrieving the first chunk alone is not enough to conclude every submission has the same deadline. A query planner should seek the related exception evidence when necessary.

## 9. Lexical retrieval, embeddings and vector databases

### 9.1 Lexical retrieval

An inverted index associates terms with the passages containing them. Lexical search is particularly important for exact identifiers, terminology, document numbers, acronyms, and numerical strings. Preserve exact-match fields alongside normalized search fields; aggressive tokenization or stemming must not destroy meaningful identifiers.

**Candidate ranking baseline:** Okapi BM25 (Best Matching 25), a term-based relevance score balancing term frequency, rarity and passage length. Compare its tokenization, exact-field handling and scoring on the actual permitted corpus. It is a relevance method, not an authority resolver.

A simplified common formulation is:

`BM25(q,p) = sum over query terms t of IDF(t) × [f(t,p)(k1+1)] / [f(t,p)+k1(1-b+b·len(p)/avglen)]`

where q is a query, p a passage, f is term frequency, IDF is inverse document frequency, len(p) is indexed passage length, avglen is average indexed length, k1 controls frequency saturation, and b controls length normalization. Actual search engines may implement variants. No k1 or b value is selected here.

### 9.2 Embeddings and similarity

An embedding model maps text into a numerical vector. For example, an embedding space of dimension d contains vectors x and y in real d-dimensional space. Similarity is model-dependent and not an exact match of facts.

A common metric is cosine similarity:

`cos(x,y) = dot(x,y) / (norm(x) × norm(y))`

for nonzero vectors. Identically dimensioned vectors are **not necessarily compatible** if they were produced by different model versions or preprocessing. Use the selected model's supported encoding, normalization and distance convention; do not assume raw scores from different models can be compared.

| Concept | Meaning |
|---|---|
| Embedding model | Produces vectors from permitted queries/passages |
| Embedding space | Compatible model, revision, dimensions, encoding, normalization and metric |
| Vector database/index | Stores or indexes vectors and associated identifiers/metadata |
| Similarity search | Finds nearest/most similar vectors in a compatible space |
| Evidence lookup | Fetches original passage text/locators after authorization; vector itself is not a citation |

### 9.3 Candidate vector indexing approaches

- Exact nearest-neighbor search: compute distances across eligible vectors; useful as a correctness baseline for small corpora.
- Approximate nearest-neighbor (ANN) search: trade compute and memory for measured recall/latency; validate performance under real access filters, updates and deletion.
- One shared index with verified eligibility filtering, or separate indexes for approved isolation boundaries. Evaluate based on actual security and data governance requirements, not convenience.

Candidate implementations from Document 02 remain unselected. A single database with both lexical and vector indexing can satisfy the logical capabilities if it passes the relevant tests.

### 9.4 Embedding-space migration and consistency

1. Register the new embedding-space descriptor; reject incompatible or unknown spaces.
2. Pin a source/extraction snapshot and build a separate generation.
3. Compare expected passage IDs, counts, checksums where relevant, and retrieval quality.
4. Evaluate against lexical/vector/hybrid baselines and authorized negative fixtures.
5. Switch a controlled retrieval configuration to the new generation; record its identity and keep rollback where policy allows.
6. Retire old indexes according to retention, backup and security policy.

**Do not repair incompatible vector data by merely relabeling metadata.** Re-embed from verified passages or explicitly fail closed. An embedding model upgrade is a material change requiring evaluation; a language model upgrade alone need not change embeddings if the retrieval space remains identical.

### 9.5 Synchronized index publication and lifecycle

Treat the source registry, original artifacts and versioned extraction store as authoritative for evidence identity. Lexical and vector indexes are **derived**, may lag, and must not be allowed to override authorization or authority.

| Event | Required proposed behavior |
|---|---|
| Accepted new version | Preserve prior bytes/records; assign new version; extract/index separately; approval is independent |
| Reference approval, supersession or correction | Commit scoped authority decision and history; invalidate affected applicability views; refresh search metadata without unnecessary re-embedding |
| Extraction/chunking change | Create new extraction/chunk revision and generation; preserve old citation mapping if retention permits |
| Embedding change | Register a new space and re-embed in a separate vector generation; do not relabel old vectors |
| Access revocation | Immediately enforce current policy at retrieval/use/export boundaries; invalidate scoped caches; reconcile physical indexes asynchronously where approved |
| Authorized removal or retention expiry | Apply hold/retention checks; suppress access as required; reconcile original/derived copies, backups and dependency records under policy |
| Partial job failure | Keep failure/coverage visible; retry idempotently; do not advertise a complete generation |
| Dependency change affecting a draft | Mark affected evidence dependencies stale or invalid; revalidate before further use or release |

**Publication protocol (proposed):**

- Persist a versioned source/extraction manifest with the exact expected eligible chunk/placement keys and policy metadata version. Enqueue work using durable job records; record completion independently for each index.
- Build lexical and vector generations against declared manifests. Validate identity sets and mappings, missing/duplicate/orphan records, embedding-space compatibility, processing gaps and authorized search filters.
- Publish one **retrieval snapshot manifest** referencing the selected lexical generation, vector generation(s), extraction snapshot and compatible configuration. An atomic registry pointer update selects the manifest; independent search engines need not share a distributed transaction.
- A hybrid retrieval run pins the compatible published manifest for reproducibility of input lineage, not identical ranking or model output guarantees. It checks current authorization and applicable authority independently of that manifest; stale index metadata is not a permission grant. On policy changes, remove now-ineligible candidates and fail closed if safe filtering cannot be established.
- If an engine fails or coverage differs, return explicit per-strategy coverage/failure. A policy-permitted fallback may use a known eligible generation, but must disclose its limitations and cannot satisfy a completeness requirement it has not met.
- Retain authorized prior manifests for audit/rollback. Rollback cannot restore revoked access, retired authority, or data removed under policy. Reconcile counts and identity sets periodically and after changes.

Current authorization at protected use/return boundaries is separate from freshness targets, indexing concurrency, physical removal deadlines and retention under DEC-004, DEC-009 and DEC-011. A current-policy uncertainty fails closed. Fence or revalidate acceptance against current authority/access, exact attempt, source and task/graph revisions; suppress stale or revoked results, pause/revalidate dependents and reconcile in-flight effects under 04.04/05.05/05.06. Data already sent to an approved endpoint cannot be retroactively withdrawn; prevent further unauthorized use and apply approved handling/incident policy. Restore only after reconciling current policy, authority, tombstones/holds, locator and generation integrity; see 02 §12. Rebuild requires compatible source/extraction and embedding artifacts/provider; otherwise mark unavailable, do not relabel or claim identical vectors. The intended guarantee is not that two distributed engines update simultaneously, but that each result declares a coherent evidence snapshot and current policy is always enforced.

## 10. Hybrid retrieval and evidence assembly

### 10.1 Request and scope contract

Proposed inputs to the retrieval service (not a final API or MCP wire schema): query, task purpose, requested effective date, optional recorded-time cutoff, authorized workspace/source scope derived from verified identity, selected reference/report rules when applicable, limits, requested evidence roles, and retrieval configuration version.

The service resolves eligibility through verified backend policy. Apply the date precondition in §5.5 before any tool invocation. Separate authorized selection references from permission; a selected placement does not establish eligibility. It must not trust a caller-provided workspace ID, permission flag or agent assertion as proof of access.

### 10.2 Retrieval strategy selection

| Request pattern | Candidate approach |
|---|---|
| Exact document number, term or quoted clause | Lexical/field lookup, then source location verification |
| Paraphrase or thematic question | Vector search with lexical complement |
| Mixed exact/semantic question | Hybrid search and optional reranking |
| Specific approved document with comprehensive request | Targeted full-document/section analysis, with coverage checks |
| Comparison across versions | Explicit version selection and structured diff plus permitted semantic analysis |
| Quantitative table/record question | Typed structured query where available; source-linked computation |
| Multi-part or incomplete question | Split into bounded subqueries; preserve shared authority/access policy |

The initial implementation can use explicit request classification or a simple rules-based router. Introduce adaptive agents only when evaluation supports their value. The agent may request a strategy; deterministic services own eligibility and evidence resolution.

### 10.3 Hybrid pipeline

1. Validate access and purpose; resolve applicable authority scope **before governing retrieval**.
2. Retrieve top candidate passages via lexical and vector strategies independently, with authorized filters.
3. Map both lists to a canonical eligible evidence key that preserves placement, version, extraction, exact passage/span and relevant governing decision context. Do not merge on hash, passage text or chunk ID alone. If several chunks map to one eligible evidence item, collapse within each strategy using a reviewed deterministic rank policy before fusion; retain provenance.
4. Fuse candidate ranks, optionally rerank eligible candidates for task relevance, and retain strategy metadata.
5. Deduplicate overlapping spans only within compatible authorized evidence identity; retain distinct placements/authority contexts, versions, exceptions and conflicts. Rank over eligible candidates; do not expose restricted candidates, their counts, gaps, rank offsets or hidden duplicate matches. Test filtered approximate search against eligible exact-search baselines and assess timing/count/error side channels; if isolation or safe filtering cannot be established, fail closed or select an approved isolated strategy. Do not claim zero leakage from post-filtering alone.
6. Expand nearby authorized evidence if necessary; budget context across subquestions and source roles.
7. Recheck eligibility and source version before returning text; retain exact locators.
8. Report incomplete/failed strategies and evidence gaps, including when a result is based on only one available retriever.

### 10.4 Fusion baseline: reciprocal rank fusion

Reciprocal Rank Fusion (RRF) is a candidate way to combine independently ranked lists without assuming their raw scores share units. It scores candidate passage p by:

`RRF(p) = sum over result lists j containing p of 1 / (c + rank_j(p))`

Here rank starts at 1 and c is a positive smoothing constant. A passage absent from a list contributes zero from that list. The constant is a tunable configuration value; no production value is selected.

**Illustrative computation only (c = 60):**

| Passage | Lexical rank | Vector rank | RRF score |
|---|---:|---:|---:|
| A | 1 | 3 | 0.032266 |
| B | 2 | 1 | 0.032522 |
| C | 3 | Absent | 0.015873 |

B ranks first in this synthetic example. This does **not** show better retrieval quality in our corpus. Compare RRF against single-retriever baselines and other candidate fusion/reranking methods. RRF is not a probability or evidence confidence score.

**Authority invariant:** If passage A is from an inapplicable version, it must not be considered a governing candidate regardless of its lexical/vector scores. Historical or comparison purposes can retrieve it under a separately labeled scope.

### 10.5 Context budgeting

A model's context window includes instructions, task information, evidence and output allowance; not all tokens should be assigned to retrieved chunks. Reserve budget for system constraints, required response structure and generation. Track evidence coverage rather than merely maximizing token count.

Prioritize exact governing clauses, necessary definitions, exceptions, directly relevant facts, and conflicting evidence. Avoid duplicate passages. If the required set does not fit, use scoped hierarchical retrieval, deterministic extraction or a bounded multi-pass workflow; report omissions. No context length or model selection is assumed.

### 10.6 Retrieval Controller — bounded adaptive retrieval

The **Retrieval Controller** is a proposed logical service/function, not a separately allocated component or agent. It coordinates authorized retrieval strategies within one evidence request. Document 03 owns its knowledge-side request/result behavior; [04.04](04_AGENTIC_ARCHITECTURE/04.04_ORCHESTRATION.md) owns higher-level planning, delegation, persistent workflow transitions and escalation. [05.02](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md) owns normalized tool contracts and [06.05](06_APPLICATION_WORKFLOWS/06.05_RESEARCH_AND_ANALYSIS.md) owns outer business procedure. The controller cannot create new tasks, widen scope, change required outcomes or admit a new binding by itself.

```mermaid
flowchart TD
    Q[Authorized request and evidence needs] --> P[Resolve purpose, dates, scope and budgets]
    P --> A[Select allowed retrieval actions]
    A --> R[Execute lexical, vector, metadata or targeted retrieval]
    R --> V[Validate eligibility, provenance and evidence coverage]
    V --> C{All mandatory needs supported?}
    C -->|Yes| S[Return scoped evidence package]
    C -->|No| B{Permitted useful next action within budget?}
    B -->|Yes| A
    B -->|No| G[Return partial evidence, gaps and stop reason]
```

#### Proposed request/result contract

| Input | Required interpretation |
|---|---|
| Task query and purpose | Explicit question, governing/working/historical roles and applicable dates |
| Evidence needs | Known questions, mandatory fields, required evidence roles/quality, and optional needs; unknown requirements are not assumed absent |
| Scope | Effective authorization derived from authenticated caller, allowed collections and action policy; never trust model-generated permissions |
| Retrieval policy | Enabled strategies, allowed scope transitions, freshness requirements, configuration versions |
| Budgets | Server-verified parent reservation plus scoped attempt/time/candidate/tool/token and no-progress limits; charge every attempt, retry and nested call against parent, including failures; release unused reservation through trusted engine. Specific values TBD |

The result includes the retrieval run identity, snapshot references, selected evidence, per-need sufficiency states, conflict/coverage warnings, action trace, and a structured stop reason. It returns **evidence**, not final report approval.

#### Strategy rules and adaptive actions

| Observed condition | Candidate next action |
|---|---|
| Known document number, version or field | Exact metadata lookup or structured field match before semantic ranking |
| Broad paraphrase or multiple concepts | Lexical/vector search, bounded query decomposition and rank fusion |
| Rule found but exception/definition missing | Retrieve parent section or explicitly linked adjacent sections; search exception terms within eligible governing scope |
| Known authorized document but scattered required details | Targeted section enumeration or full-document processing if permitted and within budget |
| Table value with ambiguous units or header | Retrieve original table/headers; use deterministic structured extraction where available |
| Conflicting claims | Seek independent eligible evidence and governing precedence; return conflict if unresolved |
| No progress or retrieval failure | Use policy-approved alternative strategy or return a typed gap; do not silently broaden access |

Start with a deterministic controller using request classification, permitted strategy rules, an evidence-need checklist and finite retry policy. An optional LLM planner can **propose** query rewrites or follow-up searches; only the controller validates whether the action is permitted and useful. Every action consumes its budget, including unsuccessful attempts. Record attempted strategies and normalized query/scope combinations to avoid repeating the same failed search.

```text
validate_admitted_request_date_scope_and_parent_reservation()
pin_compatible_retrieval_snapshot()
initialize_exact_submitted_need_set_and_budget()
while allowed_attempts_and_time_remain:
    select_next_permitted_action()
    charge_attempt_within_parent_reservation()
    execute_and_validate_candidates()
    update_need_states_with_current_eligible_evidence()
    validate_unique_need_identity_applicability_counts_and_references()
    if known_nonempty_applicable_mandatory_set_supported_and_no_blocking_gap:
        recheck_current_access_authority_lineage_and_dependencies()
        return SUFFICIENT_EVIDENCE  # for the exact admitted need set
    if no_useful_permitted_action_or_no_progress:
        break
return_typed_partial_or_blocked_evidence_with_gaps_and_stop_reason()
```

This pseudocode is illustrative, not executable. The 05.02 proposed normalized COMPLETE requires KNOWN nonempty mandatory set, ratio 1, positive supported count, nonempty evidence/need states, SUFFICIENT_EVIDENCE and no gaps. Verify actual counts, exact admitted need IDs, support, applicability and references independently. UNKNOWN or EMPTY does not produce COMPLETE; use the compatible partial/blocked outcome with explicit gaps. A known nonempty local subset can be complete only for that submitted set; 06 owns full business inventory and qualified/empty-set objective semantics. Never equate tool success with accepted workflow completion. Possible stop reasons include sufficient evidence, missing input, unresolved authority, conflict, no new evidence, budget exhausted, dependency failure, or access change. A workflow can request user/curator input using these results; the retrieval controller cannot grant permissions, waive a required field or authorize publication. No fixed top-k or attempt count is selected.

### 10.7 Evidence Sufficiency Assessment

Relevance ranking answers "which candidates are promising?" **Sufficiency** asks "are the known task requirements supported by eligible, usable evidence?" It is a structured assessment of observed evidence, not proof of complete knowledge or truth.

Create one evidence-need record for each known question/mandatory report field or governing rule. For report generation, derive mandatory needs from the applicable reviewed report specification, not the model's guess. For exploratory questions, a planner may propose a decomposition, labeled as provisional. Needs must carry purpose, mandatory/optional flag, expected source role, type or quality constraint, supporting/conflicting evidence references, and unresolved reason.

| Need state | Meaning |
|---|---|
| SUPPORTED | Eligible evidence meets the defined need and validation rule |
| PARTIAL | Some required subparts are present but coverage is incomplete |
| MISSING | No sufficient eligible evidence was located within the permitted search |
| CONFLICTING | Eligible evidence disagrees and applicable resolution is unavailable |
| UNCERTAIN | Evidence is ambiguous, low-quality or not yet validated |
| NOT_APPLICABLE | A documented rule or authorized decision establishes the need does not apply |

Access denial is an internal policy outcome, not permission to disclose the existence of restricted evidence. User-facing gaps should not reveal restricted source identities.

**Illustrative mandatory completion rule:** all applicable mandatory needs must be SUPPORTED, with no blocking authority conflict, invalid citations or extraction gaps. NOT_APPLICABLE counts only with a valid independently verified rationale bound to the exact need and rule/decision; exclude it from the applicable denominator, not count it as supported. Validate unique need identities, known complete applicable inventory, matching support references and count equality before a formal ratio; unresolved applicability means unknown inventory. A permitted exception is not evidence support. Optional needs may remain open with disclosure. A mandatory requirement cannot be dropped by an agent to improve its coverage score; a waiver, where permitted, is a separately recorded human decision owned by Document 06.

A coverage ratio can summarize progress: supported applicable mandatory needs divided by total applicable mandatory needs. The denominator is the validated known requirements set, not the number of retrieved chunks. If that set is unknown or empty, report formal coverage as not established (ratio null) rather than 100%. Even 100% of the defined needs does not establish exhaustive research or factual truth. Confidence/similarity scores cannot substitute for supporting evidence or deterministic rules.

**Context allocation:** allocate space by need, not just global rank. Reserve space for governing clauses, exact values, mandatory exceptions and contradictory evidence. Keep source/need mappings when summarizing; if evidence cannot fit, use bounded passes or return a gap. A partial evidence set may support a qualified answer or a draft marked incomplete, but does not establish compliant reporting.

## 11. Evidence, citations and grounded generation

### 11.1 Evidence response contract

Each evidence item returned to an agent or application should carry:

- Stable document/version and passage/extraction identities.
- Original-source locator (page/section/table/record as applicable).
- Relevant excerpt and its source role (governing, working evidence, historical, or unresolved).
- Applicable date and authority decision reference where relevant.
- Extraction/index warnings, retrieval run/configuration references and conflict indicators.
- Verified access scope; do not expose credentials or hidden policy data.

The candidate Need/Evidence source_role enum in 05.02 is GOVERNING, WORKING, HISTORICAL or UNRESOLVED. Apply this projection only under the reviewed task purpose and current eligibility:

| Knowledge role / purpose | Candidate projection |
|---|---|
| Applicable approved governing rule | GOVERNING only after scoped authority resolution |
| Authorized task-specific factual evidence | WORKING when permitted for the declared need |
| Authorized historical inquiry/comparison | HISTORICAL, not current governing by default |
| Supporting or derived material | WORKING or HISTORICAL only if explicitly compatible with that need/purpose and validated lineage; never infer governing status from role or summary |
| Unresolved authority or uncertain permitted role | UNRESOLVED with explicit limitations; cannot satisfy a governing need |

When no compatible authorized projection exists, return a safe gap rather than coercing a role or inventing an enum. Any expanded wire vocabulary requires separate review in 05. Preserve richer semantic role and source lineage in owning records; no schema changed here.

A citation shown to the user should resolve to the same authorized original and locator, not merely an LLM-generated title or chunk number. Reauthorize on open/download. An evidence identifier is a runtime record key, distinct from the engineering `EVD` prefix (verification evidence register).

### 11.2 Answer/report assembly

Separate **source evidence** from **interpretation**, **calculated values**, **assumptions**, and **missing information**. For substantive source-derived claims, attach the supporting evidence or state that sufficient evidence was not located. Verify that cited text actually supports the claim, not just that the document exists.

When evidence conflicts, distinguish factual disagreement from source-authority conflict. Preserve both eligible claims and provenance; resolve precedence through approved policy or authorized human review, not by choosing the more confident wording.

For numerical answers, use exact extracted values and deterministic calculations where available; record units, rounding rules, formula and source cells. Models may suggest computations but should not invent required values. Report validation, release and waiver policy belong in [Document 06](06_APPLICATION_WORKFLOWS/README.md).

### 11.2.1 Proposed claim-level evidence contract

Every substantive assertion should be linked to the evidence and the specific validation it received. The contract below is conceptual; final transport schemas belong in Document 05 and report field bindings in Document 06.

| Claim field | Meaning |
|---|---|
| claim_id, task_or_draft_revision | Stable assertion identity within an output revision |
| statement, claim_type | Source assertion, interpretation, calculation, assumption or unresolved question |
| need_id | Evidence requirement this claim addresses, where applicable |
| typed_value, unit, formula | Where relevant, exact value, measurement unit and deterministic calculation provenance |
| evidence_links | One or more eligible evidence item IDs, relation (supports, contradicts, qualifies), exact span/cell locator |
| validation_state | Unverified, supported, partially supported, conflicting, unsupported, or invalidated |
| reviewer_or_validator, validation_policy | Method and identity/version of verification; distinguish deterministic checks, model-assisted assessments and human decisions |
| dependency_snapshot | Original source/extraction/authority and access context used; recheck before reuse |

For quotations and numeric claims, verify the original span/cell and transformations. For interpretation, verify that the cited evidence supports the inference, and preserve qualifications. A valid document link alone is not entailment; model-assisted citation checking is fallible and must be evaluated, with appropriate human review for consequential outputs. Never claim that citation existence guarantees truth.

**Claim lifecycle:** draft → validate → review as applicable → invalidate/revalidate on dependency changes. If a supporting source is revoked, hide restricted evidence in outputs and apply policy to dependent drafts. The workflow engine governs transitions and approvals; the knowledge service provides evidence validity and dependency signals.

### 11.3 Failure and abstention

| Failure condition | Expected system behavior |
|---|---|
| No eligible evidence | State insufficient evidence; do not imply information does not exist anywhere |
| Authority ambiguity | Show permitted candidate sources and unresolved applicability; request authorized resolution when required |
| Index/embedding mismatch | Reject affected vector query; permit clearly labeled safe fallback only if policy allows |
| Partial extraction | Expose missing page/section coverage; do not claim complete review |
| Unauthorized source | Deny without exposing sensitive metadata or content |
| Citation cannot resolve | Mark claim unsupported or regenerate using valid evidence; do not fabricate locator |
| Evidence revoked during a workflow | Recheck access before further model use, review or output; pause or regenerate affected draft under policy |

## 12. Memory, freshness, and revocation

A user may request related research across several turns. Persist authorized task decisions, pending questions, retrieval references and approved summaries separately from authoritative knowledge.

- Scope memory to the verified user/workspace/task; define expiration, retention and deletion policy before operational use.
- Re-resolve cited version and current access when memory is reused.
- Record source dependencies on derived summaries/drafts. Revalidate when relevant authority, source, access or index changes.
- Treat deletion/revocation as a policy-governed lifecycle event across originals, indexes, caches, memory and artifacts. Historical records may be retained only where authorized; no claim that removing an index entry erases every copy.
- A past generated answer is not a governing source. Never use a summary as a substitute for required original evidence.

Concurrency and durable run state remain owned by the workflow runtime. The knowledge subsystem owns source/index lineage, evidence invalidation signals and permission checks. The approved freshness and in-flight-task revocation policy remains open.

### 12.1 Interface with collaborative task artifacts and agent memory

[04.05](04_AGENTIC_ARCHITECTURE/04.05_AGENT_COLLABORATION.md) owns agent message and shared task artifact semantics; [04.06](04_AGENTIC_ARCHITECTURE/04.06_MEMORY_AND_CONTEXT.md) owns agent context assembly and candidate memory representations. A shared task workspace is a logical view over authorized task records, not an authoritative knowledge library or additional access grant.

Expose evidence by source/version/passage and authorized placement reference, with authority decision, retrieval snapshot, validation state, need/claim mapping and dependencies. Re-resolve every shared reference against current recipient permissions before exposing content, metadata or derived claims. A reference passed in an agent message cannot bypass Document 03 eligibility checks. Preserve competing claims and their supporting/conflicting evidence separately; message sender confidence or consensus cannot determine authority. Summaries, findings and reviewed prior-run observations retain their source dependencies; do not promote them to governing material automatically.

A nested retrieval or skill invocation accepts a server-verified parent budget reservation and returns usage, stop reason and evidence/need state. Count failed and repeated attempts; enforce limits in the retrieval service as well as outer orchestration. The proposed tool schemas in [05.02](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md) and execution records in [05.05](05_MCP_INTEGRATION/05.05_TOOL_EXECUTION.md) define the current candidate projections; trusted reservation and current acceptance are not model-supplied fields. When source access, authority or extraction validity changes, propagate affected references to trusted task-state services, suppress newly unauthorized content, and revalidate or pause dependent work. Historical audit retention is distinct from reuse eligibility.

Relevant new proposed requirements FR-31, FR-32 and FR-34; planned tests TEST-COM-003, TEST-SKL-001 and TEST-EVAL-002 supplement existing retrieval, citation and revocation cases. See [04.09](04_AGENTIC_ARCHITECTURE/04.09_EVALUATION_AND_TESTING.md) and the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md). This is a targeted interface refinement; original authority and retrieval algorithms, existing test IDs and open technology decisions are preserved.

## 13. Retrieval evaluation: measure each stage separately

### 13.1 Build a synthetic gold dataset

A gold dataset is a versioned set of questions, expected relevant passages, authority/temporal labels, access scopes and expected behavior. Use an independent reviewer for a representative subset; define how disagreements and unjudged passages are handled.

Include cases for exact identifiers, paraphrases, multi-part questions, tables/numerical facts, old and current procedures, future-effective rules, corrections, conflicting guidance, missing answers, partial OCR, workspace isolation and prompt injection. Include at least two distinct scopes and known authorized/denied records in synthetic fixtures. Do not use real protected information in the repository.

### 13.2 Metric definitions

| Metric | Meaning |
|---|---|
| Precision at k | Relevant results among the first k results divided by k (when at least k are returned; document treatment of shorter lists) |
| Recall at k | Relevant gold items retrieved in the first k divided by all known relevant gold items for the query |
| Mean Reciprocal Rank (MRR) | Average reciprocal rank of the first relevant item, using zero for no match |
| Normalized Discounted Cumulative Gain (nDCG) | Ranking quality with graded relevance and rank discount, normalized to the ideal ranking |
| Authority correctness | Correct governing source/version/scope among cases where authority is determinate |
| Citation correctness | Whether the source locator and cited version resolve and support the corresponding claim |
| Evidence coverage | Required questions/claims supported by eligible evidence; distinguish retrieval from generation failure |
| Abstention quality | Correctly withholding unsupported conclusions, and avoiding unnecessary refusal on supported tasks |
| Extraction quality | Page/table/locator coverage and accuracy on labeled samples |
| Operational metrics | Latency distributions, processing time, index freshness, model/tool usage and cost |

**Metric conventions:** k means the ranked-list cutoff, not the RRF smoothing constant c. Define denominator, corpus snapshot, relevance grade rules, and no-answer handling before reporting results. Freeze cutoff and short-list convention (including missing ranks), exclude or separately score no-gold/no-answer queries with explicit counts, document unjudged items and adjudicate representative samples; do not silently treat every unjudged result as irrelevant. Use gold labels per authorized scope, purpose, date/cutoff and source role, with separate denial fixtures. Report authority correctness, locator validity and claim support separately, not as one aggregate citation score. Security negative cases are pass/fail gates; a high average ranking score cannot compensate for unauthorized data leakage.

### 13.3 Comparative experiment

Hold source scope, corpus snapshot, test questions and scoring constant while comparing:

1. Lexical-only baseline.
2. Vector-only baseline.
3. Hybrid ranking/fusion.
4. Hybrid plus reranking or structure-aware chunking.
5. Targeted full-document retrieval for the subset where appropriate.
6. Optional bounded agentic retrieval versus fixed/rules-based routing.

Capture query strategy, candidate lists, evidence selection, index/model/configuration identities and stage latency. Diagnose failures by stage: ingestion → eligibility/authority → retrieval → context assembly → generation/citation → validation. Do not attribute all answer errors to the model.

Targets and acceptance thresholds remain TBD (To Be Determined) under DEC-009; the proposed values in 07 are not approved or measured. Predeclare test scope, metrics and thresholds before formal held-out evaluation; pin evaluator, interpreter/dependencies, corpus, exact configs and commands. See 08 for evidence/assurance and 01 §11.1 for provisional applicability. The comparisons above are proposed experiments, not observed results.

### 13.4 Concrete evaluation protocol

Use distinct development/tuning and held-out evaluation fixtures (group related document versions/questions together to reduce leakage). Version both, keep relevance labels independent of retriever selection, and report results by query category instead of only aggregate averages. Compare methods under the same source, authorization and comparable resource budgets; record differences in latency, token consumption, candidate depth and failure behavior.

**Illustrative retrieval metric calculation:** if a question has four labeled relevant passages and a method returns three of them among its first five results, precision at 5 is 3/5 = 0.60 and recall at 5 is 3/4 = 0.75. If the first relevant result is ranked second, its reciprocal rank is 1/2 = 0.50. These are hypothetical scores, not measured project outcomes.

| Additional evaluation dimension | Expected measurement |
|---|---|
| Adaptive retrieval benefit | Difference in required-evidence coverage versus fixed retrieval, and extra attempts, time and cost |
| Sufficiency calibration | Correct complete/incomplete decisions, false-sufficient rate, missed conflict rate and appropriate escalation |
| Temporal/authority accuracy | Correct applicable decision/version under each valid-time and recorded-time case |
| Claim grounding | Supported assertions / substantive assertions, with locator validity measured separately |
| Index consistency | Missing, duplicate, orphan and incompatible keys per generation; snapshot and policy validity |
| Extraction quality | Separate character/word errors, table-value and locator accuracy, page coverage, and failure reporting |

Treat unauthorized disclosures and fabricated locators as separate critical failures, never hidden in mean scores. Define approved release thresholds under DEC-009; synthetic hard-gate test expectations do not imply a statistical guarantee. A candidate method should only replace the baseline if evidence supports the tradeoff for the intended task.

## 14. Initial build and logical interfaces

[07 §§2–3.1](07_IMPLEMENTATION_ROADMAP.md) owns the proposed sequence. No pilot or stack selected. M1 reviews exact contracts and simulated fixtures; M2.1 prepares immutable pre-ingested synthetic versions, placements, authority decisions, known extraction/locator coverage and real lexical/vector services; M2.2 implements trusted state and security; M2.3 validates scoped MCP/direct parity. M3 recommended selected-pair assessment, M4 controlled draft, M5 extension/adaptive comparison. Preparing pre-ingested fixtures is not implementing live upload, malware scanning, OCR, discovery or promotion. Those features retain their target design and require separate scope. No automatic authorization from this sequence.

Illustrative operations remain: ingest_document, compare_versions, resolve_authority, retrieve_evidence, get_passage, evaluate_retrieval. [05.02 §2](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md#2-initial-proposed-tool-registry--seven-contracts) allocates proposed TOOL-KNOW-001, TOOL-KNOW-002, TOOL-KNOW-003 and TOOL-DOC-001 to retrieval, authority, passage and comparison; ingestion mutation and retrieval evaluation remain unallocated. The [candidate schema bundle](05_MCP_INTEGRATION/schemas/tool_contracts.schema.json) projects source/version/placement/extraction identity, original locator mapping, evidence needs and coverage, authority and typed gaps. Knowledge service owns semantic verification; TEST-INT-012/013/016 and TEST-INT-021 remain planned, not verified. No CMP records or live bindings implied.

### 14.1 Implementation sequence refinement

Start with authorized source identity/authority and fixture provenance, exact eligible lookup, lexical and vector retrieval over a coherent published snapshot, exact evidence mapping and a deterministic bounded retrieval controller. Evaluate adaptive LLM planning only after comparison shows benefit. No model, database, runtime or additional physical service selected. Maintain broader ingestion, graph retrieval, advanced reranking, multi-space federation and cross-task memory as later candidates rather than initial requirements. The full worked example below illustrates target behavior, not proof or selection of the first pilot.

### 14.2 Worked reference example — synthetic monthly equipment status report

**Purpose:** Demonstrate the entire source-to-evidence-to-draft path using fictitious, non-operational documents. All letters, dates, quantities and local labels below are illustrative; they are not organizational policy or master engineering IDs. This example extends the proposed reference journeys WF-DOC-001 (document reconciliation) and WF-RPT-001 (controlled report creation) without selecting a pilot.

#### Step 1 — Source inventory and authority

Assume a fictional team, a curator with approval rights, and an analyst with read/draft rights. The analyst requests a November 2026 equipment status report for Team Alpha. The required report specification is synthetic: report period, inspected count, serviceable count, serviceability percentage, applicable exception rule, deadline, and reviewer designation.

| Local source label | Source / version | Authority or evidence role | Illustrative content and locator |
|---|---|---|---|
| A | Equipment Reporting Procedure v1 | Superseded for the requested period | §2: deadline seven calendar days after month end |
| B | Equipment Reporting Procedure v2 | Approved for Team Alpha effective 2026-10-01, recorded 2026-10-10 | §2, p. 2: deadline five calendar days after month end; §3, p. 3: inspected and serviceable counts, percentage; §5, p. 6: if serviceability below 90%, include corrective-action narrative |
| C | Equipment Reporting Procedure v3 draft | Unreviewed proposal, not governing | §2: proposed ten-day deadline |
| D | November equipment register v1 | Authorized working data for Team Alpha | Sheet Equipment, cells B2=100 inspected, C2=85 serviceable |
| E | Reviewer designation record v1 | Approved administrative reference if present | Not present in the authorized synthetic fixture |
| F | Team Beta equipment register | Outside analyst's permission scope | No content, metadata or match information may be returned |

The actual report rule set and roles are synthetic, not approved organizational SOPs. All source placements are independent. A–C represent related versions of one document family; D is a different source family. The curator compares v1 and v2 and records v2's approval/supersession decision; the analyst cannot promote v3.

#### Step 2 — Ingest and index

Preserve originals and hashes. Extract B's sections and D's table cells. In this example all required pages of B and cells of D are readable. Store passage and chunk mappings, approved authority decisions and workspace placements. Build compatible lexical/vector generations and publish a validated retrieval snapshot. No real index build is asserted.

Example local relational records:

| Record | Local key | Relationship / meaning |
|---|---|---|
| Document | procedure | Parent family of A–C |
| Version | procedure-v2 | Parent document procedure, immutable bytes B |
| Placement | alpha-reference-v2 | Approved reference workspace + procedure-v2 |
| Authority decision | alpha-approval-v2 | Placement alpha-reference-v2, Team Alpha scope, valid/recorded times above |
| Extraction run | extract-v2-first | One extraction of procedure-v2 |
| Passage | passage-rule-3 | Extract-v2-first, p. 3 §3 |
| Chunk | chunk-rule-3 | Maps to passage-rule-3 and its heading span |

These local keys are examples of runtime data values, not new identifier prefixes or actual system records.

#### Step 3 — Resolve scope and retrieve

Request: "Prepare the November equipment status report using applicable guidance and team records."

The controller resolves current access, Team Alpha, November 30 as the reporting period end, and the applicable approved v2 rules. The November report deadline is December 5, 2026 under the synthetic five-calendar-day rule. A and C cannot govern this task, even if their semantic scores exceed B. F is excluded before exposing results.

First retrieval uses metadata/exact lookup for B, then lexical and vector queries for reporting requirements and equipment data. Suppose this pass finds B §2 and §3, and D's counts, but misses B §5. Assess need coverage, then perform a targeted lookup of the governing procedure's remaining requirements and exception sections. Retrieve B §5. A separate approved-scope lookup for reviewer designation returns no sufficient evidence. The controller stops when no useful permitted lookup remains, not when a fixed number of chunks has been retrieved.

#### Step 4 — Calculate and assess sufficiency

A deterministic calculation yields serviceability = 85 / 100 × 100 = **85%**. The rule requires a corrective-action narrative because 85% is below 90%. The scenario contains no verified corrective-action narrative and no designated reviewer record.

| Mandatory evidence need | Final state | Basis |
|---|---|---|
| Report period | SUPPORTED | User request: November 2026 |
| Reporting deadline | SUPPORTED | B, p. 2 §2; deterministic calendar calculation |
| Inspected count | SUPPORTED | D, Equipment!B2 |
| Serviceable count | SUPPORTED | D, Equipment!C2 |
| Serviceability percentage | SUPPORTED | B §3, D B2/C2; calculated 85% |
| Applicable exception rule | SUPPORTED | B, p. 6 §5 |
| Required corrective-action narrative | MISSING | Triggered by verified 85%; no approved factual input |
| Reviewer designation | MISSING | No sufficient authorized evidence located |

The applicable mandatory-need coverage is 6/8 = 75%. The conditional narrative becomes mandatory once the exception is established; the denominator is updated rather than hiding the new requirement. This is a worked calculation, not an acceptance threshold.

#### Step 5 — Source-linked draft and human checkpoint

Illustrative output:

> November 2026 equipment status, Team Alpha — **incomplete draft, not approved for release**. Inspected: 100; serviceable: 85; serviceability: 85% [Equipment register v1, Equipment!B2:C2; calculation 85/100 × 100]. Due December 5, 2026 [Equipment Reporting Procedure v2, p. 2 §2]. A corrective-action narrative is required because serviceability is below 90% [v2, p. 6 §5]. **Missing:** verified corrective-action narrative and reviewer designation. Provide the missing inputs or obtain an authorized determination under applicable policy.

The example contains neither a fabricated corrective action nor an invented reviewer. The controller returns the supporting evidence, two gaps, and a stop reason; the workflow engine owns the request for input, draft status and required human checkpoint. Actual publication remains outside the retrieval controller's authority.

#### Step 6 — Reusable verification fixture

This scenario exercises approved/superseded/draft source handling, current scope isolation, targeted follow-up retrieval, numeric provenance, conditional needs, and incomplete draft handling. Convert it to synthetic fixture documents and automated tests later, with expected evidence locators and access-denial assertions. It is not yet an executable fixture, a test run, or verified evidence.

## 15. Acceptance tests and traceability

The [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) indexes these test identifiers. TEST = test case; KNOW = knowledge; DOC = document; ING = ingestion; RET = retrieval; SEC = security; DATA = data quality, identity and provenance; INF = infrastructure; RPT = reporting. Numeric suffixes identify distinct test plans, not test results.

### 15.1 Reuse existing test cases

| Existing tests | Purpose |
|---|---|
| TEST-KNOW-001 / TEST-KNOW-002 | Current versus obsolete authority; supported and unsupported answers |
| TEST-ING-001 | Native/scanned PDF, tables and malformed files |
| TEST-DOC-001 / TEST-DOC-002 | Duplicate and related-version detection; source-linked differences |
| TEST-RET-001 | Compare lexical, vector and hybrid retrieval |
| TEST-SEC-001 / TEST-SEC-002 | Authorization and prompt/tool injection negative tests |
| TEST-INF-002 / TEST-INF-003 / TEST-INF-009 | Index lineage, embedding-space migration, revocation |

Existing test definitions remain in Documents 01 and 02.

### 15.2 Additional planned knowledge-specific tests

The following IDs were allocated as **test plans** in revision 0.1 and are retained with their existing meanings, proposed owners and no execution evidence.

| ID | Test stimulus | Expected evidence / acceptance behavior | Requirement links | Proposed owner |
|---|---|---|---|---|
| `TEST-KNOW-003` | Synthetic backdated and late-recorded authority decisions | Valid-time versus recorded-time queries return correct versions, with unknown/conflicting scope surfaced. | FR-01, FR-06, FR-27 | Reference steward / QA |
| `TEST-KNOW-004` | Governing reference and relevant conflicting workspace note | Report uses applicable governing rules; working note remains labeled as evidence and cannot override authority. | FR-01, FR-06, FR-27 | Reference steward / QA |
| `TEST-DOC-003` | Identical bytes uploaded in two different permission scopes | Shared content does not merge document placements or expose restricted metadata; lineage and access remain independent. | FR-04, FR-10 | Data engineering / security |
| `TEST-ING-002` | Mixed native text, scanned page, missing table cells, and unreadable exception clause | Coverage and locators are correct; partial status propagates; no invented text or claim of complete review. | FR-03, FR-02, NFR-ING-001 | Ingestion / QA |
| `TEST-RET-002` | Exact identifiers, acronyms and numeric strings | Lexical and exact-field retrieval identify expected authorized passages; normalization does not destroy identifiers. | FR-28, FR-07 | Retrieval / QA |
| `TEST-RET-003` | Semantic paraphrases plus incompatible embedding-space query | Vector results evaluated against labeled passages; incompatible/unknown space rejected. | FR-29, NFR-DATA-001 | Retrieval / QA |
| `TEST-RET-004` | Eligible lexical/vector ranked lists plus a highly similar inapplicable source | Fusion arithmetic and deduplication match fixtures; ineligible source never becomes governing evidence. | FR-27, FR-30 | Retrieval / QA |
| `TEST-RET-005` | Long procedure with a rule and distant exception; table/header evidence | Evidence coverage and locator validation capture required exceptions/units or explicitly flag gaps. | FR-02, FR-07, FR-30 | Retrieval / QA |
| `TEST-RET-006` | One retriever fails or index generation is partial/stale | Fallback follows policy, labels missing coverage, and never claims a complete hybrid run. | FR-07, FR-29, FR-30 | Retrieval / operations |
| `TEST-DATA-001` | Re-extract a document with changed chunk boundaries | Prior citation lineage retained when permitted; new citations map to correct extraction/version; no silent locator reuse. | FR-02, NFR-DATA-001 | Data engineering / QA |
| `TEST-SEC-003` | Revoke source access while an authorized task has cached evidence and memory | Subsequent retrieval, reuse, and export obey revocation policy; draft is paused/revalidated as needed. | FR-10, NFR-SEC-003 | Security / QA |
| `TEST-KNOW-005` | Gold supported, unsupported and conflicting claims with deliberately invalid citations | Citation support and authority checked; unsupported assertions are withheld or flagged for review. | FR-02, FR-12, NFR-RET-001 | Evaluation lead / SME |

### 15.3 Additional test plans introduced in revision 0.2

The following cases refine existing requirements and acceptance coverage rather than change the approved project directions. All remain planned; their assigned IDs are listed in the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md).

| ID | Test stimulus | Expected evidence / acceptance behavior | Requirement links | Proposed owner |
|---|---|---|---|---|
| `TEST-KNOW-006` | Overlapping authority scopes, future-effective versions, unknown dates, and historical correction | Resolver returns appropriate version or explicit ambiguity/conflict; historical queries enforce current permissions. | FR-01, FR-06, FR-27, FR-10 | Reference steward / security / QA |
| `TEST-DATA-002` | Attempt inconsistent placement/chunk/version relations and orphaned index entries | Integrity checks reject inconsistent relations; logical source identity and historical locators remain separate. | FR-02, FR-03, FR-10, NFR-DATA-001 | Data engineering / QA |
| `TEST-DATA-003` | Lexical generation succeeds while vector build fails; concurrent authority or access change | No falsely complete hybrid snapshot; manifest/fallback and current authorization enforced; rollback cannot revive revoked data. | FR-07, FR-27, FR-29, FR-30, NFR-DATA-001 | Retrieval / operations / security |
| `TEST-RET-007` | First retrieval misses a mandatory exception; repeat query yields no new evidence | Controller uses permitted targeted lookup, records new need, terminates within budget or returns explicit gap; no unapproved scope expansion. | FR-07, FR-19, FR-27, FR-30 | Retrieval / workflow / QA |
| `TEST-RET-008` | All top-ranked passages look relevant but one mandatory field is absent or conflicted | Sufficiency assessment blocks compliant status; missing or conflicting needs remain visible; optional/conditional needs handled explicitly. | FR-02, FR-09, FR-30, NFR-RET-001 | Retrieval / reporting SME / QA |
| `TEST-KNOW-007` | Valid document citation attached to an unsupported claim; source later revoked | Claim-level validation detects unsupported assertion and invalidates dependent evidence under approved policy. | FR-02, FR-10, FR-12, NFR-DATA-001 | Evaluation / security / QA |
| `TEST-RPT-003` | Synthetic equipment report journey in §14.2 | Correct governing v2, 85% calculation, deadline and triggered exception; two missing needs; incomplete draft only; no restricted metadata or unauthorized approval. | FR-01, FR-02, FR-07–FR-10, FR-21, FR-30 | Reporting SME / QA |

For each case retain approved fixture version, source snapshots, identities/roles, configuration and model versions, expected/observed results, test-run reference, reviewer and disposition. No engineering evidence ID (EVD) is allocated until an actual reviewable verification artifact exists.

## 16. Open decisions, risks, and handoff

| Open item | Required before implementation/operational acceptance |
|---|---|
| DEC-002 / ASM-001 | Confirm source hierarchy, reference owners, effective-time semantics, conflict-resolution policy and actual approval roles |
| DEC-003 / ASM-006 | Confirm file formats, languages, corpus distribution, exact extraction needs and evaluation dataset |
| DEC-004 / ASM-007 | Confirm permitted data scopes, access policy, retention, deletion, export and model endpoint handling |
| DEC-005 / ADR-004 (candidate) | Evaluate lexical/vector engines, embedding models, deployment constraints and migration strategies |
| DEC-009 | Establish representative baselines and measurable retrieval, extraction, latency, cost and citation acceptance thresholds |
| ASM-012 / DEC-011 | Confirm stable identity, temporal correction, index freshness and version/change policy |

Relevant existing risks include RISK-001 (wrong authority), RISK-002 (data leakage), RISK-006 (model/index incompatibility), and RISK-007 (report compliance failure). This chapter proposes mitigations and tests; it does not close risks or approve assumptions.

**Handoff to [Document 04 — Agentic Architecture](04_AGENTIC_ARCHITECTURE.md):** Consume the Retrieval Controller and Evidence Sufficiency Assessment contracts in §10.6–10.7. Define how bounded planners propose permitted retrieval actions, respond to typed evidence gaps, coordinate tools, request input, stop or escalate, and persist task state. Do not duplicate source eligibility, authority, snapshot, or claim-evidence rules in agent prompts.

**Handoff to Document 05 — MCP Integration:** Define the tool/resource contracts for scoped retrieval, passage lookup, authority resolution, and document comparison. Tool authorization, schema/version compatibility and failure handling remain independent of the agent.

**Handoff to Document 06 — Workflows:** Apply the governed evidence and source rules to the document-reconciliation and reporting journeys, including required input validation and approvals.

## 17. Review checklist

- [ ] Are source authority, access, extraction status, and relevance independent?
- [ ] Can current, historical, and as-known-at-time queries be distinguished?
- [ ] Are original versions and citation locators preserved across re-extraction and index migration?
- [ ] Are workspace/authority rules enforced independently of ranking and model prompts?
- [ ] Are exact lexical and semantic vector retrieval independently testable?
- [ ] Are incomplete extraction, retrieval failure, conflict and missing evidence visible?
- [ ] Are logical collections separate from physical storage and access grants?
- [ ] Are authority conflicts, bitemporal queries and current authorization independently validated?
- [ ] Are partial index publication, synchronized snapshot manifests and revocation handled safely?
- [ ] Does adaptive retrieval stop on sufficiency, bounded no-progress, or explicit failure?
- [ ] Are claim-level citations and mandatory evidence needs independently verifiable?
- [ ] Is the synthetic worked example reproducible as a future fixture?
- [ ] Are all new test IDs indexed in the master register, with terminology explained?
- [ ] Are proposed algorithms, thresholds and technology choices still explicitly unselected?
- [ ] Are agent/tool/report-specific details delegated to their owning guides?

## Technical references (informative)

The following public sources inform candidate algorithms, not requirements for any particular product. Exact control/standards mappings belong in Document 08.

- Manning, Raghavan, and Schütze, *Introduction to Information Retrieval*, Cambridge University Press (2008), especially probabilistic retrieval and retrieval evaluation. [Online textbook](https://nlp.stanford.edu/IR-book/). BM25 is an illustrative lexical baseline.
- Cormack, Clarke, and Büttcher, *Reciprocal rank fusion outperforms Condorcet and individual rank learning methods* (2009). [Publication record and DOI](https://doi.org/10.1145/1571941.1572114). RRF is an illustrative fusion baseline; project-specific quality has not been measured.

---
*End of draft. No source corpus, benchmark result, production authorization, or deployed capability is asserted.*

### Tool contract semantic validation handoff

[05.02](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md) tightens read-tool schemas; the knowledge backend still owns cross-field need-count/coverage, applicable authority, source/placement/extraction lineage, and exact original locator mapping. Candidate normalized spans use half-open Unicode code point offsets within pinned normalized passage; implementation must verify coordinate system and original mapping. Unknown/empty mandatory-set ratios remain null, with known-subset counts diagnostic only. TEST-INT-021 is planned. See [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md). No actual retrieval or data validation is claimed.
