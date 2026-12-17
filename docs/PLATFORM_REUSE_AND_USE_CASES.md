# Platform vision and cross-application use cases — discussion overview

**Status:** Non-normative explanation; candidate stakeholder/leadership narrative, not an approved requirement, pilot, product or release.  
**Project:** Agentic Knowledge & Reporting Platform  
**Baseline:** Existing modular direction [ADR-001](../decisions/ADR-001-modular-extensible-agentic-architecture.md), [00](00_SYSTEM_OVERVIEW.md), [01](01_REQUIREMENTS_ASSUMPTIONS.md), [03](03_KNOWLEDGE_RETRIEVAL.md), [04.10](04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md), [06.01](06_APPLICATION_WORKFLOWS/06.01_APPLICATION_COMPOSITION.md) and [07](07_IMPLEMENTATION_ROADMAP.md).  
**Boundary:** The concept began from a NORTHBOT-related assessment opportunity; it **does not depend on rebuilding, modifying, replacing, retiring, endorsing or integrating NORTHBOT**. No classified, operational or organizational source material is included here.

## Executive description

The Agentic Knowledge & Reporting Platform is a **proposed reusable, modular and policy-governed capability** to retrieve *authorized* organizational knowledge and task data, identify the applicable standard operating procedures (SOPs), policies and guidance, conduct evidence-based analysis, and produce validated **draft** reports or other traceable mission products through configurable workflows and approved specialist capabilities. Its value proposition is repeatable, reviewable work across more than one application—not the creation of many chatbots or new agents.

This is a **design objective**, not a deployed service or validated organizational benefit. Approval to experiment, connect to operational systems, adopt an actual SOP, generate/release an official product or select an environment remains separate.

## One core, different job configurations

| Stable shared capability (proposed) | Reviewed per-application variation |
|---|---|
| Governed source identification, version/authority and permission checks | Allowed reference libraries and factual workspaces; SOP precedence, current dates and owners |
| Lexical/vector retrieval and exact source locators | Task subject, knowledge scope, eligible reference/evidence types |
| Bounded workflow engine, existing skills/agents and tool adapters | Supported objective, workflow selection and only justified additional specialist logic |
| Typed calculation, evidence verification and safe failure | Business rule thresholds, field inventory, date/exception rules and evaluator |
| Versioned report-product drafting, review checkpoints and audit | Approved report specification, format, designated reviewer and authorized output recipient |

The actual application manifest only **restricts and composes approved revisions**; it does not grant access or make an unavailable tool executable. A user's working file may be valid factual evidence without being an authoritative policy. An AI explanation, reference match or citation alone never proves a governing rule, report field or approval.

A new mission workflow **does not imply a new agent**. Prefer configuration and already registered roles/skills; add deterministic functions, adapters or specialized agents only for independently justified capability gaps. A genuinely incompatible contract or new orchestration primitive needs an explicit reviewed architectural change.

## Practical reusability and expected application development

**What we are primarily designing now:** the shared knowledge, evidence-analysis, governed orchestration and controlled draft-report **foundation**. It is **not** a fully implemented workflow for every department. An actual analyst or organizational mission would normally require work to model its task sequence, source connections, SOP/rule applicability, calculation/validation needs, human review and output specification. New specialist tools, adapters, skills or agents may be appropriate; some simpler tasks reuse existing capabilities with configuration only. We should **expect and measure per-application engineering**, not promise that every workflow is plug-and-play.

**Exceptions matter:** a compatible departmental workflow extension is different from a new platform primitive or incompatible security/real-time requirement. Some use cases may require significant workflow/component redesign or a separately reviewed platform extension; others may not be appropriate for this architecture at all. Preserve the core's security, source-authority, audit and independent-approval invariants. The [04.10 extension dispositions](04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md#14-expected-application-specific-engineering-and-exceptional-cases) document how to determine fit, justified extension or non-fit. **Broad applicability is a design hypothesis; it has not been established empirically.**

## Illustrative use cases (not selected pilots)

| Candidate | User question / desired product | Example variation / important qualification |
|---|---|---|
| **NORTHBOT assessment** | Evaluate requirements, document/source coverage, observed behavior and evidence gaps; prepare an assessment draft. | Motivating assessment **use case**, not proof of the platform, a completed pilot or a NORTHBOT-replacement authorization. |
| **Command readiness reporting** | Assemble authorized readiness facts against applicable approved criteria to draft a traceable assessment. | Different data source, rules, exact calculation, sensitivity and reviewers; entirely hypothetical until separately scoped. |
| **Staff guidance/product preparation** | Retrieve governing staff procedures and authorized task data, then prepare a structured product for review. | Distinct report specification, current SOP version, owner, workflow and output-approval rules; no automatic publication. |
| **Training or administrative compliance** | Determine which approved policy applies to an authorized record set and draft evidence-backed gap or action report. | Different source adapter, date/eligibility calculation and permitted scope; hypothetical, not an active HR system. |

These examples are intentionally *cross-domain*, not permissions or commitments. One use case may be a simple deterministic process, another may need adaptive bounded agent reasoning. No organization-wide cross-system access or sharing is presumed.

## Proposed controlled proof, not a completed test

1. **M0:** Separately approve a synthetic or explicitly authorized pilot scenario, scope, owner, permitted environment, security/approval controls, success thresholds and prohibitions.
2. **M1–M3 (prototype A):** Prove a small authorized selected-pair document reconciliation with exact source spans, version/authority checks, validated differences, failure and denial paths.
3. **M4 (prototype B):** Apply a reviewed *synthetic* report specification and known inventory to draft a traceable product with missing-data handling, deterministic validation and required human checkpoints; no official release.
4. **M5 (reuse):** Configure a **different application manifest** and governing rule/product template, reuse the same core, add only justified missing compatible capability, and compare source/configuration diff, correct eligible retrieval, safe denials, accuracy, completion, regressions, adaptation effort and bounded costs. Reuse the **planned** `TEST-EXT-005`/`TEST-EXT-006` with applicable tests. No M5 experiment is activated.
5. **M6 (future):** Independently assess operational suitability and obtain all necessary approvals; nothing here implies deployment or compliant/releasable artifacts.

A NORTHBOT assessment can inform a chosen evaluation question, but **neither NORTHBOT's redesign nor its replacement is a dependency** for advancing a general-purpose platform after separate owner authorization.

## Proposed historical product comparison as an evaluation option

For product-quality evidence, seek **volunteered historical analytical products already reviewed by human analysts**, together with the original tasking and contemporaneous input records, from explicitly authorized owners. In an approved test environment, reproduce the task **without showing the agent the original finished product**; independent evaluators then score source support, rule compliance, completeness, calculations, safe gaps/escalation and human correction effort. The prior approved product is a reference, **not the only possible correct result**. Freeze source effective dates, information cutoffs and evaluation criteria; begin with synthetic substitutes where historical material is not approved.

This would test whether the system can produce a *comparable draft*, **not** show that NORTHBOT was rebuilt or that a second department can reuse the platform without custom engineering. A second distinct workflow and development-diff/regression analysis belong to the separate M5 reuse proof. Formal sample choice, authority to use real records, thresholds and testing are still open; see the [Historical Product Replay Evaluation Plan](HISTORICAL_PRODUCT_REPLAY_EVALUATION_PLAN.md).

## Stakeholder questions and status boundaries

- **What should the first pilot be?** Recommend A then B on synthetic/approved inputs, subject to **unselected DEC-001** and M0 permission; this is proposed, not executed.
- **How easily does it transfer?** It is **designed for reuse**, but departments often need new workflows, SOP/rule implementations, data adapters and possibly specialist agents/tools. Some cases need substantial redesign of a component or a separate architecture. M5 must measure additional code and engineering effort, unchanged core behavior, exceptions and regressions; ease of modification is not yet proven.
- **Is NORTHBOT the pilot?** No. The current assessment is a **motivating use case**. Only a separately scoped, executed and measured study of an authorized platform slice could qualify as its pilot.

**Non-goals for this clarification:** No new technical identifier, operational rule, selected vendor/SDK, replacement recommendation, staff requirement, report template, workflow/agent registry entry, acceptance test result, implementation authorization or changes to current dependency/role closure. The [master traceability register](MASTER_TRACEABILITY_REGISTER.md) remains the sole owner of IDs and statuses.
