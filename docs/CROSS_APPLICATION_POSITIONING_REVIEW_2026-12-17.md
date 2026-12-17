# Cross-application platform positioning — integrated documentation review

**Date:** 2026-12-17 (MST). **Scope/task:** `platform-reuse-positioning`, user-authorized bounded clarification. **Baseline:** current reviewed main [`82a9d83c1ccfe04fa45d62971534ab90dcec9664690426c6f00ad1e8153fdf45`](https://github.com/mli-cyber/agentic-knowledge-platform/commit/82a9d83c1ccfe04fa45d62971534ab90dcec9664690426c6f00ad1e8153fdf45), following owner-merged PR #25. **Candidate:** [PR #26](https://github.com/mli-cyber/agentic-knowledge-platform/pull/26), `review/platform-reuse-positioning`. **Disposition:** candidate for separate owner approval, **not merged**; no M0, implementation or pilot activated.

## 1. Summary of source-supported findings

The proposed broader mission—reuse the same governed retrieval, evidence, analysis, workflow and reporting capabilities to process different authorized organizational tasks under their own standard operating procedures (SOPs), guidelines, product rules and review processes—**already has a design basis**. [00](00_SYSTEM_OVERVIEW.md) and [01](01_REQUIREMENTS_ASSUMPTIONS.md) describe multi-application intent; accepted [ADR-001](../decisions/ADR-001-modular-extensible-agentic-architecture.md) sets versioned extensibility; [03](03_KNOWLEDGE_RETRIEVAL.md) differentiates governing reference materials from factual workspaces; [04.02](04_AGENTIC_ARCHITECTURE/04.02_SKILL_ARCHITECTURE.md) defines reusable procedures; [04.10](04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md) governs eligible extensions; [06.01](06_APPLICATION_WORKFLOWS/06.01_APPLICATION_COMPOSITION.md) owns application composition/admission; [06.05](06_APPLICATION_WORKFLOWS/06.05_RESEARCH_AND_ANALYSIS.md) is a shared evidence procedure; [07](07_IMPLEMENTATION_ROADMAP.md) already proposes A→B then M5 second-application proof. The original motivating NORTHBOT assessment is **not** an assigned or executed pilot, deployment, integration or replacement mandate.

The gap is **communication and consistency**, not proof that the architecture must be replaced. Historical 04.10 §1.1 presupposed allocation of a new agent when discussing any new agent *or workflow*; correction explicitly makes compatible configuration/reuse the first option. This is an interpretation consistent with ADR-001 rather than a new role, policy or tool obligation. An actual production SOP, domain report type, data scope or permission cannot be inferred from examples.

## 2. Changes and owning-document boundaries

| Document | Candidate amendment | Owner boundary preserved |
|---|---|---|
| [README](../README.md) | Executive reusable-platform mission, NORTHBOT non-dependency, link to non-normative overview and corrected 05 status | Navigation and project overview only; architecture owned by 00–07 |
| [00](00_SYSTEM_OVERVIEW.md) | Three conceptual layers: shared core, configurable application, justified extensions | No new physical services, no selected users or operating environment |
| [01](01_REQUIREMENTS_ASSUMPTIONS.md) | Cross-application interpretation of existing ADR-001, NFR-EXT-001, FR-32/36 and test gates | No new FR/NFR/DEC/ID, no new normative requirement or security authority |
| [04.10](04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md) | Configuration-first sequence; new agent only for distinct justified capability | 04 registry, mandatory roles and existing contracts; new tech requires separate reviews |
| [06.01](06_APPLICATION_WORKFLOWS/06.01_APPLICATION_COMPOSITION.md) | Application-specific objective/SOP/fact/format/reviewer, stable shared contracts | Manifest restricts choices but grants no policy, rights or runtime binding |
| [07](07_IMPLEMENTATION_ROADMAP.md) | NORTHBOT use-case versus authorized pilot; A→B retained, M5 second-app proof measured | DEC-001 still open, M0a inactive, all M1–M6 gated |
| [Overview](PLATFORM_REUSE_AND_USE_CASES.md) | Concise leadership-facing, hypothetical cross-application examples and proof strategy | **Non-normative**; no application approval, baseline or implemented behavior |

## 3. Integrated technical consistency findings

1. **Knowledge/authority (03):** Governing SOPs, reporting rules and templates must be independently resolved for exact purpose, scope and applicable date. Factual task data may come from a different authorized workspace; no one application can generalize authority or permissions across the command. Explicit references do not imply trust.
2. **Agents/skills/extensions (04):** Preserve existing seven agent identities, three reusable skill contracts, mandatory outcome and role closure, bounded agent-to-agent communication and trusted orchestration. New agents are **not** a per-job default; deterministic processors and adapters are not relabeled agents.
3. **MCP/tool/permissions (05):** No new tool or MCP server, binding, schema or transport. The authorization and workflow-engine acceptance/settlement boundaries remain unchanged; verified contract compatibility is still required for new capabilities.
4. **Applications and products (06):** An application selects reviewed eligible workflow definitions, available roles, policies, source scope, report specifications and approvals; no manifest grants access or waives fields. `WF-DOC-001` and `WF-RPT-001` remain proposed disabled reference journeys, not NORTHBOT-specific live workflows.
5. **Roadmap/security (07/08):** First synthetic selected-pair A and controlled-draft B remain the **proposed** sequence, not selected DEC-001. M5's second manifest is a *future* reuse demonstration, not automatic deployment; testing must compare unchanged shared core, application configuration/code deltas, source correctness, safe denials, outcome regressions and effort. Deployment and authority remain separate M6 decisions.
6. **NORTHBOT status:** Its existing assessment supplies a plausible evaluation question, but neither a completed platform test nor a requirement to rebuild or replace NORTHBOT. All named organizational application examples are non-operational and require owner/SME/data-security approvals if ever selected.

No significant cross-document contradiction remains in the **new positioning text** after differentiating existing reviewed direction from unapproved execution claims. This is a limited documentation-alignment review, not a full technical rereview of all specifications.

## 4. Observed checks, non-executed work and exact limits

- **GitHub baseline:** Verified main `82a9d83c1ccfe04fa45d62971534ab90dcec9664690426c6f00ad1e8153fdf45` after PR #25 merge. Findings-only PR #23 remains open; the original Phase 3 findings file is preserved on main. Source files in this PR are based on that exact main commit.
- **Relative Markdown links:** Scanned **137 occurrences** across seven edited overview/technical documents outside fenced blocks; **137/137** resolved to actual files in the candidate repository tree, **zero missing**. The five external URL occurrences were counted but not dereferenced; fragment anchors were not validated.
- **Expanded complete-PR Markdown link check:** On the assembled **11 changed documentation files**, 265/265 relative file-link occurrences resolved to actual repository files, zero missing. 93 external URL occurrences were counted but not dereferenced; Markdown fragment anchors were not checked. This is broader than the first seven-file 137-link audit and does not replace technical verification.
- **Contract/blob preservation:** Exact Git blobs **unchanged** versus main: master traceability register, 05 `tool_contracts.schema.json`, 05 `integration_records.schema.json`, 05 `candidate_bindings.json` and 06 `06.02_WORKFLOW_CONTRACTS.md`. No new identifier or machine-readable interface allocated.
- **Functional tests:** **NOT EXECUTED** for this documentation-only task. The historical 130/130 Draft 2020-12 fixture and 67/67 synthetic semantic results from PR #24 are not being re-labeled as evidence for this new wording. All **99** product acceptance tests remain **Planned**; no M5 proof, model, SDK, authorization, performance, security, compliance or runtime acceptance.
- **Unselected choices:** DEC-001 pilot, actual SOP/report specification, organizational roles and approval authority, deployment/SDK, data permissions, numerical acceptance and reuse thresholds all remain open or separately owned.

## 5. Review recommendation and owner gate

**Recommend approval of the bounded clarification as a *design-alignment update*, subject to owner review of [PR #26](https://github.com/mli-cyber/agentic-knowledge-platform/pull/26).** It makes the reusable organizational purpose explicit, states NORTHBOT as a candidate use case rather than a replacement requirement, preserves the previously accepted security and approval controls, clarifies agent-versus-config extension decisions, and makes reuse evidence an M5 measurement rather than an asserted achievement.

**Do not merge automatically.** Owner may approve, revise or decline this PR. No follow-on architecture/implementation/operational decision, test run or PR #23 administrative closure is implied. After a separately approved merge, verify exact reviewed content on main, reconcile process records and consider the next authorized task; M0 still requires independent approval.
