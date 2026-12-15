"""Independent synthetic shape regressions from the v0.3 integrated review.
No fixture is a credential, approval, actual invocation, or runtime acceptance test.
"""
from copy import deepcopy

TOOL = "tool_contracts.schema.json"
RECORD = "integration_records.schema.json"
DIGEST = "a" * 64
TIME = "2026-12-10T12:00:00Z"
LATER = "2026-12-10T13:00:00Z"


def build_review_cases(original):
    cases = []
    by_name = {c["name"]: c for c in original}

    def add(name, file, pointer, valid, instance):
        cases.append(dict(name=name, file=file, pointer=pointer, valid=valid, instance=deepcopy(instance)))

    def mutate(name, file, pointer, base, changes, valid=False, remove=()):
        instance = deepcopy(base)
        for path, value in changes:
            node = instance
            for key in path[:-1]:
                node = node[key]
            node[path[-1]] = value
        for key in remove:
            del instance[key]
        add(name, file, pointer, valid, instance)

    def original_mutation(name, base_name, changes):
        c = by_name[base_name]
        mutate(name, c["file"], c["pointer"], c["instance"], changes)

    original_mutation("review: resolved authority without decision", "resolve_authority valid result", [(("result", "decision_refs"), [])])
    original_mutation("review: resolved report authority without eligible version", "get_report_spec valid result", [(("result", "authority", "eligible_versions"), [])])
    original_mutation("review: supported need without supporting references", "retrieve_evidence valid result", [(("result", "need_states", 0, "supporting_refs"), [])])
    original_mutation("review: conflicting need without conflict references", "retrieve_evidence valid result", [(("result", "need_states", 0, "state"), "CONFLICTING")])
    original_mutation("review: complete retrieval with no evidence", "retrieve_evidence valid result", [(("result", "evidence"), [])])
    original_mutation("review: complete retrieval with no need states", "retrieve_evidence valid result", [(("result", "need_states"), [])])
    original_mutation("review: complete retrieval with zero supported count", "retrieve_evidence valid result", [(("result", "coverage", "supported_count"), 0)])
    original_mutation("review: percentage trailing newline", "calculate_ratio valid result", [(("result", "percentage"), "85\n")])
    original_mutation("review: digest trailing newline", "MCP binding", [(("schema_digest",), DIGEST + "\n")])
    original_mutation("review: tool identifier trailing newline", "MCP binding", [(("tool_id",), "TOOL-KNOW-003\n")])
    original_mutation("review: invalid calendar date", "resolve_authority valid input", [(("valid_date",), "2026-02-30")])
    original_mutation("review: mutation cannot report NONE", "mutation unknown", [(("effect",), "NONE")])
    original_mutation("review: unknown effect cannot claim receipt", "mutation unknown", [(("receipt_ref",), "receipt1")])
    mutate("review: committed mutation with receipt", RECORD, "Effect", by_name["mutation unknown"]["instance"], [( ("effect",), "COMMITTED"), (("receipt_ref",), "receipt1")], True)

    binding = dict(binding_ref="bind1", binding_revision=1)
    identity = dict(tool_id="TOOL-KNOW-003", contract_version="0.1.0")
    scope = dict(run_id="run1", step_id="step1", logical_operation_ref="op1", task_revision=1, graph_revision=1)
    schema_ref = dict(local_path="tool_contracts.schema.json", pointer="#/$defs/get_passage_input", sha256=DIGEST)
    records = {
        "ToolIdentity": dict(record_kind="TOOL_IDENTITY", tool_id=identity["tool_id"], name="get_passage", owner_role="Knowledge", purpose="Synthetic passage lookup"),
        "ContractRevision": dict(record_kind="CONTRACT_REVISION", **identity, owner_role="Knowledge", purpose="Synthetic passage lookup", non_goals=["No mutation"], input_schema=schema_ref, payload_schema={**schema_ref, "pointer":"#/$defs/get_passage_payload"}, result_schema={**schema_ref, "pointer":"#/$defs/get_passage_result"}, semantic_profile_ref="sem1", effect_class="READ_PROPOSE", required_dependencies=["source-lookup"], status="PROPOSED"),
        "Compatibility": dict(record_kind="COMPATIBILITY", compatibility_ref="compat1", **identity, **binding, scope_profile_ref="scope1", semantic_profile_ref="sem1", fixture_suite_ref="suite1", evidence_refs=["synthetic-evidence"], status="PASS"),
        "Enablement": dict(record_kind="ENABLEMENT", **binding, environment_ref="synthetic-env", policy_revision="pol1", state="DISABLED", decision_ref="disabled-decision", valid_until=None),
        "Health": dict(record_kind="HEALTH", **binding, observed_at=TIME, expires_at=LATER, status="UNKNOWN", diagnostic_ref=None),
        "AuthorizationDecision": dict(record_kind="AUTHORIZATION_DECISION", decision_ref="auth1", principal_ref="synthetic-principal", on_behalf_of_ref=None, delegation_ref=None, purpose_ref="purpose1", action_ref="read-passage", resource_scope_ref="scope1", destination_ref=None, **binding, **scope, invocation_id="inv1", policy_revision="pol1", consent_ref=None, approval_ref=None, payload_digest=DIGEST, disposition="DENY", reason_code="synthetic-denial", issued_at=TIME, expires_at=LATER, obligations=[]),
        "Invocation": dict(record_kind="INVOCATION", invocation_id="inv1", **scope, **identity, **binding, execution_context_ref="ctx1", authorization_decision_ref="auth1", budget_reservation_ref="budget1", argument_digest=DIGEST, arguments_ref="args1", deadline=LATER, attempt=1),
        "LogicalOperation": dict(record_kind="LOGICAL_OPERATION", **scope, **identity, effect_class="READ_PROPOSE", canonical_intent_digest=DIGEST, action_key=None, approval_ref=None, disposition="PENDING"),
        "Checkpoint": dict(record_kind="CONTINUATION_CHECKPOINT", checkpoint_ref="cp1", handle_ref="handle1", invocation_id="inv1", request_state_ref="opaque-state", expected_input_schema_ref="schema1", authorized_responder_scope_ref="scope1", graph_revision=1, task_revision=1, expires_at=LATER, state="WAITING", response_ref=None),
        "Acceptance": dict(record_kind="RESULT_ACCEPTANCE", acceptance_ref="accept1", invocation_id="inv1", result_ref="result1", task_revision=1, graph_revision=1, policy_revision="pol1", disposition="STALE", reason_code="synthetic-stale", decided_at=TIME),
        "Conformance": dict(record_kind="CONFORMANCE_RECORD", capability_id=identity["tool_id"], contract_version="0.1.0", **binding, artifact_digest=DIGEST, fixture_suite_ref="suite1", dependency_closure_ref="closure1", reviewer_role="Reviewer", reviewer_ref="synthetic-reviewer", checks=[dict(check=k, disposition="PASS", evidence_ref="synthetic-"+k.lower()) for k in ("SCHEMA", "DEPENDENCIES", "COMPATIBILITY", "POLICY", "BEHAVIOR", "REGRESSION", "TRACEABILITY")], disposition="VALIDATED", recorded_at=TIME),
    }
    for pointer, record in records.items():
        add("review: "+pointer+" shape", RECORD, pointer, True, record)
        mutate("review: "+pointer+" rejects unknown field", RECORD, pointer, record, [( ("untrusted_grant",), True)])

    auth=records["AuthorizationDecision"]
    for key in ("run_id", "step_id", "logical_operation_ref", "invocation_id"):
        mutate("review: authorization requires "+key, RECORD, "AuthorizationDecision", auth, [], remove=(key,))
    mutate("review: compatibility PASS needs evidence", RECORD, "Compatibility", records["Compatibility"], [(("evidence_refs",), [])])
    mutate("review: health invalid time", RECORD, "Health", records["Health"], [(("observed_at",), "not-a-time")])
    mutate("review: invocation invalid attempt", RECORD, "Invocation", records["Invocation"], [(("attempt",), 0)])
    mutate("review: mutation needs action key", RECORD, "LogicalOperation", records["LogicalOperation"], [(("effect_class",), "CONTROLLED_MUTATION")])
    mutate("review: answered checkpoint needs response", RECORD, "Checkpoint", records["Checkpoint"], [(("state",), "ANSWERED")])
    conform=records["Conformance"]
    mutate("review: validated conformance cannot be empty", RECORD, "Conformance", conform, [(("checks",), [])])
    mutate("review: validated conformance cannot omit required check", RECORD, "Conformance", conform, [(("checks",), conform["checks"][:-1])])
    mutate("review: validated conformance cannot include NOT_RUN core check", RECORD, "Conformance", conform, [(("checks", 1, "disposition"), "NOT_RUN"), (("checks", 1, "evidence_ref"), None)])
    mutate("review: PASS needs evidence", RECORD, "Conformance", conform, [(("checks", 1, "evidence_ref"), None)])
    mutate("review: FAIL needs evidence", RECORD, "Conformance", conform, [(("disposition",), "DRAFT"), (("checks", 1, "disposition"), "FAIL"), (("checks", 1, "evidence_ref"), None)])
    mutate("review: not applicable needs justification", RECORD, "Conformance", conform, [(("checks", 1, "disposition"), "NOT_APPLICABLE"), (("checks", 1, "evidence_ref"), None)])
    mutate("review: schema check cannot be waived", RECORD, "Conformance", conform, [(("checks", 0, "disposition"), "NOT_APPLICABLE")])
    mutate("review: duplicate check category", RECORD, "Conformance", conform, [(("checks",), conform["checks"]+[dict(check="SCHEMA", disposition="PASS", evidence_ref="other-evidence")])])
    mutate("review: binding revision required with binding", RECORD, "Conformance", conform, [(("binding_revision",), None)])
    mutate("review: revision without binding invalid", RECORD, "Conformance", conform, [(("binding_ref",), None)])
    mutate("review: validated unbound capability shape", RECORD, "Conformance", conform, [(("binding_ref",), None), (("binding_revision",), None)], True)
    mutate("review: justified type-specific nonapplicability", RECORD, "Conformance", conform, [(("checks", 2, "disposition"), "NOT_APPLICABLE")], True)
    mutate("review: enablement not run is separate", RECORD, "Conformance", conform, [(("checks",), conform["checks"]+[dict(check="ENABLEMENT", disposition="NOT_RUN", evidence_ref=None)])], True)

    # Phase 3 additive schema regressions. The 64 originals and 58 earlier
    # generated cases remain unchanged; semantic equality requires trusted checks.
    original_mutation("phase3: KNOWN input requires declared need", "retrieve_evidence valid input",
                      [(("needs",), [])])
    original_mutation("phase3: KNOWN spec fields must not be empty", "get_report_spec valid result",
                      [(("result", "requirement_set_status"), "KNOWN")])
    need_state = deepcopy(by_name["retrieve_evidence valid result"]["instance"]["result"]["need_states"][0])
    need_state["state"] = "NOT_APPLICABLE"
    need_state["supporting_refs"] = []
    need_state["conflicting_refs"] = []
    add("phase3: NOT_APPLICABLE without rationale", TOOL, "NeedState", False, need_state)
    need_state["rationale_ref"] = "approved-synthetic-rationale"
    add("phase3: NOT_APPLICABLE with rationale shape", TOOL, "NeedState", True, need_state)
    comparison = deepcopy(by_name["compare_versions valid result"]["instance"]["result"])
    old_source = deepcopy(by_name["retrieve_evidence valid result"]["instance"]["result"]["evidence"][0]["source"])
    new_source = deepcopy(old_source)
    new_source["document_version_ref"] = "v2"
    new_source["placement_ref"] = "pl2"
    diff = {"category": "CHANGED", "old_sources": [], "new_sources": [],
            "summary": "synthetic reviewed change", "validation": "VERIFIED"}
    comparison["differences"] = [diff]
    add("phase3: verified changed missing both source sides", TOOL, "compare_versions_payload", False, comparison)
    diff["old_sources"] = [old_source]
    diff["new_sources"] = [new_source]
    comparison["new"] = {"document_version_ref": "v2", "placement_ref": "pl2"}
    add("phase3: verified changed has both source sides", TOOL, "compare_versions_payload", True, comparison)
    diff["category"] = "ADDED"
    diff["new_sources"] = []
    add("phase3: verified added requires new source", TOOL, "compare_versions_payload", False, comparison)
    diff["category"] = "REMOVED"
    diff["old_sources"] = []
    diff["new_sources"] = [new_source]
    add("phase3: verified removed requires old source", TOOL, "compare_versions_payload", False, comparison)

    return cases
