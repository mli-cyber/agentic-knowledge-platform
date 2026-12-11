# Conversation and task handoff protocol

**Version:** 1.0 · 2026-12-11  
**Navigation:** [AGENTS](AGENTS.md) · [Current state](PROJECT_STATE.md) · [Task register](TASK_REGISTER.md) · [Retrieval protocol](MEMORY_RETRIEVAL.md) · [Master Traceability Register](docs/MASTER_TRACEABILITY_REGISTER.md).

## 1. When to hand off

At a completed milestone, review gate, blocked task, explicit change of workstream or conversation transition, preserve enough context that a different assistant can resume without rereading the entire chat. A handoff is a durable record, not automatic agent dispatch, approval or proof of completion.

## 2. Outgoing conversation

1. Verify current main and any active task branch/PR. Identify task key, expected deliverable and actual disposition. Do not mark a PR merged until GitHub confirms it and reviewed content is present on main.
2. Record the source and resulting commits, changed paths, significant decisions and their approval status, actual checks with observed outputs or evidence links, unresolved risks/blockers and the exact next task/gate. If a branch is pending, distinguish its contents from main.
3. Update TASK_REGISTER.md and PROJECT_STATE.md consistently; update docs/PROJECT_HANDOFF.md or a linked milestone record when technical context changes substantially. Preserve canonical contracts and historical evidence. Review substantive changes in a PR; wait for explicit approval where required.
4. Report completion or escalation in the chat, include links, and give a copyable resume prompt. Do not claim that another conversation has been notified or started unless an available mechanism actually confirms it.

## 3. Incoming conversation

Resolve the exact repository and current main; follow MEMORY_RETRIEVAL.md. Read the current task and active review branch if instructed. Verify status and compare against the pinned handoff baseline. Summarize what is complete, pending and blocked; identify next eligible task. An explicit resume/start request authorizes bounded work described in that task, not architectural merge, expanded implementation or deployment. If a source is inaccessible, stop before making unsupported decisions and report the blocker. Do not duplicate completed work.

## 4. Handoff record template

Use these fields in the task's milestone record or handoff update:

| Field | Required content |
|---|---|
| Project / task key | Repository and administrative task key |
| Baseline | Exact main commit and relevant versions |
| Output | Paths, branch, PR and resulting commit (if known) |
| Disposition | Completed, in review, blocked, or superseded; scope of approval |
| Evidence | Observed command/results, fixture scope and links; unexecuted checks explicit |
| Decisions | User-approved vs proposed; unresolved alternatives |
| Blockers | Missing information, permission, tooling or prerequisites |
| Next task / gate | Specific next deliverable, authorization boundary, required context |

A record written before merge pins the known architecture baseline and references the PR; it must not predict a future commit SHA. Verify the actual merge on resumption.

## 5. Standard resume prompt

```text
Resume the Agentic Knowledge & Reporting Platform at
https://github.com/mli-cyber/agentic-knowledge-platform.
Retrieve AGENTS.md, PROJECT_STATE.md, TASK_REGISTER.md,
MEMORY_RETRIEVAL.md and HANDOFF_PROTOCOL.md from current main.
Follow the retrieval protocol; read the relevant handoff and sources.
Identify the next eligible task and continue within its scope.
Do not repeat completed work or merge architecture without approval.
```

For a review-only conversation, replace the final instruction with the specific review task. Separate AI Claw and this repository. A new chat needs actual repository access; the prompt is not an automatic connection.
