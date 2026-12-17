# Historical replay and practical reuse — integrated documentation review

**Review date:** 2026-12-17. **Task:** `historical-replay-evaluation-planning`. **Baseline:** [reviewed main `8decc3288457966de2695414cd0bf2991b355053939b81d38fae42b6388495e4`](https://github.com/mli-cyber/agentic-knowledge-platform/commit/8decc3288457966de2695414cd0bf2991b355053939b81d38fae42b6388495e4), owner-merged PR #26. **Candidate:** [PR #27](https://github.com/mli-cyber/agentic-knowledge-platform/pull/27), branch `review/historical-replay-evaluation`. **Disposition:** Documentation review candidate; separate owner approval required before merge. No actual replay, implementation or experiment was conducted.

## 1. User-approved scope and findings

**Requested clarifications:** (1) propose comparing a system-generated product against an independently approved *historical human-produced* product using the **original tasking and input materials**; (2) describe realistic cross-application reuse where department-specific workflows, source adapters, rules, tools, skills and potentially specialist agents **normally require engineering**; (3) acknowledge exceptions requiring redesign of a specific workflow/component, a reviewed platform extension, or explicit non-fit rather than universal compatibility; (4) reconcile merged PR #26 and keep pending implementation/authorization gates clear.

**Design review finding:** Existing accepted [ADR-001](../decisions/ADR-001-modular-extensible-agentic-architecture.md), [03](03_KNOWLEDGE_RETRIEVAL.md), [04.10](04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md), [06](06_APPLICATION_WORKFLOWS/README.md) and [07](07_IMPLEMENTATION_ROADMAP.md) support the goal. Real-world historical product replay is **evaluation planning** distinct from the existing initial synthetic profiles, and does not require a new workflow ID or machine-readable contract at this stage. The earlier reuse description might otherwise imply uniformly low configuration effort; the correction distinguishes shared-core reuse from application-specific build work and exceptional platform non-fit.

## 2. Change-to-owning-source map

| Source | Candidate change and reason | Existing ownership preserved |
|---|---|---|
| [07 roadmap](07_IMPLEMENTATION_ROADMAP.md) | Optional historical case replay after synthetic M3/M4 quality gates, as-of inputs and governing SOPs, approved product *withheld* from generation, independent rubric and separate M5 reuse evidence | Existing A→B order, M0/DEC decisions, §7.1 *provisional* measures, no authorized execution |
| [Historical replay evaluation method](HISTORICAL_PRODUCT_REPLAY_EVALUATION_PLAN.md) | Non-normative candidate case eligibility, source snapshot/leakage controls, baseline, independent SME adjudication, safety cases, reviewer effort and explicit no-real-data boundary | No new source authority, workflow, metric threshold, test ID or data authorization |
| [04.10 extension patterns](04_AGENTIC_ARCHITECTURE/04.10_EXTENSION_PATTERNS.md) | Compatible application build vs reviewed platform extension vs non-fit/separate solution; distinguish expected departmental workflow redesign from core rewrite | ADR-001, exact agent/skill/tool ownership, mandatory closure, authorization and regression |
| [Cross-application overview](PLATFORM_REUSE_AND_USE_CASES.md) | Realistic department-specific development and possible exceptions; historical replay as *proposed product-quality method* | No live user/department, operational requirements or technology selection |
| [State](../PROJECT_STATE.md), [register](../TASK_REGISTER.md) and [handoff](PROJECT_HANDOFF.md) | Confirm owner-approved PR #26 merge `8decc3288457966de2695414cd0bf2991b355053939b81d38fae42b6388495e4`; record PR #27 IN_REVIEW without claiming merge or activation | Historical evidence remains; PR #23 unmerged remains a distinct administrative item |

## 3. Cross-document assurance checks

1. **Source authority:** Historical cases need effective-time and recorded-time reference interpretation, distinct factual workspaces, unchanged current permission checks and an explicit original input cutoff. An approved product is not automatically a governing SOP or an error-free answer.
2. **Independent evaluation:** Withhold completed human product and later review comments from the generating agent and retrieval corpus. Prefer blinded grading, stable held-out cases, deterministic checks of values/source locators, SME adjudication of alternative valid outputs, and explicit human reference errors. No word-for-word equality requirement.
3. **No premature operational access:** An analyst's willingness to participate does not approve use of historical materials. Specific source owner, organizational permissions, security environment, model/tool egress and retention must be authorized first; synthetic substitutes are the planning default. No real document/source is copied here.
4. **Architecture boundaries:** The quality proof (controlled report M4) and reusability proof (second application M5) are distinct. A new task may require an adapter, tool, deterministic function, skill, specialist agent or new workflow. Breaking core changes require a new review/approval; irreconcilable use cases are rejected/deferred rather than silently weakening requirements.
5. **Governance/contract stability:** No change to Document 01 registered FR/NFR/DEC/TEST definitions, Document 03 authority model, Document 05 schemas/candidate bindings, Document 06 workflow contracts, Document 08 assurance, or the 220-record master ID register. No unsupported mandatory role was removed, protocol/capability enabled or new technical ID allocated.

## 4. Observed review evidence and limitations

- **Verified base:** PR #26 merged, main `8decc3288457966de2695414cd0bf2991b355053939b81d38fae42b6388495e4`, reviewed PR head and merged main had zero file differences.
- **Targeted first pass:** Four technical-planning Markdown changes (04.10, 07, platform overview and new replay method); 52 relative links evaluated against candidate repository tree and **52/52 resolved**; zero missing. External links not fetched, anchors not independently validated.
- **Integrated candidate check:** Re-evaluate full PR paths and static local links before merge. Report actual results separately; this text is a review plan if that step has not yet run.
- **Executable validations:** **NONE RUN** for this documentation-only task. No model or agent runs, no historical input product accessed, no security or operational approval, and no newly passing registered acceptance tests. Prior PR #24 offline schema/fixture observations are not reused as fresh outcomes. All 99 product acceptance tests remain Planned and ten proposed caller relations disabled/UNRESOLVED.
- **Open decisions:** DEC-001 selected pilot, historical case and data approval, authorized report specification/SOP precedence, environment, role/SME approvals, independence, threshold/sample sizes and cost/quality claims. Actual command data cannot be placed into GitHub by acceptance of this text.

## 5. Recommendation and owner gate

**Recommend documentation-only approval** of this candidate after checking exact changed files, current main, links and preservation of technical contracts. The new material improves evaluation rigor and prevents an overly broad plug-and-play reuse claim without changing the agreed architecture. **Do not merge PR #27 automatically.** User approval of the PR would authorize only incorporation of documentation. It would **not** activate M0, select an operational pilot, authorize historical products, run tests, approve architecture changes or close PR #23.
