# Candidate schema and binding artifacts

[Module](../README.md) · [Tool contracts](../05.02_TOOL_DESIGN.md) · [Execution](../05.05_TOOL_EXECUTION.md) · [Master Traceability Register](../../MASTER_TRACEABILITY_REGISTER.md)

All seven TOOL records retain proposed contract revision 0.1.0 and disabled status. These are machine-readable draft shapes, not approved runtime contracts or MCP wire descriptors. The schema uses JSON Schema 2020-12 and local definitions; select fragments with the full root available for local reference resolution. The root validates normalized results across the seven tool IDs.

| Tool ID | Operation | Input definition | Result definition |
|---|---|---|---|
| `TOOL-KNOW-001` | retrieve_evidence | `#/$defs/retrieve_evidence_input` | `#/$defs/retrieve_evidence_result` |
| `TOOL-KNOW-002` | resolve_authority | `#/$defs/resolve_authority_input` | `#/$defs/resolve_authority_result` |
| `TOOL-KNOW-003` | get_passage | `#/$defs/get_passage_input` | `#/$defs/get_passage_result` |
| `TOOL-DOC-001` | compare_versions | `#/$defs/compare_versions_input` | `#/$defs/compare_versions_result` |
| `TOOL-DOC-002` | get_extraction_status | `#/$defs/get_extraction_status_input` | `#/$defs/get_extraction_status_result` |
| `TOOL-DATA-001` | calculate_ratio | `#/$defs/calculate_ratio_input` | `#/$defs/calculate_ratio_result` |
| `TOOL-RPT-001` | get_report_spec | `#/$defs/get_report_spec_input` | `#/$defs/get_report_spec_result` |

[Schema bundle](tool_contracts.schema.json) · [Candidate bindings](candidate_bindings.json)

The result branches separate execution, business outcome, effect and validation. Validated partial/blocked payloads require explicit gaps; failed/unvalidated results carry typed errors. Payloads are tool-specific. Do not insert success data into a failure branch; preserve eligible partial evidence as a validated partial payload where possible. Common usage values are bounded by independent trusted policy. The numeric shape limits are illustrative defensive schema bounds, not approved performance targets. Review the pending external-operation/interim state mapping in 05.05.

Semantic rules remain mandatory: valid date/date-time parsing; span end greater than start and within actual extraction; source version/placement/extraction consistency; authorized reference resolution, current evidence and authority; complete coverage only when mandatory-set known, denominator positive and every required need supported; unknown/empty coverage ratio null; operand equality with verified source value, matching units, subset relation, positive denominator, precision and reviewed rounding; resolved report specification only when an eligible version exists; no missing or fabricated approval. A business COMPLETE result does not grant publication. Validate cross-field state combinations and effect evidence at trusted runtime. Schema validation cannot establish these database/policy constraints.

Use a local standards-compliant validator with format checks enabled, no network reference fetching, and schema complexity/size limits. Test each of the seven input and result pairs with positive, malformed, partial, denied, stale and failure fixtures. Contract-level acceptance remains TEST-INT-012/013, not a claim of passing runtime behavior. The schemas have not been tested against a running MCP server.

The binding map is declarative review data, not executable configuration or authorization. Review missing operations in 05.09 and Document 06 before any end-to-end report workflow is enabled.
