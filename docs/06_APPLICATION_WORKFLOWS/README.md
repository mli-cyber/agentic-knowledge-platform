# 06 — Application and Workflow Architecture module

**Project:** Agentic Knowledge & Reporting Platform  
**Module revision:** 0.2.1 — Phase 2 reviewed candidate  
**Status:** Structure approved through [PR #3](https://github.com/mli-cyber/agentic-knowledge-platform/pull/3); Phase 1 integrated corrections merged through [PR #4](https://github.com/mli-cyber/agentic-knowledge-platform/pull/4); Phase 2 v0.1.1 topic corrections reviewed; verify PR #5 merge. No executable workflow or operational enablement.  
**Source:** [Reviewed outline baseline](https://github.com/mli-cyber/agentic-knowledge-platform/commit/91669a10153ede1c2afa8702e0a25712abbaf340500799b69169ba0136c73c1d)  
**Navigation:** [Stable entry point](../06_APPLICATION_WORKFLOWS.md) · [Master Traceability Register](../MASTER_TRACEABILITY_REGISTER.md) · [Project README](../../README.md).

## 1. Module navigation and delivery

The thirteen-topic structure and constrained adaptive design were approved as the project design direction. Topic numbers are navigation, not software versions, engineering identifiers or priority ranks. The first six detailed specifications are available; 06.00–06.03 are reviewed v0.1.1, 06.04–06.05 v0.1.1. Remaining topics are planned. WF-DOC-001 has a proposed logical definition revision, not an executable configuration.

| Phase | Topic | Purpose / status |
|---|---|---|
| 1 | [06.00 — Application overview](06.00_APPLICATION_OVERVIEW.md) | Logical boundaries, ownership and modes; draft |
| 1 | [06.01 — Application composition](06.01_APPLICATION_COMPOSITION.md) | Manifest, catalog resolution, admission and version lifecycle; draft |
| 1 | [06.02 — Workflow contracts](06.02_WORKFLOW_CONTRACTS.md) | Definition, step/edge, adaptive graph, completion and recovery; draft |
| 1 | [06.03 — Request and interaction](06.03_REQUEST_AND_INTERACTION.md) | Objective interpretation, checkpoints, progress and outputs; draft |
| 2 | [06.04 — Document reconciliation](06.04_DOCUMENT_RECONCILIATION.md) | WF-DOC-001 candidate 0.1.0; disabled, in review |
| 2 | [06.05 — Research and analysis](06.05_RESEARCH_AND_ANALYSIS.md) | Shared bounded evidence/analysis procedure; in review |
| 3 | 06.06_REPORT_SPECIFICATIONS.md | Versioned specification and conditional requirements; planned |
| 3 | 06.07_CONTROLLED_REPORT_WORKFLOW.md | WF-RPT-001 detailed definition; planned |
| 3 | 06.08_HUMAN_DECISIONS_AND_OUTPUT_LIFECYCLE.md | Business decisions and artifact lifecycle; planned |
| 4 | 06.09_ADAPTIVE_AND_EVENT_WORKFLOWS.md | Adaptive and event business patterns; planned |
| 4 | 06.10_EVALUATION_AND_DEVELOPER_GUIDE.md | Workflow conformance, integration and extension proof; planned |
| 4 | 06.11_REFERENCE_SCENARIOS.md | Synthetic end-to-end traces; planned |
| 4 | 06.12_FUTURE_EXPLORATION.md | Optional extensions; planned |

Read 06.00 then 06.01 and 06.02 for application/workflow engineering; read 06.03 for user interaction and business checkpoints. The [approved outline](../06_APPLICATION_WORKFLOWS.md) retains the original dependency review, two reference journey blueprints, planned filenames and design alternatives. Use the [technical specification template](../04_AGENTIC_ARCHITECTURE/SPECIFICATION_TEMPLATE.md). Maintain canonical ownership of existing contracts and avoid duplicated registries or engine states.

## 2. Phase 1 interface decisions (proposed for review)

- A manifest is a reviewed composition root, not a permission grant. Exact reviewed workflow and required dependency closure, compatibility, current enablement and admission are distinct.
- A workflow defines business objective/outcomes, steps and accepted-artifact dependencies. Conditional predicates have explicit unknown handling; mandatory gates cannot disappear through a skip or replan.
- Deterministic gates and bounded adaptive subgraphs reuse Document 04's engine. Business completion, artifact lifecycle and tool result acceptance remain separate; required effects must be independently confirmed.
- Human interaction persists scoped questions/decision checkpoints and exposes role-aware status. A user reply is not automatically authority or approval; current revisions, scope and evidence govern continuation.
- The initial design uses explicit objective routing and pre-ingested synthetic data where appropriate. Actual pilot, technology stack, security policy and formal report specification are unresolved. Upload and persistent draft creation are writes, not read-only permissions.

The [Document 04 extension contract](../04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md) owns common Unified Capability Discovery and composition semantics; 06.01 specializes business manifest requirements. [Document 04 orchestration](../04_AGENTIC_ARCHITECTURE/04.04_ORCHESTRATION.md) and [Document 05 execution](../05_MCP_INTEGRATION/05.05_TOOL_EXECUTION.md) own actual execution and trusted operation/acceptance records. [Document 03](../03_KNOWLEDGE_RETRIEVAL.md) owns evidence and governing source authority.

## 3. Validation and maturity boundary

Phase 1 establishes logical field contracts, worked disabled sketches and planned evaluation cases, not finalized machine-readable schemas or executable catalog definitions. Phase 2 defines WF-DOC-001 candidate logical revision 0.1.0; WF-RPT-001 remains an unversioned reference journey. Neither is executable or enabled. No new technical IDs are introduced; master register v0.9.2 retains 220 records and 99 planned acceptance tests. All seven tool bindings remain proposed and disabled.

Use the existing [common Capability Conformance Framework](../05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#5-shared-capability-conformance-framework). Prior Document 05 offline validation (122/122 expected structural cases) is not workflow, semantic, authorization, or runtime evidence. No additional runtime or acceptance test is executed by this phase. Local illustrative examples do not constitute approved configurations.

## 4. Review gate

The [Phase 1 review record](PHASE1_REVIEW_2026-12-11.md) documents the five corrections. The user directed the recommended correction/review/merge sequence. PR #4 merged at e3fb382c6e5230bc652ff44e81b820449750dbd4ab77e276ef4c0bb3664a0f3d; Phase 2 is now drafted. Resolve concrete interface ambiguities or incompatibilities, not speculative expansion. [Phase 2 integrated review](PHASE2_REVIEW_2026-12-11.md) records the corrections. Review disposition: user directed merge PR #5 after readback. Verify merge before Phase 3. Phase 2's first disabled workflow definition, exact input mappings, stable outcome predicates, dependency closure and shared research procedure. No live binding or actual policy resolved. After user disposition and merge, proceed to Phase 3. Phase 3 owns report specifications, report workflow and business decision/output lifecycle. All later detailed work remains subject to the established review process.
