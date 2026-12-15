# 05 — MCP and Tool Integration Architecture module

**Project:** Agentic Knowledge & Reporting Platform  
**Module revision:** 0.4-candidate — bounded Phase 3 corrections (not merged)  
**Status:** Draft for technical review; no implementation or operational authorization  
**Master Traceability Register:** [Identifier and terminology index](../MASTER_TRACEABILITY_REGISTER.md)  
**Parent:** [Stable Document 05 entry point](../05_MCP_INTEGRATION.md) · [Project README](../../README.md)

## Start here

[05.00 Integration Overview](05.00_INTEGRATION_OVERVIEW.md) establishes integration responsibilities, the tool execution lifecycle and boundaries with Documents 02–04 and planned Document 06. This module redistributes and expands the [original v0.1 draft](https://github.com/mli-cyber/agentic-knowledge-platform/blob/cee4d1cafb260954f2cce6d2963a6f92c333a7d3d780d8cd097fa07690e0f49d/docs/05_MCP_INTEGRATION.md). Topic numbers 05.00–05.10 identify navigation, not priority, implementation phase or software version. Topic v0.2, TOOL contract 0.1.0, MCP protocol date and SDK version are independent.

| Topic | Detailed owner | Purpose | Original v0.1 section(s) |
|---|---|---|---|
| 05.00 | [Integration overview](05.00_INTEGRATION_OVERVIEW.md) | Logical responsibilities, lifecycle and handoff | 1, 2, 4, 17 |
| 05.01 | [MCP protocol](05.01_MCP_PROTOCOL.md) | Revision-specific messages, transports, capabilities and extensions | 3, 5, external references |
| 05.02 | [Tool design](05.02_TOOL_DESIGN.md) | Seven proposed contracts, granularity and schemas | 8, 9.1–9.2 (revised schemas) |
| 05.03 | [Tool registry](05.03_TOOL_REGISTRY.md) | Registration, discovery, progressive loading and binding | 6 |
| 05.04 | [Server architecture](05.04_SERVER_ARCHITECTURE.md) | Server grouping, deployment and external trust | Expanded from 4, 6, 10 |
| 05.05 | [Tool execution](05.05_TOOL_EXECUTION.md) | Invocation, composition, substitution and recovery | 7, 11 |
| 05.06 | [Security and authorization](05.06_SECURITY_AND_AUTHORIZATION.md) | Identity, consent, access, approval and external boundaries | 10 |
| 05.07 | [Developer guide](05.07_DEVELOPER_GUIDE.md) | Tool package, adapters and extension proof | 9.3, 15 |
| 05.08 | [Evaluation and testing](05.08_EVALUATION_AND_TESTING.md) | Twenty-five planned integration tests and shared conformance | 12, 16 |
| 05.09 | [Reference scenarios](05.09_REFERENCE_SCENARIOS.md) | Synthetic workflows and machine-readable binding map | 13, 14 |
| 05.10 | [Future exploration](05.10_FUTURE_EXPLORATION.md) | Optional capabilities and research backlog | New |

## Reading paths

| Reader | Suggested path |
|---|---|
| New developer / reviewer | 05.00 → 05.09 → relevant detail |
| Integration engineer | 05.01 → 05.02 → 05.03 → 05.05 → 05.07 |
| Platform engineer | 05.04 → 05.05 → 05.07; consult 02 and 04.04 |
| Security reviewer | 05.06 → 05.04 → 05.03 → 05.08 |
| Evaluation engineer | 05.02 → 05.08 → 05.09 |
| Research / optional capabilities | 05.10 |

## Machine-readable design artifacts

- [Tool schema bundle](schemas/tool_contracts.schema.json): seven candidate input/result pairs with shared definitions and typed failure branches.
- [Candidate binding map](schemas/candidate_bindings.json): proposed agent/skill-to-tool relationships, all disabled.
- [Schema guide](schemas/README.md): selection, semantic validation and limitations.

These are original project-level draft schemas and mapping data, not executable MCP wire definitions or runtime configurations. Actual SDK, implementation bindings, fixture validation, security policy and operational enablement remain open. The revised passage and calculation contracts align reference spans, original mapping, operands, units and rounding; all other detailed semantics remain subject to review.

## Design maturity and migration

Preserve all seven existing TOOL IDs and ten original TEST-INT plans. Nine additional planned TEST-INT cases address schema validation, discovery, external trust, substitution, asynchronous recovery, composition and independent authorization. See [05.08](05.08_EVALUATION_AND_TESTING.md). No runtime acceptance test has been executed. The historical source is available through Git; the original entry page retains its two canonical registry anchor targets. All new topics follow the [technical specification template](../04_AGENTIC_ARCHITECTURE/SPECIFICATION_TEMPLATE.md) as appropriate. Candidate design is distinct from reviewed implementation and deployment authority.

## Revision 0.3 — precise interfaces

All eleven topic documents have been revised to v0.3. Seven TOOL identities and existing proposed contract revision 0.1.0 remain stable and disabled; revised schema drafts require exact digest pinning, not automatic compatibility. Six new planned tests TEST-INT-020–025 supplement the prior nineteen.

| Artifact | Purpose |
|---|---|
| [Integration record schemas](schemas/integration_records.schema.json) | Fourteen candidate registry, authorization, operation/attempt, handle/checkpoint, acceptance and conformance record types |
| [Schema fixtures](schemas/schema_fixtures.json) | Sixty-four positive/negative expected structural cases |
| [Offline validator](schemas/validate_contracts.py) | Reproducible Draft 2020-12 validation with local references and format checks |
| [Semantic fixtures](schemas/semantic_fixtures.json) | Twenty-one reference vectors for data invariants, transitions, acceptance and substitution |
| [Reference tool package](examples/get_passage/README.md) | Disabled passage lookup manifest, binding and policy |
| [Synthetic execution trace](examples/synthetic_execution_trace.json) | Hypothetical operation and stale result handling; incomplete report release blocked |

A restricted local schema-keyword check originally matched 64/64 fixture expectations. The integrated review on 2026-12-11 subsequently executed the full Draft 2020-12 runner: baseline 64/64, corrected 122/122 (64 preserved + 58 review), 28/28 input/result/common-record definitions positive and negative, 105 root-union checks and 4 local-reference guard probes. See [integrated review record](INTEGRATED_REVIEW_2026-12-11.md) and [additional cases](schemas/review_schema_cases.py). Runtime tests remain pending. The common capability conformance framework in [05.08 §5](05.08_EVALUATION_AND_TESTING.md#5-shared-capability-conformance-framework) aligns with Documents 04.09 and 04.10. All candidate bindings are unassessed and their dependency closures unresolved. No operational implementation or technology selection is implied.

## Current checkpoint

The v0.3.1 integrated correction review was approved and merged through PR #2. Document 06 final design review and Documents 07–08 planning baselines are approved through PRs #8, #10 and #12. The [project-wide readiness review](../PROJECT_READINESS_REVIEW_2026-12-11.md) is approved through PR #14. Check protocol examples against the selected SDK only after authorized selection; use 05.07/05.08 for applicable implementation gates. Advanced semantic discovery and optional protocol extensions remain exploration. M0a awaits separate direction; bindings and implementation remain inactive.

The targeted review updates 05.01, 05.02, 05.03, 05.05, 05.06, 05.08 and 05.09 to v0.3.1; other topic versions remain v0.3. Exact schema digests change, but no new capability or test-plan IDs and no operational enablement are introduced. All 99 acceptance-test plans remain Planned. The review run is not full acceptance of TEST-INT-020.

## Phase 3 Document 05 v0.4 — merged design baseline

The owner approved and merged [correction PR #24](https://github.com/mli-cyber/agentic-knowledge-platform/pull/24) at [`9b4b1236f00f`](https://github.com/mli-cyber/agentic-knowledge-platform/commit/9b4b1236f00f8b7b21491cb7919c011c2a8d52e01f2fe7c1fbab0cfd30229a70), with **zero file differences** from its reviewed candidate head `b8a0ab5feb4c`. All 11 Document 05 topics are incorporated as a **reviewed v0.4 design milestone**, while their `v0.4-candidate` headings and all tool/record schemas remain **proposed execution interfaces**, not deployed or enabled implementations. Earlier v0.3/v0.3.1 statements above are historical checkpoints.

The owner-approved 14 original Phase 3 findings are preserved *unchanged* in a separate administrative candidate as [the original findings report](../MCP_REEVALUATION_PHASE3_2026-12-14.md), pending separate administrative PR merge into main; findings-only [PR #23](https://github.com/mli-cyber/agentic-knowledge-platform/pull/23) remains OPEN until preservation is verified on main. The [integrated correction review](../MCP_PHASE3_CORRECTIONS_REVIEW_2026-12-14.md) retains Packages A–C, validation evidence and limitations. [Final reviewed Actions run #49467689941](https://github.com/mli-cyber/agentic-knowledge-platform/actions/runs/49467689941) passed 130/130 structural and 67/67 synthetic semantic fixture expectations; **not** backend, security, MCP SDK or operational acceptance.

All seven TOOL IDs, 25 TEST-INT IDs, 220 master technical identities, all 99 Planned acceptance tests and ten disabled, unresolved caller bindings are preserved. No pilot, SDK, report specification, external provider, operational policy or runtime execution was authorized. M0a remains READY but inactive; M0b/M1–M6 and implementation remain unauthorized.
