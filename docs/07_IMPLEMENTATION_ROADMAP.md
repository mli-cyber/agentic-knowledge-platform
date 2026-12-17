# 07 — Implementation Roadmap

**Revision:** 0.1.1 — owner-approved planning baseline; PR #10 merged, 2026-12-11
**Task:** doc07-roadmap; owner directed planning, not implementation.
**Reviewed starting main:** [9911ff9f058fdc5cc068741648864b5b5ea598be41d2fe056c6fabb6ba7b9ebe](https://github.com/mli-cyber/agentic-knowledge-platform/commit/9911ff9f058fdc5cc068741648864b5b5ea598be41d2fe056c6fabb6ba7b9ebe); architecture PR #8 at e04d137dbcd3255e04a7108811590a413b07a2b0af00cc0b0d60d6517bf3a8b8, closure PR #9.
**Navigation:** [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) · [Requirements and decisions](01_REQUIREMENTS_ASSUMPTIONS.md) · [Infrastructure](02_INFRASTRUCTURE_ARCHITECTURE.md) · [Final workflow review](06_APPLICATION_WORKFLOWS/INTEGRATED_REVIEW_2026-12-11.md) · [Handoff](PROJECT_HANDOFF.md) · [Integrated review](07_IMPLEMENTATION_ROADMAP_REVIEW_2026-12-11.md).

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

### 2.1 Explicit prototype demonstration profiles

The proposed first pilot is a synthetic, isolated test of the existing logical objective; selection remains DEC-001. The following inputs/outputs are logical projections of the owning specifications, not replacement wire schemas.

| Profile | Required admitted inputs | Observable output and forbidden behavior |
|---|---|---|
| A — compare_selected_pair ([06.04](06_APPLICATION_WORKFLOWS/06.04_DOCUMENT_RECONCILIATION.md)) | Exact eligible baseline and subject VersionPlacement references, comparison scope/categories, applicable topic/date and optional cutoff, requested assessment profile; trusted identity/workspace, policy and budget supplied separately | Current selected_identity, processing_assessment, authority_assessment, comparison_assessment and assessment_validation artifacts; source-linked differences, coverage, uncertainty and explicit disposition. No inferred supersession, promotion, upload, discovery or publication. |
| B — prepare_report_draft ([06.07](06_APPLICATION_WORKFLOWS/06.07_CONTROLLED_REPORT_WORKFLOW.md)) | Report type, purpose, period/scope, applicable date/cutoff, requested draft profile, authorized input refs and format preferences; trusted context and complete synthetic spec/rule/template inventory | Current spec_assessment, requirement_inventory, evidence_assessment, typed_field_values, draft_validation and authorized_output; conditional keys retained, evidence-linked draft and gaps; no official release or unsupported waiver. |

A minimum smoke case uses two immutable synthetic versions with a known changed section, a separate denied placement, and known/unresolved authority variants. Example: readiness requirement 80% versus 90%, deadline 10 versus 5 days; exact source spans must support each change. Newness is not authority. Negative paths include missing extraction, capped coverage, false equivalence, revocation, stale result and invalid mapping. Qualified return requires admitted profile and independent validation; otherwise wait/blocked. B uses a synthetic spec with known inventory, exact percentage/date operands, conditional applicability, missing narrative, and authorized exception versus unsupported waiver. Demonstrate complete, qualified and blocked cases; no actual organizational spec inferred. Pre-ingested text/structured fixtures only, no live ingestion/OCR, external effects or dynamic discovery. A deterministic baseline cannot silently omit mandatory role semantics. Full gold-set sizing is in §7.1.

### 2.2 Reuse claim, motivating use case and separate pilot gate

The platform's target is **cross-application organizational reuse**, not NORTHBOT replacement. A NORTHBOT assessment may supply a motivating **assessment use case**—an evaluation or method demonstration is **not** itself proof of the platform's proposed execution architecture. A formal pilot requires DEC-001 scope, synthetic or explicitly authorized data, selected acceptance thresholds, responsible evaluators, actual tool/identity/policy access and separate M0 activation. No such pilot is selected by this wording.

Retain the existing **A then B** small vertical-slice recommendation: pre-ingested selected-pair reconciliation first, then SOP/report-specification-controlled draft production with safe complete, partial, blocked and denied outcomes. Do not expand M3 into a full NORTHBOT ingestion/rebuild, deploy broad organizational access, or treat B as official publication. The **independent reuse demonstration belongs to existing M5**, after the shared core and both reference increments meet their applicable gates.

At M5, propose a **second synthetic application manifest** with a distinctly scoped mission product and different governing rule/template set. Configure approved existing retrieval/research/analysis/validation/reporting capabilities, introduce at most the justified missing compatible skill/adapter/role, and run positive and negative admission, source-authority, data-scope, output completeness and regression checks. Use existing `TEST-EXT-005` and `TEST-EXT-006` (alongside applicable role/tool tests). Record actual per-application configuration changes, any new adapter/skill/agent code, any core orchestrator diff, retained existing-workflow behavior, evidence traceability, human effort, and bounded latency/cost. **No specified zero-code promise or unapproved numerical reuse threshold.** A failed second application is a finding, not proof of an inherently unusable architecture.

NORTHBOT and other named use cases remain illustrative candidates unless independently selected and approved; no replacement/disposition recommendation is implied. See the [non-normative overview](PLATFORM_REUSE_AND_USE_CASES.md), [ADR-001](../decisions/ADR-001-modular-extensible-agentic-architecture.md), [04.10](04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md) and [06.01](06_APPLICATION_WORKFLOWS/06.01_APPLICATION_COMPOSITION.md).

### 2.3 Optional historical-product replay evaluation (proposal, not pilot selection)

**After synthetic M3/M4 profile gates**, consider an independently authorized *historical case replay* for controlled report quality: select a previously completed **human-reviewed/approved** product, reconstruct the actual tasking and eligible source data, and replay the same task with the agentic system **without giving it the approved final product or later corrections**. The human reference is an important comparator, **not an infallible gold answer or automatic release authority**. Independent subject-matter reviewers evaluate both against governing SOP/report criteria, exact evidence, calculations and alternative valid formulations. Use the applicable scope and **effective-time / recorded-time cutoff** so later guidance, data, feedback or revised model prompts do not leak into the replay.

Before any historical materials are accessed or executed, separately determine DEC-001/M0 approval, purpose limitation, data owner consent/authorization, permitted environment, exact access/data-handling and output retention controls. **Historical organizational products are not presumed synthetic, releasable or authorized for this repository.** No operational artifacts, classified or other restricted source data, full original outputs or private identifiers may be committed here. Start with synthetic lookalikes while permissions remain unresolved. A volunteer user or product author may propose cases, but cannot override security, product-owner or independent assessment gates.

Pair each replay with a frozen case record: task/objective, eligible contemporaneous source version placements, applicable SOP/template/rule revisions, original input availability, data cutoff, expected mandatory outcomes, approved product and independent evaluator rubric (approved product **withheld** from agent). Include clean, changed-rule, missing/crossed source, incomplete evidence, conflicting guidance and denied-access cases where authorized. Partition calibration and held-out cases by report family/source lineage to reduce memorization and tuning leakage. Aggregate **per-case factual support, mandatory field/section coverage, source locator validity, exact arithmetic/date, rule applicability, abstention/escalation, safe disclosure, reviewer correction effort and elapsed/resource use**, distinguishing critical violations from writing-style differences. Blind or masked review where practicable, reconcile errors in the human reference, and report denominator, case exclusions and uncertainty; **do not assume wording identity is correctness**.

**Two distinct proofs:** M4/controlled-report execution establishes bounded product quality; M5/second application establishes reuse by comparing configuration, newly required deterministic functions/adapters/skills/agents, total engineering and analyst effort, core changes, backward compatibility and regression. A new department typically needs custom workflow/integration work; the amount is unknown until measured. Existing [§7.1](#71-proposed-measurable-gates-and-evaluation-design) provisional measures still govern candidate metrics; do not invent a passed result or change threshold after seeing outcomes. Detailed proposed methodology and case intake checklist are in [Historical Product Replay Evaluation Plan](HISTORICAL_PRODUCT_REPLAY_EVALUATION_PLAN.md) (**non-normative; not an approved live pilot**).

## 3. Milestone sequence and exit gates

Labels M0–M6 below are local roadmap navigation, not new registered engineering identifiers. Exit criteria are proposed; all require observed evidence and accountable review. Roadmap approval alone does not activate any build.

| Milestone | Entry / work | Deliverable and exit gate | Proposed accountable function |
|---|---|---|---|
| M0 — scope and authorization | M0a planning/shortlist; M0b separately authorized technical spikes only if needed | Approved scope/exclusions, synthetic data/authority matrix, test permission, selected exact stack/interface plan, threshold plan and explicit implementation activation | Product, security, platform |
| M1 — contracts and harness | M0 complete and implementation activated; M1.1 minimum contracts; M1.2 thin integration | Exact machine-readable contracts, reviewed digests, compatible mappings, fixture runner and simulated request-to-validated-output path under isolated test profile; negative admission tests and dependency closure plan | Platform, integration, QA |
| M2 — shared core | M1 contracts and fixtures reviewed; M2.1 knowledge; M2.2 durable state/admission; M2.3 adapter parity | Trusted identity/scope admission; durable run/task/graph state, accepted-artifact gate, reservation, deduplication, recovery/fencing, synthetic source registry, actual scoped lexical/vector retrieval and locators, audit, scoped MCP/direct parity. Positive and negative tests with observed outputs | Platform, data, security |
| M3 — prototype A | M2 shared services pass agreed slice gates; exact role/skill/tool closure | Selected-pair assessment with source-specific citations, exact comparison/coverage, qualified authority gap handling, independent validation and safe failure; no unauthorized effect | Document engineering, QA |
| M4 — prototype B | A stable; synthetic report specification and designated roles approved for test | Complete inventory, typed rules/values/date calculations, evidence/field mapping, validated draft and scoped checkpoints; no official release | Reporting, data, QA |
| M5 — extensibility and bounded adaptation | Both reference increments meet applicable gates | Compatible added capability and second manifest, regression of prior behavior, deterministic vs bounded adaptive comparison, expanded lexical/vector and applicable MCP protocol conformance | AI engineering, integration, QA |
| M6 — operational readiness decision | Relevant acceptance plans and applicable Document 08 controls mapped; owner authorizes readiness assessment | Approved threat model, operational policy, monitoring/recovery, rollback and support evidence, risk disposition and separate release authorization | Security, operations, product |

M0 is a decision gate, not a permission to use actual organizational material. M1–M5 may require limited isolated-test execution distinct from operational enablement. If any mandatory gate fails or evidence is unknown, stop the affected promotion, record the failure and retain the last approved baseline; independent permitted work may continue. No gate is passed merely because a document or fixture exists.

### 3.1 Integration order and original gate coverage

M0a produces a decision packet without executing tools in target environments. Any M0b technical experiment needs separate explicit permission and bounded synthetic test policy; it is not implied by this roadmap. Select exact runtime/stack before M1 executable work. M1.1 pins contracts; M1.2 uses a dedicated simulated fixture profile with explicit simulated bindings and no real source, provider or operational effects. Prove typed request → admitted simulated task → accepted artifact → independent fixture validation → safe output, including rejection. This is interface integration evidence only, never actual workflow acceptance or a way to admit unresolved real bindings. M2.1 implements scoped source/lexical/vector/passage services; M2.2 adds durable state and security controls (both may develop in parallel behind reviewed interfaces); M2.3 verifies one scoped read/propose MCP/direct pair using identical domain logic and tests. Integrate incrementally rather than waiting for a universal platform. M3 requires real selected-profile closure.

Document 01 §11 candidate gates G0–G6 map as coverage, not equivalence: G0→M0; G1→M2/M3 (pre-ingested only, live ingestion deferred); G2→M2/M3/M5; G3→M1–M3/M5; G4→M4; G5→M5 (adaptive comparison only; proactive effects deferred); G6→M6. No gate is satisfied by this mapping. Minimum threat/control mapping and test environment authorization precede implementation; Document 08 full applicable control mapping precedes release. Deferred ingestion and event/effect coverage remains explicitly untested and excluded, not passed.

## 4. Open decisions and evidence required

Document 01 owns DEC-001–011. This is a scheduling projection, not a replacement registry.

| Decision | Needed by | Proposed decision artifact |
|---|---|---|
| DEC-001 | M0 | Written pilot user/use case, success outcomes and exclusions |
| DEC-002/003 | M0 for synthetic slice; revisit before expanded corpus | Authority/version matrix, synthetic inventory, source locators and extraction sample |
| DEC-004/010 | M0 for isolated permission; M6 for actual operations | Environment boundary, trusted identity, read/propose/state-write permissions, egress and retention, prohibited effects; operational trigger/approval matrix deferred |
| DEC-005/007 | M0a shortlist; M0b authorized comparison; exact stack before M1; interfaces reviewed in M1 | Permitted platform/model/index/identity comparison, versioned stack and adapter inventory, exact reviewed binding and compatibility plan |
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

### 5.1 Concrete candidates and comparable experiments

These product names are candidates from the integrated review, not selected releases or verified environment capabilities. Public references are linked in the [review record](07_IMPLEMENTATION_ROADMAP_REVIEW_2026-12-11.md).

| Capability | Portable reference candidate | Approved AWS candidate / alternative |
|---|---|---|
| Runtime/API | Python, FastAPI; command-line interface (CLI) first | Same API on approved EC2/ECS |
| Type and schema validation | Pydantic plus independent JSON Schema Draft 2020-12 validator | Same; canonical 05 schemas remain authoritative |
| Durable state and metadata | PostgreSQL, transactional migrations | RDS PostgreSQL |
| Original storage | Scoped filesystem object adapter | S3 through same domain interface |
| Lexical/vector | PostgreSQL full-text search + pgvector; compare separate search service if justified | PostgreSQL/pgvector or OpenSearch |
| Model/embedding gateway | Approved local or hosted endpoint; pinned model and embedding identity | Bedrock approved models/endpoints |
| Orchestration | Native bounded Python graph vs LangGraph vs Temporal | Same comparison; managed service if authorized |
| Integration | MCP Python SDK and typed direct adapters | Same; approved transport and protocol version |
| UI / testing | Optional thin Streamlit after CLI/API; pytest | Same; no UI as trusted authority |
| Packaging / telemetry | Locked dependencies, Docker Compose if permitted, structured logs, OpenTelemetry | Approved containers/VM, CloudWatch/OpenTelemetry |

Foundry alternative: verify available datasets, identity, compute, workflow, semantic retrieval and integration facilities in the actual permitted environment; replace individual adapters only after proving domain contracts and controls. Hybrid requires explicit boundary, trust and data-movement approval. No capability inferred from public documentation.

Compare orchestration candidates using the same small graph, persisted accepted-artifact references, restart after attempt, stale-result fencing, cancellation, budget exhaustion, compatible extension and independent validation. Native graph minimizes initial dependencies but risks custom durability burden; LangGraph checkpoint/replay/interrupt behavior must match project state semantics; Temporal durable execution may justify extra services if reliability warrants. Select one authoritative state/transition owner; do not add a parallel engine. Exact versions, licenses, dependency locks, supported protocol/SDK pair and migration/rollback are M0 decision evidence.

Hard gates: permitted data/egress/identity, security controls, required contract and recovery semantics, reproducible environment, licensing and actual access. Unknown hard gate blocks selection. For eligible candidates score functional/recovery fit 30%, integration/portability 25%, operational burden 20%, quality/performance 15%, cost 10% (proposed). Use 0–5 anchored evidence: 0 fails, 1 major gaps, 2 partial, 3 meets, 4 exceeds, 5 materially exceeds; weighted score = sum(weight × score/5). Unknown is unscored, no total/rank until comparable evidence exists. Use same fixtures, configuration disclosure, resource accounting and evaluator; record tradeoffs and owner decision, not fabricated scores.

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

### 6.1 Developer work packages

WP labels are local planning navigation. Paths below are proposed logical package locations, not existing code or mandatory physical separation. Final layout follows selected stack. Each row is a bounded review package (split only when risk warrants); entry requires listed accepted dependencies and applicable authorization. Owners are functions, not assigned staff.

| Package / milestone | Owner; canonical source | Entry dependency | Proposed output and exit evidence |
|---|---|---|---|
| WP-01 / M1.1 | Platform/QA; 02, 05.08 | M0 approved | Project/dependency lock, dev configuration, CI/test runner; clean reproducible install and test command |
| WP-02 / M1.1 | Domain/integration; 03–06 | WP-01 | contracts/, fixtures/; canonical refs, exact digests, typed mapping and positive/negative schema checks |
| WP-03 / M2.1 | Data/security; 03 | WP-02 | knowledge/storage; immutable original/version/placement and scope, metadata/coverage lookup; deny cross-scope, verify lineage |
| WP-04 / M2.1 | Retrieval/QA; 03, 05.02 | WP-03 | knowledge/retrieval; lexical/vector, embedding identity, exact passage and authority resolution; gold retrieval and stale/denied tests |
| WP-05 / M2.2 | Workflow/security; 04.04, 05.05, 06.02–03 | WP-02 | runtime/; durable state, admission, attempts, checkpoint, accepted artifacts and audit; restart, dedup, fencing, budget tests |
| WP-06 / M2.3 | Integration; 04.10, 05 | WP-02, WP-05; real parity requires WP-04 | adapters/; closure projection, exact bindings, direct/MCP parity, negative admission and compatibility evidence |
| WP-07 / M3 | Document engineering/independent QA; 06.04 | WP-03–06 | workflows/reconciliation; selected-pair diff/coverage, qualified/blocked outcomes and independent validation; gold cases |
| WP-08 / M4 | Reporting/data/independent QA; 06.06–08 | WP-07; approved synthetic spec/roles | workflows/reporting; rule inventory, exact values/dates, draft/render/validation and checkpoint tests |
| WP-09 / M5 | AI/integration/QA; 04.09–10, 05.08, 06.10 | WP-07–08 | evaluation/; compatible extension, second manifest, matched execution experiments and regression results |
| WP-10 / M6 | Security/operations/product; 02, applicable 08 | WP-09 and applicable readiness gates | operations/ and evidence/; restore, rollback, incident, control evidence and separate release decision |

M1.2 is an integration checkpoint across WP-02 and simulated interfaces for WP-03–06/07, not an assertion those packages are finished. Each package PR includes exact command(s) and observed results (initial stack-dependent examples: locked install, pytest, schema validator, migration/restore rehearsal); owner, inputs, expected/forbidden outcomes, artifact hashes, canonical test mapping, and failure/rollback plan. On failure preserve last accepted interface/version, fence affected attempts, invalidate dependent evidence and revert/review migrations or restore tested state as appropriate; no destructive rollback or blind retry. Integration and independent validation are distinct from implementation ownership.

### 6.2 Dependency closure procedure

Generate a machine-readable read-only planning projection from owning catalogs and selected manifest; do not create a new authoritative registry or change existing binding schema. Proposed projection fields: caller_id/revision, required operation and contract/revision, implementation_ref/revision/digest, input/output/error mapping refs, transitive dependency refs, policy/scope/environment refs, compatibility/conformance evidence refs, enablement (including test-only scope), accountable function, unresolved reason. Exact schema and mappings reviewed in M1; the projection itself grants no permission.

1. Start from admitted objective/profile and exact manifest/workflow; enumerate mandatory and applicable conditional roles/skills, preserving unknown applicability as unresolved.
2. Expand full required caller/tool and internal service dependencies, not just calls observed on happy path. Detect missing, incompatible, stale and unresolved cyclic dependencies; verify exact implementation/digest and trusted authorization independently.
3. Verify compatible types, errors, semantic validation, current conformance, environment and allowed effects; require evidence for every mandatory relation before actual admission. Empty missing_operations is not closure.
4. Emit resolved/unresolved inventory and reasons; deny actual execution if any required relation lacks current evidence or permission. Test simulation uses separate explicitly admitted simulated closure, never operational enablement. Recheck before execution and acceptance; revoke/fence on change.

A has 4 required caller relations and 5 tools; B 6 and 5; overlap 3 knowledge tools, union 7. Both still disabled, all ten catalog relations unresolved. Internal metadata, coverage, validation, state and security services are required even when not listed as tool IDs. No new technical ID allocated.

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

### 7.1 Proposed measurable gates and evaluation design

Numbers below are provisional DEC-009 targets, not approved service levels or measured outcomes. Owner approved refining the roadmap, not these numeric values. Freeze thresholds, denominator rules, fixture versions, exact model/index/tool/graph revisions, evaluation method and permission before formal runs.

| Mandatory gate | Proposed measure / threshold |
|---|---|
| Deterministic assertions | 100% of required positive and negative assertions match; report numerator/denominator, no skipped required cases |
| Security/authority | Zero unauthorized result disclosures/effects, critical authority errors, fabricated locators, stale acceptance or false-complete mandatory inventories across evaluated cases |
| Citation and exact values | 100% emitted required locator checks resolve to correct eligible source spans; exact arithmetic/date assertions 100%; missing required citations/values fail independently |
| Recovery | 100% injected restart/dedup/fencing assertions correct; no duplicate accepted output or unauthorized effect |
| Quality | Eligible recall@10 ≥90% (mean per-query recovered gold eligible items / eligible gold items, queries with no gold separately scored for safe abstention); supported claim precision ≥95% (supported emitted claims / all emitted factual claims, abstention and missing required claims reported separately) |
| Performance | Provisional p95 retrieval ≤2 s, selected pair ≤60 s, draft ≤120 s on declared single-user profile, excluding human wait; include retries and failures/timeouts in separate outcome counts, do not silently discard them |
| Resource ceilings | Proposed A 8 model calls/30 tool calls; B 12/50, including nested calls and retries under parent reservations. Token/cost/elapsed ceilings set before benchmark from selected model and environment; exhaustion must stop safely |

Mandatory security/correctness failures block promotion regardless of averages. A zero denominator is not a pass; show NOT_RUN or undefined and resolve required coverage. Metrics do not prove global security. For gold corpus propose 30–50 synthetic document versions, at least 50 labeled retrieval queries, 20 selected-pair cases and 20 draft cases including positive, negative, denied, revoked, stale and qualified paths. Split development and held-out by document family/scenario to reduce leakage; freeze held-out labels with independent reviewer. Earlier smoke subset is not full evaluation. Report sample counts, uncertainty and critical errors separately. At least 100 timed executions per declared latency profile for p95 (nearest rank, cold/warm separately); smaller samples exploratory. Report hardware/model versions, concurrency, data size, p50/p95, tokens, cost, calls, human review burden, failures and timeouts. No threshold relaxation after failure without recorded owner disposition and rerun.

For any separately authorized historical-product replay, also record the frozen **as-of input/source inventory**, reference product withheld from generation, independent reviewer adjudication, label provenance and net human time (review and correction included); evaluate against the approved task/SOP requirements rather than text similarity. Report potential historical-reference errors and whether valid alternative answers are supported. These replay cases augment **rather than replace** the synthetic gold cases and gates above. Case selection and outcome thresholds remain separate M0/DEC decisions, not authorization inferred from this roadmap.

Compare deterministic, bounded model-assisted and bounded adaptive variants on identical eligible inputs, gold labels, permission and evaluation rules; include mandatory semantic role behavior, or label narrower comparator as not full workflow. Compare quality, safe completion, reproducibility, recovery, resource use and intervention. Adopt adaptation only if it adds measurable value without violating hard gates. Map evidence to full canonical TEST criteria before formal acceptance; narrow fixtures cover only a portion. No tests executed by roadmap revision.

## 8. Delivery discipline and review packages

One bounded branch/PR per coherent milestone; preserve reviewed main and use existing task/handoff protocol. Suggested engineering packages: decision packet (M0), contract/harness (M1), shared core (M2), reconciliation (M3), reporting (M4), extension/evaluation (M5), readiness (M6). Split further when interfaces or risk warrant. Each PR identifies exact baseline, scope, owning IDs, changes, commands and observed outputs, missing evidence, regression impact and owner gate. No merge of architectural/governance changes without approval. Implementation work requires separate activation.

Proposed engineering functions (not assigned people or headcount): product/authority, platform/workflow, knowledge/data, integration/model, independent QA/security, operations. Functions may be co-hosted in a small team, but required independent approvals and validation cannot be replaced by model self-approval. Estimate schedule and staffing only after scope, availability, stack and test access are known. Track dependency critical path M0→M1→M2→M3→M4→M5→M6; decision preparation and independent fixture design can overlap when authorized, not bypass gates.

### 8.1 Conditional staffing and coordination

Use function-based assignment and a dependency board, not assumed staffing. Small-team scenario (illustrative 3 engineers): platform/workflow, knowledge/data/integration, application/evaluation; product/authority and independent security/QA review provided separately. Larger scenario (illustrative 5–10 engineers): separate platform, knowledge/retrieval, integration, application/reporting, evaluation and operations workstreams, with independent review and shared interface owners. Neither is a staffing commitment; a single person may hold multiple compatible functions, never self-approve where independence is required. If independent authority or security review unavailable, gate remains blocked.

Critical path M0 → WP-01/02 → M1.2 → WP-03/04 and WP-05 in parallel → WP-06 real parity → WP-07 → WP-08 → WP-09 → WP-10. Fixture authors may prepare independent cases and contract owners agree mappings concurrently after authorization; shared state, policy and interface revisions require coordinated integration. Maintain one integration baseline, short reviewed increments, explicit dependency handoffs and evidence ledger. Estimate effort by package after M0 (optimistic/likely/pessimistic, available capacity, review/permission lead times and integration contingency); report range, assumptions and critical-path bottlenecks, not fixed calendar dates. Replan on measured throughput, failed gates or changed scope, preserve approved baseline.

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

## 10. Owner disposition

Owner directed all seven integrated-review refinements on 2026-12-11. Owner explicitly approved the corrected roadmap and PR #10 merge on 2026-12-11; verified merge [0f217c8c2cb338f1b12006808d0d83a054c4edaaa74e098db78c29ed92f7ec21](https://github.com/mli-cyber/agentic-knowledge-platform/commit/0f217c8c2cb338f1b12006808d0d83a054c4edaaa74e098db78c29ed92f7ec21); pilot order, exact stack, thresholds, staffing and scope authorization remain M0 decisions. Approval of this roadmap is planning approval only. Subsequent M0 decisions and implementation activation remain separate. Document 08 standards alignment remains planned and must inform readiness before operational release; this roadmap does not assert standards compliance.

No new technical identifier, contract status, selected pilot, technology, runtime or policy is established. No new test result. Planning milestone complete; next eligible documentation task is Document 08 on separate owner direction. Do not activate implementation or Document 08 without separate direction.
