# Document 06 — Final integrated design review

**Date:** 2026-12-11  
**Task:** doc06-review  
**Baseline:** [PR #7 merged, module v0.4.1](https://github.com/mli-cyber/agentic-knowledge-platform/commit/8bd8e391ab6a3f22f0524e2125e54f3344a216d406dfbc5d2596d18b533a97c3)  
**Candidate:** module v0.5, final integrated design disposition; owner review required before merge  
**Navigation:** [Module guide](README.md) · [Master Traceability Register](../MASTER_TRACEABILITY_REGISTER.md) · [Project state](../../PROJECT_STATE.md)

## 1. Executive disposition

Recommend **design closure with explicit implementation prerequisites**, not runtime acceptance. All thirteen topics reviewed together against 00–05 and ADR-001, following four phase reviews. The logical division of application composition, orchestration, knowledge authority/evidence, tool interfaces, business rules, independent decisions and conformance is coherent. Retain the two proposed logical workflow revisions WF-DOC-001 and WF-RPT-001 0.1.0, both disabled; retain seven agent, three skill and seven tool contracts. No new engineering identity, role, registry, engine, service deployment or workflow identity. No production or test execution authorization, pilot or actual governing specification selected. The user directed a final design review, not implementation or merge of this new candidate.

Prior phase findings remain addressed: conditional closure, unknown applicability, accepted-artifact joins, bounded replans, exact approval, snapshot compatibility, capped projections, independent qualified-output validation, attempt identity before authorization, event deduplication and isolated test permission. Six small topic clarifications are in this review package; no 03–05 schema or contract changes. Do not reopen architecture solely to elaborate deferred implementation details. Reopen only for a concrete interface incompatibility, failed acceptance condition, security/control gap or approved change of scope.

## 2. Topic-by-topic disposition

| Topic | Review result and implementation boundary |
|---|---|
| 06.00 application overview | Retain logical ownership, shared architecture, explicit modes; update historical references to proposed definitions. |
| 06.01 composition | Exact contract/manifest pinning, closure, conditional admission consistent with 04.10/05.03; clarify isolated conformance eligibility; update disabled sketches to logical revision. |
| 06.02 workflow contracts | Preserve typed edges, stable outcomes, engine ownership; clarify profile-specific predicates and terminal checkpoint fencing. |
| 06.03 interaction | Keep scoped request deduplication, factual versus decision responses and authorized progress; implementation needs durable correlation and projection. |
| 06.04 reconciliation | Preserve selected-pair narrow scope and authority assessment; clarify qualified authority-gap join; metadata/coverage validator and exact binding unresolved. |
| 06.05 shared research | Keep one bounded procedure and canonical need/claim aggregation; clarify call-subset versus full business completeness. |
| 06.06 report specification | Keep typed rules, authority/inventory/applicability, exception and template boundaries; clarify exact threshold evaluation using accepted operands rather than rounded wire percentage. |
| 06.07 controlled reporting | Keep draft-only, mandatory predicates, exact validation; actual spec lookup, value/date/validation/rendering and role closure unresolved. |
| 06.08 decisions/lifecycle | Keep independent factual input, review, waiver, exact approval and attempt authorization; release remains deferred. |
| 06.09 adaptive/event patterns | Keep bounded adaptation, mandatory invalidation independent of event enablement; future trigger/impact/notification only after scope and policy decisions. |
| 06.10 evaluation/developer guide | Keep common conformance, isolated test profile, canonical coverage mapping and strict extension proof; actual fixture suite and benchmark pending. |
| 06.11 scenarios | Keep independent synthetic scenarios A–E and negative variants; no observed workflow trace. |
| 06.12 exploration | Keep options and gates; defer expansion, propose roadmap before pilot approval. |

## 3. Final cross-document findings and corrections

| Finding | Resolution in candidate / ownership |
|---|---|
| Admission versus isolated testing | 06.01 aligns ordinary enablement with 04.10/05.03 and independently authorized isolated candidate testing in 06.10. Final VALIDATED cannot be prerequisite for obtaining the very conformance evidence; scoped test permission is not ordinary enablement. No revocation bypass. |
| Business outcome profile and terminal closure | 06.02 binds mandatory predicate evaluation to exact admitted profile; retains ordinary unmet outcomes under qualified/exception alternatives, fences closed checkpoint responses. No automatic downgrade or new state enum. 04.04/04.03 remain canonical. |
| Qualified reconciliation authority gap | 06.04 ordinary join requires accepted authority assessment; independently admitted qualified join can consume typed validated gap, not fabricated Authority response. Safe blocked status if no artifact can pass. Align 06.07. |
| Retrieval subset versus complete requirement set | 06.05 accepted COMPLETE for a call's known subset does not establish full report inventory or denominator. Reconcile stable needs under 03 §10.7 and exact 05.02 wire record. |
| Exact versus rounded comparison | 06.06 TOOL-DATA-001 wire result has verified operands and rounding metadata, not a separate unrounded percentage. Approved deterministic exact rational/decimal predicate uses verified operands; no fabricated wire field or reverse-rounding. Missing capability blocks required condition. |
| Historical documentation | 06.00/06.01 reflect proposed logical revisions and drafted topic ownership; module and entry-point checkpoints refreshed. No executable revision/digest established. |

The admission clarification applies to the same trusted path with a distinct authorized environment context; it is not a new runtime service or exception for user/model requests. Final encoding of test eligibility and lifecycle is a prerequisite in the implementation roadmap.

## 4. Missing interfaces and dependency closure

Current candidate_bindings.json has ten caller relations (seven agent roles and three skills), all disabled/unresolved. Taking the union of tool_bindings for the mandatory role/skill selections in 06.04/06.07 yields:

| Slice | Required candidate role/skill closure | Tool union | Binding map explicit missing operations |
|---|---|---|---|
| Selected pair | AGT-DOC-001, AGT-RSCH-001; SKL-DOC-001, SKL-KNOW-001 | TOOL-DOC-001/002, TOOL-KNOW-001/002/003 (5) | document metadata lookup |
| Controlled draft | AGT-RPT-001, AGT-EVAL-001, AGT-RSCH-001, AGT-ANL-001; SKL-RPT-001, SKL-KNOW-001 (Analysis may use knowledge skill under reviewed relation) | TOOL-RPT-001, TOOL-DATA-001, TOOL-KNOW-001/002/003 (5) | structured value lookup; report validation/rendering; deterministic date calculation; deterministic report validation |
| Both | 6 unique roles, 3 skills, 7 tools; excludes optional planning/change impact | all seven existing tool contracts | union above, plus common services |

These are candidate contract counts, not runtime agents or service counts. The binding map is not the complete required dependency closure. No implementation reference, binding revision, conformance, policy or environment enablement has been established for either workflow. A narrower deterministic-only profile would need reviewed definition/role changes and must not silently omit required current contracts. Implementing role behavior through a single process/model or deterministic functions is compatible if reviewed semantics and accountability are preserved.

| Interface family | Needed before first selected-pair increment | Needed for draft increment / deferred |
|---|---|---|
| Shared admission/config | Exact manifest, workflow, supported objective/profile, catalog/binding resolver; verified identity/workspace, policy, isolated-test authorization, finite budgets | Reuse; extend only for report requirements. No generic dynamic catalog service required initially. |
| Durable engine | Run/task/graph revision, accepted-result gate, reservation, deduplication, checkpoints, cancellation/fencing, recovery/audit and safe projection (04.04/06.03/06.02) | Reuse; dynamic planning and cross-run child workflows deferred. |
| Knowledge | Pre-ingested synthetic original/version/placement/extraction/locator, authority, scoped retrieval and passage, current source checks, exact metadata lookup | Reuse; structured values and governing rule evidence. Live ingestion/large corpus and source promotion deferred. |
| Reconciliation | Deterministic scoped diff and exact coverage manifest lookup, verified change/absence/relationship, compatible snapshots, assessment output validation | Reusable for later change impact; related-document discovery deferred. |
| Reporting | Not required for selected pair; no new report type or tool needed there | Full spec/rule/template artifact lookup (beyond TOOL-RPT-001 projection), typed field/value and rule inventory, validated subset arithmetic/date, claim/field/render validation, scoped draft result. Actual report policy remains open. |
| Decisions/artifacts | Minimal authorized state and assessment return, exact lineage and validator; factual clarification only as needed | Draft/checkpoint policy, required factual/designation checks, independent decisions only if selected objective requires; no official release/notification. |
| Proactive and external effects | Exclude | Dependency impact lookup, event producer/order/dedup and receipt/reconciliation adapters; separately approved future variants only. |

Resolve actual interface request/result, errors, semantic checks, version/digest, source lineage and authorization before implementing selected path. Prefer typed internal service boundaries for deterministic operations where appropriate (DEC-007); do not allocate TOOL IDs merely because a service exists. Evidence and authority remain owned by 03, execution/attempt records by 04/05, business types by 06. Physical process/storage/service separation is a later 02/07 decision.

## 5. Minimum machine-readable contract and validation increment

Recommend defining only the selected slice's executable contracts when roadmap scope/stack and fixture policy are agreed. Do not design a comprehensive workflow language or general policy engine now. Use existing Document 05 Draft 2020-12 schemas and 04/05 semantics by local references or reviewed compatible type mapping; do not duplicate source records, engine states, authorization or effect contracts. Each logical family below may share a file or typed module. A reviewed canonical serialization and exact digest must bind each executable artifact; no self-referential digest or secrets in definitions.

| Minimum contract family | Essential fields/invariants | Gate |
|---|---|---|
| Application manifest and objective routing | Exact definition/revision, supported objective and outcome profile, input/result refs, declared dependency bounds, policy/checkpoint/resource refs, independent eligibility | First increment |
| Workflow definition and graph | Stable step/outcome keys, typed mappings, acyclic initial dependencies, explicit ALL/ANY, applicability, accepted-output predicate, required/optional closure, allowed effects/limits/stop | First increment |
| Request, objective, run/task state and checkpoint linkage | Scoped key/digest, verified principal via trusted context, current revisions/graph, reserved budget, accepted result refs, valid continuation, terminal fencing | First increment; reuse 04/05 types |
| Selected-pair input, coverage and assessment | Exact version-placement/extraction/scope/category, coverage/locator/authority refs, findings and uncertainty, typed gaps, profile-specific validation | Selected-pair increment |
| Shared need/claim/artifact/validation wrapper | Existing Need/NeedState/Authority/Evidence references, stable outcome/need keys and scope, snapshot compatibility, exact artifact digest and independent validation refs | Both |
| Report spec, restricted rule/field/template and draft | Complete inventory, typed predicate operators, exact operands/basis, field/need mapping, verified source/role and applicability, representation and validation | Draft increment; do not encode arbitrary DSL |
| Fixture and observed evidence records | Fixture version and input, expected/forbidden states/results, actor/scope, test environment/limits, dependency simulation, exact artifact and observed check refs | Each increment before claiming any acceptance |

Minimum fixture bundle for implementation: selected-pair happy path and verified unresolved authority; missing extraction/capped diff/false equivalence/denied source; unknown/disabled closure and typed mapping failure; mandatory key preservation, stale graph/response and duplicate request/crash; qualified return validation and no raw unsafe output; source/access revocation. Draft increment adds exact complete vs unknown spec inventory, 85/100 below threshold, 90% nonapplicable, rounded/exact boundary, missing/zero denominator, missing narrative and designation, permitted qualified versus ordinary wait/blocked, citation/semantic/render mismatch, stale decision and unauthorized export. Map each to existing TEST-DOC-001/002/003, TEST-RPT-001/002/003, TEST-WF-004/006/007/009/010, TEST-EXT-005/006, TEST-INT-020/021/023/024/025 and TEST-SEC-003/005 as applicable; exact canonical stimulus/expected evidence must be mapped before full acceptance. Event, external effect and extension fixtures required only at their own gates, not passed by omission.

Small design reference fixture and pure calculation oracle are included under [review/reference_cases.json](review/reference_cases.json) and [review/review_reference_checks.mjs](review/review_reference_checks.mjs). They are independent of workflow engine and backend and are not final machine-readable workflow contracts or full registered tests. Reproduce from that directory with Node if available; no implementation language chosen by the script. Do not expand it into a parallel runtime or use it to assert policy, provenance or semantic validation.

## 6. Complexity control and prototype readiness

Recommend sequential increments within the initial prototype, preserving Document 00 §8's intention to demonstrate both representative tasks. This is a proposed sequence, not approved pilot selection. Start with selected-pair reconciliation (A); then reuse the shared interfaces for one synthetic controlled draft (B). Report-first is defensible if owner prioritizes the reporting result, but adds full spec/rule/value/date/render dependencies before validating the shared core. Combined all-at-once raises closure and fault-isolation burden. Do not claim the first increment proves both journeys or agentic benefit.

Use a deterministic directed acyclic graph, explicit routing, finite budget, small typed catalog, local source fixtures and controlled checkpoint/progress output. Co-host logical functions where allowed (02); one model or process may serve several roles with reviewed scope and attribution. Start with authorized pre-ingested synthetic sources, no large ingestion pipeline. Preserve source-specific citations, exact authority, access, current accepted outputs, audit/recovery and required independent decisions; these are not optional simplifications. Use reviewed deterministic operations for exact diff, arithmetic, dates, type and rule checks. Add model-assisted interpretation/research under bounded contracts and compare with the deterministic baseline (DEC-008). Do not silently change role closure or claim no model is needed for required semantic work without evaluated evidence.

Defer multi-agent dynamic team formation, generalized workflow generation, broad proactive automation/notifications, live mutation/publishing, graph database/deep retrieval variants, self-learning, distributed microservice deployment, multi-model routing and full generic rule authoring until justified by actual use and evaluation. Keep explicit lexical/vector retrieval and suitable MCP exposure in target design per DIR-003; initial fixture adapter or deterministic baseline does not fulfill that target or interoperability acceptance. Technology selection belongs to roadmap and architecture decisions; no framework/cloud/database selected.

## 7. Prerequisites and roadmap handoff

| Gate | Required decision/evidence | Owner / canonical open decision |
|---|---|---|
| Scope | Choose first user/use case, desired assessment/draft, prototype increments and excluded effects | DEC-001, product owner |
| Data/authority | Synthetic source inventory, original locators/extraction, known authority precedence and approved test fixture data/scope | DEC-002/003, reference/data owners |
| Security | Isolated test permission, verified actor/workspace, read/propose and necessary state/audit write policies, retention, no unauthorized egress | DEC-004/010, security/operations |
| Stack and integration | Compare permitted hosting/runtime, models, lexical/vector identity, deterministic stores, internal APIs vs MCP protocol/adapter; exact reviewed bindings | DEC-005/007, platform/integration |
| Reporting increment | Reviewed synthetic spec/rules/format and designation, scoped input/decision profile; no actual organizational authority inferred | DEC-006, reporting owner |
| Evaluation | Deterministic vs bounded agent benefit, gold fixtures, agreed thresholds/finite limits, actual executed evidence | DEC-008/009, evaluation/QA |
| Change/recovery | Dependency revision/invalidations, restart/fencing, reapproval/regression and current authorization | DEC-011, QA/operations |

Proposed milestone order for Document 07 to evaluate: scope/stack/security decision → exact minimal contract and isolated fixture harness → common state and knowledge services → selected-pair result with safe failure paths → controlled-draft extension with actual evidence → compatible extension proof and governed adaptation comparison. Do not operationally enable until relevant conformance and authorization. Do not use this sequence as staffing, schedule, production readiness or scope commitment.

## 8. Observed review evidence

At baseline 8bd8e391ab6a3f22f0524e2125e54f3344a216d406dfbc5d2596d18b533a97c3, GitHub readback: 13/13 topics present, v0.1.1, master links, balanced code fences and guide links. 131 unique technical identifiers referenced by topics (expanded explicit ranges/slashes) resolve against 220 master records including 99 planned tests; no unknown IDs. 32/32 distinct internal relative link file targets resolve (file existence only; not external URL/anchor validation). Nine selected Document 05 wire comparisons matched: Authority enum, NeedState enum, Coverage set, retrieval stop reasons, exact Need fields, ratio required fields, spec required payload fields and comparison/spec array caps. Binding map parsed, ten caller relations disabled, both required tool unions extracted; no resolved implementation inferred.

Actual limited independent reference execution: 27/27 expected cases matched (9 binary truth-table pairs, 3 NOT, 7 ratio threshold/invalid cases, 7 coverage cases, 1 calendar-date calculation) in JavaScript isolate. Exact same pure functions serialized to repository script; Node CLI wrapper not executed. Known 6/8 remains 75% after permitted-waiver flag; unknown/empty/unknown applicability ratio null, duplicate needs invalid, 89.96% exact vs illustrative rounded tenth differs, December 5 deadline. The oracle operates on synthetic already-assessed inputs; it does not verify source/authority, security, canonical rule engine, decimal wire schema, actual runtime or effects. Prior Document 05 122/122 structural fixture result is historical only, not rerun. No Document 06 executable workflow schema or runtime exists. No registered acceptance test passed. Baseline review branch changes and readback verified separately before PR submission. All 220 master records and 99 Planned test plans preserved.

## 9. Final gate

Recommend accepting Document 06 as **reviewed logical design, implementation not ready until explicit prerequisites are met**. Owner disposition and merge of this review candidate close doc06-review; then doc07-roadmap eligible for separate direction. No further general design expansion or repetitive phase review recommended. Revisit targeted contracts only on implementation evidence or concrete change. No new technical IDs, enabled bindings, operational authorization or selected pilot. A merged design PR is not acceptance of individual proposed FR/NFR/AGT/SKL/TOOL/WF/TEST records.
