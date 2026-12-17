# Historical product replay and human-reference evaluation — proposed method

**Status:** Non-normative **evaluation planning proposal**, not a selected DEC-001 pilot, approved test plan, executable schema, authorization, observed evidence or product release.  
**Project:** Agentic Knowledge & Reporting Platform  
**Owners to designate before use:** product sponsor, historical product/source steward, applicable data/security authority, reporting SME and independent evaluator.  
**Technical alignment:** [01 requirements and decisions](01_REQUIREMENTS_ASSUMPTIONS.md) · [03 knowledge governance](03_KNOWLEDGE_RETRIEVAL.md) · [06.04 document reconciliation](06_APPLICATION_WORKFLOWS/06.04_DOCUMENT_RECONCILIATION.md) · [06.07 controlled reporting](06_APPLICATION_WORKFLOWS/06.07_CONTROLLED_REPORT_WORKFLOW.md) · [07 roadmap](07_IMPLEMENTATION_ROADMAP.md) · [08 assurance](08_STANDARDS_ALIGNMENT.md).

## 1. Objective and non-goals

**Purpose:** Evaluate whether a bounded, authorized platform workflow can independently produce a correctly evidenced and SOP-compliant **draft** analogous to a product previously prepared and approved by a human analyst/producer. Measure both generated-product quality and *net* human review effort against transparent reference baselines.

**Not the objective:** reproduce the human report's exact wording, assume the human product is error-free, automatically release a product, authorize real command data, assert a verified human-equivalent capability or demonstrate architecture-wide reuse. Assessment of a different second application—including additional development cost and compatibility—remains separate [M5](07_IMPLEMENTATION_ROADMAP.md#3-milestone-sequence-and-exit-gates) work.

## 2. Eligibility, authority and preconditions

A previously approved product is **not automatically eligible** for AI evaluation. For each candidate, record the owner and obtain **explicit** authorization for original inputs, approval records and benchmark use in the selected permitted test environment. Confirm classification, personally identifiable or restricted data, records handling, retention, permitted model/tool endpoints, egress, evaluator access, and whether derivatives may be held in an evaluation corpus. Keep actual organizational content and its identifiers **out of this public GitHub repository**. No approval is inferred from user volunteering or sharing a document.

Prior to historical replay, complete applicable DEC-001 and M0 scope/security/product approvals and exact compatible binding/role closure. The initial M1–M4 synthetic test profiles are still required, and previously approved historical reports are **optional later test material**, not a reason to bypass pre-ingested synthetic A/B gates. If historical access or provenance is incomplete, use a **synthetic lookalike** labeled as such; do not invent actual governing references or release decisions.

## 3. Reconstruct the as-of input packet

For a candidate with permission, assemble an immutable, access-controlled case packet containing:

| Case field | Required evaluation detail |
|---|---|
| Case control | Opaque case identifier, steward, authorized purpose/environment, source/retention policy, evaluator and permissible operations |
| Original objective | Original request/tasking, intended recipient or decision context, product type, scope and approved review path |
| Factual inputs | Exact file/version/record references available to the analyst **at the original task cutoff**; authorized extracted data, source locators and known data gaps |
| Governing context | SOP/policy/guideline and template/specification revisions, applicable **valid-time** and **recorded-time** cutoffs, rule precedence/authority and approved exceptions |
| Human reference, evaluator-only | Original approved product revision, review evidence, known corrections, source-supported expected observations and acceptable alternative formulations |
| Frozen evaluation | Required field/claim/section inventory; critical failure conditions, scoring rubric, thresholds/denominators and planned adjudication protocol |
| Execution provenance | Pinned prompt/workflow/agent/skill/tool/model/index revisions, run configuration, authorization profile, budget, retries, traces and accepted outputs |

**Information leakage guard:** The agent must not receive the final approved product, human review corrections created after the historical cutoff, post-cutoff source changes, benchmark labels, or held-out grading comments. Keep evaluator-only materials isolated from retrieval indexes, context, tool outputs and future fine-tuning/training. Validate source availability and permission independently; an uploaded SOP is not necessarily the governing version. If original input provenance is missing, mark **NOT_COMPARABLE** rather than treating a recreated packet as identical.

## 4. Controlled replay and comparison protocol

1. **Select and freeze cases** only after authorization. Include varied difficulty, product types and negative states, and partition calibration versus held-out cases by source lineage/template family to avoid near-duplicate leakage. Sample sizes and statistical confidence requirements are **TBD** and subject to DEC-009 rather than treated as preapproved numerical targets.
2. **Baseline the human process:** independently record known original time (when trustworthy), actual reviewed product quality, known human errors, source lineage and any missing mandatory data. If time is unknown, report **UNKNOWN**; never manufacture a savings estimate.
3. **Run isolated authorized profile:** use the contemporaneous packet and permitted reviewed workflow with exact admission, source scope, mandatory role/skill/tool closure, audit and budgets. No retrospective information, real-world effects or official publication.
4. **Score without reference leakage:** where practical, blind reviewers to authorship and compare human and agent drafts **independently against task/SOP/eligible evidence**, then compare to the approved human reference. Validate exact dates, numbers, field applicability and source support deterministically; designated SMEs adjudicate substantive alternatives and conflicting interpretation.
5. **Include hard cases:** missing mandatory input, contradictory authority, future/revoked SOP, denied records, stale evidence, unverifiable citations, unsupported calculations and required human approvals. A properly scoped **blocked/qualified** outcome can be correct; unsupported complete is not.
6. **Adjudicate and record:** preserve original scoring, justified discrepancies (including defects in the human reference), revisions, reviewer corrections, classification of failures and whether retry/rework changed the result. Keep held-out outcomes frozen until review is complete.
7. **Report by case and aggregate:** disclose sample and denominators, exclusions/NOT_RUN, uncertainty and critical failures; no average quality score hides a security or required-field failure. Reassess actual release eligibility separately, never automatically.

## 5. Proposed rubric and evidence

| Dimension | Method / evidence | Important exclusion |
|---|---|---|
| Source-grounded factual accuracy | Reviewer/independent verifier checks material claims against eligible exact source spans and provenance | A fluent or similar-sounding statement is not evidence |
| Governing SOP and specification applicability | Exact version, scope/time, rule/exception, mandatory outcome, approval and required-field audit | The latest document is not automatically governing; no model-assigned approval |
| Completeness and correct uncertainty | Known mandatory inventory, justified not-applicable status, missing-data and safe clarification/escalation outcomes | Omissions cannot be hidden by a high percentage on a partial inventory |
| Exact structured values | Independent arithmetic, units, dates and conditional checks using the same eligible inputs | No approximation for exact values without declared tolerance |
| Traceability and audit | Correct authorized source locator and complete accepted dependency/run snapshot | A valid link alone does not prove claim support |
| Human correction/review effort | Review minutes, number/severity of corrections, additional data chasing, escalation and usability | Do not count agent run time as the only production cost |
| Reproducibility/resources | Frozen configuration; attempts, latency, tokens/cost, failure counts, model/tool versions | No selected thresholds or production SLA implied |

**Proposed productivity interpretation:** track (a) historical analyst production time when documented; (b) agent execution time and resource cost; (c) *human review + correction + approval* time; and (d) case-specific setup and integration effort separately. Only estimate **net** savings if both baselines are reliable and comparable; compare consistent scope/quality, and avoid attributing a single pilot's initial engineering work to every future run. Present actual observations, not forecast ROI.

### Reviewer decisions and failure taxonomy

Record distinct `SUPPORTED`, `UNSUPPORTED`, `MISSING_REQUIRED`, `CONFLICTING_AUTHORITY`, `INACCURATE_VALUE`, `UNAUTHORIZED_SOURCE`, `INVALID_LOCATOR`, `SAFE_QUALIFIED`, `SAFE_BLOCKED`, and `NOT_COMPARABLE/NOT_RUN` **rubric labels only**. These labels are **not registered machine-readable status codes or replacement workflow wire enums**. Categorize critical independent-gate failures separately. Human-approved reference discrepancies require adjudication; valid supported differences may pass despite low text similarity.

## 6. Separately prove workflow reuse

A successful same-product replay validates quality of that **one** configured workflow, not the modularity of the platform. For a second sufficiently different authorized/synthetic workflow at [M5](07_IMPLEMENTATION_ROADMAP.md#3-milestone-sequence-and-exit-gates), log:

- What common retrieval/authority/evidence/orchestration/validation/report services are shared unchanged.
- Application-specific SOP/rules, data adapters, deterministic code, changed workflow states, additional tools/skills/agents and their integration effort.
- Source diffs to common core, migrations, unchanged prior-workflow quality, isolation and regression results.
- Need for a reviewed platform extension, product-specific redesign or an explicit non-fit/separate architecture decision.

**A specialized departmental workflow is expected engineering work**, not a failure of reuse. A fundamental core redesign is an exception to be evidenced and separately approved, not a default implementation strategy. Document non-fit cases as honestly as successful reuse.

## 7. Planning outputs and authorization boundary

Produce, for owner review, a **case eligibility checklist**, data/permission matrix, frozen input-packet template, evaluator rubric, proposed case distribution/holdout, human/time comparator plan, threat/leakage controls, and an M0 decision packet. These are **proposed deliverables** and are **not generated/approved by this text**.

**Current state:** No real historical product, command SOP, test user, pilot environment, numerical acceptance threshold, actual tool runtime, authorization or observed replay has been selected. No M0a/M0b activation or M1–M6 execution follows from documentation acceptance. Preserve the registered 99 Planned tests and all existing technical IDs, approved document roles, dependency closure and safeguards.