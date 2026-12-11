# 05 — MCP and Tool Integration Architecture

**Project:** Agentic Knowledge & Reporting Platform  
**Module revision:** 0.3.1 — integrated review correction draft  
**Status:** Draft; implementation and verification pending  
**Navigation:** [Document 05 module](05_MCP_INTEGRATION/README.md) · [Master Traceability Register](MASTER_TRACEABILITY_REGISTER.md)

Document 05 now consists of eleven independently maintained technical specifications. This page preserves the stable entry point. The [v0.1 monolithic draft](https://github.com/mli-cyber/agentic-knowledge-platform/blob/cee4d1cafb260954f2cce6d2963a6f92c333a7d3d780d8cd097fa07690e0f49d/docs/05_MCP_INTEGRATION.md) remains in Git history.

| Topic | Detailed owner |
|---|---|
| 05.00 | [Integration overview](05_MCP_INTEGRATION/05.00_INTEGRATION_OVERVIEW.md) |
| 05.01 | [MCP protocol](05_MCP_INTEGRATION/05.01_MCP_PROTOCOL.md) |
| 05.02 | [Tool design](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md) |
| 05.03 | [Tool registry](05_MCP_INTEGRATION/05.03_TOOL_REGISTRY.md) |
| 05.04 | [Server architecture](05_MCP_INTEGRATION/05.04_SERVER_ARCHITECTURE.md) |
| 05.05 | [Tool execution](05_MCP_INTEGRATION/05.05_TOOL_EXECUTION.md) |
| 05.06 | [Security and authorization](05_MCP_INTEGRATION/05.06_SECURITY_AND_AUTHORIZATION.md) |
| 05.07 | [Developer guide](05_MCP_INTEGRATION/05.07_DEVELOPER_GUIDE.md) |
| 05.08 | [Evaluation and testing](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md) |
| 05.09 | [Reference scenarios](05_MCP_INTEGRATION/05.09_REFERENCE_SCENARIOS.md) |
| 05.10 | [Future exploration](05_MCP_INTEGRATION/05.10_FUTURE_EXPLORATION.md) |

The seven proposed tool contracts remain disabled and unchanged in identity. The module adds candidate input/result schemas, implementation bindings, asynchronous execution, fourteen common record types, a reference contract package, and 25 total integration test plans. Restricted offline fixture checks are not runtime or security verification.

## 6. Tool Registry and capability discovery

Moved to [05.03](05_MCP_INTEGRATION/05.03_TOOL_REGISTRY.md#1-tool-registry-and-capability-discovery).

## 8. Initial proposed Tool Registry — seven contracts

Moved to [05.02 §2](05_MCP_INTEGRATION/05.02_TOOL_DESIGN.md#2-initial-proposed-tool-registry--seven-contracts). See the [schema bundle](05_MCP_INTEGRATION/schemas/tool_contracts.schema.json).

## 16. Acceptance tests and traceability

Moved to [05.08 §2](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#2-acceptance-tests-and-traceability), with additional cases in [§3](05_MCP_INTEGRATION/05.08_EVALUATION_AND_TESTING.md#3-additional-planned-cases--expanded-integration).

See the [integration record schemas](05_MCP_INTEGRATION/schemas/integration_records.schema.json) and [reference contract package](05_MCP_INTEGRATION/examples/get_passage/README.md). See the module guide for migration mapping and reading paths. No new protocol baseline or implementation framework selected.

**Integrated review:** [Review findings, observed offline validation and next gate](05_MCP_INTEGRATION/INTEGRATED_REVIEW_2026-12-11.md). The corrected candidate matched 122/122 structural fixture expectations; no runtime acceptance is implied. Proceed to Document 06 after owner review/approval.
