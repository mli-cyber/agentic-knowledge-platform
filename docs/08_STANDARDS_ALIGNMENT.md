# 08 — Standards Alignment and Assurance Evidence

**Revision:** 0.1.1 — owner-approved assurance planning baseline; PR #12 merged, 2026-12-11
**Task:** doc08-standards; owner directed documentation only.
**Source main:** [78dc14b85d3a5913e1451171883352af6405224c1cac7af65b5c2dd234622a94](https://github.com/mli-cyber/agentic-knowledge-platform/commit/78dc14b85d3a5913e1451171883352af6405224c1cac7af65b5c2dd234622a94); architecture PR #8, planning PR #10, administrative closure PR #11.
**Navigation:** [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) · [Requirements](01_REQUIREMENTS_ASSUMPTIONS.md) · [Infrastructure](02_INFRASTRUCTURE_ARCHITECTURE.md) · [Roadmap](07_IMPLEMENTATION_ROADMAP.md) · [Handoff](PROJECT_HANDOFF.md) · [Integrated review](08_STANDARDS_ALIGNMENT_REVIEW_2026-12-11.md).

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

### 2.1 Reference maintenance and applicability profiles

The integrated review records public publisher checks dated 2026-12-11; no new publisher or full normative-text assessment is claimed by this revision. Retain final SSDF 1.1 (2022); SSDF 1.2 initial public draft (2025-12-17) is a watch item, not adopted. AI RMF 1.0 remains pinned; monitor revision activity. SP 800-53/53A release 5.2.0 update dated 2025-08-27; distinguish release from revision. OWASP Agent Control Standard ([ACS](https://genai.owasp.org/resource/agent-control-standard-acs/), publisher resource 2026-09-01) is an informative candidate, not adopted or mapped as a mandatory framework. ISO editions are published catalog references; no licensed clause assessment. MCP revisions are published protocol references; JSON Schema is a pinned dialect. For each retained reference, the table above provides publisher, version/date and purpose; status is published/pinned except explicitly identified watch items. For conditional references below, applicability and edition selection are unresolved.

At M0 and each affected release, record source URL, edition/release, publication status/date, retrieval date, applicable locator, amendments/errata, owner and change-impact disposition. Pin actual authoritative text or approved reference location and digest when permitted. Do not automatically replace a final version with a draft, new revision or provider claim. Reassess affected mappings under DEC-011; preserve historical evidence against its original edition. If exact control text or version cannot be confirmed, mark unresolved before normative assessment.

| Candidate profile | Conditional reference and obligation | Required decision / responsibility |
|---|---|---|
| Isolated synthetic prototype | AI RMF, SSDF, selected security/threat guidance, actual supported interface specs | Approve isolated boundary, synthetic fixtures and permitted effects; direct application safeguards and verified shared infrastructure; no assumed enterprise authorization |
| Enterprise | Applicable organizational policy, privacy/records/accessibility obligations; ISO management system only if adopted | Identify jurisdiction, data categories, processing purpose, organizational roles and provider contract; no implied ISO certification |
| Federal non-national-security system | [SP 800-37 Rev. 2](https://csrc.nist.gov/pubs/sp/800/37/r2/final), [SP 800-53B](https://csrc.nist.gov/pubs/sp/800/53/b/upd1/final), [FIPS 199](https://csrc.nist.gov/pubs/fips/199/final), [FIPS 200](https://csrc.nist.gov/pubs/fips/200/final) as applicable | Competent authority determines categorization, tailored baseline, assessment and authorization; no federal baseline selected |
| Nonfederal CUI | [SP 800-171 Rev. 3](https://csrc.nist.gov/pubs/sp/800/171/r3/final) and applicable 800-171A assessment procedures, subject to controlling contract/revision | Contract and security authority determine obligations, boundary and assessment; not interchangeable with federal 800-53 baseline |
| Classified/national-security | Separate applicable authoritative security/accreditation regime | No generic approval or assumption that above federal profile suffices; no restricted data in this repository |

[FIPS 140-3](https://csrc.nist.gov/pubs/fips/140-3/final) is a conditional cryptographic module reference, not blanket product certification. All profiles are unselected. Record each obligation's governing authority, applicability rationale, boundary, edition, direct/shared/inherited owner, provider evidence scope/date and remaining application responsibilities. Inherited controls require verified evidence for actual service/configuration; unknown or expired evidence cannot be credited. Not applicable requires competent authority and rationale; deferral is not exemption.

Use AI RMF as proposed primary organizing lens; SSDF, zero trust and selected 800-53 controls as engineering overlays; OWASP as threat-model inputs; ISO as optional organizational themes; protocol/schema requirements independently selected. One crosswalk and one evidence projection suffice. No additional runtime compliance service.

## 3. Crosswalk method and status semantics

Use existing FR/NFR/TEST/DEC identifiers and owning documents; see [master register](MASTER_TRACEABILITY_REGISTER.md). External control labels remain in their publisher namespace. Each crosswalk row records external source/version and locator, applicability rationale, internal requirement(s), design owner/path, test plan(s), required evidence, accountable function, earliest gate and residual gap. Mapping is many-to-many and partial unless all applicable normative requirements are independently assessed. A test may support multiple controls but evidence must establish each assertion separately.

Maintain independent dimensions:
- Applicability: proposed relevant, conditional, deferred or authority-approved not applicable (with rationale). Unknown is unresolved, not not-applicable.
- Design: mapped, gap, or reviewed design; no implementation claim.
- Evidence: NOT_RUN, partial observed evidence, observed pass/fail against exact criteria, independently accepted evidence; full registered TEST status owned by master.
- Authorization: none, isolated test only, operationally approved scope. Never infer from design or a passing test.

All rows below are proposed mappings, design-level only and NOT_RUN for full control assessment. No new technical identifier is introduced. Exact clause-level ISO mappings require licensed source and qualified review; use thematic rows only in v0.1.1.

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

### 5.1 Additional candidate control coverage

Control labels are candidate locators, abbreviated descriptions rather than verbatim normative titles. Verify exact selected control parameters and 800-53A assessment objectives before assessment. Existing tests are representative partial evidence only; additional checks listed here are assessment gaps, not newly registered TEST records.

| Candidate control | Existing requirement / design | Representative test or additional assessment gap | Function / gate |
|---|---|---|---|
| IA-5 authenticator management; AC-2 account management | FR-10, NFR-SEC-001; 02, 05.06 | TEST-INT-019 partial revocation; inspect secret storage, rotation, service account lifecycle, expiry and recovery | Security/platform M0–M2 |
| SC-8 transmission protection; SC-23 session authenticity | FR-20, FR-31, NFR-SEC-001; 05.06 | TEST-INT-004, TEST-SEC-005 partial identity; verify transport, certificate/peer/session protection as applicable | Integration/security M1–M2 |
| SC-12 key management; SC-13 cryptographic protection; SC-28 at rest | NFR-SEC-003, NFR-OPS-001; 02–03 | Gap: approved crypto/key/storage configuration, rotation and restore evidence; FIPS module evidence only if applicable | Security/platform before exposure |
| CM-7 least functionality | FR-20, FR-35, NFR-SEC-002; 04–05 | TEST-GOV-001, TEST-INF-008; inspect restricted process, filesystem, network and tool allowlists | Security/platform M1–M2 |
| SI-2 flaw remediation; RA-5 vulnerability monitoring | NFR-EVAL-001, NFR-OPS-001; 07 | Gap: dependency scan, triage, patch and regression record; TEST-REG-002 partial disablement | Engineering/security M1–M6 |
| SI-12 information management/retention; MP-6 sanitization | NFR-SEC-003, NFR-OPS-001; 03 | TEST-SEC-003 partial access revocation; separately verify retention/hold, approved disposal and backups | Data/security M0–M6 |
| SA-9 external services; SR-4 provenance; SR-11 component authenticity | FR-22, NFR-INT-001; 05, 07 | TEST-INT-015 partial onboarding; supplier evidence, component hashes and provenance, software/model inventory | Integration/security M0–M1 |
| SI-4 monitoring; AU-12 audit generation | FR-11, NFR-OBS-001; 02, 04–05 | TEST-INF-012, TEST-TRACE-002; additionally assess detection, alert routing and protected event generation | Operations/security M2–M6 |
| CP-4 contingency testing; IR-3 incident response testing | NFR-REL-001, NFR-OPS-001; 07 | TEST-INF-011 partial restore; separate incident tabletop, recovery and response exercise | Operations/security M2/M6 |
| PT privacy family (conditional) | FR-10, NFR-SEC-003, NFR-GOV-001 | Gap: processing authority, purpose, minimization, disclosure and retention; exact applicable controls selected by privacy authority | Privacy/data M0 before actual personal data |

Do not equate access revocation with sanitization, authentication with transport protection, or a dependency inventory with vulnerability remediation. Minimum synthetic profile emphasizes identity, credentials, scope/egress, dependency integrity, safe rendering, audit and recovery. Full organizational obligations remain conditional.

## 6. Agentic and generative threat coverage

The OWASP agentic category identifiers below refer to the 2026 edition, not internal risk IDs. Both 2026 threat lists are mapped below using their publisher-specific locators. Labels are concise paraphrases, not normative controls.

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

### 6.1 Explicit OWASP LLM 2026 crosswalk

Use the [2026 publisher index](https://genai.owasp.org/top-10-for-llm-applications-2026/) and the integrated review's verified edition; never mix 2025 category numbers. All rows proposed, evidence NOT_RUN.

| LLM risk | Safeguard / existing requirement | Representative planned test and remaining gap |
|---|---|---|
| LLM01 prompt injection | Trusted policy separate from content; NFR-SEC-002, FR-20 | TEST-SEC-002, TEST-INF-008, TEST-INT-005; direct and indirect adversarial variants |
| LLM02 sensitive information disclosure | Scope and output enforcement; FR-10, FR-27, NFR-SEC-003 | TEST-SEC-003, TEST-INT-004; add synthetic secret/output leakage probes |
| LLM03 excessive agency | Bounded discretion, admission and approval; FR-19, FR-21, FR-35 | TEST-GOV-001, TEST-INT-024 |
| LLM04 supply chain | Reviewed pinned components; FR-22, NFR-INT-001 | TEST-INT-015; supplier/model/package evidence gap |
| LLM05 data/model poisoning | Provenance, authority and reviewed updates; FR-06, NFR-DATA-001, NFR-EVAL-001 | TEST-KNOW-004, TEST-EVAL-002; poisoned synthetic source/index and supplier integrity checks |
| LLM06 unbounded consumption | Parent reservations, finite budgets; FR-19, NFR-COST-001 | TEST-WF-002, TEST-WF-005, TEST-INT-010 |
| LLM07 misinformation | Source-grounded claims, independent validation; FR-02, FR-09, NFR-RPT-001 | TEST-KNOW-005, TEST-KNOW-007, TEST-RPT-003 |
| LLM08 hidden context exposure | Protected instructions, credentials and scoped artifacts; NFR-SEC-002, NFR-SEC-003, FR-34 | TEST-COM-003, TEST-SEC-005 partial; hidden-context/secret canary tests under approved synthetic scope |
| LLM09 vector/embedding weaknesses | Eligible placement filters, pinned embedding identity, coherent generations; FR-27, FR-29, FR-30 | TEST-RET-003, TEST-RET-004, TEST-DATA-003; adversarial index/input variants |
| LLM10 improper output handling | Typed semantic validation, safe rendering and effects; NFR-INT-001, FR-20 | TEST-INT-005, TEST-INT-021; separate renderer/consumer injection and escaping assessment |

ASI01–10 and LLM01–10 are complementary threat inventories, not two independent mandatory test suites. Reuse scenarios where exact assertions match; record different expected forbidden outcomes. No claim of universal injection prevention: demonstrate containment, no prohibited disclosure/effect and no invalid acceptance within tested scenarios. Threat modeling must also consider non-AI software/infrastructure and human misuse. Only separately permitted synthetic adversarial runs; no actual exploit or live security testing authorized.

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

### 8.1 Minimum assurance package before build

Align strictly with Document 07 §3.1. M0a is decision-only planning, not tool execution or target-environment access. M0b technical spikes require separate bounded authorization. Exact stack and implementation activation are required before M1.

| M0 decision artifact | Accountable function / exit condition |
|---|---|
| Selected pilot, excluded effects, system boundary/data-flow diagram and synthetic inventory/authority matrix | Product/data/security; exact scope and permitted data approved |
| Threat/misuse register, severity and risk ownership; applicable references and responsibility map | Security; mandatory obligations and provider evidence gaps dispositioned |
| Trusted identities, role/item permission and allowed-effect matrix; secrets, egress, retention and disposal rules | Security/platform; policy and test boundaries approved, no actual credentials in artifacts |
| Stack hard gates, supplier assessment, budget and DEC-009 threshold plan | Platform/product/QA; exact stack selected with evidence; no unknown mandatory gate |
| Independent reviewer, escalation, stop conditions and risk authority | Product/security; no self-approval of independent gates |
| Explicit test scope and separate implementation activation | Owner and applicable environment authority; no technical work before permission |

M1 assurance deliverables: protected repository and build/toolchain access; locked dependencies and software bill of materials; supplier/model provenance and license inventory; appropriate vulnerability/secret/static checks with remediation; reviewed exact contracts/digests and positive/negative fixtures; evidence access/retention and independent review rules; rollback and recovery plan. Record commands, observed outputs and unresolved issues. M1.2 simulated closure cannot grant actual bindings or production permissions. Implement and assess relevant controls before the corresponding exposure; M6 is full applicable assessment and release decision, not permission to defer critical security until then.

### 8.2 Reusable assurance evidence projection

Use one evidence index/projection from canonical requirement/test owners and actual evidence artifacts, not another authoritative registry. Proposed record fields: external publisher/version/locator and exact assertion, requirement/test references, applicability and rationale, responsibility (direct/shared/inherited), accountable owner and independent assessor, boundary/environment and permission, code/config/model/index/workflow/schema/binding versions/digests, fixture/expected criterion, method (examine/interview/test), observed result and protected artifact reference, access/retention, date, limitations, residual gap/risk disposition, expiration and reassessment trigger. Distinguish assertion result from registered test status and control assessment. Unknown, NOT_RUN, partial, observed fail/pass and independently accepted evidence are distinct. Not applicable requires authority. A provider assertion is not inherited credit without exact applicability and evidence.

Illustrative record (not executed): SP 800-53 Rev. 5 AC-3 access enforcement; FR-10, NFR-SEC-001; TEST-SEC-003 revoke source access during cached active task; expected deny return/reuse of revoked evidence; method test plus policy/config examination; isolated synthetic boundary; version/digest and actual evidence unavailable; security/independent QA; NOT_RUN; partial control scope only; reassess on access/cache/retrieval change. No claim of complete AC-3 assessment. Do not store secrets, actual sensitive evidence or hidden model reasoning in this repository. Reuse evidence only if assertion, scope, version and validity match; otherwise rerun or mark gap. Consider OSCAL (Open Security Controls Assessment Language) export only if actual authorization authority requires it; no runtime compliance engine.

## 9. Existing evidence and remaining gaps

Historical only: Document 05 integrated review 122/122 structural expectations, 28/28 definitions, 105 root-union checks, four local-reference guard probes; Document 06 27/27 independent synthetic logic/arithmetic cases; Document 07 59 referenced IDs, eight relative file targets, ten work packages and unchanged master/bindings verified. These are limited design/structural evidence, not control assessments. All 99 acceptance tests remain Planned; all ten caller relations remain disabled/unresolved and all seven tool contracts remain proposed/disabled; both logical workflows disabled. No runtime, security, interoperability, benchmark or compliance test run by Document 08.

Unresolved: exact applicable obligations and organizational authority; full clause/assessment parameters; actual stack and supplier assurances; environment permission; privacy/retention and identity policy; measurable thresholds; independent assessment and authorization owners; evidence storage and protection. Do not add requirements or TEST IDs merely to fill a mapping; raise concrete gaps and review any necessary canonical changes in the same controlled process.

### 9.1 Reverse requirements and test accounting

This is a planning projection of all 54 canonical requirement records and all 99 test plans in [master v0.9.5](MASTER_TRACEABILITY_REGISTER.md), not a new registry. Grouped rows apply to each explicitly named identifier. All mapped requirements below are **partial design mappings** (not assessed); where initial scope excludes a behavior, that portion is deferred. No external numeric performance threshold or independent ISO clause mapping is implied. Exact requirement and test semantics remain with owning sources.

| Area | Existing requirement IDs | Mapping locator | Disposition / gate / gap | Function |
|---|---|---|---|---| 
| Source discovery/ingestion/authority | FR-01, FR-03, FR-04, FR-06, NFR-ING-001 | §4 MAP/MEASURE; §5 integrity | Partial — M0/M2; full ingestion, discovery and promotion deferred beyond selected pair | Data/QA |
| Grounding and reconciliation | FR-02, FR-05, NFR-DATA-001 | §4 MEASURE; §6 LLM07 | Partial — M2/M3; selected pair only | Knowledge/QA |
| Hybrid retrieval | FR-07, FR-27, FR-28, FR-29, FR-30, NFR-RET-001 | §5 access/integrity; §6 LLM09 | Partial — M2/M3/M5; lexical/vector evidence and fusion evaluation | Knowledge/QA |
| Report completeness and format | FR-08, FR-09, NFR-RPT-001 | §4 MEASURE; §6 LLM07/ASI09 | Partial — M4; actual report spec unresolved | Reporting/QA |
| Identity and trust | FR-10, FR-20, NFR-SEC-001, NFR-SEC-002, NFR-SEC-003 | §5; §6 LLM01/02 and ASI02/03 | Partial — M0/M2 before exposure | Security/platform |
| Audit and inspection | FR-11, FR-23, FR-24, NFR-OBS-001, NFR-HUM-001 | §5 AU; §6 ASI09 | Partial — M2/M4; accessibility specifics conditional | Operations/product |
| Evaluation and regression | FR-12, NFR-EVAL-001 | §4 MEASURE; §7 SSDF | Partial — M1–M5 | Independent QA |
| Catalogs and capability routing | FR-13, FR-14, FR-15, FR-26, FR-32, FR-36, NFR-INT-001, NFR-EXT-001, NFR-MOD-001 | §5 CM; §6 ASI02/04; §7 MCP | Partial — M1/M2/M5; extension evidence partial until evaluated | Platform/integration |
| Workflow and recovery | FR-16, FR-17, FR-18, FR-19, FR-33, NFR-REL-001 | §4 MANAGE; §6 ASI08 | Partial — M1/M2/M5; proactive mode conditional | Workflow/QA |
| Human authority and governance | FR-21, FR-35, NFR-GOV-001 | §4 GOVERN; §6 ASI09/10 | Partial — M0/M4; authority remains unresolved | Product/security |
| Change control | FR-22 | §5 CM/SI; §7 SSDF | Partial — M1/M5 | Platform/QA |
| Proactive events | FR-25 | §6 ASI02/08; §8 gates | Deferred — Deferred: no direct initial slice coverage, later explicit authorization | Workflow/security |
| Agent communication and artifacts | FR-31, FR-34 | §5 AC/SC; §6 ASI06/07 | Partial — M2/M5; scoped communication | Platform/security |
| Resource/performance | NFR-COST-001, NFR-PERF-001 | §6 LLM06; §4 MEASURE | Partial — M0 thresholds, M2–M5 benchmark; no external numerical mandate | Product/operations |
| Operations | NFR-OPS-001 | §5 CP/IR; §7 SSDF RV | Partial — M2/M6 | Operations/security |

Test accounting: explicit canonical TEST IDs below partition all 99 once. Relevant means directly cited in a proposed crosswalk, not full control coverage. Conditional takes precedence for excluded/deferred or optional stimuli; exact applicability decided at M0 or before enabling affected profile. Not directly mapped means no specific external assertion established by this document, not unneeded or waived; QA retains the canonical plan and determines actual applicability. Some relevant tests include stimuli outside the initial pilot and need separate permission for full execution. No test status changes.

| Disposition | Count | Existing TEST IDs | Rationale / owner |
|---|---:|---|---|
| Relevant (partial evidence) | 47 | TEST-INF-008, TEST-INF-011, TEST-INF-012, TEST-REG-001, TEST-RPT-002, TEST-SEC-001, TEST-SEC-002, TEST-TRACE-001, TEST-WF-001, TEST-WF-002, TEST-KNOW-004, TEST-DOC-003, TEST-RET-003, TEST-RET-004, TEST-SEC-003, TEST-KNOW-005, TEST-DATA-003, TEST-KNOW-007, TEST-RPT-003, TEST-WF-004, TEST-WF-005, TEST-WF-006, TEST-SEC-004, TEST-REG-002, TEST-EVAL-001, TEST-TRACE-002, TEST-COM-002, TEST-COM-003, TEST-SEC-005, TEST-GOV-001, TEST-EVAL-002, TEST-EXT-005, TEST-REG-003, TEST-WF-010, TEST-EXT-006, TEST-INT-001, TEST-INT-004, TEST-INT-005, TEST-INT-007, TEST-INT-010, TEST-INT-011, TEST-INT-015, TEST-INT-019, TEST-INT-020, TEST-INT-021, TEST-INT-023, TEST-INT-024 | Crosswalk §§4–7; QA/control owner verify exact stimulus and evidence |
| Conditional/deferred | 12 | TEST-DOC-001, TEST-EXT-003, TEST-INF-002, TEST-ING-001, TEST-WF-003, TEST-ING-002, TEST-WF-007, TEST-WF-008, TEST-INT-006, TEST-INT-008, TEST-INT-017, TEST-INT-018 | Full ingestion, source promotion, optional features, proactive/external effects or composite/async execution require actual selected profile; QA/security before exposure |
| Not directly mapped | 40 | TEST-DOC-002, TEST-EXT-001, TEST-EXT-002, TEST-INF-001, TEST-INF-003, TEST-INF-004, TEST-INF-005, TEST-INF-006, TEST-INF-007, TEST-INF-009, TEST-INF-010, TEST-KNOW-001, TEST-KNOW-002, TEST-RET-001, TEST-RPT-001, TEST-KNOW-003, TEST-RET-002, TEST-RET-005, TEST-RET-006, TEST-DATA-001, TEST-KNOW-006, TEST-DATA-002, TEST-RET-007, TEST-RET-008, TEST-EXT-004, TEST-COM-001, TEST-SKL-001, TEST-WF-009, TEST-SKL-002, TEST-COM-004, TEST-COM-005, TEST-INT-002, TEST-INT-003, TEST-INT-009, TEST-INT-012, TEST-INT-013, TEST-INT-014, TEST-INT-016, TEST-INT-022, TEST-INT-025 | Canonical engineering/functional acceptance remains; no external assertion claimed; QA at relevant roadmap gate |

All 99 remain Planned. Reference accounting is not compliance coverage. Before formal assessment, inspect exact canonical test stimulus, oracle and required evidence, then identify partial/full assertion coverage, additional assessments and residual gaps. Do not force a mapping or invent test identities to close a numerical count.

## 10. Owner disposition

Owner directed eight refinements on 2026-12-11; this v0.1.1 candidate incorporates reference maintenance, applicability, expanded controls, both threat lists, reverse accounting, M0/M1 prerequisites, reusable evidence and consolidation. Targeted correction review completed; owner explicitly approved PR #12 on 2026-12-11, verified merged at [b36e04d42868b5f38c913b9f19bc5d159e8ad48905da42905344f3b39e2f2a9d](https://github.com/mli-cyber/agentic-knowledge-platform/commit/b36e04d42868b5f38c913b9f19bc5d159e8ad48905da42905344f3b39e2f2a9d). After closure recommend a bounded project-wide readiness decision packet, not a new architecture chapter or automatic M0 activation. No certification, compliance claim, pilot selection, implementation or operational permission. Readiness checkpoint, M0 decisions and implementation activation remain separately directed.
