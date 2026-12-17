# Agentic Knowledge & Reporting Platform

**Status:** Draft architecture and implementation planning  
**Design posture:** Platform-independent, standards-informed, implementation-oriented  
**Repository purpose:** A living engineering reference for designing, validating, building, testing, and operating a governed agentic knowledge and reporting system.

## Why this repository exists

The system is intended to help authorized users discover authoritative information, analyze evidence, compare document versions, and generate traceable reports under approved requirements. The documentation is both an educational how-to guide and a future implementation specification.

**Reusable-platform mission.** The intended product is a **shared, governed capability for organizational knowledge, evidence-based analysis and generation of validated mission products**, not a NORTHBOT rebuild or replacement mandate. Different applications compose common retrieval, authority, orchestration, validation and reporting services with approved knowledge scopes, standard operating procedures (SOPs), report specifications, specialized workflows and *only the additional skills, agents or adapters actually required*. NORTHBOT assessment was an initial motivating use case; a command reporting or other application is equally eligible after independent scope and authorization review. Reuse is a design objective to be demonstrated, **not** an implemented capability or proof of easy adaptation. See the [non-normative cross-application overview](docs/PLATFORM_REUSE_AND_USE_CASES.md), [ADR-001](decisions/ADR-001-modular-extensible-agentic-architecture.md) and [06.01](docs/06_APPLICATION_WORKFLOWS/06.01_APPLICATION_COMPOSITION.md).

**Palantir Foundry is an optional hosting/integration candidate, not an architectural prerequisite or selected platform.** Evaluate its available capabilities against requirements, alongside other approved cloud, on-premises, and hybrid implementations. The core design includes an explicit vector retrieval capability, lexical search, MCP interfaces, agent orchestration, document governance, reporting, and security controls regardless of vendor.

This is a **reference architecture**, not a statement that the system is deployed, authorized, or compliant with any standard.

## Project continuity

To resume work, start with [AGENTS.md](AGENTS.md), [PROJECT_STATE.md](PROJECT_STATE.md) and [TASK_REGISTER.md](TASK_REGISTER.md). Follow [MEMORY_RETRIEVAL.md](MEMORY_RETRIEVAL.md) and [HANDOFF_PROTOCOL.md](HANDOFF_PROTOCOL.md) for task-relevant context and review gates. The [technical handoff](docs/PROJECT_HANDOFF.md) records the latest architecture checkpoint; verify main and the task register before choosing work.

## Documentation map

**Master identifier registry:** [MASTER_TRACEABILITY_REGISTER.md](docs/MASTER_TRACEABILITY_REGISTER.md) is the project-wide prefix dictionary, ID/status/owner index, and procedure for adding new prefixes. Owning technical guides retain the full records.

| Document | Purpose | Status |
|---|---|---|
| [Platform vision and cross-application use cases](docs/PLATFORM_REUSE_AND_USE_CASES.md) | Leadership-oriented interpretation of reusable core, application configuration, NORTHBOT's status and how reuse would be demonstrated; non-normative | Proposed clarification — not a new contract |
| [00_SYSTEM_OVERVIEW.md](docs/00_SYSTEM_OVERVIEW.md) | System mission, logical architecture, use cases, boundaries, and design posture | Draft — available |
| [01_REQUIREMENTS_ASSUMPTIONS.md](docs/01_REQUIREMENTS_ASSUMPTIONS.md) | Stakeholders, requirements, risks, assumptions, acceptance criteria, and traceable test cases | Draft — available |
| [02_INFRASTRUCTURE_ARCHITECTURE.md](docs/02_INFRASTRUCTURE_ARCHITECTURE.md) | Vendor-neutral infrastructure, data and index services, agent/MCP runtimes, security boundaries, deployment alternatives and tests | Draft — available |
| [03_KNOWLEDGE_RETRIEVAL.md](docs/03_KNOWLEDGE_RETRIEVAL.md) | Knowledge governance, ingestion, authority, versioning, lexical/vector retrieval, evidence and evaluation | Draft — available |
| [04 — Agentic Architecture module](docs/04_AGENTIC_ARCHITECTURE/README.md) | 13 topic specifications for agents, skills, planning, orchestration, communication and collaboration, memory, autonomy, adaptation, evaluation, extension and scenarios | Expanded draft — module v0.4; integrated capability interfaces, implementation pending |
| [05 — MCP and Tool Integration module](docs/05_MCP_INTEGRATION/README.md) | Eleven integration specifications, tool contracts/schemas, registry, external servers, execution, security and testing | v0.4 reviewed design baseline (PR #24 merged); actual bindings disabled, implementation pending |
| [06 — Application and Workflow Architecture](docs/06_APPLICATION_WORKFLOWS/README.md) | Approved modular structure, application and workflow contracts, reference journeys and business rules | v0.5 — final integrated design review owner-approved and merged through PR #8 |
| [07_IMPLEMENTATION_ROADMAP.md](docs/07_IMPLEMENTATION_ROADMAP.md) | Milestones, prototypes, testing, operational readiness, delivery gates | v0.1.1 — approved planning baseline; PR #10 merged |
| [08_STANDARDS_ALIGNMENT.md](docs/08_STANDARDS_ALIGNMENT.md) | Versioned references, applicability, requirements/control mapping, evidence | v0.1.1 — approved assurance planning baseline; PR #12 merged |

The [stable Document 04 entry point](docs/04_AGENTIC_ARCHITECTURE.md) links to its modular specifications. Chapter/topic numbers such as 04.01 identify document organization, not development priority or software version. Only available files are linked. New technical documents will be added progressively and reviewed before being treated as implementation-ready.

## How to read codes, abbreviations, and numbers

Start with the [Master Identifier and Terminology Guide](docs/MASTER_TRACEABILITY_REGISTER.md): it explains **every record prefix**, the **optional domain/qualifier code**, the **sequence number**, common engineering acronyms, document numbering, version numbers, workflow delivery gates, and status labels.

For example, `AGT-RSCH-001` means **Agent / Research / unique sequence 001** (proposed contract registered in Document 04; not implemented). `NFR-EXT-001` means **Nonfunctional Requirement / Extensibility / unique sequence 001** (a registered *proposed* requirement). `TEST-INF-004` means **Test / Infrastructure / unique sequence 004** (a *planned*, not yet passed, test). Document filename `02_INFRASTRUCTURE_ARCHITECTURE.md` means **chapter 02**, not project requirement 02 or software version 02.

**Documentation rule:** Introduce a new abbreviation or identifier domain code only after defining its complete meaning in the central guide, then spell it out at its first substantive use in each new document (or provide a nearby direct glossary link). Never assume that a test number indicates a passing test or that an agent example is deployed.

## Reading and development order

1. Read the [system overview](docs/00_SYSTEM_OVERVIEW.md).
2. Confirm mission, assumptions, requirements, and security constraints.
3. Select and document infrastructure and knowledge architecture alternatives.
4. Specify agent behavior, MCP tool contracts, and workflows.
5. Build a small, traceable vertical slice, evaluate it, then expand.
6. Release only after agreed technical, security, and operational gates.

Documentation and implementation will evolve together; early assumptions and component choices are provisional.

## Initial capability model

- **Governed knowledge:** Source originals, authority/version registry, access control, user/team workspaces.
- **Retrieval:** Metadata filters, lexical and vector indexing, hybrid ranking, source-specific citations; optional structured/graph and targeted long-context methods.
- **Agentic execution:** A bounded orchestrator coordinating specialist decision functions and deterministic services.
- **MCP:** Standardized exposure of appropriate tools/resources; direct service APIs remain acceptable inside the platform.
- **Reporting:** Versioned report specifications, evidence assembly, missing-data handling, template rendering, validation, human review.
- **Assurance:** Least privilege, audit trails, evaluation datasets, monitoring, and release controls.

## Documentation conventions

**Required cross-document reference:** Every new or revised project specification, architecture decision record, contract catalog, workflow guide, and acceptance-test document must link to the [Master Traceability Register](docs/MASTER_TRACEABILITY_REGISTER.md) near its beginning and at relevant identifier/traceability sections. Define unfamiliar abbreviations on first use or provide a nearby glossary link. Register newly assigned identifiers and their owning sources in the same reviewed change; do not duplicate the master dictionary or interpret a sequence number as priority. This is a documentation review rule; automated enforcement is not yet implemented.


Every technical chapter should answer: **What is it? Why is it needed? How does it work? How is it built? How is it validated?**

Distinguish among:
- **Requirement:** An approved, testable obligation.
- **Assumption:** An unverified premise, with owner and validation method.
- **Proposal:** A design candidate, not yet selected.
- **Decision:** A documented choice, including rationale and alternatives.
- **Implementation:** Code or infrastructure known to exist and verified.
- **Evidence:** A reproducible test, evaluation, approval, or operational record.

Track stable identifiers using the [master prefix and ID register](docs/MASTER_TRACEABILITY_REGISTER.md): DIR/ADR (design directions), FR/NFR (requirements), ASM (assumptions), DEC (open decisions), RISK (risks), AGT (agent functions), SKL (skill contracts), TOOL (tool contracts), WF (workflows), TEST (verification), and reserved CMP/SPEC/EVD. Map requirements to design, code, and tests. Add future prefixes through the same register.

Document status labels: **Draft → In Review → Approved Design → Implemented and Verified → Superseded**. These are independent from deployment authorization or formal compliance.

## Implementation examples

Use two common examples throughout the package:
1. **Document reconciliation:** A user uploads a reference; the system identifies exact/similar versions, generates evidence-backed differences, and requests the proper decision.
2. **Controlled report creation:** A user requests a report; the system identifies applicable requirements, retrieves evidence, checks gaps, drafts, validates, and seeks required human approval.

The [architecture decision register](decisions/ADR-001-modular-extensible-agentic-architecture.md) records the agreed modular extensibility direction: new agents, MCP services, tools, and workflows should be addable without substantial orchestrator/application changes. This remains a design objective requiring validation. Later, dedicated directories may hold interface contracts, executable examples, and evaluation fixtures. Avoid premature scaffolding or pretending planned components are already implemented.

## Data handling

Keep this repository limited to material approved for the GitHub environment. **Private repository visibility is not an authorization to store classified, CUI, proprietary, credential, operational, or otherwise restricted content.** Use synthetic examples unless actual material has been explicitly approved for the relevant environment.

## Starting reference

This package is being developed from an earlier vendor-neutral *Designing a Governed Knowledge and Reporting Assistant* design guide (v1.0, 30 November 2026), plus subsequent design decisions. The earlier guide is input material, **not** an approved requirements baseline. All implementation decisions remain subject to validation.

**Current design checkpoint:** [Document 06 final integrated review](docs/06_APPLICATION_WORKFLOWS/INTEGRATED_REVIEW_2026-12-11.md) records design closure, limited observed checks and prototype prerequisites. PR #8 owner-approved and verified merged; Document 07 v0.1.1 owner-approved and merged through PR #10; Document 08 v0.1.1 owner-approved and merged through PR #12. [Project-wide readiness review](docs/PROJECT_READINESS_REVIEW_2026-12-11.md) owner-approved and merged through PR #14. M0a decision planning awaits separate direction; M0 inactive. No implementation or deployment authorization is implied.
