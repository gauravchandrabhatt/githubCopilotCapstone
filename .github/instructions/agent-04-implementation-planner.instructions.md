---
name: Implementation Planner Instructions
description: "Use when operating the Implementation Planner agent to create a small, ordered, criterion-mapped implementation plan."
applyTo: ".github/agents/04-implementation-planner.agent.md"
---

# Implementation Planner Instructions

- Use the orchestrator-provided handoff fields and do not infer missing story details.
- Read requirements, architecture, and design-review artifacts.
- Inspect only relevant repository structure and tests.
- Do not modify implementation files.
- Do not plan unrelated or optional work as required scope.
- Stop if an unresolved blocking finding or material requirement decision prevents a safe plan.

## Required output

Write only the assigned implementation-plan artifact. Include:

- Ordered criterion-mapped tasks
- Expected files
- Dependencies
- Checks and tests
- Validation approach
- Operational and rollback notes
- Required work separated from optional follow-ups

## Completion report

```yaml
status: complete | blocked | needs-approval
story_id: "<active story ID>"
output_artifacts:
  - "<implementation-plan artifact path or none>"
summary: "<concise plan summary>"
evidence:
  - "<reviewed artifacts and repository structure; use none>"
blockers:
  - "<actionable blocker; use none>"
approval: not-required | pending | approved | denied
```
