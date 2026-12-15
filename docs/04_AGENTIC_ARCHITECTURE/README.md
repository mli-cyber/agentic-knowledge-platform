# 04 — Agentic Architecture Documentation Module

**Project:** Agentic Knowledge & Reporting Platform  
**Module revision:** 0.5 — Phase 2 correction candidate  
**Status:** Candidate design revisions; pending integrated owner approval; no implementation or validation performed  
**Master Traceability Register:** [Project identifier conventions, glossary and consolidated record index](../MASTER_TRACEABILITY_REGISTER.md)  
**Parent:** [Document 04 entry point](../04_AGENTIC_ARCHITECTURE.md) · [Project README](../../README.md)

## Start here

Read [04.00 Architecture Overview](04.00_ARCHITECTURE_OVERVIEW.md) for the architecture's purpose, logical boundaries, requirements and open decisions. This module splits the original [Document 04 v0.1](https://github.com/mli-cyber/agentic-knowledge-platform/blob/5551e3142115ba9a748b8189eb1cfe90b7a8e1a6e0acc37df6c35634f4481fe5/docs/04_AGENTIC_ARCHITECTURE.md) into maintainable technical topics; it does not turn the draft into an implemented system.

**Numbering:** 04 denotes the architecture chapter; 04.00–04.12 are navigation/topic numbers. Local section numbering restarts within each file. Module revision 0.5 and individual file revisions 0.3 or 0.4 are documentation versions. Neither is a priority, implementation stage, agent contract version, or software release. Stable project record identifiers and their meanings are defined in the master register; the original agent and test IDs have not changed.

## Specification index and ownership

| Topic | Document and purpose | Status |
|---|---|---|
| 00 | [Architecture overview](04.00_ARCHITECTURE_OVERVIEW.md) — Architecture principles, logical boundaries, inherited requirements, decisions and review | Revised draft |
| 01 | [Agent design and registry](04.01_AGENT_DESIGN.md) — Seven registered proposed agent contracts, lifecycle, common invocation/result envelopes | Revised draft |
| 02 | [Skill architecture](04.02_SKILL_ARCHITECTURE.md) — Reusable procedures, skill/tool/workflow boundaries, three proposed skill contracts | Candidate design |
| 03 | [Planning and reasoning](04.03_PLANNING_AND_REASONING.md) — Plan/action contracts, bounded loop, candidate hierarchical planning | Revised draft |
| 04 | [Orchestration and durable execution](04.04_ORCHESTRATION.md) — Execution patterns, state, recovery, nested budgets, proactive events | Revised draft |
| 05 | [Agent communication and collaboration](04.05_AGENT_COLLABORATION.md) — Hybrid communication, typed messages, scoped artifacts, delegation and negotiation | Revised draft |
| 06 | [Memory and context](04.06_MEMORY_AND_CONTEXT.md) — Model gateway, context, memory boundaries and candidate memory taxonomy | Revised draft |
| 07 | [Autonomy and governance](04.07_AUTONOMY_AND_GOVERNANCE.md) — Execution modes, action authority, approvals, security and multidimensional discretion | Revised draft |
| 08 | [Adaptation and controlled learning](04.08_ADAPTATION_AND_LEARNING.md) — Reviewed feedback, improvement experiments and controlled changes | Candidate design |
| 09 | [Evaluation and testing](04.09_EVALUATION_AND_TESTING.md) — Validation, traceability, comparative evaluation and twenty-five planned test cases | Revised draft |
| 10 | [Extension patterns](04.10_EXTENSION_PATTERNS.md) — Compatibility, deployment independence and candidate application composition | Revised draft |
| 11 | [Reference scenarios](04.11_REFERENCE_SCENARIOS.md) — Synthetic equipment report and candidate future scenarios | Revised draft |
| 12 | [Future exploration](04.12_FUTURE_EXPLORATION.md) — Unallocated candidate roles, research backlog and design review questions | Exploration backlog |

## Reading paths

| Reader / goal | Recommended path |
|---|---|
| New developer or reviewer | 04.00 → 04.11 → relevant technical topics |
| Agent or skill engineer | 04.01 → 04.02 → 04.03 → 04.05; consult 04.07 and 04.09 |
| Platform / workflow engineer | [02 Infrastructure](../02_INFRASTRUCTURE_ARCHITECTURE.md) → 04.04 → 04.05 → 04.07 → 04.10 |
| Knowledge engineer | [03 Knowledge Retrieval](../03_KNOWLEDGE_RETRIEVAL.md) → 04.06 → 04.03 → 04.05 |
| Security / evaluation reviewer | 04.00 → 04.07 → 04.09 → 04.11 |
| Research / future capabilities | 04.02, 04.08 and 04.12; separate ideas from reviewed designs |

The numbers are organizational, not a required reading sequence or priority. Consult [01 Requirements](../01_REQUIREMENTS_ASSUMPTIONS.md) and the [Master Traceability Register](../MASTER_TRACEABILITY_REGISTER.md) for applicable requirements, definitions and status.

## Migration map

| Original Document 04 v0.1 content | New detailed owner |
|---|---|
| Original §1–2, §16.2–16.3, §17 | [04.00 Architecture overview](04.00_ARCHITECTURE_OVERVIEW.md) |
| Original §4–5, §6.1–6.2 | [04.01 Agent design and registry](04.01_AGENT_DESIGN.md) |
| Original §7.2–7.3 | [04.03 Planning and reasoning](04.03_PLANNING_AND_REASONING.md) |
| Original §7.1, §8, §9.1, §12 | [04.04 Orchestration and durable execution](04.04_ORCHESTRATION.md) |
| Original §6.3, §7.4 | [04.05 Agent collaboration](04.05_AGENT_COLLABORATION.md) |
| Original §9.2–9.3 | [04.06 Memory and context](04.06_MEMORY_AND_CONTEXT.md) |
| Original §3, §10 | [04.07 Autonomy and governance](04.07_AUTONOMY_AND_GOVERNANCE.md) |
| Original §11, §15 | [04.09 Evaluation and testing](04.09_EVALUATION_AND_TESTING.md) |
| Original §13, §16.1 | [04.10 Extension patterns](04.10_EXTENSION_PATTERNS.md) |
| Original §14 | [04.11 Reference scenarios](04.11_REFERENCE_SCENARIOS.md) |

The original reader guide and scope are restated in the overview and module navigation. Former sections spanning several subjects are divided at subsection boundaries. The seven original agent contracts and ten original planned tests retain their IDs (the complete current test inventory is twenty-five), with authoritative detailed locations in 04.01 and 04.09. Earlier revisions remain accessible through Git history.

## Design maturity and document conventions

- **Migrated draft:** carries existing proposed design content; review and expansion still pending. It does not imply formal design approval.
- **Candidate design / exploratory outline:** a question or design option to investigate. No commitment to implement or allocate a new ID.
- **Approved design, implementation and verification:** require the applicable review, actual software, and reviewable test evidence respectively, as defined in the master register.

Each technical specification should use the [specification template](SPECIFICATION_TEMPLATE.md) where appropriate: purpose, terms, architecture, mechanism, alternatives, contracts, implementation guidance, worked example, evaluation, risks and traceability. Reference the master register near the beginning and in relevant traceability sections; define new codes before allocation. Avoid duplicating canonical contracts across documents.

## Revision 0.3 — review priorities

Project-level direction DIR-011 covers controlled agent communication and reusable agentic architecture. Proposed FR-31–FR-35, three SKL (Skill) contracts and nine additional planned tests are indexed in the [Master Traceability Register](../MASTER_TRACEABILITY_REGISTER.md). Centralized typed messaging and a minimal task artifact store are the candidate initial scope; external Agent-to-Agent (A2A) interoperability, richer peer/event patterns and automated improvement remain candidates. All seven earlier agent contracts and ten earlier agentic test plans are preserved.

Review the expanded architecture, role/skill contracts and communication interface first. Then check planning, orchestration, context and governance for interface consistency; use scenario and evaluation specifications to identify missing contracts. Documents 00–03 have been updated with targeted cross-document refinements, not fully restructured. Detailed pilot, deployment and tool protocol decisions remain open.

## Revision 0.4 — integrated capability interfaces

The four reviewed specifications are now v0.3: [04.02 Skills](04.02_SKILL_ARCHITECTURE.md), [04.03 Planning](04.03_PLANNING_AND_REASONING.md), [04.05 Communication](04.05_AGENT_COLLABORATION.md) and [04.10 Extension](04.10_EXTENSION_PATTERNS.md). Overview, agent design, orchestration, governance and evaluation have matching v0.3 interface refinements. The remaining topic specifications stay at v0.2; no blanket revision implies their content changed.

The common discovery interface in 04.10 separates authorized descriptor discovery, exact compatible binding and execution admission. Skills support progressive loading and bounded composition; planners interpret objectives and distinguish local decisions from cross-task replanning; communication separates delivery, request admission, execution and result acceptance. Disagreement and wait-cycle handling are explicit. The application manifest remains an illustrative contract, not runnable configuration.

Proposed FR-36 and six additional planned tests are recorded in the [Master Traceability Register](../MASTER_TRACEABILITY_REGISTER.md). All previous records remain unchanged. Documents 01 and 02 have targeted v0.3.1 updates. [Document 05 module v0.2](../05_MCP_INTEGRATION/README.md) defines proposed tool contracts; Document 06 must define actual workflow contracts. Runtime bindings remain pending; no external protocol, framework or operational enablement is selected.

## Current checkpoint

**Phase 2 v0.5 candidate (2026-12-14):** All 13 topics revised under approved correction packages A–C. The prior revision notes above are historical. The reviewed foundation is 00 v0.3 and 01–03 v0.4 through PR #18. Candidate clarifications align 04 with 05–08: exact required role/skill semantics, compatible deterministic or model-assisted implementations, one trusted durable controller, terminal recovery ownership and single-owner accounting, placement-aware evidence/communication, scoped context and exact-action authorization. 06.01 owns composition; 04.10 discovery is a projection. 07 owns M1–M5 sequence; A then B recommended, not selected; extension/adaptive comparison at M5. All 7 AGT, 3 SKL and 25 TEST identities remain proposed/planned; no executable binding or new technical ID. [Phase 2 findings](../AGENTIC_REEVALUATION_PHASE2_2026-12-11.md) and [integrated correction review](../AGENTIC_PHASE2_CORRECTIONS_REVIEW_2026-12-14.md) record review scope and limitations. No M0 or implementation activation. Pending owner merge approval.


Document 05 integrated review closed through PR #2; Document 06 final design review approved through PR #8. Documents 07–08 planning baselines and the [project-wide readiness review](../PROJECT_READINESS_REVIEW_2026-12-11.md) are approved through PRs #10, #12 and #14. These milestones and PR #18 supersede the earlier review sequence; candidate agent contracts remain unimplemented. Follow current main and the task register. M0a awaits separate direction; no implementation activated.

**Scope reminder:** Seven proposed agent contracts, three proposed skill contracts and twenty-five Document 04 planned tests are documented. No executable agent or skill implementation, model provider, framework, workflow engine, external agent protocol, or production authorization is selected or implemented.

Integration alignment: 04.02, 04.04 and 04.07 now have v0.3.1 handoffs; 04.10 v0.3.2 points to the canonical modular registry and substitution interface. No existing agent, skill or workflow record changes identity.

Further Document 05 v0.3 alignment: 04.04 v0.3.2 defines trusted operation/result acceptance handoff; 04.07 v0.3.2 defines trusted authorization decision handoff; 04.09 v0.3.1 and 04.10 v0.3.3 link the shared [Capability Conformance Framework](../05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#5-shared-capability-conformance-framework). Existing agent/skill/workflow identities remain unchanged.
