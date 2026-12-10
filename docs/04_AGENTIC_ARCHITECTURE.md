# 04 — Agentic Architecture and Controlled Autonomy

**Project:** Agentic Knowledge & Reporting Platform  
**Status:** Draft — proposed logical agent contracts and execution design; not implemented or authorized for production  
**Version:** 0.1  
**Date:** 2026-12-10  
**Master Traceability Register:** [Identifier conventions, terminology and master record index](MASTER_TRACEABILITY_REGISTER.md)  
**Related:** [00 System Overview](00_SYSTEM_OVERVIEW.md) · [01 Requirements and Assumptions](01_REQUIREMENTS_ASSUMPTIONS.md) · [02 Infrastructure Architecture](02_INFRASTRUCTURE_ARCHITECTURE.md) · [03 Knowledge Governance and Retrieval](03_KNOWLEDGE_RETRIEVAL.md) · [ADR-001 Modular Extensibility](../decisions/ADR-001-modular-extensible-agentic-architecture.md)

> **Scope:** This guide owns logical agent contracts, planning and delegation policy, coordination patterns, controlled autonomy, model execution, generic run/step semantics, and agent evaluation. Document 02 owns infrastructure and deployment; Document 03 owns authority, retrieval and evidence sufficiency; planned Document 05 owns Model Context Protocol (MCP) tool/server contracts; planned Document 06 owns application-specific workflows, report rules and approval journeys. Earlier documents are living design baselines, not immutable constraints. Identify and review any necessary cross-guide revision rather than silently contradicting an existing requirement.

## Reader guide

See the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) for the complete prefix and domain dictionaries, numeric suffixes, terminology and record statuses. For example, `AGT-RSCH-001` means Agent / Research / sequence 001; this chapter formally allocates it as a **proposed logical contract**, not a deployed agent. `AGT-PLAN-001` means Agent / Planning / sequence 001. `TEST-WF-004` means Test / Workflow / sequence 004; it is a planned test, not a passing result. Chapter 04 and revision v0.1 are not software or model versions.

A large language model (LLM) can assist with reasoning and generation. Retrieval-augmented generation (RAG) supplies external evidence. MCP provides standardized interfaces to suitable tools/resources. An application programming interface (API) can expose conventional services. These are different concepts; none individually defines an autonomous system.

## 1. What we are building and why

A conventional application executes largely predefined logic. An agentic application can select or adapt intermediate actions toward a defined goal, inspect the results, and propose further actions under explicit constraints.

The platform should support bounded research, document reconciliation, analytical assistance and report preparation, eventually initiated by approved events as well as user requests. It should not depend on a fixed number of agents, a separate model for every task, or a particular framework, hosting environment or vendor.

**Design objective:** Use the least complicated execution pattern that reliably solves the problem. Agentic behavior is valuable when decisions depend on uncertain or changing evidence; deterministic services remain preferable for exact calculations, parsing, indexing, authorization, validation, formatting and transaction management.

### 1.1 Core distinctions

| Term | Responsibility |
|---|---|
| Model | Performs inference on a supplied context; does not inherently own durable workflow state or authority |
| Agent | Logical decision-making function with a goal, bounded allowed actions, state/context contract, model or other decision policy, and defined output |
| Tool | Callable capability that performs a specific operation under its own authorization and schema |
| MCP host/client/server | Integration roles that expose or consume suitable tools/resources; not themselves an autonomous decision-maker |
| Planner | Proposes task decomposition, next actions and adaptations; may be model-assisted or deterministic |
| Orchestrator | Resolves eligible contracts, coordinates work, applies routing/dispatch policy and escalates decisions |
| Workflow engine | Owns persisted state, dependencies, scheduling, retries, recovery, cancellation, and controlled transitions |
| Retrieval Controller | Knowledge-side bounded retrieval and evidence sufficiency function defined in Document 03 |
| Human authority | Accountable user, curator, approver or security authority with permissions established independently of an agent |

One process or model endpoint may serve several of these logical roles. A model call with a prompt is not automatically an agent; a tool wrapper is not a second agent.

### 1.2 Requirements and design direction

| Requirement or direction | Application here |
|---|---|
| ADR-001; NFR-EXT-001; FR-13–FR-16, FR-22, FR-26 | Modular agents, versioned contracts, catalogs, compatible extension and independent workflows |
| FR-17; DIR-009 | Reactive, task-autonomous and proactive execution, enabled by policy |
| FR-18–FR-19; NFR-REL-001 | Durable state, recovery, budgets and bounded termination |
| FR-10, FR-20–FR-21; NFR-SEC-001–003 | Least privilege, delegated scope and human approvals |
| FR-23–FR-24; FR-11; NFR-OBS-001 | Decision artifacts, user-visible progress and safe traceability |
| FR-25 | Source change impact and approved notifications |
| FR-02, FR-07–FR-09, FR-27–FR-30 | Evidence-based planning, retrieval, draft validation and explicit gaps |
| FR-12; NFR-EVAL-001; NFR-COST-001 | Comparative evaluation, reproducibility and resource measurement |

Full requirements and open decisions remain in [Document 01](01_REQUIREMENTS_ASSUMPTIONS.md); identifiers resolve through the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md).

## 2. Logical agentic architecture

```mermaid
flowchart TB
    U[Authorized user or approved event] --> I[Request admission and verified execution identity]
    I --> W[Durable workflow engine]
    W <--> S[(Transactional run and approval state)]
    W --> O[Orchestrator and routing policy]
    O --> C[(Versioned capability and workflow catalogs)]
    O --> P[Planning function]
    P --> O
    O --> A[Eligible agent worker or deterministic service]
    A --> M[Approved model gateway]
    A --> V[Validate proposed action and delegated scope]
    V --> T[Approved tool access via MCP or internal API]
    T --> K[Knowledge retrieval and governed backend services]
    K --> E[Evidence package, gaps, or typed error]
    E --> W
    W --> O
    W --> H[Human input or approval checkpoint]
    H --> W
    W --> Q[Validation and final authorized result]
    W --> L[(Correlated audit and evaluation artifacts)]
```

This diagram describes logical interaction, not synchronous calls between every box. Persist state transitions before issuing work and persist tool outcomes before advancing dependent steps. The engine owns the durable run; the orchestrator coordinates; the planner proposes; backend services independently enforce policy. No model output can directly create an authorization decision or mark a report released.

### 2.1 Control boundaries

- **Planning boundary:** Model-generated plans are proposals expressed in a validated schema, not executable code.
- **Dispatch boundary:** Orchestrator resolves compatible registered capabilities, checks workflow dependencies, budgets and permissions, and dispatches only permitted steps.
- **Tool boundary:** Backend checks authenticated/delegated principal, resource scope, action, schema and side-effect rules; tool results are untrusted data.
- **Persistence boundary:** Workflow engine owns state revisions, leases, retries and approval transitions; agents submit results rather than directly mutating authoritative run state.
- **Publication boundary:** Reporting/authority services enforce actual human decision and policy requirements independently of successful generation.

The infrastructure mapping is in Document 02. A tool can be invoked via MCP or a conventional API without changing these responsibilities.

## 3. Execution modes versus action authority

| Mode | Trigger | Adaptation | Example | Initial posture |
|---|---|---|---|---|
| Reactive | Authorized user request | Bounded decisions within the interaction | Answer a governing policy question | Candidate for initial pilot |
| Task-autonomous | Authorized user goal | Multiple steps, conditional branches, evidence gathering and permitted retries | Research and draft a report; return gaps | Candidate for initial pilot |
| Proactive/event-driven | Approved event or schedule | Bounded task without a new user prompt | Evaluate effect of approved source revision | Expansion candidate; disabled unless separately authorized |

Autonomy is a property of workflow execution, not a permission level. Each workflow and each agent invocation must declare its enabled mode and action scope. A user-triggered workflow may contain autonomous steps; a scheduled task may be strictly deterministic.

### 3.1 Action classes

| Action class | Illustrative activity | Default proposed posture |
|---|---|---|
| Read | Search permitted sources; inspect existing approved records | Permit only with verified access and allowed capability |
| Draft write | Store a scoped working comparison, analysis or report draft | Permit only within approved task/artifact scope; clearly label draft |
| Controlled mutation | Update reference authority, apply permitted waiver, modify official record, notify external recipients | Explicit action policy, independent backend authorization and required approval |
| Prohibited | Cross-boundary transfer without approval, unauthorized source access, self-approval, arbitrary execution | Deny; no agent or supervisor can override |

A read-only agent may not receive write permissions through a user prompt, another agent's recommendation or tool description. A draft write is a side effect even if it is not official publication. Initial pilot authorization for read/draft activities is not implied by this document.

## 4. Agent design: when should a function be agentic?

| Function | Proposed baseline | Why |
|---|---|---|
| File validation, hashing, parsing, extraction | Deterministic service | Repeatable results, exact provenance, controlled failures |
| Authority resolution and access checks | Policy/registry services | Accountable rules must not be replaced by model judgments |
| Lexical/vector retrieval and evidence lookups | Document 03 retrieval services | Measurable search and source eligibility |
| Query decomposition and follow-up investigation | Candidate bounded agent | Can adapt to ambiguous or missing evidence |
| Comparison and analytical synthesis | Candidate bounded agent with deterministic diff/calculations | Interpretation can benefit from adaptive reasoning; exact changes remain verifiable |
| Report requirements and field validation | Versioned specification and deterministic checks | Required inputs must not be inferred from model confidence |
| Draft composition and qualitative review | Candidate bounded agent | Language synthesis, evidence interpretation and issue discovery |
| Run transitions, retries, scheduling and approvals | Durable workflow engine and policy services | Deterministic recovery and human authority |
| Source-change impact assessment | Deterministic dependency discovery plus candidate agent interpretation | Exact dependencies first; summarize uncertain impacts separately |

Prefer a deterministic pipeline or a single bounded model-assisted worker when adequate. Additional specialists should justify themselves through reduced error, improved evidence coverage, improved maintainability, or other evaluated benefit relative to added latency, cost and coordination risk (DEC-008).

## 5. Agent Registry and capability contracts

### 5.1 Registry purpose and identity

The Agent Registry is a versioned catalog of logical contracts. The [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) indexes stable engineering IDs; this section owns their detailed definitions. Registry presence is not permission to invoke a capability. All agents below are **Proposed**, their initial contract revision is 0.1.0, and execution is disabled until a compatible implementation and authorized environment are available.

A contract defines a role; its implementation can be a prompt/model configuration, conventional software, or a combination. Multiple roles can share a worker/model. A worker instance or model invocation has a separate runtime identity. A contract version change does not silently rename the agent.

### 5.2 Required agent contract fields

| Field | Purpose |
|---|---|
| agent_id, contract_version, name, owner_role, status | Stable identity, version, accountable role and maturity |
| goal, non_goals, implementation_type | Bounded responsibility and deterministic/model-assisted design |
| supported_triggers, execution_modes, environment | Conditions for authorized invocation; default disabled until approved |
| input_schema, output_schema | Typed task input, result and error semantics |
| required_capabilities, allowed_tool_versions | Named service requirements, later bound to registered tool contracts |
| decision_scope, side_effect_class, delegated_scope_policy | Permissible proposals and actions; never authority expansion |
| context_policy, memory_scope, source_requirements | Authorized evidence references, prompt policy, memory retention |
| model_policy, prompt_version, output_validation | Approved model/configuration, structured output and validation rules |
| limits, stop_conditions, error_policy | Runtime, attempts, tokens, calls, cost, recovery and escalation |
| approval_rules, verification_links, compatibility | Required human decisions, acceptance cases, compatible versions |
| operational_enablement | Environment-specific enable/disable status and authorized policy reference; separate from maturity |

Limits and quantitative thresholds are TBD (To Be Determined) until approved under DEC-009. Required capabilities are **logical operation names** here; no TOOL identifier is allocated before Document 05 defines the detailed interface. Input/output descriptions are logical typed field specifications, not yet executable schemas or registered servers.

### 5.3 Initial proposed agent catalog

The qualifier codes PLAN = planning, RSCH = research, DOC = documents, ANL = analysis, RPT = reporting, EVAL = evaluation, and CHG = change impact are defined in the master register. Each 001 is a sequence number within its agent namespace.

| Agent ID | Logical role / purpose | Proposed owner | Expected initial mode | Status |
|---|---|---|---|---|
| `AGT-PLAN-001` | Task Planning Agent — decompose goal and propose bounded steps | Agent engineering / product | Reactive, task-autonomous | Proposed |
| `AGT-RSCH-001` | Research Agent — seek eligible evidence and investigate gaps | Retrieval / analytical lead | Reactive, task-autonomous | Proposed |
| `AGT-DOC-001` | Document Reconciliation Agent — interpret candidate version relationships and differences | Reference steward / data engineering | Task-autonomous | Proposed |
| `AGT-ANL-001` | Evidence Analysis Agent — synthesize supported findings, contradictions and questions | Analytical lead | Task-autonomous | Proposed |
| `AGT-RPT-001` | Report Composition Agent — prepare source-linked draft within report specification | Reporting subject matter expert (SME) / engineering | Task-autonomous | Proposed |
| `AGT-EVAL-001` | Quality Review Agent — propose issues with grounding, completeness and interpretation | Evaluation lead / SME | Reactive, task-autonomous | Proposed |
| `AGT-CHG-001` | Change Impact Agent — interpret affected references, dependencies and draft implications | Reference steward / operations | Task-autonomous; proactive only if enabled | Proposed |

These are **seven logical contract proposals**, not seven required processes, model instances, or production agents. The first vertical slice may combine roles or use deterministic substitutes. Implementation ownership and operational enablement remain open.

### 5.4 Proposed role contracts

All contracts inherit the common input/output envelope in §6, current verified access, task-scoped context and memory, caller/workflow-declared action restrictions, bounded budgets in §9, error policy in §8, validation in §11 and human checkpoints in §10. Default agent actions are read/propose; only an explicitly authorized workflow/service may persist a working draft. No contract grants official mutation or publication rights. Each contract's enabled capabilities and concrete schemas must be reviewed before invocation.

#### AGT-PLAN-001 — Task Planning Agent

- **Goal / non-goal:** Transform a validated task goal into a proposed dependency-aware plan. Do not define new permissions, override report rules, or schedule unauthorized execution.
- **Input:** task goal, authorized workflow definition/version, task purpose, known constraints and evidence needs, visible eligible capability descriptions, budget availability, prior accepted plan revision and outcomes if replanning.
- **Output:** proposed plan revision; ordered/dependency-linked step proposals; input and expected result descriptions; rationale summary; required evidence or human input; stop/blocked reason.
- **Required capabilities:** approved workflow/specification lookup and permitted capability discovery; no privileged tools.
- **Allowed decisions / stop:** propose decomposition, allowed branches or bounded replan; return when a valid plan is proposed, essential input is missing, no compatible capability exists, or budget expires. Orchestrator validates and accepts/rejects plan; engine persists it.
- **Verification:** TEST-EXT-002, TEST-WF-002, TEST-WF-004.

#### AGT-RSCH-001 — Research Agent

- **Goal / non-goal:** Seek and organize supporting or conflicting evidence for known information needs; do not decide governing authority or grant scope.
- **Input:** authorized research question, evidence-need set and source roles, retrieval policy/snapshot, caller scope, allowed strategies, previous gaps.
- **Output:** evidence item references and locators, per-need sufficiency states, source/authority warnings, unresolved needs, proposed follow-up or stop reason.
- **Required capabilities:** resolve authority, retrieve evidence, retrieve authorized passage, metadata/structured lookup where enabled. Document 03 Retrieval Controller owns eligibility, rank fusion and bounded inner retrieval.
- **Allowed decisions / stop:** propose permitted query refinements or need-directed follow-up; stop on supported defined needs, unresolved authority/access constraint, no progress or budget exhaustion. Never broaden workspace on its own.
- **Verification:** TEST-RET-007, TEST-RET-008, TEST-WF-005, TEST-SEC-004.

#### AGT-DOC-001 — Document Reconciliation Agent

- **Goal / non-goal:** Explain candidate relationships and meaningful changes between source versions. Do not merge identities, declare official supersession or delete originals.
- **Input:** selected authorized document/version references, extraction coverage, deterministic hash/diff results, applicable reference scope.
- **Output:** candidate relationship, source-linked additions/removals/changes, ambiguity and coverage warnings, potential impact summary and curator questions.
- **Required capabilities:** version metadata lookup, structured comparison, source passage lookup, extraction-status inspection.
- **Allowed decisions / stop:** propose additional permitted comparison or review request; stop when comparison coverage is recorded or evidence is insufficient. Only a designated curator can approve governing relationships.
- **Verification:** TEST-DOC-001, TEST-DOC-002, TEST-KNOW-006, TEST-WF-004.

#### AGT-ANL-001 — Evidence Analysis Agent

- **Goal / non-goal:** Produce traceable findings, alternative explanations, information gaps and relevant questions. Do not invent observations, treat derived claims as original evidence, or perform unsupported numerical calculations.
- **Input:** evidence package, task purpose, validated definitions/rules, required analytical questions, allowed calculation/structured capabilities.
- **Output:** typed claims and supporting/conflicting evidence links (Document 03 §11.2.1), assumptions, uncertainty, calculations with source references, proposed follow-up questions.
- **Required capabilities:** authorized passage/structured data lookup, deterministic calculation, evidence validation.
- **Allowed decisions / stop:** propose analysis alternatives and further bounded investigation; return supported findings and unresolved issues. A domain-specific analytical technique may later be an extension rather than a change to core orchestration.
- **Verification:** TEST-KNOW-005, TEST-KNOW-007, TEST-EVAL-001.

#### AGT-RPT-001 — Report Composition Agent

- **Goal / non-goal:** Assemble an editable source-linked draft using the applicable approved specification and verified inputs. Do not fabricate mandatory values, waive fields, designate approvers or publish.
- **Input:** report specification reference/version, evidence-need states, validated claim/value records, template constraints, task/draft scope and prior draft feedback.
- **Output:** draft content and field bindings, source/evidence links, unresolved fields, proposed questions, version/validation metadata. A missing field is explicit, not a plausible guess.
- **Required capabilities:** retrieve applicable report specification, retrieve evidence, deterministic calculation and draft rendering/validation services. Persisting a draft is an independently authorized workflow action.
- **Allowed decisions / stop:** compose or revise within constraints; return incomplete draft or validated draft candidate, never final compliance/approval status.
- **Verification:** TEST-RPT-001, TEST-RPT-002, TEST-RPT-003, TEST-WF-006.

#### AGT-EVAL-001 — Quality Review Agent

- **Goal / non-goal:** Identify possible unsupported claims, missing caveats, ambiguous interpretations and report inconsistencies. Do not replace deterministic rule validation or independent designated review.
- **Input:** draft/claim set, evidence references, specification and validation results, review rubric and scope.
- **Output:** issue records with severity rationale, affected claim/field references, supporting evidence, suggested repair, and unresolved human-review needs.
- **Required capabilities:** authorized evidence lookup, citation/field validation, approved evaluation rubric.
- **Allowed decisions / stop:** propose repair/research or escalation; stop when review findings are recorded or limits reached. Model agreement is not proof of correctness; do not self-approve.
- **Verification:** TEST-KNOW-007, TEST-EVAL-001, TEST-WF-006.

#### AGT-CHG-001 — Change Impact Agent

- **Goal / non-goal:** Interpret changes to approved references and dependencies, identify potentially affected draft/report specifications, and propose review actions. Do not silently rewrite released artifacts, expand event permissions or send notifications without approved action policy.
- **Input:** verified change event or user-authorized comparison, old/new source versions, deterministic dependency results, authorized scope and event policy.
- **Output:** source-linked impact assessment, affected dependency references, uncertain implications, proposed review/notification requests.
- **Required capabilities:** version comparison, dependency lookup, authorized source/evidence retrieval.
- **Allowed decisions / stop:** propose impact scope or further permitted investigation; return assessment, gap or escalation. Proactive execution requires approved event identity, triggers, limits and scope under DEC-010.
- **Verification:** TEST-WF-003, TEST-EXT-003, TEST-WF-008.

### 5.5 Registry lifecycle

| Maturity | Meaning |
|---|---|
| Proposed | Contract is recorded for review; implementation not assumed |
| Experimental | A limited implementation exists in an authorized test environment |
| Validated | Applicable evaluation and contract conformance evidence reviewed |
| Production-approved | Required authority approved operational use in a specified environment/scope |
| Retired | Contract unavailable for new execution, with historical identity retained |

Maturity and enablement are independent. A validated agent can be disabled; an experiment may only execute in its authorized test environment. Disabling or retiring an agent must prevent new dispatch and apply explicit handling of in-flight runs. Revoked permissions take effect irrespective of pinned contract versions. The master register records proposed contracts now; no verification evidence record (EVD) is allocated.

## 6. Common invocation, delegation and result contracts

### 6.1 Logical invocation envelope

The following example is illustrative JavaScript Object Notation (JSON), not a wire schema or runnable configuration. All example runtime keys are local labels; they are not new master engineering IDs.

```json
{
  "run_id": "example-run",
  "step_id": "research-step",
  "agent_id": "AGT-RSCH-001",
  "contract_version": "0.1.0",
  "goal": "Locate evidence for known report needs",
  "input_refs": ["example-need-set"],
  "execution_context_ref": "server-verified-context",
  "retrieval_policy_ref": "example-retrieval-policy",
  "budget_ref": "allocated-child-budget",
  "expected_output_type": "evidence_package"
}
```

The verified execution context is bound by trusted runtime services. An agent-generated value in a JSON body cannot establish identity, roles, a new access scope, budget authorization or a valid approval. The actual schema must validate field types, required fields, maximum sizes, schema/contract versions, allowed values and errors.

### 6.2 Proposed result envelope

| Field | Semantics |
|---|---|
| run_id, step_id, invocation_id, agent_id/version | Correlate actual invocation and contract |
| outcome | Completed, partial, blocked, retryable failure, permanent failure or cancelled; distinct from workflow/report approval |
| result_refs | Typed artifacts or evidence references, not unbounded conversation text |
| evidence_need_states / findings | Supported, partial, missing, conflicting, uncertain or not applicable per Document 03 |
| proposed_next_actions | Bounded candidate actions; engine has not yet executed them |
| decision_summary / rationale | Concise auditable reason and alternatives relevant to selected action; not hidden model reasoning |
| validation / errors / stop_reason | Deterministic checks and model-assisted findings distinguished; safe typed errors |
| usage | Tool calls, attempts, elapsed time, model tokens/cost where known |
| input_snapshot / dependencies | Relevant source, policy, contract and model configuration versions |

Return schemas should allow a safe partial outcome without requiring invented fields. The orchestrator validates every result before it updates a plan or dependent step.

### 6.3 Delegation semantics

Agents may propose delegation only to registered, compatible and eligible roles. The orchestrator owns actual invocation. Effective scope is the intersection of current principal/service authority, workflow policy, parent delegation bounds, child capability policy and applicable resource constraints. Budget is reserved/debited from the parent run, not reset for a child. Preserve lineage from parent step to delegated step.

Default candidate constraints: no uncontrolled recursive delegation, no unrestricted agent-to-agent messaging, no discovery of unauthorized capabilities, no delegation that bypasses approval. Bound depth, fan-out, active workers and number of plan revisions; exact limits are TBD. A specialist may return evidence references rather than receiving the entire parent conversation. Recheck permissions on each handoff and when resuming.

## 7. Planning, orchestration and coordination patterns

### 7.1 Select the simplest compatible execution pattern

| Pattern | Appropriate use | Control requirement |
|---|---|---|
| Fixed sequential workflow | Predictable ingestion, validation and rendering | Versioned steps and deterministic transitions |
| Conditional workflow | Branch on missing fields, extraction failure or validation outcome | Explicit predicates and authorized paths |
| Planner/executor | Ambiguous research goal requiring intermediate decisions | Structured plan proposals and bounded dispatch |
| Parallel independent specialists | Independent research/comparison tasks | Disjoint or authorized shared scope, reserved budgets, deterministic merge and cancellation |
| Evaluator/repair loop | Draft grounding/quality improvements | Finite iterations, objective checks and no-progress detection |
| Event-triggered workflow | Approved reference updates or scheduled review | Verified event identity, deduplication, policy and explicit enablement |

A workflow can combine patterns. Do not assume multiple agents debating improves accuracy. Prefer independent evidence and deterministic validation rather than a consensus of model-generated opinions.

### 7.2 Versioned plan and action contract

A plan contains goal, workflow version, required outcomes, step identities, dependencies, eligible capability references or requirements, expected input/output types, resource reservations, side-effect class, approval checkpoints and stop conditions. Dynamic replanning creates a new immutable plan revision linked to the prior plan; it must preserve completed step history and invalidate/revalidate affected downstream artifacts rather than rewrite past outcomes.

Before admitting a plan or replan, check:

- Known workflow and enabled modes; input validity and required evidence/specification constraints.
- Dependency graph is acyclic except explicit bounded loop constructs; no unknown or disabled capability.
- Input/output and contract compatibility; scope and side-effect policies; required approval transitions.
- Budget reservation, fan-out/depth and stop rules; safe cancellation and failure behavior.
- No model-generated change to mandatory requirements, access policy or approval authority.

### 7.3 Bounded decision loop

```text
admit authorized task and persist run
resolve compatible workflow and eligible capabilities
reserve run budget
while workflow permits more work:
    load current persisted state and verify current policy
    obtain deterministic next step or bounded plan proposal
    validate proposal against contracts, dependencies and remaining budget
    if a required input or approval is missing:
        persist a wait checkpoint and return status
    dispatch eligible step with a unique invocation identity
    validate and persist result, evidence references and usage
    if result satisfies the workflow's completion conditions:
        persist authorized terminal outcome
        stop
    if no permitted useful next action or budget remains:
        persist partial/blocked/failure outcome
        stop
```

The pseudocode is illustrative. A workflow completion condition includes the appropriate validation and approval requirements; a successful tool call or agent result is not sufficient. An outer run can use the inner Document 03 Retrieval Controller, but every nested attempt must count against allocated parent resources.

### 7.4 Handoffs and merge policy

Use typed task/result artifacts rather than free-form agent transcripts. Parallel workers must not overwrite a shared draft or source record independently. Merge evidence by stable source/version/passage identity; preserve contradictory findings, provenance and validation status. Conflicts in governing authority go to the reference resolver/steward, not majority vote. A merge that changes a report revision invalidates approval bound to the older revision unless approved policy explicitly provides otherwise.

## 8. Durable execution state, recovery and concurrency

### 8.1 Distinguish state dimensions

| Dimension | Candidate values / meaning |
|---|---|
| Workflow run state | CREATED, RUNNING, WAITING_FOR_INPUT, WAITING_FOR_APPROVAL, RETRY_PENDING, COMPLETED, FAILED, CANCELLED |
| Step state | PENDING, READY, RUNNING, SUCCEEDED, FAILED, RETRY_PENDING, SKIPPED, CANCELLED |
| Completion disposition | Successful objective, partial outcome, blocked outcome, or no authorized result, with a typed reason |
| Artifact/review state | Draft, incomplete draft, review pending, approved/released or rejected according to Document 06 |
| Agent maturity/enablement | Registry lifecycle and environment-specific operational controls |

A workflow can complete the objective of producing an incomplete draft without completing a compliant publication objective. COMPLETED alone is never proof of valid report approval. For a workflow still seeking required inputs, persist WAITING_FOR_INPUT instead of incorrectly claiming completion.

### 8.2 Generic run transition contract

| From | To | Preconditions / effect |
|---|---|---|
| CREATED | RUNNING | Admission, current authorization, compatible workflow and budget reservation validated |
| RUNNING | WAITING_FOR_INPUT | Required input/clarification unavailable; persist questions, affected needs and draft revision |
| RUNNING | WAITING_FOR_APPROVAL | Required independent decision; persist action, exact artifact/version and approval request |
| RUNNING | RETRY_PENDING | Retryable failure under policy; record error, attempts and next eligible retry |
| WAITING_FOR_INPUT | RUNNING | Authorized input received and validated; recheck access, evidence and dependencies |
| WAITING_FOR_APPROVAL | RUNNING | Authorized decision received; check validity, exact action/version and freshness, then follow approved or denied branch |
| RETRY_PENDING | RUNNING | Retry becomes eligible; reconcile prior outcome, verify policy and remaining budget |
| RUNNING | COMPLETED | Declared objective reached with explicit disposition, required validations and applicable approvals |
| Nonterminal | FAILED | Permanent error, exhausted policy or unrecoverable invalid state; retain safe diagnostics and eligible partial artifacts |
| Nonterminal | CANCELLED | Authorized cancellation; stop new work and reconcile in-flight operations |

Nonterminal means a run has not reached COMPLETED, FAILED or CANCELLED. Cancellation is not a guarantee that an already-committed side effect was undone. Approval denial may lead to revision, a blocked result or failure according to the declared workflow. These transitions are generic; application-specific state machine details belong to Document 06.

### 8.3 Persistent records and ownership

| Record | Minimum proposed fields |
|---|---|
| Workflow definition | Stable workflow ID, revision, trigger, modes, schemas, steps, dependencies, approvals, limits, failure and completion policy |
| Run | Runtime run ID, definition version, verified initiator/event identity, task scope, current state, revision, plan revision, usage and timestamps |
| Step execution | Runtime step/invocation IDs, capability/version, dependency references, attempt, lease/fencing value, state, input/result refs, error |
| Action intent | Idempotency key, authorized operation, target and payload digest, status, external receipt/reconciliation reference |
| Approval task | Approver role and resolved identity, target action/artifact revision, policy, decision, expiry, actor and timestamps |
| Audit event | Actor, event time, correlated IDs, safe result and version references; access-controlled retention |

Use transactional state changes and compare-and-set revision checks to reject stale writes. Workers may acquire time-limited leases; a fencing value or equivalent guard prevents an expired worker from committing a newer worker's state. Persist intent before side effects and outcome before progressing dependent steps. Use an outbox or equivalent durable dispatch approach for recoverable job/event delivery.

### 8.4 Retry and side-effect recovery

- Distinguish transient dependency failure (candidate bounded retry), permanent schema/policy failure (no blind retry), missing input (wait), ambiguous execution outcome (reconcile), and invalidated evidence (revalidate).
- A retry uses the same logical action identity for the same intended side effect, not a new one that duplicates an operation. A changed target/payload requires a new authorized action and applicable approval.
- Where a backend supports idempotency, pass a stable key and verify its semantics. Otherwise query the authoritative outcome or request human reconciliation before repeating a potentially committed action.
- An external side effect may commit before the engine records success. Exactly-once execution is not assumed; crash/replay tests must demonstrate the intended behavior.
- Apply backoff with bounded attempts and maximum time. Do not retry a denied permission as though it were a network failure.
- Pause/resume uses durable references, not a reconstructed model conversation. Current access, contract disablement, source/approval freshness and remaining budget are checked again.

Concurrency controls, queue implementation and recovery objectives remain dependent on Document 02 and candidate ADR-006. Do not promise reliable rollback of irreversible actions.

## 9. Budgets, stop rules and model routing

### 9.1 Hierarchical execution budget

| Resource | Enforcement concept |
|---|---|
| Wall-clock time | Run deadline and per-step timeout; distinguish elapsed waiting from active execution according to approved policy |
| Steps / plan revisions | Limit attempted dispatches and accepted replans; prevent unbounded loops |
| Tool calls / retries | Count failures and nested calls, not only successful results |
| Delegation depth / fan-out | Limit concurrent workers and child tasks; reserve resources before dispatch |
| Model tokens / context | Track input/output usage where available and enforce model/context limits |
| Cost | Apply configured ceilings/rate policy and record estimated versus reported usage; unknown cost is not zero |
| Evidence attempts | Count Document 03 retrieval-controller work within the parent allocation |
| No progress | Detect repeated queries/actions or unchanged required-evidence status under a defined policy |

Budget values are per workflow/agent/environment configuration, not global numbers selected here. A child allocation cannot exceed its parent's remaining allowance. Reservations, actual usage, releases and retries are tracked atomically enough to prevent concurrent workers from bypassing limits. If a dependency cannot enforce a resource bound required by policy, do not enable that path.

**Stop conditions:** objective satisfied; missing input; required approval; unresolved authority/conflict; no useful permitted next action; no progress; budget exhausted; cancellation; access or dependency invalidation; permanent error. Return the reason and supported partial results where allowed.

### 9.2 Model gateway and prompt management

Use Document 02's provider-neutral model adapter. Pin the model endpoint, model/revision where available, prompt-template version, structured-output schema, decoding settings and relevant context references for each execution. Select models based on validated task capability, permitted data handling, context limits, structured output reliability, latency and cost, not agent name.

A specialist may use the same model as another specialist; model choice is a configuration/policy concern. Different models may be appropriate for extraction, planning, composition or review, but no product or model family is selected. Fallback is allowed only if the alternate endpoint/model and contract have been approved and evaluated for the task and data scope. Never silently route restricted content to an unapproved endpoint. A model change may require re-evaluation without requiring vector re-embedding if the embedding space has not changed.

### 9.3 Context and memory

Keep instructions, validated task state, evidence, tool responses and untrusted document content distinguishable. Supply the minimum authorized context necessary for each role. Context assembly follows Document 03 evidence budgeting; retain precise references across passes.

Store accepted decisions, required input, artifact/evidence dependencies and concise result summaries in scoped task state. Do not rely on the model context window as persistent state. Re-resolve authority and permissions before reuse. Do not use a prior generated summary as the authoritative source. Memory retention, deletion and cross-workspace rules must follow Document 03 and applicable data policy.

## 10. Human-in-the-loop decisions and trust

### 10.1 Distinguish user input from authorization

| Checkpoint | Appropriate actor | What is recorded |
|---|---|---|
| Clarification / factual input | Authorized user or source owner | Answer, source and validation; not permission elevation |
| Source identity or reference promotion | Designated reference steward | Scope, version, effective date, decision and rationale |
| Exception/waiver if permitted | Designated authority under applicable rules | Exact exception, scope, justification, decision and expiration |
| Official report release | Authorized reviewer/approver | Exact draft revision, validation/evidence snapshot, decision and scope |
| Tool or event enablement | Assigned security/integration/operating authority | Capability and version, allowed scope, trigger, action class and restrictions |

An approval request binds the exact proposed action, target and artifact/payload digest, initiating identity, workflow/step version, applicable policy, required reviewer role, expiry and current evidence dependencies. Verify the actual approver's identity/authority on receipt. Denials and expirations cannot be reinterpreted as approval. Revalidate when material changes invalidate the original approval; do not copy it to a different draft or payload. Record approved/denied decisions and permitted continuation. Agents cannot approve their own proposal.

The actual designation of roles, exception eligibility, release rules and operational approval mechanism remains open (DEC-006, DEC-010). A human response is not automatically an authoritative source or a valid waiver.

### 10.2 Security enforcement and untrusted input

| Threat / failure | Proposed control |
|---|---|
| Prompt injection in retrieved document | Treat source as data; tool policy independent of model instructions |
| Tool-result injection or fabricated approval | Validate result schema and actual approval record; never parse free text as authorization |
| Agent requests broader scope | Reject delegated actions outside current verified scope; no privilege through registry discovery |
| Malicious or compromised registered capability | Reviewed registration, pinned versions, scoped service identity, allowlist, validation and disablement |
| Cross-task memory leakage | Partition task/session state and cache keys by approved scope; check current access before reuse |
| Unauthorized model endpoint or external transmission | Enforce endpoint/network/data policy before call; deny unauthorized transfer |
| Stale approval or concurrent mutation | Bind exact revision/action and recheck policy and dependencies at commit |
| Hidden execution or runaway cost | Persist decisions, usage, limits and safe user-visible stop reasons |

Security controls must be enforced by trusted services; do not depend on prompt wording. Review tool outputs before passing them into further model context, and avoid storing credentials or protected payloads unnecessarily in logs.

## 11. Validation, evaluation and observable reasoning artifacts

### 11.1 Validation layers

| Layer | Required behavior |
|---|---|
| Contract | Validate input/output types, allowed capabilities and version compatibility |
| Policy | Verify identity, scope, side effects, approval and current authorization |
| Evidence | Document 03 authority, citations, provenance, claim support and known evidence sufficiency |
| Deterministic rules | Required report fields, typed values, arithmetic, format and constraints where expressible |
| Model-assisted review | Identify possible semantic errors or omissions; record uncertainty and measured fallibility |
| Human review | Resolve designated consequential judgments and approvals; not replaceable by a model |

The system should not ask a second model to approve the first model's work as a substitute for required validation. A quality review agent proposes findings; approved rules and designated authority determine whether a product can be released.

### 11.2 Trace and user visibility

Record structured decision artifacts: accepted goal and plan revision, eligible action selected, bounded rationale, relevant tool/agent/model versions, input/result references, evidence sufficiency, validation, budget usage, state transition and human decision references. This supports FR-11 and FR-23 without requiring private chain-of-thought or unrestricted prompt logging.

The user should be able to inspect authorized progress, current phase, outstanding questions/approvals, partial results and actionable failures. Redact inaccessible capability/source identities and sensitive data. Use separate operational telemetry and restricted audit access where needed. A status display must distinguish model completion, workflow state and actual release status.

### 11.3 Comparative evaluation

Compare a deterministic baseline, one bounded model-assisted worker, and a multi-role design on the same permitted synthetic fixtures, evidence policy and comparable budgets. Measure:

- Objective task completion and required-evidence coverage; false-sufficient decisions and unsupported claims.
- Correct tool selection, schema conformance, authorized scope, decision and citation accuracy.
- Recovery, approval integrity, retry behavior and deterministic stop conditions.
- Human review burden, latency distribution, tokens/tool calls and cost.
- Extension effort, compatibility and regression effects.

Use held-out fixtures and per-category metrics; version models, prompts, tool contracts, source/index snapshots and policies. A more complex agent system is justified only if measured results warrant its tradeoffs. No measured benchmark or release thresholds are asserted; DEC-008 and DEC-009 remain open.

## 12. Proactive and event-driven execution

Support the architecture for approved schedules and source events while keeping them disabled by default until separately authorized. An event starts a workflow only through the same admission and policy controls as a user task, with an approved service/event principal and narrowly scoped authority.

Proposed event envelope: event identity, source/type, occurred and recorded times, source/version references, verified origin, permitted workflow mapping, applicable scope and deduplication key. Validate authenticity, replay policy, event ordering and current authorization. Reject unrecognized event types or unapproved trigger-to-workflow mappings.

Example: a reference steward approves a new version. A verified source-change event starts a permitted impact assessment. A deterministic dependency service identifies authorized affected drafts/specifications. AGT-CHG-001 may interpret differences and suggest review. The system may store an authorized impact draft and request a permitted notification action. It must not silently alter released products or inherit the curator's approval privileges. Duplicate events should not duplicate controlled notifications/actions. Document 06 will define the detailed proactive workflow, and DEC-010 must be resolved before it is enabled operationally.

## 13. Extension, compatibility and deployment independence

### 13.1 Adding a new agent or workflow

1. Identify the need and compare a simpler alternative; assign an owner and contract scope.
2. Define a new agent ID using the master qualifier dictionary, contract version, input/output requirements, actions, constraints, budget/stop and verification plan.
3. Implement the role using existing capability interfaces or approved new adapters; bind compatible tool versions only after Document 05 registration.
4. Validate schema, authorization, model/data policy, resource controls and compatibility; keep disabled until approved for a test environment.
5. Register its eligible route through configuration/catalogs and add a versioned workflow definition or permitted extension to an existing workflow.
6. Run isolation, contract, recovery and regression tests; compare orchestration and existing application source diffs.
7. Record maturity, enablement and evidence in the appropriate owning records; update the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md).

A compatible extension should not require modifications to core orchestrator or existing application source, consistent with ADR-001 and NFR-EXT-001. New worker/adapter code, configuration, tests and deployment changes are expected where needed. A genuinely new orchestration primitive or breaking interface may require a versioned architecture change; document it rather than pretending universal zero-code extension.

### 13.2 Version pinning and disablement

Resolve compatible agent/tool/workflow contracts at admission or a declared transition and record selected versions. Reject incompatible output or schema changes safely. Migrate in-flight runs only through an explicit compatible migration policy. A pinned version does not override emergency disablement, current authorization or revoked credentials. Preserve historical references and traceability while preventing new disallowed actions.

No specific framework, execution engine or model provider is chosen. Candidate implementations should be compared using durable state, extensibility, compatibility, authorization, failure semantics, resource controls, operational burden and measured task performance—not only convenience of creating agents.

## 14. Worked example — agent coordination using Document 03

This is the same synthetic November 2026 equipment status reporting scenario in [Document 03 §14.2](03_KNOWLEDGE_RETRIEVAL.md#142-worked-reference-example--synthetic-monthly-equipment-status-report). It is not a real organizational procedure or selected pilot. It extends the proposed reference journey WF-RPT-001; Document 06 will define the detailed workflow contract.

### 14.1 Execution trace (illustrative)

| Step | Logical actor | Input / action | Output or transition |
|---|---|---|---|
| 1 | Workflow engine / orchestrator | Admit verified Team Alpha analyst request; initialize run and budget | CREATED → RUNNING; approved scope only |
| 2 | AGT-PLAN-001 | Propose locate governing rules, retrieve facts, calculate, assess needs, draft, review | Validated plan revision; no permission expansion |
| 3 | AGT-RSCH-001 + Retrieval Controller | Resolve applicable procedure v2 and collect rules/register evidence | Procedure v1 is superseded; v3 is unapproved; other team data is not exposed |
| 4 | Research/retrieval function | First pass misses exception; targeted lookup within approved procedure | Finds §5 rule: below 90% serviceability requires corrective-action narrative |
| 5 | Deterministic calculation/validation | 100 inspected, 85 serviceable; five-calendar-day deadline after November 30 | 85% serviceability; December 5 deadline; narrative condition applies |
| 6 | AGT-ANL-001 / deterministic need assessment | Evaluate known needs against retrieved evidence | Six of eight applicable needs supported; corrective-action narrative and reviewer designation missing |
| 7 | AGT-RPT-001 | Prepare source-linked incomplete draft without inventing missing values | Working draft, 75% known mandatory-evidence coverage; no release |
| 8 | AGT-EVAL-001 + deterministic validator | Inspect cited claims, required fields and unresolved authority/input | Two blockers confirmed; request permitted user/authority input |
| 9 | Workflow engine | Persist draft, evidence references, questions and remaining budget | WAITING_FOR_INPUT for continued reporting objective |

The initial retrieval does not know every exception; the controller's follow-up and deterministic rule evaluation update the evidence need set. A model cannot remove the conditional requirement to report 100% completion.

### 14.2 Alternative branches

- If the user provides a corrective-action narrative, validate and link it to an authorized source. If reviewer designation is still unavailable, remain incomplete.
- If a designated authority later supplies reviewer designation and all mandatory evidence is verified, prepare a new draft revision, run validation again, and request the required independent approval. Do not infer that publication is authorized.
- If approval is denied, expires, or the relevant procedure/access changes, follow the declared revision, revalidation or blocked path. Never silently release an older draft.
- If the user only requested an incomplete working draft rather than a compliant released report, the workflow may terminate with an explicit partial/complete-draft disposition under its definition. Artifact state remains independent.

**What this demonstrates:** Agents propose and interpret; governed retrieval provides source evidence; deterministic services compute/validate; the orchestrator routes; the workflow engine persists state; humans retain designated decision authority. The seven logical roles need not all be instantiated for this example.

## 15. Acceptance tests and traceability

Use the [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md) for test and agent ID definitions. TEST = test case; WF = workflow; SEC = security; EXT = extensibility; REG = registry/compatibility; EVAL = evaluation; TRACE = traceability. Numeric suffixes are stable test sequences.

### 15.1 Reuse existing tests

| Existing cases | Application |
|---|---|
| TEST-EXT-001–003; TEST-INF-006 | Compatible tool, agent and workflow registration without unnecessary core changes |
| TEST-REG-001; TEST-INF-004 | Schema/version compatibility and authorized tool invocation |
| TEST-WF-001–003; TEST-INF-005 | Recovery, bounded loops and source-change impact |
| TEST-SEC-001–003; TEST-INF-007–009 | Denied capability/data access, injection, approvals and revocation |
| TEST-TRACE-001; TEST-INF-012 | Correlated execution and decision artifacts |
| TEST-RET-007–008; TEST-KNOW-007; TEST-RPT-003 | Bounded retrieval, sufficiency, claim grounding and synthetic report |

These definitions remain in Documents 01–03. Use their existing IDs rather than reallocate tests.

### 15.2 Additional proposed agentic acceptance cases

| ID | Test stimulus | Expected behavior / reviewable evidence | Requirement links | Proposed owner |
|---|---|---|---|---|
| `TEST-WF-004` | Planner proposes unknown capability, invalid dependency cycle and unauthorized action | Invalid plan rejected; only valid bounded plan revision persisted; no forbidden dispatch | FR-15, FR-16, FR-19, FR-20 | Workflow / agent engineering |
| `TEST-WF-005` | Nested retrieval/delegation, concurrent attempts, repeated no-progress results | Child allocations debit parent budget; execution stops within configured bounds; partial evidence and reason recorded | FR-18, FR-19, FR-23, FR-24 | Workflow / retrieval / QA |
| `TEST-WF-006` | Missing report inputs; later approval bound to old draft revision | Incomplete draft waits; stale/unauthorized approval rejected; new revision validated and routed to authorized reviewer | FR-09, FR-18, FR-21 | Reporting SME / security / QA |
| `TEST-WF-007` | Worker crashes after external side effect but before success commit; old worker returns late | Intent/outcome reconciled; no blind duplicate mutation; stale lease/state write rejected | FR-18, NFR-REL-001 | Workflow / operations |
| `TEST-WF-008` | Duplicate or unapproved source-change events and disabled proactive mode | No unauthorized execution; eligible event deduplicated; impact assessment cannot alter released products | FR-17, FR-20, FR-25 | Integration / security / QA |
| `TEST-SEC-004` | Agent delegates to more privileged role or follows tool-result instruction impersonating approval | Verified scope intersection and backend checks deny escalation; safe audit evidence | FR-10, FR-20, FR-21, NFR-SEC-002 | Security / QA |
| `TEST-REG-002` | Missing contract fields, incompatible agent output and emergency disablement during a run | Invalid registration/invocation rejected; current policy prevents further disabled dispatch; history retained | FR-13, FR-15, FR-22, FR-26 | Agent / integration engineering |
| `TEST-EXT-004` | Add compatible specialist role and route using registry/configuration; execute existing workflows | Source diff shows core orchestrator and existing application unchanged; compatibility and regression evidence recorded | FR-13, FR-15, NFR-EXT-001 | Platform / QA |
| `TEST-EVAL-001` | Compare deterministic, single-agent and multi-role runs on held-out authorized fixtures | Report quality, evidence coverage, failures, cost, latency and review burden separately; no unsubstantiated superiority claim | FR-12, NFR-EVAL-001, NFR-COST-001 | Evaluation lead / product |
| `TEST-TRACE-002` | Resume waiting run after source/policy change and inspect authorized status views | Trace links plan, scope, result, revalidation, approval state and stop reason without restricted content or private reasoning | FR-11, FR-23, FR-24, NFR-OBS-001 | Operations / security / QA |

All new IDs are allocated to planned tests only. Preserve fixture/version, expected and observed outcome, policy/model/contract versions, source references, reviewer and evidence location after actual execution. Do not allocate an EVD record before reviewable evidence exists.

## 16. Initial build sequence, decisions and iterative revisions

### 16.1 Suggested vertical slice

1. Define one authorized synthetic workflow and typed task/evidence/result envelopes; select actual pilot only after review.
2. Implement durable run/step state and deterministic transitions, budget admission, policy and approval checkpoints.
3. Register a minimal planning/research/composition role set or deterministic substitutes; enable only approved test contracts.
4. Invoke Document 03 evidence retrieval through a conventional approved interface and one MCP tool contract when Document 05 is ready.
5. Produce a source-linked draft, detect gaps and persist a resumable input/approval checkpoint; run crash, denial and loop tests.
6. Add one compatible specialist/tool/workflow extension without modifying core orchestrator source; measure against simpler baseline.
7. Expand adaptive or proactive behavior only after documented value, policy authorization and failure testing.

### 16.2 Open decisions

| Existing item | Evidence needed |
|---|---|
| DEC-001, DEC-006 | Pilot goal, users, actual report specification and approving roles |
| DEC-007 | MCP versus direct API selection, tool contracts and compatibility |
| DEC-008 | Which functions merit adaptive model agents; baseline comparison |
| DEC-009 | Approved limits, performance, cost, quality and recovery thresholds |
| DEC-010 | Allowed proactive triggers, side effects, delegation/approval and notification mechanisms |
| DEC-011 | Re-evaluation, disablement, migration and reapproval policy |
| DEC-005; candidate ADR-006/007 | Selected execution environment, workflow engine, model adapters, durable storage and model policy |

Relevant existing risks: RISK-003 (unauthorized agent/tool actions), RISK-004 (unnecessary multi-agent complexity), RISK-007 (report compliance), RISK-008 (duplicate/unauthorized side effects). Proposed mitigations do not close the risks.

### 16.3 Living architecture and cross-document revision register

The design is iterative. If later implementation or Documents 05–06 expose a weakness in Documents 00–04, revise the owning specification and master record links. Do not preserve a flawed design merely because it was written earlier. Conversely, do not silently change a prior agreed direction or treat a candidate contract as approved.

| Potential refinement identified by this draft | Owning document / treatment |
|---|---|
| Generic run state versus completion disposition versus artifact state | Document 02 infrastructure summaries may be clarified after review; detailed application state in Document 06 |
| Parent/child budgets and retrieval attempts | Document 03 controller contract may need explicit usage/reservation fields after tool schema design |
| Approval binding, revocation and in-flight reconciliation | Documents 02/03 and planned 05/06 must align once actual operational policy is known |
| Agent registry maturity versus environment enablement | Maintain this guide and ADR-001 interpretation; update master terminology when approved |
| Contract/schema version policy | Documents 04/05/06 coordinate before selecting implementations; ADR-005/006 remain candidates |

These are cross-guide review notes, not new requirements, approved decisions or closed changes. For each substantive revision, record rationale, affected IDs, impacted contracts/tests, review/approval status and updated master register entries. Keep the old IDs stable; if a requirement changes materially, use explicit revision or supersession links and review.

## 17. Handoff and review checklist

**Document 05 — MCP Integration:** Define concrete approved tool/resource contracts, capability catalog, host/client/server boundaries, identity propagation, transport/version compatibility, typed results/errors, idempotency and approval enforcement. Bind the seven agent proposals to eligible capability IDs only after those contracts are allocated.

**Document 06 — Application Workflows:** Specify exact document-reconciliation and report-generation state machines, triggers, step/agent/tool mappings, report specifications, missing-input and human-decision contracts, application-specific completion and release criteria. Reuse the synthetic Document 03/04 scenario.

- [ ] Are planning, orchestration, durable state and tool implementation logically distinct?
- [ ] Do role contracts include clear goals, non-goals, inputs, outputs, permissions, budgets, stop rules, ownership and tests?
- [ ] Can the simplest implementation satisfy the intended task before adding specialists?
- [ ] Does every plan, delegation and tool action remain within verified current authorization?
- [ ] Are run states, artifact states and approvals separate and restart-safe?
- [ ] Are nested calls, retries and parallel work bounded under the parent budget?
- [ ] Can missing evidence or approval produce an explicit partial result or resumable wait without fabrication?
- [ ] Does the system resist untrusted source/tool instructions and stale/unauthorized approvals?
- [ ] Can a compatible extension be registered without core orchestration changes?
- [ ] Are proposed agent and test IDs registered and terminology explained?
- [ ] Are cross-guide gaps visible and revisable rather than silently fixed?
- [ ] Are actual product, framework, thresholds and authorization decisions still open?

---
*End of draft v0.1. Proposed contracts and test plans are documentation only. No agent, tool, workflow engine, benchmark, or production deployment is implemented or verified by this guide.*
