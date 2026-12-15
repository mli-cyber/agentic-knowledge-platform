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

The result branches separate execution, business outcome, effect and validation. Validated partial/blocked payloads require explicit gaps; failed/unvalidated results carry typed errors. Payloads are tool-specific. Do not insert success data into a failure branch; preserve eligible partial evidence as a validated partial payload where possible. Common usage values are bounded by independent trusted policy. The numeric shape limits are illustrative defensive schema bounds, not approved performance targets. Interim states and external handles belong to the integration record bundle below, not the terminal read-tool results. All read-tool effects are NONE; a mutation effect belongs to a separate reviewed mutation contract, not these seven tools.

Semantic rules remain mandatory: valid date/date-time parsing; span end greater than start and within actual extraction; source version/placement/extraction consistency; authorized reference resolution, current evidence and authority; complete coverage only when mandatory-set known, denominator positive and every required need supported; unknown/empty coverage ratio null; operand equality with verified source value, matching units, subset relation, positive denominator, precision and reviewed rounding; resolved report specification only when an eligible version exists; no missing or fabricated approval. A business COMPLETE result does not grant publication. Validate cross-field state combinations and effect evidence at trusted runtime. Schema validation cannot establish these database/policy constraints.

Use a local standards-compliant validator with format checks enabled, no network reference fetching, and schema complexity/size limits. Test each of the seven input and result pairs with positive, malformed, partial, denied, stale and failure fixtures. Contract-level acceptance remains TEST-INT-012/013, not a claim of passing runtime behavior. The schemas have not been tested against a running MCP server.

The binding map is declarative review data, not executable configuration or authorization. All candidate relations are unassessed and all closures unresolved. Review missing operations in 05.09 and Document 06 before any end-to-end report workflow is enabled.


## v0.3 draft refinements

[Integration records](integration_records.schema.json) defines fourteen structural record types: ToolIdentity, ContractRevision, Compatibility, Binding, Enablement, Health, AuthorizationDecision, Invocation, LogicalOperation, Effect, Handle, Checkpoint, Acceptance and Conformance. These are separate from protocol wire schemas and tool-specific payloads; only trusted services create trusted records. The exact draft digest must be pinned; contract version 0.1.0 is retained because no runtime or approved binding exists. Earlier draft shapes are not automatically compatible.

[Schema fixtures](schema_fixtures.json) contains 64 positive/negative expected shape cases. A restricted local keyword check matched all 64; it is not general standards conformance. To run a full standards-based local validation in an approved Python environment with jsonschema installed:

```sh
python docs/05_MCP_INTEGRATION/schemas/validate_contracts.py
```

The runner compiles both Draft 2020-12 schemas, selects fragments, enables format checking and rejects nonlocal schema references. Full standards-based execution was subsequently completed on 2026-12-11: 64/64 baseline and 122/122 corrected expectations; 28/28 input/result/record definitions positive and negative, 105 root-union checks and four local-reference guards. See [review record](../INTEGRATED_REVIEW_2026-12-11.md). The corrected runner additionally loads [58 review cases](review_schema_cases.py) while preserving the original 64 JSON fixtures. Runtime and backend semantic acceptance remain pending. [Semantic fixtures](semantic_fixtures.json) contains 21 synthetic cases for cross-field and source-dependent checks, transition/acceptance and compatibility. These are small reference vectors, not actual backend or security verification. See [05.08](../05.08_EVALUATION_AND_TESTING.md) for conformance gates and planned TEST-INT-020–025. No acceptance test is marked passed.

## v0.3.1 integrated-review corrections

AuthorizationDecision requires immutable run/step/logical-operation/invocation identities; Effect distinguishes read NONE from mutating NOT_COMMITTED/COMMITTED/UNKNOWN. Compatibility PASS needs an evidence reference. Conformance binds exact binding revision and reviewer reference, requires unique core checks and evidence or justified nonapplicability before VALIDATED, and keeps enablement separate. The read contracts require necessary authority and evidence references and reject trailing newline patterns. Local reference guards reject nonlocal or unresolved references, resource rebasing and dynamic indirection, and the runner uses an explicit no-fetch registry. Exact byte digests for approved schema artifacts must be recomputed; review canonical hashes are not registry digests. All artifacts remain disabled candidate designs; no acceptance-test plan is marked passed.

## Phase 3 proposed correction suite (v0.4 candidate; not approved)

[Dependency closure inventory](profile_dependency_closure.json) is a disabled reference, not an executable manifest or grant. [Structural validator](validate_contracts.py) must execute all 64 original fixture expectations, 58 original review-generated expectations and new additive P3 regressions using Draft 2020-12; [independent semantic cases](phase3_semantic_cases.json) must be checked by [semantic runner](validate_semantics.py) alongside all 21 historical synthetic vectors. Original files and original results are retained; old positives were **shape-only**, including inconsistent synthetic passage span/version placement. Semantic correctness is an independent requirement.

Never infer source/authority decision validity, exact arithmetic, unique need identity, accepted outcome or authorization from a JSON Schema result. Strict JSON parsing rejects duplicate members before digests. Profile/SDK/transport, canonicalization digest domains, numeric thresholds, actual permissions and live effects remain unselected. The candidate [validation workflow](../../../.github/workflows/mcp-phase3-offline-validation.yml) executes offline checks only when available; check actual run logs before claiming success. No registered acceptance test is marked passed.
