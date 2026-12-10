# 03 — Knowledge Governance and Retrieval

**Project:** Agentic Knowledge & Reporting Platform  
**Status:** Draft for technical and stakeholder review — proposed design, not implemented  
**Version:** 0.1  
**Date:** 2026-12-10  
**Master Traceability Register:** [Identifier definitions, terminology, and record index](MASTER_TRACEABILITY_REGISTER.md)  
**Related:** [00 System Overview](00_SYSTEM_OVERVIEW.md) · [01 Requirements and Assumptions](01_REQUIREMENTS_ASSUMPTIONS.md) · [02 Infrastructure Architecture](02_INFRASTRUCTURE_ARCHITECTURE.md) · [ADR-001 Modular Extensibility](../decisions/ADR-001-modular-extensible-agentic-architecture.md)

> **Scope:** This chapter owns the proposed logical knowledge model, source governance, ingestion, evidence preservation, retrieval strategies, and evaluation design. Document 02 owns deployment and infrastructure. Planned Document 04 owns agents and durable task execution; Document 05 owns Model Context Protocol (MCP) interfaces; Document 06 owns end-to-end workflows and report specifications. No product, database, embedding model, corpus size, organizational authority hierarchy, or performance target is selected here. Use only synthetic or explicitly approved data.

## Reader guide

The [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) explains each identifier prefix, middle domain code, sequence number, and status. Examples: `FR-27` is Functional Requirement 27; `NFR-RET-001` is Nonfunctional Requirement / Retrieval / 001; `TEST-RET-002` is Test / Retrieval / sequence 002. A registered test is a **plan**, not a passing result. The 03 in the filename is a chapter number; v0.1 is a document revision.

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
    Evidence --> Context[Context assembly with stable evidence references]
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

## 5. Canonical identity and version model

### 5.1 Conceptual records and identifiers

These are proposed **runtime data fields**, not newly assigned master engineering record prefixes. Internal identifiers may be implemented as opaque unique keys. Use descriptive field names; do not infer meaning from numeric values or filenames.

| Record | Grain / key | Core fields |
|---|---|---|
| Workspace | One permission scope; `workspace_id` | Owner, type, policy reference, retention class |
| Document | One logical source family; `document_id` | Canonical title, issuer, external source identifiers, owner |
| Document version | One immutable version of one source; `document_version_id` | Parent document, original artifact reference, content hash, issuer version label, issue date, recorded time |
| Source placement | One authorized association of a version with a library/workspace | Workspace, version, ACL/policy reference, acquisition provenance |
| Authority decision | One governed approval/applicability decision | Version, scope, authority state, effective interval, recorded interval, reviewer, rationale, supersession relationship |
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

**State transitions:** Receive → validate → extract → index; failure and partial states require an explicit recovery/retry policy. Reference approval is a separate authenticated decision. Supersession and retirement change applicability, not physical extraction success. Effective-date decisions, rather than a status label alone, determine authority for historical requests.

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

## 10. Hybrid retrieval and evidence assembly

### 10.1 Request and scope contract

Proposed inputs to the retrieval service (not a final API or MCP wire schema): query, task purpose, requested effective date, optional recorded-time cutoff, authorized workspace/source scope derived from verified identity, selected reference/report rules when applicable, limits, requested evidence roles, and retrieval configuration version.

The service resolves eligibility through verified backend policy. It must not trust a caller-provided workspace ID, permission flag or agent assertion as proof of access.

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
3. Map both lists to shared passage/evidence identities.
4. Fuse candidate ranks, optionally rerank eligible candidates for task relevance, and retain strategy metadata.
5. Deduplicate overlapping spans without losing distinct source versions, exceptions or conflicting claims.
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

## 11. Evidence, citations and grounded generation

### 11.1 Evidence response contract

Each evidence item returned to an agent or application should carry:

- Stable document/version and passage/extraction identities.
- Original-source locator (page/section/table/record as applicable).
- Relevant excerpt and its source role (governing, working evidence, historical, or unresolved).
- Applicable date and authority decision reference where relevant.
- Extraction/index warnings, retrieval run/configuration references and conflict indicators.
- Verified access scope; do not expose credentials or hidden policy data.

A citation shown to the user should resolve to the same authorized original and locator, not merely an LLM-generated title or chunk number. Reauthorize on open/download. An evidence identifier is a runtime record key, distinct from the engineering `EVD` prefix (verification evidence register).

### 11.2 Answer/report assembly

Separate **source evidence** from **interpretation**, **calculated values**, **assumptions**, and **missing information**. For substantive source-derived claims, attach the supporting evidence or state that sufficient evidence was not located. Verify that cited text actually supports the claim, not just that the document exists.

When evidence conflicts, distinguish factual disagreement from source-authority conflict. Preserve both eligible claims and provenance; resolve precedence through approved policy or authorized human review, not by choosing the more confident wording.

For numerical answers, use exact extracted values and deterministic calculations where available; record units, rounding rules, formula and source cells. Models may suggest computations but should not invent required values. Report validation, release and waiver policy belong in the planned workflow/report specification guide.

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

**Metric conventions:** k means the ranked-list cutoff, not the RRF smoothing constant c. Define denominator, corpus snapshot, relevance grade rules, and no-answer handling before reporting results. Security negative cases are pass/fail gates; a high average ranking score cannot compensate for unauthorized data leakage.

### 13.3 Comparative experiment

Hold source scope, corpus snapshot, test questions and scoring constant while comparing:

1. Lexical-only baseline.
2. Vector-only baseline.
3. Hybrid ranking/fusion.
4. Hybrid plus reranking or structure-aware chunking.
5. Targeted full-document retrieval for the subset where appropriate.
6. Optional bounded agentic retrieval versus fixed/rules-based routing.

Capture query strategy, candidate lists, evidence selection, index/model/configuration identities and stage latency. Diagnose failures by stage: ingestion → eligibility/authority → retrieval → context assembly → generation/citation → validation. Do not attribute all answer errors to the model.

Targets and acceptance thresholds remain TBD (To Be Determined) under DEC-009. The comparisons above are proposed experiments, not observed results.

## 14. Initial build and logical interfaces

**Suggested build order, not a selected stack:**

1. Establish approved synthetic sources, workspaces, authority decisions and permission fixtures.
2. Build document/version/placement registry, original store and extraction/passage pipeline.
3. Implement exact lookup, lexical search and the source locator resolver.
4. Register one embedding space and vector index generation; enforce compatible queries and scoped filters.
5. Implement hybrid fusion and evidence response contract, with trace IDs and failure warnings.
6. Connect a read-only retrieval tool to the MCP integration and bounded workflow prototype.
7. Run the original and additional acceptance cases, compare baselines, document limitations and open decisions.

Illustrative service operations: `ingest_document`, `compare_versions`, `resolve_authority`, `retrieve_evidence`, `get_passage`, `evaluate_retrieval`. These are **operation names, not allocated TOOL or CMP records**. Document 05 will define MCP tool schemas and authorization contracts; component contracts will be allocated only when detailed records are created.

Do not assume every operation is agentic. File validation, hashes, indexing, policy enforcement and deterministic scoring can be implemented conventionally; planning and investigation may use bounded model-based decisions.

## 15. Acceptance tests and traceability

The [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) indexes these test identifiers. TEST = test case; KNOW = knowledge; DOC = document; ING = ingestion; RET = retrieval; SEC = security; DATA = data quality, identity and provenance. Numeric suffixes identify distinct test plans, not test results.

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

All following IDs are newly allocated **test plans**, with proposed owners and no execution evidence.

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

**Handoff to Document 04 — Agentic Architecture:** Define how a bounded planner selects retrieval modes, identifies evidence gaps, requests further authorized evidence, stops or escalates, and maintains state. Treat knowledge/retrieval services as reusable capabilities, not model-owned sources of truth.

**Handoff to Document 05 — MCP Integration:** Define the tool/resource contracts for scoped retrieval, passage lookup, authority resolution, and document comparison. Tool authorization, schema/version compatibility and failure handling remain independent of the agent.

**Handoff to Document 06 — Workflows:** Apply the governed evidence and source rules to the document-reconciliation and reporting journeys, including required input validation and approvals.

## 17. Review checklist

- [ ] Are source authority, access, extraction status, and relevance independent?
- [ ] Can current, historical, and as-known-at-time queries be distinguished?
- [ ] Are original versions and citation locators preserved across re-extraction and index migration?
- [ ] Are workspace/authority rules enforced independently of ranking and model prompts?
- [ ] Are exact lexical and semantic vector retrieval independently testable?
- [ ] Are incomplete extraction, retrieval failure, conflict and missing evidence visible?
- [ ] Are all new test IDs indexed in the master register, with terminology explained?
- [ ] Are proposed algorithms, thresholds and technology choices still explicitly unselected?
- [ ] Are agent/tool/report-specific details delegated to their owning guides?

## Technical references (informative)

The following public sources inform candidate algorithms, not requirements for any particular product. Exact control/standards mappings belong in Document 08.

- Manning, Raghavan, and Schütze, *Introduction to Information Retrieval*, Cambridge University Press (2008), especially probabilistic retrieval and retrieval evaluation. [Online textbook](https://nlp.stanford.edu/IR-book/). BM25 is an illustrative lexical baseline.
- Cormack, Clarke, and Büttcher, *Reciprocal rank fusion outperforms Condorcet and individual rank learning methods* (2009). [Publication record and DOI](https://doi.org/10.1145/1571941.1572114). RRF is an illustrative fusion baseline; project-specific quality has not been measured.

---
*End of draft. No source corpus, benchmark result, production authorization, or deployed capability is asserted.*
