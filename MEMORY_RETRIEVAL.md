# Task-oriented project memory retrieval

**Version:** 1.0 · 2026-12-11  
**Scope:** This repository; GitHub is durable project memory, not model memory.  
**Navigation:** [AGENTS](AGENTS.md) · [State](PROJECT_STATE.md) · [Tasks](TASK_REGISTER.md) · [Handoff protocol](HANDOFF_PROTOCOL.md) · [Master Traceability Register](docs/MASTER_TRACEABILITY_REGISTER.md).

## 1. Minimum retrieval sequence

1. Confirm repository `mli-cyber/agentic-knowledge-platform`, branch and exact current main commit; retrieve repository instructions at that ref. Do not read AI Claw or other projects for this task.
2. Load AGENTS.md, this file, PROJECT_STATE.md, TASK_REGISTER.md and HANDOFF_PROTOCOL.md. Read the root README for navigation and the relevant section of the master register for identifiers. Check actual PR/branch status if work is pending. A task state referring to a PR is conditional on verified merge state.
3. Identify task key, authorization, deliverable, baseline, dependencies, acceptance and user gate. Retrieve [detailed handoff](docs/PROJECT_HANDOFF.md) when resuming across conversations, resolving a milestone or when relevant context is missing.
4. Read the canonical sources needed for that task. Prefer targeted sections, exact IDs and relevant changes over a full repository dump; expand only when necessary for consistency. Use exact commit refs for a stable review and inspect current main again before a merge.
5. Report discrepancies or retrieval failures explicitly. If a required source is unavailable, do not replace it with a guess or earlier chat memory.

## 2. Source ownership and conflict resolution

User's explicit current direction and approved repository changes define scope; obey applicable security constraints. Main is the reviewed project baseline; a review branch is candidate state only unless explicitly designated. The task register owns process status, state points to next task, handoff records technical checkpoint, master register indexes technical IDs and canonical documents own full contracts. Actual test output and review records establish observed evidence. A handoff does not override later approved changes. If sources disagree materially, inspect exact commits/PRs, record the inconsistency and ask for direction when required. Do not silently change architecture or reinterpret a proposal as approval.

## 3. Retrieval guide for Document 06

For `doc06-outline`, first read [01 requirements and reference workflows](docs/01_REQUIREMENTS_ASSUMPTIONS.md) and master rows for WF-DOC-001 and WF-RPT-001 (proposed reference journeys, not executable versions). Then read targeted [03 knowledge retrieval](docs/03_KNOWLEDGE_RETRIEVAL.md) evidence/authority and completion rules; [04 module guide](docs/04_AGENTIC_ARCHITECTURE/README.md) and relevant 04.02–04.07, 04.10–04.11 sections; [05 module guide](docs/05_MCP_INTEGRATION/README.md), 05.02/05.03/05.05/05.06/05.08/05.09 and [integrated review](docs/05_MCP_INTEGRATION/INTEGRATED_REVIEW_2026-12-11.md). Retrieve machine-readable schemas only for specific interface checks. Expand infrastructure or protocol detail when needed for a concrete boundary. Do not reread all fixtures or redo completed structural review unless the requested task requires it.

## 4. Context efficiency

Keep a compact working note: exact baseline, task, agreed decisions, evidence references, unresolved issues, next action. Use paths and section anchors rather than pasting entire files into chat. Store durable decisions, reviewed specifications and milestone evidence in GitHub through the approved change process. Create a checkpoint at meaningful boundaries and before context degradation; exact remaining context tokens are not assumed measurable. Do not assume future chats see this conversation or automatically retrieve the repository. Use the resume prompt and actual repository access.
