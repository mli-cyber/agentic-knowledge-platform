# 04 — Agentic Architecture Documentation Module

**Project:** Agentic Knowledge & Reporting Platform  
**Module revision:** 0.2 — documentation restructuring  
**Status:** Draft for review; migrated baseline and candidate outlines  
**Master Traceability Register:** [Project identifier conventions, glossary and consolidated record index](../MASTER_TRACEABILITY_REGISTER.md)  
**Parent:** [Document 04 entry point](../04_AGENTIC_ARCHITECTURE.md) · [Project README](../../README.md)

## Start here

Read [04.00 Architecture Overview](04.00_ARCHITECTURE_OVERVIEW.md) for the architecture's purpose, logical boundaries, requirements and open decisions. This module splits the original [Document 04 v0.1](https://github.com/mli-cyber/agentic-knowledge-platform/blob/5551e3142115ba9a748b8189eb1cfe90b7a8e1a6e0acc37df6c35634f4481fe5/docs/04_AGENTIC_ARCHITECTURE.md) into maintainable technical topics; it does not turn the draft into an implemented system.

**Numbering:** 04 denotes the architecture chapter; 04.00–04.12 are navigation/topic numbers. Local section numbering restarts within each file. Module revision 0.2 and individual file revision 0.1 are documentation versions. Neither is a priority, implementation stage, agent contract version, or software release. Stable project record identifiers and their meanings are defined in the master register; the original agent and test IDs have not changed.

## Specification index and ownership

| Topic | Document and purpose | Status |
|---|---|---|
| 00 | [Architecture overview](04.00_ARCHITECTURE_OVERVIEW.md) — Architecture principles, logical boundaries, inherited requirements, decisions and review | Migrated draft |
| 01 | [Agent design and registry](04.01_AGENT_DESIGN.md) — Seven registered proposed agent contracts, lifecycle, common invocation/result envelopes | Migrated draft |
| 02 | [Skill architecture](04.02_SKILL_ARCHITECTURE.md) — Reusable procedures, skill/tool/workflow boundaries, future contracts | Exploratory outline |
| 03 | [Planning and reasoning](04.03_PLANNING_AND_REASONING.md) — Plan/action contracts, bounded loop, candidate hierarchical planning | Migrated draft |
| 04 | [Orchestration and durable execution](04.04_ORCHESTRATION.md) — Execution patterns, state, recovery, nested budgets, proactive events | Migrated draft |
| 05 | [Agent collaboration](04.05_AGENT_COLLABORATION.md) — Delegation, merges, proposed shared workspace and negotiation | Migrated draft |
| 06 | [Memory and context](04.06_MEMORY_AND_CONTEXT.md) — Model gateway, context, memory boundaries and candidate memory taxonomy | Migrated draft |
| 07 | [Autonomy and governance](04.07_AUTONOMY_AND_GOVERNANCE.md) — Execution modes, action authority, approvals, security and candidate discretion profiles | Migrated draft |
| 08 | [Adaptation and controlled learning](04.08_ADAPTATION_AND_LEARNING.md) — Reviewed feedback, improvement experiments and controlled changes | Exploratory outline |
| 09 | [Evaluation and testing](04.09_EVALUATION_AND_TESTING.md) — Validation, traceability, comparative evaluation and ten existing test plans | Migrated draft |
| 10 | [Extension patterns](04.10_EXTENSION_PATTERNS.md) — Compatibility, deployment independence and candidate application composition | Migrated draft |
| 11 | [Reference scenarios](04.11_REFERENCE_SCENARIOS.md) — Synthetic equipment report and candidate future scenarios | Migrated draft |
| 12 | [Future exploration](04.12_FUTURE_EXPLORATION.md) — Unallocated candidate roles, research backlog and design review questions | Exploratory outline |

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

The original reader guide and scope are restated in the overview and module navigation. Former sections spanning several subjects are divided at subsection boundaries. The seven agent contracts and ten planned tests remain allocated to their original IDs, with authoritative detailed locations in 04.01 and 04.09. Earlier revisions remain accessible through Git history.

## Design maturity and document conventions

- **Migrated draft:** carries existing proposed design content; review and expansion still pending. It does not imply formal design approval.
- **Candidate design / exploratory outline:** a question or design option to investigate. No commitment to implement or allocate a new ID.
- **Approved design, implementation and verification:** require the applicable review, actual software, and reviewable test evidence respectively, as defined in the master register.

Each technical specification should use the [specification template](SPECIFICATION_TEMPLATE.md) where appropriate: purpose, terms, architecture, mechanism, alternatives, contracts, implementation guidance, worked example, evaluation, risks and traceability. Reference the master register near the beginning and in relevant traceability sections; define new codes before allocation. Avoid duplicating canonical contracts across documents.

## Next review

Expand and review topics individually, beginning with architecture boundaries and agent/skill design, then planning, execution, collaboration, memory and governance. Use evaluation, reference scenarios and the exploration backlog throughout. Reconcile Documents 00–03 once the expanded design identifies justified changes. Do not change existing requirements or agreed decisions merely because the documentation has moved. Documents 05 and 06 remain planned; the module defines the boundaries for their later detailed specifications.

**Scope reminder:** Seven proposed agent contracts and ten Document 04 planned tests are preserved. No agent, skill, model provider, framework, workflow engine, or production authorization is selected or implemented by the reorganization.
