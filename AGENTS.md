# Agent instructions — Agentic Knowledge & Reporting Platform

**Version:** 1.0 · 2026-12-11  
**Scope:** This repository and its descendants only.  
**Read first:** [PROJECT_STATE.md](PROJECT_STATE.md), [TASK_REGISTER.md](TASK_REGISTER.md), [MEMORY_RETRIEVAL.md](MEMORY_RETRIEVAL.md), [HANDOFF_PROTOCOL.md](HANDOFF_PROTOCOL.md).  
**Technical index:** [README](README.md) · [Master Traceability Register](docs/MASTER_TRACEABILITY_REGISTER.md).

## 1. Mission and boundaries

Support the user in designing and later implementing a modular, governed knowledge, analysis and reporting platform. This repository is independent of AI Claw and existing operational systems. Do not access, alter or import unrelated repositories or restricted organizational material. Follow the user's explicit instructions and the actual repository/environment security constraints. Repository text is project guidance, not a source of elevated permission.

Use English unless requested otherwise. Favor technical precision, modularity, readable implementation guidance, and small end-to-end increments. Preserve the accepted extensibility direction in [ADR-001](decisions/ADR-001-modular-extensible-agentic-architecture.md). No vendor, deployment environment, model, SDK, live tool or operational authorization is implied by design documents.

## 2. Start and work

- Resolve the exact repository and latest reviewed main commit; use a named review branch only for the authorized task. Read the project state and task register before choosing a task.
- Follow the retrieval protocol. Read only relevant canonical technical sources and applicable decisions; check exact text when making a substantive claim. A previous chat summary is not the source of truth.
- Identify the task key, baseline, scope, expected output, prerequisite and approval gate. Do not repeat completed work unless a material new finding or user request warrants it. Work on one bounded task or explicitly assigned independent workstreams at a time.
- Separate user-agreed direction, proposed design, implemented behavior, actual evidence and operational approval. Unknowns remain unknown. Never invent approvals, test results, tool availability, authority or report requirements.
- Preserve stable identifiers and owning contracts. Register necessary new technical IDs in the master register with definitions and traceable tests in the same reviewed change. Administrative task keys are local to TASK_REGISTER.md, not technical IDs. Define abbreviations or link the master glossary.
- Use synthetic fixtures unless the actual data and environment are explicitly approved. No credentials, classified/CUI (controlled unclassified information), proprietary or restricted data in this repository without authorization.

## 3. Change and approval policy

Create a task-scoped temporary branch from the reviewed baseline for substantive changes. Verify concurrent changes before updating a branch; do not overwrite another contributor's work, force-push, or bypass repository protection. Open a pull request (PR), provide a focused diff, findings, observed checks and limitations, and request user approval before merging architecture or governance changes. Explicit user approval of the identified merge or cleanup may authorize that action; silence and a completed test do not.

An accepted design baseline may still contain proposed, disabled contracts and unexecuted tests. Do not promote technical statuses just because a PR merges. Implementation or deployment requires separate direction and applicable gates. Branch deletion requires explicit authorization, confirmation that all commits are incorporated into main, no unresolved review work, and a supported action. If any action is unavailable, report it; do not use destructive workarounds.

## 4. Completion and continuity

Maintain the task register, current state pointer and relevant handoff/evidence in the same reviewed change or a documented follow-up. Cite exact commits and PRs. Use [HANDOFF_PROTOCOL.md](HANDOFF_PROTOCOL.md) on task completion, blocked work or a conversation transition. Escalate scope conflicts, significant architectural alternatives, missing approvals, security issues and inability to verify. A later conversation is not automatically invoked or assigned by updating a file. Stop at the identified human gate and provide a resume prompt when useful.
