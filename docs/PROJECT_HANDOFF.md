# Project handoff — Agentic Knowledge & Reporting Platform

**Handoff date:** 2026-12-11  
**Status:** Architecture and contract design; implementation not activated  
**Repository:** [mli-cyber/agentic-knowledge-platform](https://github.com/mli-cyber/agentic-knowledge-platform)  
**Verified source baseline:** [main at 993d2cf4c06c01dcd07417e34b559c86881ca8c4fd79dc86df1acb0c64aa9aac](https://github.com/mli-cyber/agentic-knowledge-platform/commit/993d2cf4c06c01dcd07417e34b559c86881ca8c4fd79dc86df1acb0c64aa9aac)  
**Read first:** [Project README](../README.md) · [Master Traceability Register v0.9](MASTER_TRACEABILITY_REGISTER.md)  
**Handoff scope:** Continuation of this repository only. This is a distinct project from AI Claw's external project-memory repository and from any existing operational application. Do not import unrelated data or assume their requirements.

## 1. Executive status

The project is a platform-independent reference architecture for governed organizational knowledge discovery, analytical assistance, document version reconciliation and evidence-supported report generation. The intended system coordinates modular agents, reusable skills, tools and workflows through versioned contracts and trusted services. The current repository is an engineering design and education package, not an operational system.

The latest main readback supersedes the earlier conversational checkpoint of Document 05 v0.2 and 93 planned tests: Document 05 is now v0.3, and the master register is v0.9. No implementation or deployment is authorized by this handoff. Existing source documents remain the authoritative owners of their definitions and statuses.

| Document | Verified status at source baseline |
|---|---|
| [00 — System overview](00_SYSTEM_OVERVIEW.md) | Draft available |
| [01 — Requirements and assumptions](01_REQUIREMENTS_ASSUMPTIONS.md) | v0.3.1; requirements, assumptions, risks and open decisions |
| [02 — Infrastructure](02_INFRASTRUCTURE_ARCHITECTURE.md) | v0.3.3; vendor-neutral deployment and trusted integration |
| [03 — Knowledge retrieval](03_KNOWLEDGE_RETRIEVAL.md) | v0.3.3; authority, provenance, hybrid retrieval and evidence |
| [04 — Agentic architecture](04_AGENTIC_ARCHITECTURE/README.md) | Module v0.4; 13 technical topics; later targeted integration alignment |
| [05 — MCP and tool integration](05_MCP_INTEGRATION/README.md) | Module v0.3; all 11 topic specifications refined; engineering contract and conformance artifacts |
| 06_APPLICATION_WORKFLOWS.md | Planned; next architecture chapter, not yet established as a versioned executable workflow catalog |
| 07_IMPLEMENTATION_ROADMAP.md | Planned |
| 08_STANDARDS_ALIGNMENT.md | Planned |

## 2. Traceability inventory

Master register v0.9 records **220 unique identifiers**: 36 functional requirements, 18 nonfunctional requirements, seven proposed agent contracts, three proposed skill contracts, seven proposed tool contracts and 99 planned test cases, including 25 integration tests in Document 05. The remainder are directions, decisions, assumptions, risks and workflow reference records. The previous 214 register rows were reported preserved in v0.9. All TEST records remain Planned. These counts are documentation inventory, not delivery completion or test pass rates.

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

Module v0.3 refines all eleven topics (05.00–05.10). The seven proposed TOOL identities and candidate contract revision 0.1.0 are stable and disabled; earlier draft schema shapes are not automatically compatible, and exact artifact digests must be pinned. See [05.02](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md), [05.03](05_MCP_INTEGRATION/05.03_TOOL_REGISTRY.md), [05.05](05_MCP_INTEGRATION/05.05_TOOL_EXECUTION.md), [05.06](05_MCP_INTEGRATION/05.06_SECURITY_AND_AUTHORIZATION.md), [05.07](05_MCP_INTEGRATION/05.07_DEVELOPER_GUIDE.md) and [05.08](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md).

| Existing artifact | Status / next use |
|---|---|
| [Tool contract schemas](05_MCP_INTEGRATION/schemas/tool_contracts.schema.json) | Seven candidate normalized input/result pairs, all read/propose |
| [Integration record schemas](05_MCP_INTEGRATION/schemas/integration_records.schema.json) | Fourteen candidate registry, authorization, execution, acceptance and conformance record types |
| [Candidate binding map](05_MCP_INTEGRATION/schemas/candidate_bindings.json) | Disabled, unassessed, dependency closures unresolved |
| [Structural fixtures](05_MCP_INTEGRATION/schemas/schema_fixtures.json) | 64 expected positive/negative shape cases |
| [Offline validator](05_MCP_INTEGRATION/schemas/validate_contracts.py) | Full JSON Schema Draft 2020-12 runner; execution pending per source baseline |
| [Semantic fixtures](05_MCP_INTEGRATION/schemas/semantic_fixtures.json) | 21 synthetic reference cases; actual backend semantic/security tests pending |
| [Passage lookup package](05_MCP_INTEGRATION/examples/get_passage/README.md) | Disabled design fixture, no resolving endpoint or implementation; synthetic digest |
| [Synthetic execution trace](05_MCP_INTEGRATION/examples/synthetic_execution_trace.json) | Hypothetical operation, stale result handling and blocked incomplete report release |

The source module reports 64/64 fixture expectations matched by a restricted keyword checker. That is not full standards-based schema conformance and not runtime acceptance. No live MCP, backend semantic, security, performance or end-to-end workflow test has been demonstrated. Do not relabel TEST-INT-020 through TEST-INT-025 or any of the 99 plans as passed merely because the files exist.

The shared [Capability Conformance Framework](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#5-shared-capability-conformance-framework) covers engineering conformance across agents, skills, tools and workflows. It is not a new required service or authorization mechanism. Document 04.04, 04.07, 04.09 and 04.10 have targeted alignments. No requirement or new agent/tool identity was allocated by the v0.3 refinement.

## 5. Next work — recommended sequence, not an approval to implement

**Immediate continuation:** review the current v0.3 interfaces and execute offline contract validation before moving into the next major design chapter. Do not recreate the already completed v0.3 refinement or restart from v0.2.

1. Re-read the current main commit, this handoff, the root README, master register, Document 05 module guide and targeted current specs; report changes since the pinned baseline. Verify any repository instructions that now exist.
2. Review 05.02, 05.03, 05.05, 05.06 and 05.08 together: tool shape/semantic invariants; binding and dependency lifecycle; independent execution/effect/business/validation/acceptance states; trusted identity and authorization; conformance gates. Inspect the exact relevant schemas and fixture definitions rather than relying only on prose.
3. In an approved local Python environment with jsonschema available, run the repository's offline validator:
   ```sh
   python docs/05_MCP_INTEGRATION/schemas/validate_contracts.py
   ```
   Record exact source commit, validator and dependency versions, command, observed results, failures and limitations. No network schema dereferencing. If the environment cannot run it, report the blocker; never invent output. Distinguish fixture-shape checks from semantic tests and full runtime acceptance. Recommend any needed correction through a branch and pull request (PR).
4. Review 05.07/05.09 for the minimum compatible implementation and missing tool dependencies. Present any consequential design changes and readiness recommendation to the user. Keep the seven tools disabled.
5. After review disposition and user direction, outline Document 06 — Application and Workflow Architecture. Use the existing reference journeys WF-DOC-001 and WF-RPT-001 and synthetic scenarios. Do not allocate executable versions, additional tools or report SPEC records until their owning contracts are defined and reviewed. Preserve human checkpoints, rule authority, evidence sufficiency, durable task state, operation acceptance, and workflow completeness. Start small rather than expanding the catalog prematurely.
6. Document 07 will sequence implementation, vertical-slice milestones, delivery and verification gates; Document 08 will map applicable standards to controls and evidence. Both remain planned. Revisit previous chapters when justified.

## 6. Unresolved decisions and risks

Document 01 owns DEC-001–011. These remain the decisions to inspect and resolve with appropriate stakeholders; this handoff does not decide them:

| Decision | Pending question |
|---|---|
| DEC-001 / 002 / 003 | First users/use case; governing source ownership and precedence; actual corpus formats and scale |
| DEC-004 / 005 | Approved security boundaries, identity, hosting, model and retrieval technologies |
| DEC-006 / 007 | First report specification and approval roles; MCP versus direct tool inventory and supported protocol/SDK matrix |
| DEC-008 / 009 | Deterministic versus adaptive execution tradeoffs; measurable quality, cost, latency and reliability thresholds |
| DEC-010 / 011 | Authorized triggers/effects and approval policy; change impact, regression and reapproval |

Particular blockers for a real implementation: incomplete implementation/dependency closure, no selected pilot or technology stack, pending full schema/semantic verification, no actual authorization policy or report specification, no verified runtime. The documentation and synthetic examples can continue without resolving every deployment question; deployment and test claims cannot.

## 7. Continuation and review discipline

Use GitHub as durable source of project state. Retrieve only relevant files at the current main or explicitly identified review branch; use exact commit and artifact versions when citing a baseline. The repository root did not contain AGENTS.md or MEMORY_RETRIEVAL.md at the source baseline (404 on read); do not invent their contents. Follow the actual repository README conventions. This handoff recommends temporary branches and PRs for substantive changes; obtain user approval before merging architecture changes. A merged draft is not necessarily an approved operational design.

Keep each technical document readable, modular and implementation-oriented. Define abbreviations and record qualifiers at first use or link the master glossary. Preserve stable IDs and ownership; register new records with their definitions and tests in the same reviewed change. Keep source files canonical, avoid duplicate contracts and preserve old links when restructuring. Separate accepted directions, candidate designs, executable implementations and actual evidence. Use synthetic examples only unless explicit approval covers the data and environment. Do not transfer unrelated project or restricted organizational material into this repository.

When completing a task, record branch/PR, changed files, exact baseline and resulting revision, checks run and observed results, unresolved blockers, and the next authorized action. Stop for user review where architectural or scope approval is needed. Do not assume work happens in other conversations automatically.

## 8. New conversation resume prompt

```text
Resume the Agentic Knowledge & Reporting Platform in GitHub repository
mli-cyber/agentic-knowledge-platform. This is separate from AI Claw.

Retrieve docs/PROJECT_HANDOFF.md from the handoff review branch if not yet
merged, and refresh current main, README, Master Traceability Register,
and the relevant Document 05 v0.3 specifications and schema artifacts.
Use GitHub as the source of truth and report any newer baseline.

Continue at the Document 05 contract/conformance review and full offline
Draft 2020-12 validation gate. Do not repeat completed v0.3 work. Inspect
05.02, 05.03, 05.05, 05.06 and 05.08 and the relevant schemas/fixtures.
Run the existing validator if the approved environment supports it;
report actual results and blockers, distinguish shape from semantic,
security and runtime evidence, and recommend any needed corrections.

Preserve existing identifiers and proposal/implementation status.
Keep all candidate bindings disabled. Use a temporary branch and pull
request for substantive changes; obtain approval before merging
architecture changes. Present findings and a readiness recommendation
before drafting Document 06 Application and Workflow Architecture.
```

**End of handoff.** The pinned commit is the design-state baseline inspected on 2026-12-11, not the commit containing this handoff. Refresh main on each resumption.
