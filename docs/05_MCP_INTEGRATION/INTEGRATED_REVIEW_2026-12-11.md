# Document 05 v0.3 integrated review and correction record

**Date:** 2026-12-11  
**Disposition:** Candidate v0.3.1 — documentation/structural validation complete; owner review and merge pending  
**Source:** [Verified main baseline](https://github.com/mli-cyber/agentic-knowledge-platform/commit/993d2cf4c06c01dcd07417e34b559c86881ca8c4fd79dc86df1acb0c64aa9aac)  
**Tested executable artifacts:** [Review-branch commit](https://github.com/mli-cyber/agentic-knowledge-platform/commit/1de6ae2af1ae0a796a96e1fd67d2716284d20bbddc1a04cffbd3ae9941393a44) (subsequent edits are documentation only)  
**Navigation:** [Module guide](README.md) · [Master Traceability Register](../MASTER_TRACEABILITY_REGISTER.md) · [Document 04](../04_AGENTIC_ARCHITECTURE/README.md)

## 1. Executive disposition

The integrated design is sufficiently coherent to recommend transition to **Document 06 — Application and Workflow Architecture after review approval**, with the targeted corrections below. This is not production readiness or proof of running services. Preserve seven proposed disabled TOOL (tool contract) identities and revisions, three SKL (skill) and seven AGT (agent) identities. No new registry identity, requirement, component, tool, or acceptance-test identifier is allocated. Existing 220 records and 99 planned tests remain; all 25 integration acceptance plans remain Planned. The exact candidate schema file digests change; no operational contract migration is implied.

## 2. Integrated specification review

| Topic | Disposition / boundary |
|---|---|
| 05.00 Integration overview | Retain canonical ownership: Document 04 workflow/acceptance; 05 integration contracts; 03 evidence; 06 application rules. |
| 05.01 MCP protocol | Clarified modern required/optional metadata, legacy compatibility and input continuation ID/state. Checked version-pinned official protocol text; no SDK (software development kit) round trip. |
| 05.02 Tool design | Hardened necessary authority/need/evidence constraints, retrieval completion and strict numeric/identifier patterns. Cross-field arithmetic, actual evidence and conditional report rules remain semantic. |
| 05.03 Registry | Compatibility PASS needs evidence, exact conformance binding revision and artifact digest profile; keep dependency closure, compatibility and enablement distinct. |
| 05.04 Server architecture | Retain logical grouping, approved endpoints and data boundary, supplier review, advisory health. Physical topology unselected. |
| 05.05 Tool execution | Corrected outdated invocation example, attempt/decision correlation, effect combinations and documented handle transition edges. Runtime transitions, idempotency, cancellation and recovery still unverified. |
| 05.06 Security | Bind decisions to exact run/step/operation/attempt, binding and arguments; deny reuse, require fresh applicable authorization; actual principal/scope checks remain trusted services. |
| 05.07 Developer guide | Retain disabled get_passage package, shared schemas, placeholder rejection and extension proof. No executable operation or selected framework. |
| 05.08 Evaluation | Full offline validator run; broader record coverage, local-only reference protection and structural conformance completeness. Separate optional enablement observation from validation. |
| 05.09 Scenarios | Clarify synthetic trace is event summary, not a trusted authorization/acceptance record. Formal report completion blocked by unknown requirements; actual workflows in 06. |
| 05.10 Exploration | Keep semantic ranking, marketplace, optional extensions and generated wrappers deferred; do not add scope. |

Review included the module's current sections, normalized and common record schemas, original structural/semantic fixtures, disabled package and example trace, and Document 02/03 state and Document 04 integration boundaries. Protocol references are [2026-07-28 tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), [2026-07-28 base protocol](https://modelcontextprotocol.io/specification/2026-07-28/basic/index) and [2025-11-25 tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools). No protocol revision or provider is selected.

## 3. Findings and corrections

| Finding | Observed baseline deficiency | Correction and remaining boundary |
|---|---|---|
| A — Authority and evidence | RESOLVED without authority decision/eligible version; supported/conflicting need without corresponding refs; COMPLETE retrieval with empty evidence/needs or zero supported count accepted by shape | Require necessary nonempty references, positive supported count and nonempty complete payload. Actual scope, source, counts, conflict and ratio consistency remain semantic. |
| B — Authorization identity | AuthorizationDecision lacked run, step, logical operation and invocation identity; revisions alone repeat across tasks | Required four explicit identities; preallocate before decision; bind exact invocation and payload digest under reviewed canonicalization profile. Runtime replay/forgery checks remain pending. |
| C — Effect ambiguity | Mutation could be NONE; UNKNOWN could carry a receipt | Only read/propose NONE; writes NOT_COMMITTED/COMMITTED/UNKNOWN; UNKNOWN has no authoritative receipt. Actual effect proof/reconciliation remains pending. |
| D — Conformance and compatibility | PASS could lack evidence; VALIDATED could omit checks, duplicate categories, include NOT_RUN or waive schema; binding revision and accountable reviewer not explicit | Require evidence/justification refs, exact binding revision pair and reviewer ref; unique categories; all seven core dispositions for VALIDATED, schema and traceability PASS, other core PASS or reviewed NOT_APPLICABLE. Optional ENABLEMENT remains separate. Verify evidence, authority and actual closure independently. |
| E — Validation and exact strings | Original runner covered only three common record types; no explicit no-fetch registry or unused-reference check; anchored patterns accepted trailing newline | Add 58 review shape cases across all 14 common records and seven tools; local-only JSON Pointer validation, deny external retrieval, reject scope rebasing/dynamic indirection; check root unions and positive/negative definition coverage. Strict end guards. |
| F — Specification consistency | Older example did not match Invocation record; protocol continuation phrasing and external-handle edges incomplete | Updated illustrative record and separate protected arguments, explicit identity/decision and operation transitions; modern continuation sends client responses/server state under fresh scope and distinct JSON-RPC ID. Actual interoperability and transition tests remain pending. |

27 targeted negative review examples were accepted by the baseline shapes, including the four missing authorization identities and earlier conformance examples evaluated using the baseline field set. This is evidence of a shape contract gap, **not evidence of a deployed security vulnerability**. The corrected shape suite rejected those examples according to the revised contract. Schema-only shape checks do not establish semantics or authorization.

## 4. Observed validation

Environment: Python 3.13.5, jsonschema 4.26.0, locally installed dependencies. The existing repository script was executed first without modifications; the corrected runner was executed after schema and fixture changes. Private-repository connector returned file content, not a filesystem checkout. JSON files were reconstructed locally with equivalent parsed content and verified via SHA-256 of compact sorted-key UTF-8 JSON; Python files were verified byte-for-byte. This is reproducible content-equivalence evidence, not exact local Git checkout or exact schema-file approval digest. The branch artifacts were read back and matched the local validated content hashes. An exploratory GitHub Actions workflow was temporarily added to the branch; no run was observed and it was removed. No CI (continuous integration) result is claimed.

Original command, relative to equivalent local checkout:

```sh
python docs/05_MCP_INTEGRATION/schemas/validate_contracts.py
```

Original observed output:
```text
64/64 schema fixture expectations matched
exit=0
```

Corrected observed output:
```text
122/122 schema fixture expectations matched (64 original + 58 review)
28/28 input/result/record definitions have positive and negative cases; 105 root-union checks; 4 local-reference guard probes
exit=0
```

All original fixtures are preserved unchanged in [schema_fixtures.json](schemas/schema_fixtures.json); additional independently authored regressions are generated by [review_schema_cases.py](schemas/review_schema_cases.py). The [runner](schemas/validate_contracts.py) checks Draft 2020-12 meta-schema, resolvable local references, strict no-retrieval registry, format checks, fixture uniqueness and coverage. Root union checks are additional checks of applicable fixture instances, not 105 new distinct fixture cases.

| Artifact | Baseline canonical content SHA-256 (JSON) or raw SHA-256 (Python) | Corrected tested content SHA-256 |
|---|---|---|
| tool_contracts.schema.json | `1f9252a4995ba04185b65b145ade305a9fcd0128327cebe12b496137afdc707f` | `293e8cd883fe6602144cc904599310ee670495eaf31a6dfd6cf22c5b411471f2` |
| integration_records.schema.json | `d58c85f5a90f4d07d054068358feaa93b622cd7d59cc739c1027b71acd5cd5c7` | `ea9dc38c02c39b4885d9d23028b8b51620a69d78baa2cdd30a17cb4f856b56ae` |
| schema_fixtures.json | `97e068a537440a80a73dc79a933fbbff23bb0c2d51dbd2ed3d21ff398bfee37a` | unchanged |
| validate_contracts.py | `b6044f8e83d328998365f97f13f14a8a2eb0c0fa2c21769cde63d05be1fdbedf` | `186d30272a6117f9399b52cc9e4440ca5b4e16b3574e39ca29c4c9603468a324` |
| review_schema_cases.py | not present | `1cbf51259b25fc656184a8f510c9ea5fa14d7555815ecb4e6f22417026a16fa8` |

Hashes are review transfer checks only; registry schema artifact SHA-256 values must be computed from actual approved bytes and pointer identity under reviewed digest policy. The exact validated files remain candidate and disabled. No secret or real organizational data used.

## 5. Remaining gates and next work

- Twenty-one existing semantic fixtures remain synthetic reference vectors; they were inspected but not executed as a backend semantic suite. Actual counts, value equality, normalized spans, authority, eligibility, identity, dependency closure, canonicalization profile, transition and acceptance behavior require trusted implementation checks.
- No MCP server/client round trip, live adapter/backend, external job, data authorization, effect, performance, adversarial runtime or deployment test was executed. This run exercises only part of TEST-INT-020 and does not mark any registered acceptance plan passed. TEST-INT-021–025 and other plans remain pending.
- Formal approval of conformance evidence, actual pilot and technology selection, security policy, dependency closure and operational authorization remain open decisions. All bindings disabled; no runtime code introduced except the offline documentation validation runner and fixture generator.
- Recommend owner review and merge of the narrow corrections; then draft Document 06 using WF-DOC-001 and WF-RPT-001 as existing proposed workflow references, with explicit task/step bindings, inputs, evidence and completion, human decision points, failure/recovery and dependencies. Allocate only justified contracts/IDs and update the master register in the same reviewed change. Do not continue expanding Document 05 without a material workflow or implementation-driven gap.

**Review discipline:** This record supersedes the earlier handoff's pending full offline validation only after the review branch is approved/merged. Refresh main when resuming. No change to the separate AI Claw repository.
