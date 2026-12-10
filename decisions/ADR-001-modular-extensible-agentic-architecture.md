# ADR-001 — Modular, extensible agentic architecture

**Status:** Accepted as a project-level architectural direction; subject to proof-of-concept validation and organizational authorization  
**Decision date:** 2026-12-10  
**Applies to:** Reference architecture, MCP capability design, agent orchestration, workflow implementation, and associated specifications  
**Related:** [System Overview](../docs/00_SYSTEM_OVERVIEW.md), [01 Requirements](../docs/01_REQUIREMENTS_ASSUMPTIONS.md), [04 Agentic Architecture](../docs/04_AGENTIC_ARCHITECTURE.md), [05 MCP and Tool Integration](../docs/05_MCP_INTEGRATION.md), `06_APPLICATION_WORKFLOWS.md`

## Identifier and terminology note

`ADR-001` means **Architecture Decision Record 001**: its number is a stable record identity, not a deployment version. `NFR-EXT-001` means **Nonfunctional Requirement / Extensibility / 001**. `AGT` means **Agent**, `TOOL` means a **tool/capability contract**, `WF` means **Workflow**, `MCP` means **Model Context Protocol**, and `SDK` means **Software Development Kit**. Follow the [Master Identifier and Terminology Guide](../docs/MASTER_TRACEABILITY_REGISTER.md) for every prefix, middle category code (such as `RSCH` = research), number and status. Example IDs in this ADR are not necessarily assigned records.

## Context

The project begins with governed knowledge retrieval, document intelligence, analysis, and controlled report generation. Future use cases may require new specialized agents, MCP services, tools, integrations, or workflows. Tight coupling to a fixed orchestrator, model, deployment platform, or domain-specific application would impede safe expansion.

The current design is **platform independent**. Foundry, approved cloud/on-premises platforms, and hybrid solutions remain candidate implementations rather than predetermined dependencies.

## Decision

**The platform shall support adding, modifying, versioning, disabling, or retiring agents, MCP services, tools, and workflows without requiring substantial changes to the core orchestrator or existing applications**, provided that changes remain within approved compatibility, authorization, resource, and governance boundaries.

Interpret "without substantial changes" as a **design objective to be verified** using representative extension tests, not as a guarantee that no changes will ever be needed.

We will:

1. Define versioned **capability contracts** for agents and tools: identifiers, schemas, description, scopes, data classification/handling constraints, permissions, errors, idempotency, timeouts, and observability.
2. Keep orchestration responsibilities distinct from tool implementations and deployment infrastructure. Prefer registry/configuration-driven discovery/routing over hard-coded assumptions about named agents or servers.
3. Model **workflow definitions** independently from individual agents: triggers, states, dependencies, retry/stop conditions, budgets, escalation/approvals, and outputs.
4. Use MCP for suitable standardized external capability exposure; permit conventional internal APIs where more appropriate. MCP servers do not themselves constitute agents.
5. Apply authorization at the backend/tool boundary, including metadata discovery; tool registration never grants permission. Human checkpoints remain mandatory for actions requiring designated approval.
6. Begin with the simplest working implementation. Use deterministic services for parsing, hashing, calculations, validation, state transitions, and access control; introduce adaptive agents where comparative evaluation justifies them.
7. Define agent/mcp/workflow registries and relevant regression/conformance checks before accepting an extension.

## Autonomous workflow classification

Document each workflow's **execution mode**, separately from its authority to act:

| Mode | Definition | Illustrative use |
|---|---|---|
| Reactive | User initiates one bounded interaction; agent uses allowable tools to answer. | Search authoritative references. |
| Task-autonomous | User initiates a goal; workflow adapts its intermediate steps, retries, and evidence gathering within limits. | Research and draft a report with validation loops. |
| Proactive / event-driven | An approved event or schedule initiates a bounded workflow without another user prompt. | Detect an updated reference and propose change-impact analysis. |

All three modes must specify authorization scope, allowed side effects, maximum step/cost/time budgets, stop conditions, escalation triggers, trace retention, and human approval gates. **Execution autonomy does not confer authority to publish, change reference status, waive mandatory rules, or access additional data.**

## Minimum catalogs

Detailed registries are defined in their respective technical documents:

- **Agent Registry** (`04_AGENTIC_ARCHITECTURE.md`): `AGT-ID`, name, goal, ownership, implementation type (LLM agent vs deterministic), trigger, allowed tool IDs, permitted decisions, input/output schemas, memory/state scope, budgets, stop/recovery/approval rules, tests, maturity status.
- **MCP Capability Catalog** ([05 MCP and Tool Integration](../docs/05_MCP_INTEGRATION.md)): server/capability ID, tool/resource name, version, JSON schema, permissions and data scopes, errors/idempotency, observability, backend dependency, compatibility status, test coverage.
- **Workflow Catalog** (`06_APPLICATION_WORKFLOWS.md`): `WF-ID`, user/event trigger, autonomy mode, state machine, participating agent/tool IDs, checkpoints, retry/compensation strategy, failure outcomes, evidence, measurable success criteria.

Statuses distinguish **Proposed**, **Experimental**, **Validated**, **Production-approved**, and **Retired**. No status asserts production security authorization by itself.

## Candidate acceptance checks (not yet approved targets)

1. Register one new read-only tool behind a test MCP server using its contract without altering core orchestrator source code.
2. Add a specialist agent using registered tools and existing workflow invocation semantics without rewriting the application API.
3. Add an event-driven workflow with independent trigger, state, human checkpoint, and cancellation/retry rules.
4. Demonstrate that an unauthorized caller cannot discover or invoke restricted capabilities.
5. Confirm older consumers remain functional under compatible additions; detect/reject breaking schema changes through versioning and regression tests.
6. Preserve traceability from the user/event trigger through agent decisions, tool calls, validations, and human approvals.

Thresholds for reliability, complexity, latency, cost, and extension effort will be selected in the requirements and evaluation plan—not invented here.

## Rationale and tradeoffs

- **Benefits:** Reusable domain capabilities, incremental delivery, clearer ownership, easier testing, substitution of platforms and models, and reduced duplicated integrations.
- **Costs/risks:** More contract discipline, version management, registry governance, failure isolation, and integration testing. Dynamic tool discovery increases security and observability needs.
- **Rejected alternative:** Hard-code every new agent and tool into one application-specific orchestrator.
- **Not selected yet:** Specific orchestration framework, MCP SDK/server layout, workflow engine, model, vector database, or deployment environment.

## Follow-up implementation artifacts

Record each resulting requirement, registered agent/tool/workflow contract, test and evidence record through the [Master Traceability Register](../docs/MASTER_TRACEABILITY_REGISTER.md). The owning specification contains the detailed contract; the master index preserves identity, status and the source link. Example IDs remain illustrative until explicitly allocated.

Translate this decision into a testable nonfunctional requirement (candidate `NFR-EXT-001`), then define contracts, registries, workflow schemas, permission checks, and demonstration tests in documents 01, 04, 05, 06, and 07.

**Scope caveat:** This is an agreed *project design direction*, not an assertion of current implementation, formal organizational requirements approval, compliance, or authority to deploy.
