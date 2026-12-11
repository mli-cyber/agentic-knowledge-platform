# Project handoff — Agentic Knowledge & Reporting Platform

**Handoff revision:** 2.1 — 2026-12-11, Document 06 final integrated review  
**Status:** Architecture and contract design; implementation not activated  
**Repository:** [mli-cyber/agentic-knowledge-platform](https://github.com/mli-cyber/agentic-knowledge-platform)  
**Verified source baseline:** [main at 56e404dc7f0daa07b236ad1fcc9662417c7c249b87cebc2cde4152d4cadfbb9f](https://github.com/mli-cyber/agentic-knowledge-platform/commit/56e404dc7f0daa07b236ad1fcc9662417c7c249b87cebc2cde4152d4cadfbb9f)  
**Read first:** [Project README](../README.md) · [Master Traceability Register v0.9.1](MASTER_TRACEABILITY_REGISTER.md)  
**Handoff scope:** Continuation of this repository only. This is a distinct project from AI Claw's external project-memory repository and from any existing operational application. Do not import unrelated data or assume their requirements.

## 1. Executive status

The project is a platform-independent reference architecture for governed organizational knowledge discovery, analytical assistance, document version reconciliation and evidence-supported report generation. The intended system coordinates modular agents, reusable skills, tools and workflows through versioned contracts and trusted services. The current repository is an engineering design and education package, not an operational system.

The verified main baseline includes [merged PR #2](https://github.com/mli-cyber/agentic-knowledge-platform/pull/2): Document 05 v0.3.1, Master Traceability Register v0.9.1, and completed integrated design review and offline structural validation. The next chapter is Document 06; do not repeat Document 05 review without a specific new finding. No implementation or deployment is authorized by this handoff. Existing source documents remain the authoritative owners of their definitions and statuses.

| Document | Verified status at source baseline |
|---|---|
| [00 — System overview](00_SYSTEM_OVERVIEW.md) | Draft available |
| [01 — Requirements and assumptions](01_REQUIREMENTS_ASSUMPTIONS.md) | v0.3.1; requirements, assumptions, risks and open decisions |
| [02 — Infrastructure](02_INFRASTRUCTURE_ARCHITECTURE.md) | v0.3.3; vendor-neutral deployment and trusted integration |
| [03 — Knowledge retrieval](03_KNOWLEDGE_RETRIEVAL.md) | v0.3.3; authority, provenance, hybrid retrieval and evidence |
| [04 — Agentic architecture](04_AGENTIC_ARCHITECTURE/README.md) | Module v0.4; 13 technical topics; later targeted integration alignment |
| [05 — MCP and tool integration](05_MCP_INTEGRATION/README.md) | Module v0.3.1; integrated design review closed, structural validation completed; implementation pending |
| [06 — Application and Workflow Architecture](06_APPLICATION_WORKFLOWS/README.md) | Phases 1–2 reviewed/merged PR #4/#5; 06.06–06.08 candidate in review; both WF logical 0.1.0 disabled |
| 07_IMPLEMENTATION_ROADMAP.md | Planned |
| 08_STANDARDS_ALIGNMENT.md | Planned |

## 2. Traceability inventory

Master register v0.9.1 records **220 unique identifiers**: 36 functional requirements, 18 nonfunctional requirements, seven proposed agent contracts, three proposed skill contracts, seven proposed tool contracts and 99 planned test cases, including 25 integration tests in Document 05. The remainder are directions, decisions, assumptions, risks and workflow reference records. All 220 master record rows and 99 planned acceptance test definitions were verified unchanged through the v0.3.1 corrections. All TEST records remain Planned. These counts are documentation inventory, not delivery completion or test pass rates.

Consult the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) for the exact meaning, owner, status and canonical source of each identifier. DIR = agreed project direction (not formal organizational approval); ADR = architecture decision record; FR/NFR = functional/nonfunctional requirement; AGT = agent; SKL = skill; TOOL = tool contract; WF = workflow; TEST = verification plan; DEC = open decision; ASM = assumption; RISK = risk; CMP/SPEC/EVD = reserved component/specification/evidence categories as defined in the register. Chapter and sequence numbers are navigation or identity, not priority or software version.

## 3. Design directions and boundaries to preserve

- Modular extensibility: [ADR-001](../decisions/ADR-001-modular-extensible-agentic-architecture.md) is the accepted project architecture direction; compatible new agents, skills, tools, services and workflows should not require substantial core orchestrator or existing application changes. Other ADRs remain candidates unless the current register shows otherwise.
- Platform independence: Foundry is optional, as are other approved cloud, on-premises and hybrid environments. No model, SDK (software development kit), hosting, database, vector engine, workflow engine or transport is selected.
- Governed authoritative reference library separate from permission-scoped working libraries; distinguish source authority, relevance, access, extraction quality and temporal applicability. Preserve original source and claim-level provenance; hybrid lexical/vector retrieval and evidence-sufficiency checks are explicit.
- Agent roles are logical contracts, not a mandatory count of model instances or services. A skill specifies a reusable method; a tool is a bounded operation; a workflow coordinates durable task execution; a model proposes, trusted services authorize and commit.
- Reactive, task-autonomous and proactive/event-driven modes are architectural directions. Initial delivery should emphasize read-only research, analysis and draft preparation. Discretion, authentication, authorization, consent and approval are separate; no operational permission is implied.
- Controlled agent-to-agent communication (DIR-011), scoped task artifacts, bounded challenges/negotiation and continuous replanning. Independent ready tasks continue during unrelated waits; message receipt, work admission, execution and result acceptance are distinct.
- Unified Capability Discovery is an authorized projection over owning catalogs; discovery, exact binding and execution admission are distinct. Progressive loading, compatibility checks, dependency closure, revocation and parent budgets remain mandatory design considerations. No additional physical registry is mandated.
- MCP (Model Context Protocol) is one adapter mechanism alongside direct service APIs and local functions. Share governed business logic where possible. Exact revision-specific interoperability is untested; protocol handles do not replace durable workflow state.
- Preserve partial/missing/conflicting/uncertain evidence and unknown mandatory requirement sets. No model may fabricate governing requirements, reviewer identity, source, approval or completion. Do not promote an incomplete draft as a released product.

## 4. Latest Document 05 milestone

Module v0.3.1 incorporates the integrated review of all eleven topics (05.00–05.10) and targeted corrections approved and merged through PR #2. The seven proposed TOOL identities and candidate contract revision 0.1.0 are stable and disabled; earlier draft schema shapes are not automatically compatible, and exact artifact digests must be pinned. See [05.02](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md), [05.03](05_MCP_INTEGRATION/05.03_TOOL_REGISTRY.md), [05.05](05_MCP_INTEGRATION/05.05_TOOL_EXECUTION.md), [05.06](05_MCP_INTEGRATION/05.06_SECURITY_AND_AUTHORIZATION.md), [05.07](05_MCP_INTEGRATION/05.07_DEVELOPER_GUIDE.md) and [05.08](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md).

| Existing artifact | Status / next use |
|---|---|
| [Tool contract schemas](05_MCP_INTEGRATION/schemas/tool_contracts.schema.json) | Seven candidate normalized input/result pairs, all read/propose |
| [Integration record schemas](05_MCP_INTEGRATION/schemas/integration_records.schema.json) | Fourteen candidate registry, authorization, execution, acceptance and conformance record types |
| [Candidate binding map](05_MCP_INTEGRATION/schemas/candidate_bindings.json) | Disabled, unassessed, dependency closures unresolved |
| [Structural fixtures](05_MCP_INTEGRATION/schemas/schema_fixtures.json) | 64 original positive/negative shape cases preserved unchanged; [58 review regressions](05_MCP_INTEGRATION/schemas/review_schema_cases.py) added |
| [Offline validator](05_MCP_INTEGRATION/schemas/validate_contracts.py) | Full JSON Schema Draft 2020-12 runner; corrected suite 122/122 expected outcomes matched; exit 0 |
| [Semantic fixtures](05_MCP_INTEGRATION/schemas/semantic_fixtures.json) | 21 synthetic reference cases; actual backend semantic/security tests pending |
| [Passage lookup package](05_MCP_INTEGRATION/examples/get_passage/README.md) | Disabled design fixture, no resolving endpoint or implementation; synthetic digest |
| [Synthetic execution trace](05_MCP_INTEGRATION/examples/synthetic_execution_trace.json) | Hypothetical operation, stale result handling and blocked incomplete report release |

The [integrated review record](05_MCP_INTEGRATION/INTEGRATED_REVIEW_2026-12-11.md) records full offline Draft 2020-12 validation: baseline 64/64 and corrected 122/122 fixture expectations, 28/28 input/result/record definitions with positive and negative cases, 105 root-union checks, four local-reference guards, exit 0 (Python 3.13.5; jsonschema 4.26.0). These are recorded structural validation results, not new tests executed during housekeeping and not runtime acceptance. The 21 semantic reference vectors were inspected but not executed as a backend suite. No live MCP, backend semantic, security, performance or end-to-end workflow test has been demonstrated. Do not relabel TEST-INT-020 through TEST-INT-025 or any of the 99 plans as passed merely because the files exist.

The shared [Capability Conformance Framework](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#5-shared-capability-conformance-framework) covers engineering conformance across agents, skills, tools and workflows. It is not a new required service or authorization mechanism. Document 04.04, 04.07, 04.09 and 04.10 have targeted alignments. No requirement or new agent/tool identity was allocated by the v0.3 or v0.3.1 refinements. Exact candidate schema digests changed; tool bindings remain disabled.

## 5. Next work — Document 06 architecture design

The current continuation is controlled by [PROJECT_STATE.md](../PROJECT_STATE.md), [TASK_REGISTER.md](../TASK_REGISTER.md) and [AGENTS.md](../AGENTS.md). This handoff provides technical context, not a second task register or authority to implement.

1. Refresh current main and read the project instructions, state, task register and retrieval protocol. Confirm the PR #2 merge and this handoff's merge state. Review the exact task-relevant specifications and report any changed baseline.
2. The user approved the outline and Phase 1 corrections; PR #4 verified merged. [06.04–06.05](06_APPLICATION_WORKFLOWS/README.md) are drafted for Phase 2 review. Read Document 01's existing WF-DOC-001 (document reconciliation reference journey) and WF-RPT-001 (controlled report generation reference journey), Document 03 evidence/authority, Document 04 planning, skills, orchestration, communication and extension patterns, and Document 05 reviewed contracts and scenarios. Identify unresolved dependencies and concrete human decisions.
3. Design the smallest useful end-to-end workflows: objective and acceptance criteria, typed inputs and outputs, governed source selection, task graph, eligible agent/skill/tool bindings, evidence and gaps, adaptive planning, human checkpoints, failure/recovery, effect boundaries and conformance. Maintain explicit workflow completion separate from tool result success. Do not invent approved report specifications or assume executable bindings.
4. Present the chapter structure and consequential choices to the user before detailed specification expansion. Use a temporary branch and pull request for substantive documentation changes. Keep existing identities and requirements; allocate new identifiers only with justified owning definitions and traceability in the same reviewed change.
5. After Document 06 review, proceed in sequence to Document 07 implementation roadmap and Document 08 standards alignment. Pilot, technology selection, operational authorization and runtime tests remain independent open gates.

Document 05's integrated design review is closed as a project milestone, not an operational acceptance. Reopen only for a concrete Document 06 interface gap, changed contract or implementation finding. Rerun the offline validator when relevant schema or fixture changes require it, or when explicitly requested; do not repeat the completed review by default.

## 6. Unresolved decisions and risks

Document 01 owns DEC-001–011. These remain the decisions to inspect and resolve with appropriate stakeholders; this handoff does not decide them:

| Decision | Pending question |
|---|---|
| DEC-001 / 002 / 003 | First users/use case; governing source ownership and precedence; actual corpus formats and scale |
| DEC-004 / 005 | Approved security boundaries, identity, hosting, model and retrieval technologies |
| DEC-006 / 007 | First report specification and approval roles; MCP versus direct tool inventory and supported protocol/SDK matrix |
| DEC-008 / 009 | Deterministic versus adaptive execution tradeoffs; measurable quality, cost, latency and reliability thresholds |
| DEC-010 / 011 | Authorized triggers/effects and approval policy; change impact, regression and reapproval |

Particular blockers for a real implementation: incomplete implementation/dependency closure, no selected pilot or technology stack, pending backend semantic, security and runtime verification, no actual authorization policy or report specification, no verified runtime. The documentation and synthetic examples can continue without resolving every deployment question; deployment and test claims cannot.

## 7. Continuation and review discipline

Use GitHub as durable source of project state. Retrieve only relevant files at the current main or explicitly identified review branch; use exact commit and artifact versions when citing a baseline. The permanent [AGENTS.md](../AGENTS.md), [MEMORY_RETRIEVAL.md](../MEMORY_RETRIEVAL.md), [PROJECT_STATE.md](../PROJECT_STATE.md), [TASK_REGISTER.md](../TASK_REGISTER.md) and [HANDOFF_PROTOCOL.md](../HANDOFF_PROTOCOL.md) are established with this handoff. Verify they are on main before treating them as reviewed repository instructions. Follow the actual repository README conventions. Use temporary branches and PRs for substantive changes; obtain user approval before merging architecture changes. A merged draft is not necessarily an approved operational design.

Keep each technical document readable, modular and implementation-oriented. Define abbreviations and record qualifiers at first use or link the master glossary. Preserve stable IDs and ownership; register new records with their definitions and tests in the same reviewed change. Keep source files canonical, avoid duplicate contracts and preserve old links when restructuring. Separate accepted directions, candidate designs, executable implementations and actual evidence. Use synthetic examples only unless explicit approval covers the data and environment. Do not transfer unrelated project or restricted organizational material into this repository.

When completing a task, record branch/PR, changed files, exact baseline and resulting revision, checks run and observed results, unresolved blockers, and the next authorized action. Stop for user review where architectural or scope approval is needed. Do not assume work happens in other conversations automatically.

## 8. New conversation resume prompt

```text
Resume the Agentic Knowledge & Reporting Platform.
Repository: https://github.com/mli-cyber/agentic-knowledge-platform

Retrieve AGENTS.md, PROJECT_STATE.md, TASK_REGISTER.md,
MEMORY_RETRIEVAL.md and HANDOFF_PROTOCOL.md from current main.
Follow the retrieval protocol and load docs/PROJECT_HANDOFF.md
and only the technical sources required for the next task.

Confirm the current baseline and identify the next eligible task.
Retrieve the Document 06 module guide and final integrated review record.
Verify the final review PR status; obtain owner disposition if pending.
After owner-approved merge, proceed to doc07-roadmap on separate direction according to
 the task register; do not repeat completed outline or Phase 1 work. Do not repeat completed
Document 05 integrated review or claim runtime acceptance.
Preserve reviewed identifiers, disabled candidate bindings,
and approval gates. Use temporary branches and pull requests.
This repository is separate from AI Claw.
```

**Phase 1 checkpoint:** [PR #3 merged](https://github.com/mli-cyber/agentic-knowledge-platform/pull/3); verified baseline [91669a10](https://github.com/mli-cyber/agentic-knowledge-platform/commit/91669a10153ede1c2afa8702e0a25712abbaf340500799b69169ba0136c73c1d). Candidate branch `docs/application-workflow-phase1`: module guide and 06.00–06.03. See [Phase 1 review record](06_APPLICATION_WORKFLOWS/PHASE1_REVIEW_2026-12-11.md) for v0.1.1 corrections. User authorized the recommended correction/review/merge and Phase 2 sequence; verify PR #4 merge before proceeding. All 220 IDs and 99 planned test definitions retained; no runtime checks, new technical IDs or enabled bindings. Verify actual PR/merge state and task register on resumption.

**Phase 2 checkpoint:** [PR #4 merged](https://github.com/mli-cyber/agentic-knowledge-platform/pull/4), verified baseline [e3fb382c](https://github.com/mli-cyber/agentic-knowledge-platform/commit/e3fb382c6e5230bc652ff44e81b820449750dbd4ab77e276ef4c0bb3664a0f3d). Branch `docs/application-workflow-phase2`: [06.04](06_APPLICATION_WORKFLOWS/06.04_DOCUMENT_RECONCILIATION.md) candidate WF-DOC-001 0.1.0, [06.05](06_APPLICATION_WORKFLOWS/06.05_RESEARCH_AND_ANALYSIS.md) shared procedure. Master v0.9.2 enriches only existing workflow row; all 220 IDs and 99 planned tests retained. No executable configuration, resolved runtime closure or acceptance-test result. Next: verify PR #5 merge, then 06.06–06.08. See Phase 2 review record. Verify actual branch/PR disposition.

**Phase 3 checkpoint:** [PR #5 merged](https://github.com/mli-cyber/agentic-knowledge-platform/pull/5), verified baseline [34236110](https://github.com/mli-cyber/agentic-knowledge-platform/commit/342361102aa5a5b328038481b3bdb40ca06d265114a9f7d324bc75a935ef6fa0). Candidate branch `docs/application-workflow-phase3`; 06.06–06.08, WF-RPT-001 logical revision 0.1.0, master v0.9.3. Both reference workflows disabled. No actual governing spec/SPEC ID, runtime closure, implementation pilot or acceptance result. Next: verify PR #6 merge then Phase 4; [Phase 3 review](06_APPLICATION_WORKFLOWS/PHASE3_REVIEW_2026-12-11.md). Verify actual PR and current main.

**Phase 4 checkpoint:** [PR #6 merged](https://github.com/mli-cyber/agentic-knowledge-platform/pull/6), verified baseline [47ead0f2](https://github.com/mli-cyber/agentic-knowledge-platform/commit/47ead0f23582f940c86ab02025329969af2129556d28e397d58cd4a1b7538825). Candidate branch `docs/application-workflow-phase4`; 06.09–06.12 draft, master v0.9.4, all 13 topic drafts present. Both workflow definitions and all bindings remain disabled. Five expected scenario traces and conformance plan, no executed workflow/acceptance suite. Next: verify PR #7 merge; [Phase 4 review record](06_APPLICATION_WORKFLOWS/PHASE4_REVIEW_2026-12-11.md), then separately directed comprehensive doc06-review before Document 07. Verify actual PR and main state; no implementation or pilot selected.

**Final Document 06 review checkpoint:** [PR #7 merged](https://github.com/mli-cyber/agentic-knowledge-platform/pull/7), verified baseline [8bd8e391](https://github.com/mli-cyber/agentic-knowledge-platform/commit/8bd8e391ab6a3f22f0524e2125e54f3344a216d406dfbc5d2596d18b533a97c3). Candidate branch `docs/application-workflow-integrated-review` module v0.5; [integrated review](06_APPLICATION_WORKFLOWS/INTEGRATED_REVIEW_2026-12-11.md), six targeted topic clarifications and limited 27-case independent reference oracle. Master v0.9.5; 220 IDs and 99 planned tests unchanged. No actual workflow schema, binding, pilot or operational authorization. Proposed sequence selected-pair then controlled draft; not approved. Next: owner disposition and merge final review candidate; then separately directed doc07-roadmap. No additional general Document 06 expansion. Verify actual main/PR state.

**End of handoff.** The pinned source commit is the last verified architecture baseline before the continuity change, not the commit containing this handoff. Refresh main and the task register on each resumption. If this handoff is still on a review branch, report the pending merge rather than assuming its governance is active.
