# Project task register

**Version:** 1.1 · 2026-12-11  
**Scope:** Administrative project work tracking; not a second requirements, workflow or test registry.  
**Navigation:** [Current state](PROJECT_STATE.md) · [Agent instructions](AGENTS.md) · [Handoff](HANDOFF_PROTOCOL.md) · [Master Traceability Register](docs/MASTER_TRACEABILITY_REGISTER.md).

## Status conventions

Task keys are descriptive local administrative labels, not technical identifiers. Use PLANNED (prerequisite not yet met), READY (prerequisites met; user direction still required as applicable), ACTIVE (explicitly assigned), IN_REVIEW (deliverable awaiting decision), BLOCKED (cannot proceed), COMPLETE (defined task accepted or verified), SUPERSEDED (replaced). A completed documentation task is not implementation or runtime acceptance. Only the owner/user can authorize an architectural merge; no automatic assignment or chat-to-chat dispatch.

## Register

| Task key | Scope | Status at continuity checkpoint | Prerequisite / evidence / gate |
|---|---|---|---|
| foundation-design | Documents 00–03 foundation | COMPLETE (draft milestone) | [README](README.md); detailed implementation decisions remain open |
| doc04-design | Agentic architecture module and integration alignment | COMPLETE (design milestone) | [04 module](docs/04_AGENTIC_ARCHITECTURE/README.md) |
| doc05-design | MCP and tool integration module v0.3 | COMPLETE (design milestone) | [05 module](docs/05_MCP_INTEGRATION/README.md) |
| doc05-review | Integrated review, offline structural validation, corrections | COMPLETE | [PR #2](https://github.com/mli-cyber/agentic-knowledge-platform/pull/2) merged; [review evidence](docs/05_MCP_INTEGRATION/INTEGRATED_REVIEW_2026-12-11.md); 122/122 expected structural cases matched; all acceptance plans still Planned |
| continuity | Updated handoff and five permanent process files | COMPLETE | [PR #1](https://github.com/mli-cyber/agentic-knowledge-platform/pull/1); owner requested cleanup and merge. Merge verified at faca3064. |
| branch-housekeeping | Remove fully incorporated historical development refs | BLOCKED (non-blocking for design) | Authorized; no delete-ref action available in current connection. Reverify refs and open PRs before manual deletion; retain main. |
| doc06-outline | Propose Document 06 structure, scope and interface gaps | IN_REVIEW | [Proposed outline](docs/06_APPLICATION_WORKFLOWS.md); user authorized start, source review complete, structure/scope and PR approval pending. |
| doc06-specifications | Draft modular application/workflow specifications | PLANNED | User disposition on doc06-outline; temporary branch and PR; preserve existing workflow reference IDs and establish justified definitions |
| doc06-review | Integrated workflow review and relevant validation | PLANNED | Reviewed specifications, recorded actual checks, user merge approval |
| doc07-roadmap | Implementation roadmap and vertical-slice gates | PLANNED | Document 06 review disposition |
| doc08-standards | Standards/control mapping and verification evidence plan | PLANNED | Relevant reviewed requirements and architecture |
| implementation | Build and verify selected pilot | PLANNED | Explicit user activation, selected scope/stack, security authorization and roadmap gates |

## Task selection and update

The user explicitly assigned `doc06-outline`; its deliverable is now in review. The next gate is user disposition of the outline and merge approval, followed by `doc06-specifications` (06.00–06.03 first). Do not start detailed specifications without that disposition. A blocked optional cleanup does not block the design task. If a new request conflicts with an active task or changes architecture, document the discrepancy and obtain the user's direction. When work completes, record exact source baseline, output path, branch/PR, observed check results, limits, disposition and successor. Update this table and [PROJECT_STATE.md](PROJECT_STATE.md) together; use detailed handoff for supporting evidence rather than copying technical contracts. Keep prior milestone evidence in Git history and linked review records.

## Technical acceptance

The 99 planned TEST records are owned by the master register and canonical technical specifications. Offline structural fixture matches are limited evidence for part of TEST-INT-020, not a passing disposition for any registered acceptance plan. Semantic, authorization, runtime, interoperability and deployment checks remain pending and are not activated by this process register.
