# Document 08 v0.1 — integrated assurance review

**Date:** 2026-12-11
**Task:** doc08-standards; review only, no implementation.
**Reviewed main:** 78dc14b85d3a5913e1451171883352af6405224c1cac7af65b5c2dd234622a94
**Reviewed PR #12 head:** 83ce0f8532f039a806991330de49d15d0063bbd3e8c8d6b09085f3ad287dac45
**Navigation:** [Document 08](08_STANDARDS_ALIGNMENT.md) · [Master register](MASTER_TRACEABILITY_REGISTER.md) · [Roadmap](07_IMPLEMENTATION_ROADMAP.md).

## Disposition
Refine to v0.1.1 before owner-approved merge. No broad reopening of Documents 00–07, no control baseline, certification, implementation, environment or operational authorization. Eight refinements proposed.

1. HIGH — Reference accuracy and maintenance. Publisher checks confirm SP 800-53/53A release 5.2.0 (2025-08-27), SSDF final v1.1 with v1.2 initial public draft (2025-12-17), AI 600-1, AI RMF 1.0 with revision activity, SP 800-207, ISO catalog editions 42001/23894/5338:2023, OWASP 2026 risk lists, MCP 2026-07-28 release, JSON Schema 2020-12. Distinguish final/draft/watchlist; record exact version/date/locator/status and last check. ISO abstracts only, no licensed clause review. Revalidate specific 2025-11-25 MCP path and control/assessment objectives before normative claims. Add OWASP Agent Control Standard (ACS, publisher resource 2026-09-01) as informative watchlist; no mandatory adoption.
2. HIGH — Applicability. Separate isolated synthetic, enterprise, federal non-national-security, nonfederal CUI and classified/national-security profiles; no automatic selection. Federal candidate references SP 800-37r2, 800-53B, FIPS 199/200; nonfederal CUI 800-171/171A revision determined by applicable contract/authority, not newest publication automatically; FIPS 140-3 conditional cryptographic module requirement, not blanket product certification. National security/classified requires distinct competent authority. Record applicability rationale, governing authority/obligation, edition, boundary, direct/shared/inherited responsibility, provider evidence and gaps; no inherited credit without verification. ISO management system scope distinct from application assurance.
3. HIGH — Missing security control coverage. Add candidate IA-5/AC-2 (credentials/account lifecycle), SC-8/23 (transport/session), SC-12/13/28 (keys/crypto/data at rest), CM-7 (least functionality), SI-2 (remediation), SI-12/MP-6 (retention/disposal), SA-9/SR-4/SR-11 (external services/provenance/authenticity), SI-4/AU-12 (monitoring/audit generation), CP-4/IR-3 (exercises), conditional PT privacy controls. Map to existing requirements/tests where actual stimulus matches; otherwise mark evidence gap, owner, gate, and proposed additional assessment, not invented TEST pass or ID. Verify exact control titles and assessment objectives during refinement. Minimal synthetic profile prioritizes identity, credentials, scope/egress, dependency integrity, validation, audit and recovery. Existing 02/03/05 controls support direction; actual implementation unknown.
4. HIGH — Both OWASP 2026 lists. Agentic ASI01–10 confirmed on publisher index. Explicit LLM list confirmed: LLM01 prompt injection, 02 sensitive disclosure, 03 excessive agency, 04 supply chain, 05 data/model poisoning, 06 unbounded consumption, 07 misinformation, 08 hidden context exposure, 09 vector/embedding weaknesses, 10 improper output handling. Map each to canonical controls, test plans and gaps; distinguish direct/indirect injections, scoped retrieval and embedding-space attacks, secrets/context exposure, safe rendering/output handling, model supplier and data poisoning, resource budgets and human overtrust. No test duplication where same scenario/evidence suffices; verify containment and forbidden outcomes rather than claiming prompt injection prevention. Synthetic adversarial tests only when separately authorized.
5. HIGH — Traceability. Actual parse: 54 canonical requirements (36 FR, 18 NFR), 33 explicitly referenced by v0.1; 21 absent: FR-01/03/04/05/06/07/08/13/15/16/17/24/25/28/29/30/32 and NFR-COST-001/EXT-001/ING-001/PERF-001 (expanded full IDs in canonical register). 43 of 99 planned tests explicitly referenced. 81 explicit internal IDs all resolve; slash shorthand not fully expanded in this count. These are reference counts, not control coverage or compliance. Add reverse coverage view of all 54 requirements with mapped/partial/deferred/no direct mapping and rationale/owner/gate; classify 99 tests as relevant/conditional/not directly mapped, do not force all to map. Use exact canonical stimulus and expected evidence, not ID presence. Examples: ingestion deferred, report format FR-08 M4, hybrid retrieval FR-28–30 M2, performance/cost M0 thresholds and M2–M5 evidence. No new technical IDs unless actual gap requires separately reviewed canonical change.
6. HIGH — Minimum M0/M1 assurance package. M0a decision-only: pilot/boundary and data-flow diagram, synthetic inventory, threat/misuse register, identity/role and allowed-effect matrix, egress/retention/secrets policy, applicability and responsibility decisions, supplier/stack hard gates, independent reviewer, thresholds and residual risk owners. M0b separate scoped authorization before any target-environment experiment. M1 starts only after exact stack/implementation activation; protected repo/build, lockfile/SBOM, vulnerability/secret checks, fixture/evidence rules, exact contracts, negative admission, rollback/recovery plan. M1.2 simulated closure never bypasses actual bindings. Full applicable assessment at M6, but applicable security controls must be implemented and assessed before affected exposure, not all postponed to M6. No actual data, live security testing or release authorized.
7. HIGH — Evidence management. One evidence index/projection keyed by existing test/requirement and external version/control, not new authoritative registry. Include exact assertion, applicability, assessment method (examine/interview/test), environment, versions/digests, evidence reference/access/retention, assessor/date, result, limitations, residual risk, expiration/change triggers. Distinguish test result from control assessment, inherited from shared/direct, not applicable from unknown, partial evidence from accepted. Add worked example (revocation test supports AC-3 only partially); reuse evidence only when boundary/version/assertion match, protect evidence itself; do not store secrets or hidden reasoning. Consider OSCAL export only if required by actual authority; no extra runtime compliance engine.
8. MEDIUM — Complexity and project consistency. Retain a single consolidated Document 08 and one crosswalk/evidence model; NIST AI RMF primary organizing lens, SSDF/zero trust/security controls engineering overlays, OWASP threat model, ISO themes optional, normative protocol profiles selected independently. Separate actual compliance work from synthetic prototype. After approval, recommend bounded project-wide implementation-readiness decision packet rather than new broad design chapters. No automatic M0 activation.

## Cross-document consistency
Targeted readback: 00 §10 explicitly standards-informed not compliance; 01 requirements remain proposed and decisions open; 02 identity/resource boundaries and secrets/transport controls; 03 placement-level access, authority independent from relevance, retention and source provenance; 04 module logical roles, bounded execution and collaboration (module index reviewed, not full subdocument re-review); 05.06 HTTP audience/token/egress and local stdio isolation; 06 final review mandatory closure, independent validation and isolated test permission; 07 M0a/M0b/M1/M2/M6 ordering; 08 proposed crosswalk. No material contradiction found in reviewed sections; gaps are mapping, assessment detail and explicit applicability, not permission to reopen architecture. Clarify 08 M0/M1 gate wording against 07; never treat audit as logging secrets or hidden reasoning.

## Public sources checked
- https://csrc.nist.gov/news/2025/nist-releases-revision-to-sp-800-53-controls
- https://csrc.nist.gov/pubs/sp/800/53/a/r5/final
- https://csrc.nist.gov/pubs/sp/800/53/b/upd1/final
- https://csrc.nist.gov/Projects/ssdf/publications
- https://csrc.nist.gov/pubs/sp/800/218/a/final
- https://csrc.nist.gov/pubs/sp/800/207/final
- https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10
- https://airc.nist.gov/airmf-resources/airmf/
- https://doi.org/10.6028/NIST.AI.600-1
- https://www.iso.org/standard/42001
- https://www.iso.org/standard/77304.html
- https://www.iso.org/standard/81118.html
- https://genai.owasp.org/top-10-for-llm-applications-2026/
- https://genai.owasp.org/agentic-applications-2026/
- https://genai.owasp.org/resource/agent-control-standard-acs/
- https://blog.modelcontextprotocol.io/posts/2026-07-28/
- https://json-schema.org/draft/2020-12/
- https://csrc.nist.gov/pubs/sp/800/37/r2/final
- https://csrc.nist.gov/pubs/sp/800/171/r3/final
- https://csrc.nist.gov/News/2024/updated-security-requirements-for-protecting-cui
- https://csrc.nist.gov/pubs/fips/199/final
- https://csrc.nist.gov/pubs/fips/200/final
- https://csrc.nist.gov/pubs/fips/140-3/final

Publisher pages/indices and catalog metadata checked, not full licensed standards, full control clauses, or every normative protocol requirement. No actual applicability determination or control assessment.

## Evidence and next gate
Main/head verified; PR #12 open/mergeable at reviewed head. Parsed master and candidate for counts above; ASI01–10 present. No runtime/schema/security/compliance tests executed; all 99 acceptance tests remain Planned. Recommend owner direction to incorporate eight refinements in v0.1.1, then targeted correction review and separate merge approval. No implementation or technical experiment activated.

## v0.1.1 correction review — 2026-12-11

Owner directed all eight refinements without merge or implementation authorization. Corrected document commit 4ddce0fb678c0ac97c229381eae38061479ed44f8d8be3aa0bee9e4bd160ed87. Findings 1–2 and 8 addressed in §2.1 and §10; 3 in §5.1; 4 in §6.1; 5 in §9.1; 6–7 in §§8.1–8.2. Actual readback: reverse accounting contains exactly 54 unique canonical requirement IDs and 99 unique test IDs, no omissions or duplicates; 47 relevant, 12 conditional, 40 not directly mapped; 158 distinct explicit internal IDs resolve (slash shorthand not expanded); ASI01–10 and LLM01–10 each present once; six relative file targets resolve (not external URLs/anchors). Master and candidate binding blobs identical to main; all ten caller relationships disabled/unresolved, all nested tool entries disabled. No runtime, schema, security, compliance or normative clause assessment run; publisher verification inherited from integrated review, not repeated. Full test semantics remain canonical; grouped mappings and applicability are proposed, not complete normative coverage. Recommend approval as assurance planning baseline only. M0 readiness packet and implementation remain separately directed.
