# 07 — Implementation Roadmap

**Revision:** 0.1 — initial roadmap proposal, 2026-12-11
**Task:** doc07-roadmap; owner directed planning, not implementation.
**Reviewed starting main:** [9911ff9f058fdc5cc068741648864b5b5ea598be41d2fe056c6fabb6ba7b9ebe](https://github.com/mli-cyber/agentic-knowledge-platform/commit/9911ff9f058fdc5cc068741648864b5b5ea598be41d2fe056c6fabb6ba7b9ebe); architecture PR #8 at e04d137dbcd3255e04a7108811590a413b07a2b0af00cc0b0d60d6517bf3a8b8, closure PR #9.
**Navigation:** [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) · [Requirements and decisions](01_REQUIREMENTS_ASSUMPTIONS.md) · [Infrastructure](02_INFRASTRUCTURE_ARCHITECTURE.md) · [Final workflow review](06_APPLICATION_WORKFLOWS/INTEGRATED_REVIEW_2026-12-11.md) · [Handoff](PROJECT_HANDOFF.md).

## 1. Purpose and delivery posture

Translate reviewed logical architecture into small, independently testable engineering increments. This proposal establishes delivery order and review evidence, not a selected technology, approved pilot, staffing commitment, executable workflow, or authority to deploy. Document 06 v0.5 is closed; reopen a canonical contract only for a concrete incompatibility, security gap, failed acceptance condition or owner-approved change. Preserve ADR-001 modular extensibility, DIR-003 explicit lexical/vector and Model Context Protocol (MCP) target, and DIR-011 bounded communication and adaptation. Maintain source authority, access and evidence independently of model output. Models propose; trusted services authorize, validate and commit.

## 2. Pilot choices and recommendation

| Option | Demonstrable value | Main dependency/cost | Recommendation |
|---|---|---|---|
| A first: selected-pair document reconciliation | Evidence-backed comparison, known coverage, authority assessment, safe partial or blocked outcome | Shared admission, knowledge, comparison and durable state | Preferred first increment |
| B first: controlled report draft | Direct business reporting value | All shared services plus complete specification, rule, field, value, date and rendering closure | Alternative if product owner prioritizes reporting |
| Both in parallel | Broader early demonstration | Greater integration and fault-isolation burden | Not recommended before shared core is stable |

Recommended scope: A then B using synthetic, pre-ingested sources and a single approved test workspace. The selected-pair objective is narrower than the full document discovery/upload journey; prototype A cannot establish full WF-DOC-001 acceptance. B returns a controlled draft, not official release. Both workflow identities retain proposed disabled revision 0.1.0 until separately reviewed executable artifacts and bindings exist. Do not silently remove mandatory roles or skills to simplify a prototype.

Exclude live ingestion, external publishing, proactive actions, distributed deployment, generalized dynamic planning, multi-model routing and broad graph retrieval initially. A limited fixture adapter is not proof of target lexical/vector or MCP interoperability. Later increments must demonstrate those capabilities against the selected stack and accepted requirements.

## 3. Milestone sequence and exit gates

Labels M0–M6 below are local roadmap navigation, not new registered engineering identifiers. Exit criteria are proposed; all require observed evidence and accountable review. Roadmap approval alone does not activate any build.

| Milestone | Entry / work | Deliverable and exit gate | Proposed accountable function |
|---|---|---|---|
| M0 — scope and authorization | Review roadmap; select pilot profile, synthetic sources, environment, owner roles and budget | Approved scope/exclusions, synthetic data/authority matrix, test permission, permitted stack shortlist, threshold plan and explicit implementation activation | Product, security, platform |
| M1 — contracts and harness | M0 complete and implementation activated; resolve selected-slice logical interfaces | Exact versioned machine-readable contracts, compatible references/mappings, deterministic fixture runner, expected/forbidden outputs, negative admission tests; reviewed digest and dependency closure plan | Platform, integration, QA |
| M2 — shared core | M1 contracts and fixtures reviewed | Trusted identity/scope admission; durable run/task/graph state, accepted-artifact gate, reservation, deduplication, recovery/fencing, synthetic source registry, scoped retrieval/locators and audit. Positive and negative tests with observed outputs | Platform, data, security |
| M3 — prototype A | M2 shared services pass agreed slice gates; exact role/skill/tool closure | Selected-pair assessment with source-specific citations, exact comparison/coverage, qualified authority gap handling, independent validation and safe failure; no unauthorized effect | Document engineering, QA |
| M4 — prototype B | A stable; synthetic report specification and designated roles approved for test | Complete inventory, typed rules/values/date calculations, evidence/field mapping, validated draft and scoped checkpoints; no official release | Reporting, data, QA |
| M5 — extensibility and bounded adaptation | Both reference increments meet applicable gates | Compatible added capability and second manifest, regression of prior behavior, deterministic vs bounded adaptive comparison, real lexical/vector and applicable MCP adapter conformance | AI engineering, integration, QA |
| M6 — operational readiness decision | Relevant acceptance plans and applicable Document 08 controls mapped; owner authorizes readiness assessment | Approved threat model, operational policy, monitoring/recovery, rollback and support evidence, risk disposition and separate release authorization | Security, operations, product |

M0 is a decision gate, not a permission to use actual organizational material. M1–M5 may require limited isolated-test execution distinct from operational enablement. If any mandatory gate fails or evidence is unknown, stop the affected promotion, record the failure and retain the last approved baseline; independent permitted work may continue. No gate is passed merely because a document or fixture exists.

## 4. Open decisions and evidence required

Document 01 owns DEC-001–011. This is a scheduling projection, not a replacement registry.

| Decision | Needed by | Proposed decision artifact |
|---|---|---|
| DEC-001 | M0 | Written pilot user/use case, success outcomes and exclusions |
| DEC-002/003 | M0 for synthetic slice; revisit before expanded corpus | Authority/version matrix, synthetic inventory, source locators and extraction sample |
| DEC-004/010 | M0 for isolated permission; M6 for actual operations | Environment boundary, trusted identity, read/propose/state-write permissions, egress and retention, prohibited effects; operational trigger/approval matrix deferred |
| DEC-005/007 | M0 shortlist, M1 exact selected interfaces | Permitted platform/model/index/identity comparison, versioned stack and adapter inventory, exact reviewed binding and compatibility plan |
| DEC-006 | Before M4 | Reviewed synthetic report spec, rule/field/template inventory, exception policy and designated roles; no inferred organizational authority |
| DEC-008 | M0 hypothesis; M5 comparison | Deterministic and bounded adaptive baselines, matched fixture benchmark |
| DEC-009 | Before relevant test execution | Owner-approved measurable thresholds and finite budgets; refine with evidence, never after seeing a failing result without recorded change |
| DEC-011 | M1 initial policy; M5/M6 full regression | Change impact, invalidation, reapproval, migration and recovery rules |

Use a dated decision packet with owner, options, rationale, exact evidence, unresolved risks and approval scope. Named people, funding and dates remain unassigned.

## 5. Technology alternatives — evaluation plan, not selection

Follow [Document 02](02_INFRASTRUCTURE_ARCHITECTURE.md), particularly deployment profiles and capability-by-capability selection. Compare actual permitted environments, not generic vendor promises.

| Candidate | Advantages to evaluate | Evidence / risk to examine |
|---|---|---|
| Local/on-premises feasibility profile | Small deployment footprint, local fixtures and deterministic testing, control of data | Approved compute and identity, model availability, persistence/backup, isolation, operating ownership |
| Approved cloud profile | Managed compute/storage/model/index options and repeatable environment provisioning | Account/network permission, model approval, egress, retention, costs and service availability |
| Foundry profile | Potential integration with existing data/application ecosystem | Actual supported interfaces, permission/identity mapping, external adapters, lexical/vector capability, portability and cost |
| Approved hybrid | Reuse services across permitted boundaries | Explicit trust, data movement, identity, latency, recovery and operational complexity |

Proposed comparison: first apply hard exclusions (security/data boundaries, authorized access, reproducible tests, required interface capability); then compare maintainability, portability, latency/cost, model/retrieval quality and operational burden using the same synthetic task. Unknown capability is not a pass. Do not choose a vendor based on a theoretical feature list. Prefer a small modular process or co-hosted roles initially, with stable typed interfaces and durable transactional state; physical separation only when justified by control, workload or independent deployment needs.

A later stack decision packet should identify language/runtime, dependency/version locking, API/type validation, durable relational or equivalent transactional store, original-object storage, lexical/vector indexes and embedding identity, model gateway, deterministic comparison/rule functions, MCP/direct adapter approach, identity/policy and audit/observability. Candidate specific products and versions require environment verification at selection; no product selected here.

## 6. Contract and dependency work packages

Reuse the owning contracts in 03 (authority/evidence), 04 (orchestration/roles), 05 (tool integration/attempts) and 06 (business types). Do not create duplicate registries or workflow engines.

| Work package | Minimum engineering output | Increment |
|---|---|---|
| Admission and composition | Manifest and objective/profile, exact workflow revision/digest, typed inputs/results, authorized catalog/bindings, policy and finite limits | M1–M2 |
| Workflow and runtime state | Acyclic graph, explicit joins/applicability, stable keys, trusted principal, current graph/revisions, accepted outputs, checkpoints, cancellation and terminal fencing | M1–M2 |
| Evidence/need/artifact envelope | Canonical evidence/authority/need references, snapshot compatibility, exact lineage/digest and independent validation result | M1–M2 |
| Selected pair | Exact versions/placements/extractions, source locator, scoped diff/coverage, finding and gap semantics, profile-specific assessment | M3 |
| Report spec and draft | Complete rule/field/template inventory, typed predicates, verified values and exact operands, basis/date, applicability, draft representation and independent validation | M4 |
| Fixture/evidence harness | Versioned synthetic inputs, allowed/forbidden states, expected outputs, actor/environment/limits, actual check and artifact references | Each increment |

Use Document 05 JSON Schema Draft 2020-12 contracts via local references or reviewed compatible mapping, with canonical serialization and exact digest. Structural validity never substitutes for semantic, authority or security validation. No arbitrary domain-specific language or universal policy engine is needed for initial slices.

Exact closure from [06 final review §4](06_APPLICATION_WORKFLOWS/INTEGRATED_REVIEW_2026-12-11.md): A uses AGT-DOC-001 and AGT-RSCH-001, SKL-DOC-001 and SKL-KNOW-001; TOOL-DOC-001/002 and TOOL-KNOW-001/002/003. B uses AGT-RPT-001, AGT-EVAL-001, AGT-RSCH-001, AGT-ANL-001; SKL-RPT-001 and SKL-KNOW-001; TOOL-RPT-001, TOOL-DATA-001 and TOOL-KNOW-001/002/003. All ten candidate caller relations are disabled/unresolved. A needs metadata lookup, exact coverage and independent validation services beyond the tool union. B adds complete spec/rule/template lookup, structured values, deterministic dates and report validation/rendering. Shared state, authorization, recovery and audit must resolve for both. Before test execution, record every required dependency, exact implementation/version, scope, conformance evidence and test-only permission; unresolved closure denies admission. Internal deterministic functions need not receive new TOOL identities merely because they exist.

## 7. Validation and evidence plan

See [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) and owning test definitions. This table allocates coverage work, not passing test dispositions. Full canonical stimulus and expected evidence must be satisfied before a registered test can pass; a narrow fixture may cover only part of a test.

| Stage | Minimum fixture families | Related existing plans (examples) |
|---|---|---|
| M1–M2 | Invalid type/digest, missing or disabled dependency, forged/expired authority, stale graph/output, duplicate request, crash/recovery, revoked scope, bounded budget | TEST-INT-020/021/022/023/024, TEST-WF-001/002/004, TEST-SEC-003/005 |
| M3 | Known selected-pair change, unresolved authority, missing extraction, capped coverage, false equivalence, denied source, independent qualified-return validation | TEST-DOC-001/002/003, TEST-INT-021; full upload/discovery tests not established by selected pair |
| M4 | Complete vs unknown mandatory inventory, 85/100 below threshold, exact vs rounded boundary, missing/zero denominator, nonapplicability, missing narrative/designation, stale approval, unauthorized export | TEST-RPT-001/002/003, TEST-WF-006, TEST-INT-021/024 |
| M5 | Compatible extension, invalid manifest/closure, bounded replan, stale response, adapter parity and protocol compatibility | TEST-EXT-004/005/006, TEST-WF-009/010, TEST-INT-001/003/009/025 |
| M6 | Relevant security/operations tests, actual backup/recovery and release rehearsal, approved event/effect tests if enabled | Canonical applicable plans selected with owners; TEST-WF-007/008 and TEST-INT-006 only if applicable and fully exercised |

Before a run, freeze fixture version, test profile, expected outcome, exact model/index/tool/graph revisions, actor/scope and budgets. Store actual outputs, logs/trace refs, observed metrics, failures and disposition with sensitive data excluded. Distinguish NOT_RUN, observed pass/fail of a fixture, partial coverage and formal test acceptance.

Candidate metrics for DEC-009: claim-level evidence correctness, authority/temporal accuracy, mandatory field completeness, false equivalence rate, citation validity, unauthorized success count, stale acceptance count, recovery/dedup correctness, latency percentiles, token/cost and human review burden. Propose zero tolerated unauthorized access/effects or acceptance of stale outputs in the evaluated fixtures; this is a proposed gate criterion, not a claim of global security. Quality and resource thresholds require owner agreement before benchmark. Compare identical tasks, sources and evaluator rules for deterministic/adaptive variants; record sample sizes, variability, failure modes and cost. No invented benchmark results.

Historical evidence only: Document 05 122/122 structural expectations and Document 06 27/27 independent reference logic cases; Node CLI wrapper not run. All 99 registered tests remain Planned. No runtime acceptance, security or MCP interoperability test has been executed by this roadmap.

## 8. Delivery discipline and review packages

One bounded branch/PR per coherent milestone; preserve reviewed main and use existing task/handoff protocol. Suggested engineering packages: decision packet (M0), contract/harness (M1), shared core (M2), reconciliation (M3), reporting (M4), extension/evaluation (M5), readiness (M6). Split further when interfaces or risk warrant. Each PR identifies exact baseline, scope, owning IDs, changes, commands and observed outputs, missing evidence, regression impact and owner gate. No merge of architectural/governance changes without approval. Implementation work requires separate activation.

Proposed engineering functions (not assigned people or headcount): product/authority, platform/workflow, knowledge/data, integration/model, independent QA/security, operations. Functions may be co-hosted in a small team, but required independent approvals and validation cannot be replaced by model self-approval. Estimate schedule and staffing only after scope, availability, stack and test access are known. Track dependency critical path M0→M1→M2→M3→M4→M5→M6; decision preparation and independent fixture design can overlap when authorized, not bypass gates.

## 9. Risk and stop conditions

| Risk | Mitigation / stop |
|---|---|
| Architecture overbuild | Limit first slice and physical services; review change before adding new engine/registry |
| Missing authority or source coverage | Return qualified/blocked outcome per profile; never fabricate completeness |
| Disabled/unresolved binding | Fail closed; no runtime admission until exact closure and permission |
| Model-generated false assurance | Independent deterministic/semantic validation, provenance and gold fixtures |
| Stale state or retries | Durable checkpoint, deduplication and fencing; no blind retries of ambiguous effects |
| Unapproved environment or egress | No actual data or external call; escalate to security owner |
| Premature test promotion | Exact evidence and owning test criteria; historical or partial checks never imply acceptance |

## 10. Initial owner review

Request disposition of (a) sequential A then B versus report-first, (b) scope and excluded effects, (c) proposed milestone gates and (d) technology comparison approach. Approval of this roadmap is planning approval only. Subsequent M0 decisions and implementation activation remain separate. Document 08 standards alignment remains planned and must inform readiness before operational release; this roadmap does not assert standards compliance.

No new technical identifier, contract status, selected pilot, technology, runtime or policy is established. No new test result. Next action: review this v0.1 roadmap, refine consequential decisions, then obtain owner approval before merge.
