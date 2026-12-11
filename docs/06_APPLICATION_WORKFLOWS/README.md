# 06 — Application and Workflow Architecture module

**Project:** Agentic Knowledge & Reporting Platform  
**Module revision:** 0.5 — reviewed logical design  
**Status:** Structure approved through [PR #3](https://github.com/mli-cyber/agentic-knowledge-platform/pull/3); Phase 1 integrated corrections merged through [PR #4](https://github.com/mli-cyber/agentic-knowledge-platform/pull/4); Phase 2 corrections merged through [PR #5](https://github.com/mli-cyber/agentic-knowledge-platform/pull/5); Phase 3 corrections merged through [PR #6](https://github.com/mli-cyber/agentic-knowledge-platform/pull/6); Phase 4 corrections merged through [PR #7](https://github.com/mli-cyber/agentic-knowledge-platform/pull/7); final integrated design review owner-approved and merged through [PR #8](https://github.com/mli-cyber/agentic-knowledge-platform/pull/8). No executable workflow or operational enablement.  
**Source:** [Reviewed outline baseline](https://github.com/mli-cyber/agentic-knowledge-platform/commit/91669a10153ede1c2afa8702e0a25712abbaf340500799b69169ba0136c73c1d)  
**Navigation:** [Stable entry point](../06_APPLICATION_WORKFLOWS.md) · [Master Traceability Register](../MASTER_TRACEABILITY_REGISTER.md) · [Project README](../../README.md).

## 1. Module navigation and delivery

The thirteen-topic structure and constrained adaptive design were approved as the project design direction. Topic numbers are navigation, not software versions, engineering identifiers or priority ranks. All thirteen topic designs reviewed through PR #7. Final review clarifies 06.00–06.02 and 06.04–06.06 (v0.1.2); other topics remain v0.1.1. Both reference workflows now have proposed logical revisions, not executable configurations.

| Phase | Topic | Purpose / status |
|---|---|---|
| 1 | [06.00 — Application overview](06.00_APPLICATION_OVERVIEW.md) | Logical boundaries, ownership and modes; reviewed |
| 1 | [06.01 — Application composition](06.01_APPLICATION_COMPOSITION.md) | Manifest, catalog resolution, admission and version lifecycle; reviewed |
| 1 | [06.02 — Workflow contracts](06.02_WORKFLOW_CONTRACTS.md) | Definition, step/edge, adaptive graph, completion and recovery; reviewed |
| 1 | [06.03 — Request and interaction](06.03_REQUEST_AND_INTERACTION.md) | Objective interpretation, checkpoints, progress and outputs; reviewed |
| 2 | [06.04 — Document reconciliation](06.04_DOCUMENT_RECONCILIATION.md) | WF-DOC-001 candidate 0.1.0; disabled, reviewed |
| 2 | [06.05 — Research and analysis](06.05_RESEARCH_AND_ANALYSIS.md) | Shared bounded evidence/analysis procedure; reviewed |
| 3 | [06.06 — Report specifications](06.06_REPORT_SPECIFICATIONS.md) | Logical spec/rule/field and template contracts; reviewed |
| 3 | [06.07 — Controlled report workflow](06.07_CONTROLLED_REPORT_WORKFLOW.md) | WF-RPT-001 logical 0.1.0; disabled, reviewed |
| 3 | [06.08 — Human decisions and output lifecycle](06.08_HUMAN_DECISIONS_AND_OUTPUT_LIFECYCLE.md) | Exact decisions, exception and artifact/effect boundaries; reviewed |
| 4 | [06.09 — Adaptive and event workflows](06.09_ADAPTIVE_AND_EVENT_WORKFLOWS.md) | Bounded adaptation, event admission, change impact and recovery; corrections reviewed |
| 4 | [06.10 — Evaluation and developer guide](06.10_EVALUATION_AND_DEVELOPER_GUIDE.md) | Conformance, fixture design, metrics and extension proof; corrections reviewed |
| 4 | [06.11 — Reference scenarios](06.11_REFERENCE_SCENARIOS.md) | Five synthetic expected traces and negative variants; corrections reviewed |
| 4 | [06.12 — Future exploration](06.12_FUTURE_EXPLORATION.md) | Expansion options and independent authorization gates; corrections reviewed |

Read 06.00 then 06.01 and 06.02 for application/workflow engineering; read 06.03 for user interaction and business checkpoints. The [approved outline](../06_APPLICATION_WORKFLOWS.md) retains the original dependency review, two reference journey blueprints, planned filenames and design alternatives. Use the [technical specification template](../04_AGENTIC_ARCHITECTURE/SPECIFICATION_TEMPLATE.md). Maintain canonical ownership of existing contracts and avoid duplicated registries or engine states.

## 2. Reviewed design direction (implementation pending)

- A manifest is a reviewed composition root, not a permission grant. Exact reviewed workflow and required dependency closure, compatibility, current enablement and admission are distinct.
- A workflow defines business objective/outcomes, steps and accepted-artifact dependencies. Conditional predicates have explicit unknown handling; mandatory gates cannot disappear through a skip or replan.
- Deterministic gates and bounded adaptive subgraphs reuse Document 04's engine. Business completion, artifact lifecycle and tool result acceptance remain separate; required effects must be independently confirmed.
- Human interaction persists scoped questions/decision checkpoints and exposes role-aware status. A user reply is not automatically authority or approval; current revisions, scope and evidence govern continuation.
- The initial design uses explicit objective routing and pre-ingested synthetic data where appropriate. Actual pilot, technology stack, security policy and formal report specification are unresolved. Upload and persistent draft creation are writes, not read-only permissions.

The [Document 04 extension contract](../04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md) owns common Unified Capability Discovery and composition semantics; 06.01 specializes business manifest requirements. [Document 04 orchestration](../04_AGENTIC_ARCHITECTURE/04.04_ORCHESTRATION.md) and [Document 05 execution](../05_MCP_INTEGRATION/05.05_TOOL_EXECUTION.md) own actual execution and trusted operation/acceptance records. [Document 03](../03_KNOWLEDGE_RETRIEVAL.md) owns evidence and governing source authority.

## 3. Validation and maturity boundary

Phase 1 establishes logical field contracts, worked disabled sketches and planned evaluation cases, not finalized machine-readable schemas or executable catalog definitions. Phase 2 defines WF-DOC-001 candidate logical revision 0.1.0; Phase 3 proposes WF-RPT-001 logical revision 0.1.0. Neither is executable or enabled. No new technical IDs are introduced; master register v0.9.5 retains 220 records and 99 planned acceptance tests. All seven tool bindings remain proposed and disabled.

Use the existing [common Capability Conformance Framework](../05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#5-shared-capability-conformance-framework). Prior Document 05 offline validation (122/122 expected structural cases) is not workflow, semantic, authorization, or runtime evidence. Phase 4 adds a workflow-specific evaluation plan and five hypothetical scenarios, not observed runs or an executable fixture suite. No additional runtime or acceptance test is executed by this phase. Local illustrative examples do not constitute approved configurations.

## 4. Review gate

[Phase 1 review](PHASE1_REVIEW_2026-12-11.md), [Phase 2 review](PHASE2_REVIEW_2026-12-11.md), [Phase 3 review](PHASE3_REVIEW_2026-12-11.md) and [Phase 4 review](PHASE4_REVIEW_2026-12-11.md) preserve phased dispositions. PR #7 verified merged at 8bd8e391ab6a3f22f0524e2125e54f3344a216d406dfbc5d2596d18b533a97c3. [Final integrated review](INTEGRATED_REVIEW_2026-12-11.md) records all thirteen topic dispositions, interface gaps, minimum contract/fixture increment, limited actual checks and proposed prototype sequence. Owner approved PR #8; merge verified at e04d137dbcd3255e04a7108811590a413b07a2b0af00cc0b0d60d6517bf3a8b8. Document 07 awaits separate direction. No actual governing specification, enabled binding or runtime acceptance. No further broad design expansion recommended.
