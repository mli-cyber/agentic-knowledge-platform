# Technical specification template

**Project:** Agentic Knowledge & Reporting Platform  
**Topic number and title:** Replace with the applicable module topic; topic number is navigation, not priority.  
**Version:** Assign the document revision separately from interface and software versions.  
**Status:** Draft / candidate design / approved for defined scope / other documented maturity.  
**Owner:** Proposed accountable role.  
**Navigation:** [Document 04 module](README.md) · [Architecture overview](04.00_ARCHITECTURE_OVERVIEW.md) · [Master Traceability Register](../MASTER_TRACEABILITY_REGISTER.md)

This is a reusable writing template, not a specification or allocated record. Adapt sections to the subject; mark inapplicable sections explicitly rather than padding the document.

## 1. Purpose and scope

What problem is being solved? Who uses it? What is inside and outside this specification? Link the canonical owner of related interfaces.

## 2. Concepts and terminology

Explain unfamiliar terms, acronyms, identifier components and numbering at first use. Refer to the master glossary for existing definitions; add new shared definitions before introducing identifiers.

## 3. Design objectives and constraints

Identify applicable requirement and decision records. Distinguish inherited baseline, candidate design, initial implementation and future exploration. Identify unresolved assumptions and decisions.

## 4. Logical architecture

Show components, ownership, trust boundaries and interfaces. Explain diagrams, arrows and symbols. Avoid assuming a particular physical deployment unless approved.

## 5. Mechanism and runtime behavior

Explain the execution sequence, inputs, state transitions, outputs, failure modes, retries and human decisions. Use illustrative pseudocode or a sequence diagram where appropriate.

## 6. Design alternatives and tradeoffs

Compare the simplest baseline with plausible alternatives. Explain evaluation questions, not unverified superiority claims.

## 7. Contracts and interfaces

Define stable identifiers, schema versions, data grain, required fields, permissions, dependencies, side effects, limits and errors. Label examples clearly; allocate records only in the owning catalog and synchronize the master register.

## 8. Implementation guidance

Describe an incremental build sequence and technology-neutral selection criteria. Separate minimum implementation scope from optional extensions; do not invent approved targets or vendor commitments.

## 9. Worked example

Use synthetic or explicitly approved fixtures. Explain inputs, permitted operations, intermediate state, expected outputs, evidence and unresolved conditions. A worked example is not a passing test.

## 10. Evaluation and acceptance

Specify baselines, fixtures, expected behavior, negative cases, metrics, thresholds or explicit TBD (To Be Determined), and actual verification evidence when available. Keep test plan status distinct from implementation status.

## 11. Risks, limitations and open decisions

Describe failure modes, unresolved dependencies, tradeoffs, affected documents and decisions requiring review.

## 12. Traceability and handoff

Link requirements, decisions, agent/tool/skill/workflow contracts where allocated, tests and evidence. Record the canonical owning document and update the [Master Traceability Register](../MASTER_TRACEABILITY_REGISTER.md) in the same reviewed change. Maintain stable IDs and record cross-document revision impacts.
