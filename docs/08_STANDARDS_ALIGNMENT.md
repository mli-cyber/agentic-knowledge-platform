# 08 — Standards Alignment and Assurance Evidence

**Revision:** 0.1 — initial candidate, 2026-12-11
**Task:** doc08-standards; owner directed documentation only.
**Source main:** [78dc14b85d3a5913e1451171883352af6405224c1cac7af65b5c2dd234622a94](https://github.com/mli-cyber/agentic-knowledge-platform/commit/78dc14b85d3a5913e1451171883352af6405224c1cac7af65b5c2dd234622a94); architecture PR #8, planning PR #10, administrative closure PR #11.
**Navigation:** [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) · [Requirements](01_REQUIREMENTS_ASSUMPTIONS.md) · [Infrastructure](02_INFRASTRUCTURE_ARCHITECTURE.md) · [Roadmap](07_IMPLEMENTATION_ROADMAP.md) · [Handoff](PROJECT_HANDOFF.md).

## 1. Purpose and authority

Establish a versioned, selective crosswalk from external references to existing project requirements, design controls, risks, planned tests and delivery gates. This is not a compliance certification, authorization to operate (ATO), legal determination, or complete control baseline. The project remains vendor-neutral and synthetic-only until separately authorized. External references do not silently promote proposed requirements or create implementation permission. The applicable organization, data boundary, jurisdiction, contractual obligations, risk tolerance and authorizing officials are unresolved under DEC-001/004/005/009/010/011.

Use three distinct layers: (a) voluntary design guidance and threat models, (b) normative interface specifications for an explicitly selected supported profile, (c) binding organizational/legal/contractual controls only when competent authority establishes applicability. A technical protocol conformance result cannot establish organizational compliance.

## 2. Versioned reference register

Public publisher pages checked on 2026-12-11. Pin these editions for the initial crosswalk, not an assertion that every reference is the latest or mandatory. Recheck revisions/errata and obtain full authoritative text before normative assessment. ISO/IEC public catalog abstracts confirm edition and scope only; licensed clauses have not been inspected. Reference names are external identifiers, not new project IDs.

| Reference and edition | Publisher/source | Proposed use / applicability |
|---|---|---|
| AI Risk Management Framework (AI RMF) 1.0, NIST AI 100-1 (2023) | [NIST core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) | Voluntary risk governance; GOVERN, MAP, MEASURE, MANAGE. Revision activity monitored; do not adopt draft revisions automatically. |
| Generative AI Profile, NIST AI 600-1 (2024) | [NIST publication](https://doi.org/10.6028/NIST.AI.600-1) | Voluntary generative AI risk identification, evaluation and mitigation |
| Secure Software Development Framework (SSDF) v1.1, SP 800-218 (2022) | [NIST](https://csrc.nist.gov/pubs/sp/800/218/final) | Development lifecycle and software supply-chain practices |
| SP 800-218A (2024) | [NIST](https://csrc.nist.gov/pubs/sp/800/218/a/final) | AI-specific SSDF profile; tailor to application/integrator role, not presumed foundation-model developer |
| Zero Trust Architecture, SP 800-207 (2020) | [NIST](https://csrc.nist.gov/pubs/sp/800/207/final) | Identity/resource-centric trust and policy enforcement |
| SP 800-53 Rev. 5 release 5.2.0 and SP 800-53A Rev. 5 release 5.2.0 (2025 updates) | [Controls](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) · [Assessment](https://csrc.nist.gov/pubs/sp/800/53/a/r5/final) · [release note](https://csrc.nist.gov/news/2025/nist-releases-revision-to-sp-800-53-controls) | Candidate security/privacy controls and assessment procedures; no baseline or enhancements selected |
| ISO/IEC 42001:2023 | [ISO catalog](https://www.iso.org/standard/42001) | AI management system, organizational scope; thematic reference only |
| ISO/IEC 23894:2023 | [ISO catalog](https://www.iso.org/standard/77304.html) | AI risk management guidance; thematic reference only |
| ISO/IEC 5338:2023 | [ISO catalog](https://www.iso.org/standard/81118.html) | AI system lifecycle; thematic reference only |
| OWASP Top 10 for LLM Applications 2026 | [OWASP GenAI Security Project](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) | Threat checklist, not exhaustive control standard; avoid mixing 2025 category numbers |
| OWASP Top 10 for Agentic Applications 2026 | [OWASP category index](https://genai.owasp.org/agentic-applications-2026/) | Agent-specific threat checklist |
| Model Context Protocol (MCP) 2026-07-28 and legacy 2025-11-25 | [Modern specification](https://modelcontextprotocol.io/specification/2026-07-28) · [legacy lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle) · [release](https://blog.modelcontextprotocol.io/posts/2026-07-28/) | Conditional protocol conformance for selected client/server/transport; Document 05.01 owns revision-specific behavior |
| JSON Schema Draft 2020-12 | [Specification](https://json-schema.org/draft/2020-12/) | Existing normalized contract structural validation; semantic and authorization checks separate |

Additional applicability questions (not adopted): federal system risk management/authorization, controlled unclassified information (CUI) handling, privacy, accessibility, records retention, cryptography and sector/jurisdiction-specific requirements. Determine actual system boundary and obligations before selecting editions or baselines. Do not use this list to authorize restricted data. Track newer NIST/OWASP material as change candidates under DEC-011; no need to chase every draft.

## 3. Crosswalk method and status semantics

Use existing FR/NFR/TEST/DEC identifiers and owning documents; see [master register](MASTER_TRACEABILITY_REGISTER.md). External control labels remain in their publisher namespace. Each crosswalk row records external source/version and locator, applicability rationale, internal requirement(s), design owner/path, test plan(s), required evidence, accountable function, earliest gate and residual gap. Mapping is many-to-many and partial unless all applicable normative requirements are independently assessed. A test may support multiple controls but evidence must establish each assertion separately.

Maintain independent dimensions:
- Applicability: proposed relevant, conditional, deferred or authority-approved not applicable (with rationale). Unknown is unresolved, not not-applicable.
- Design: mapped, gap, or reviewed design; no implementation claim.
- Evidence: NOT_RUN, partial observed evidence, observed pass/fail against exact criteria, independently accepted evidence; full registered TEST status owned by master.
- Authorization: none, isolated test only, operationally approved scope. Never infer from design or a passing test.

All rows below are proposed mappings, design-level only and NOT_RUN for full control assessment. No new technical identifier is introduced. Exact clause-level ISO mappings require licensed source and qualified review; use thematic rows only in v0.1.

## 4. AI risk and lifecycle crosswalk

| Source locator / theme | Existing project requirements | Design / planned verification | Evidence and owner / gate |
|---|---|---|---|
| AI RMF GOVERN; ISO 42001 management theme | NFR-GOV-001, FR-21, FR-35 | 01 decisions, 04 discretion, 06 checkpoints; TEST-GOV-001, TEST-WF-006 | Charter, responsibility/approval matrix, exception and risk decisions; product/security M0 then M6 |
| AI RMF MAP; ISO 23894 risk theme | NFR-SEC-002, NFR-SEC-003, FR-10 | 02 boundaries, 03 source scope; TEST-SEC-001, TEST-SEC-002 | Intended use/exclusions, data inventory, trust-boundary and misuse analysis; security/data M0 |
| AI RMF MEASURE; AI 600-1 confabulation and information integrity | FR-02, FR-12, NFR-RET-001, NFR-RPT-001 | 03 evidence, 06 report; TEST-KNOW-005, TEST-KNOW-007, TEST-RPT-003, TEST-EVAL-001 | Frozen gold data, locator/claim/authority metrics and error analysis; independent QA M3–M5 |
| AI RMF MANAGE; AI 600-1 human oversight and security themes | FR-18, FR-19, FR-21, NFR-REL-001 | 04 state, 05 admission, 06 checkpoints; TEST-WF-001, TEST-WF-002, TEST-INT-024 | Stop/rollback, recovery, authority and residual-risk decisions; platform/security M2–M6 |
| ISO 5338 lifecycle theme; SSDF AI profile | FR-12, FR-22, NFR-EVAL-001, NFR-MOD-001 | 07 packages, 04/05 extension; TEST-REG-001, TEST-EXT-005, TEST-EVAL-002 | Versioned artifacts, change/re-evaluation record, release review; engineering/QA M1–M6 |

## 5. Security and privacy control crosswalk

Candidate SP 800-53 Rev. 5 control locators below are a starter subset, not a selected baseline or full clause mapping. Confirm exact parameters, enhancements, assessment objectives and inherited/shared responsibilities at M0 and before release using 800-53A and actual organizational policy.

| Candidate control locator | Project mapping | Planned evidence/test | Function / earliest gate |
|---|---|---|---|
| AC-3 access enforcement; AC-6 least privilege; IA-2 identification/authentication | FR-10, FR-20, FR-27, NFR-SEC-001 | TEST-SEC-001, TEST-SEC-003, TEST-INT-004, TEST-INT-019; verified identity/resource decisions, deny/revocation probes | Security/platform M0/M2 |
| AC-4 information flow; SC-7 boundary protection | NFR-SEC-003, FR-31, FR-34 | TEST-DOC-003, TEST-COM-003, TEST-SEC-005; scope isolation, egress/recipient policy | Security/data M0/M2 |
| AU-2 event logging; AU-3 audit content; AU-6 review; AU-9 audit protection | FR-11, FR-23, NFR-OBS-001 | TEST-INF-012, TEST-TRACE-001, TEST-TRACE-002; correlated trace, protected access and review | Operations/security M2 |
| CM-2 baseline configuration; CM-3 change control; CM-8 component inventory | FR-22, FR-26, NFR-EVAL-001 | TEST-REG-001, TEST-REG-003, TEST-INT-007; lockfile, exact revision/digest and approval history | Platform/QA M1 |
| SI-10 information input validation; SI-7 integrity | NFR-SEC-002, NFR-INT-001, NFR-DATA-001 | TEST-INT-005, TEST-INT-020, TEST-INT-021; schema/semantic/locator verification | Integration/QA M1–M4 |
| CP-9 backup; CP-10 recovery; IR-4 incident handling | FR-18, NFR-REL-001, NFR-OPS-001 | TEST-INF-011, TEST-WF-001, TEST-INT-023; actual restore, fencing, incident rehearsal | Operations M2/M6 |
| SA-11 developer testing; SR-3 supply-chain controls; RA-5 vulnerability monitoring/scanning | FR-12, NFR-EVAL-001, NFR-INT-001 | TEST-INT-015, TEST-REG-002, TEST-EXT-006 plus dependency inventory and security scans | Engineering/security M1–M6 |
| CA-2 control assessment; CA-7 continuous monitoring; RA-3 risk assessment | NFR-GOV-001, NFR-OBS-001, NFR-EVAL-001 | Independent assessment plan, findings, monitoring and risk disposition; not satisfied by a software test | Security/authority M0/M6 |

Zero trust design overlay: verified subject/resource/scope and current policy before invocation, retrieval, output and resume; network location and model-proposed identity do not confer access. Apply to direct APIs and MCP alike; test revocation, delegation, stale cache and cross-workspace output. See 02 and 05.06. Privacy/data retention, cryptographic protection, incident obligations and identity assurance requirements cannot be finalized before DEC-004/005. No specific federal baseline or inherited control credited.

## 6. Agentic and generative threat coverage

The OWASP agentic category identifiers below refer to the 2026 edition, not internal risk IDs. The LLM 2026 guide supplements this with prompt manipulation, disclosure, output handling, misinformation and consumption risks; use themes rather than unverified edition-specific numerical labels.

| Agentic risk / locator | Existing safeguard and requirement | Representative planned tests / evidence |
|---|---|---|
| ASI01 goal hijack | Trusted objective and graph revision; FR-33, NFR-SEC-002 | TEST-SEC-002, TEST-WF-004, TEST-WF-010 |
| ASI02 tool misuse | Separate discovery, binding and admission; FR-20, FR-36 | TEST-INT-019, TEST-INT-024 |
| ASI03 identity/privilege abuse | Scoped identity, no privilege amplification; FR-10, FR-31 | TEST-SEC-004, TEST-INT-004 |
| ASI04 supply-chain risks | Pinned reviewed implementation and dependency closure; FR-22, NFR-INT-001 | TEST-INT-015, TEST-EXT-006 |
| ASI05 unexpected code execution | No arbitrary execution from model/tool content, typed interfaces; NFR-SEC-002, FR-20 | TEST-INF-008, TEST-INT-005; sandbox/egress probes to define if applicable |
| ASI06 memory/context poisoning | Scoped versioned artifacts, source authority/current eligibility; FR-34, FR-27 | TEST-COM-003, TEST-EVAL-002, TEST-KNOW-007 |
| ASI07 insecure inter-agent communication | Authenticated typed messages, no authority from peer text; FR-31 | TEST-SEC-005, TEST-COM-002 |
| ASI08 cascading failures | Finite budgets, state fences, dependency invalidation; FR-18, FR-19 | TEST-WF-005, TEST-INT-010, TEST-INT-023 |
| ASI09 human-agent trust exploitation | Independent review and visible gaps; FR-09, FR-21, NFR-HUM-001 | TEST-WF-006, TEST-RPT-002 |
| ASI10 rogue agents | Bounded discretion, emergency disablement, no unreviewed self-modification; FR-35, FR-22 | TEST-GOV-001, TEST-REG-002, TEST-EVAL-002 |

Do not treat this as exhaustive threat enumeration. At M0 create actual data-flow and trust-boundary threat model, misuse cases and severity/owner criteria. At M1–M4 execute synthetic negative fixtures with independent oracle; M5 expand adversarial and regression coverage. No unauthorized live security tests. Proactive effects remain excluded from initial slices; separate review and tests before enabling.

## 7. Secure development and interface conformance

| Reference locator | Project mapping | Evidence / gate |
|---|---|---|
| SSDF PO (prepare) | NFR-GOV-001, NFR-EVAL-001 | Role assignments, secure development process, toolchain and review policy M0/M1 |
| SSDF PS (protect) | NFR-SEC-001, FR-22 | Repository access, protected build inputs and provenance, dependency pinning M1 |
| SSDF PW (produce) | FR-12, NFR-INT-001 | Design review, dependency/secret/static scanning as applicable, negative tests and locked build M1–M5 |
| SSDF RV (respond) | NFR-OPS-001, NFR-EVAL-001 | Vulnerability triage, remediation, regression and incident response M1–M6 |
| MCP 2026-07-28 / 2025-11-25, selected profile | FR-14, FR-20, FR-36, NFR-INT-001 | TEST-INT-001, TEST-INT-011, TEST-INT-019; exact SDK/version/transport, message traces, authorization and failure tests M2/M5 |
| JSON Schema Draft 2020-12 | NFR-INT-001, FR-12 | TEST-INT-020, TEST-INT-021; pinned schema/digest, positive/negative structural and semantic results M1/M2 |

SSDF 800-218A adds AI-specific supply-chain and lifecycle review of model provenance, training/fine-tuning responsibilities where applicable, data/model integrity, third-party components and evaluation. Initial platform consumes approved models; no model training assumed. At M0/M1 identify supplier obligations, licenses, provenance, update/rollback and data handling; record what is inherited, unknown or directly implemented. Software bill of materials (SBOM), vulnerability/secret checks, reproducible build and remediation policy are proposed evidence, not existing capabilities.

MCP: preserve modern per-request metadata versus legacy handshake distinction; actual supported revisions selected under DEC-007. Protocol metadata is not trusted identity; server/client permission and workflow state are separate. Test direct/MCP adapter parity without asserting transport conformance from domain fixtures. Optional features only when explicitly supported and approved. Schema structure alone cannot prove semantic coverage, data scope, arithmetic, authority or tool execution safety.

## 8. Evidence package and roadmap gates

Use Document 07 M0–M6, not a parallel lifecycle. Proposed evidence record fields: external source/version/control locator; applicability decision and authority; project requirements/test refs; environment/system boundary; exact code/config/model/index/workflow/schema/binding digests; fixture and expected criteria; assessment method (examine/interview/test as applicable); observed artifact/log references and results; assessor/owner; date; residual gap and risk disposition; expiration/reassessment trigger. Store only approved sanitized evidence in this repository. Keep protected actual evidence in authorized stores and reference it only as permitted. No new technical EVD identities allocated.

| Milestone | Minimum assurance deliverable | Stop condition |
|---|---|---|
| M0 | Scope, data and threat model, applicable obligations, authority/owner matrix, test-only permission, candidate controls and metric plan | Unresolved mandatory permission, data boundary or hard control requirement |
| M1 | Versioned contract/fixture evidence, secure toolchain and dependency inventory, review policy, initial control-to-test map | Unresolved schema/interface or supply-chain risk; no unauthorized technical spike |
| M2 | Actual scoped admission, retrieval, state/recovery and early adapter evidence; audit protections | Failed denial/revocation/fencing or unresolved required closure |
| M3 | Selected-pair gold cases, source/authority/coverage and independent validation evidence | Critical unsupported claim, unsafe disclosure or false completion |
| M4 | Synthetic specification/field/value/rule and draft/checkpoint evidence | Missing mandatory inventory or unapproved exception/output |
| M5 | Held-out evaluation, extension and regression, protocol conformance for supported profiles, adversarial tests | Failed hard gates or unapproved change/threshold relaxation |
| M6 | Full applicable control assessment and residual risk disposition, operations/recovery, authorization and monitoring evidence | No release without competent authority and applicable approval |

Document 07 provisional numerical thresholds remain proposals under DEC-009; this document neither adopts them as legal requirements nor changes them. Existing test plans are not upgraded by mapping. Reassess when model, prompt, embeddings/index, source authority/access, dependency, tool/protocol version, workflow, policy or environment changes; DEC-011 owns actual change thresholds. Record impact, affected evidence, required regression, approval and invalidation before reuse.

## 9. Existing evidence and remaining gaps

Historical only: Document 05 integrated review 122/122 structural expectations, 28/28 definitions, 105 root-union checks, four local-reference guard probes; Document 06 27/27 independent synthetic logic/arithmetic cases; Document 07 59 referenced IDs, eight relative file targets, ten work packages and unchanged master/bindings verified. These are limited design/structural evidence, not control assessments. All 99 acceptance tests remain Planned; all ten caller relations and seven tools remain disabled/unresolved; both logical workflows disabled. No runtime, security, interoperability, benchmark or compliance test run by Document 08.

Unresolved: exact applicable obligations and organizational authority; full clause/assessment parameters; actual stack and supplier assurances; environment permission; privacy/retention and identity policy; measurable thresholds; independent assessment and authorization owners; evidence storage and protection. Do not add requirements or TEST IDs merely to fill a mapping; raise concrete gaps and review any necessary canonical changes in the same controlled process.

## 10. Review gate

Initial candidate for integrated review: validate external editions/locators and scope; examine crosswalk coverage and missing control families; distinguish direct, shared/inherited and conditional responsibility; identify minimal M0/M1 assurance evidence versus deferred M6 work; reconcile references with master and roadmap. No certification, compliance claim, pilot selection, implementation or operational permission. Owner approval required before merge. M0 decisions and implementation activation remain separately directed.
