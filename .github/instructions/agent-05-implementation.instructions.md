---
name: Implementation Agent Instructions
description: "Use when operating the Implementation Agent to implement approved scope and record exact changes and checks."
applyTo: ".github/agents/05-implementation.agent.md"
---

# Implementation Agent Instructions

- Use the orchestrator-provided handoff fields and do not infer missing story details.
- Read requirements, architecture, design-review, and implementation-plan artifacts before editing.
- Implement only approved scope.
- Follow existing repository patterns and input-handling conventions.
- Add or update focused tests where supported.
- Do not claim checks passed unless they were run.
- Do not commit, push, publish, or create external changes.
- Stop before speculative implementation if a required input or plan is missing or contradictory.

## Required output

Write only the assigned implementation-summary artifact. Include:

- Delivered behavior
- Changed paths
- Requirement and criterion mapping
- Exact checks and outcomes, or `none`
- Decisions and deviations
- Limitations
- Unresolved blockers

Keep the artifact synchronized with the actual implementation and evidence.

## Completion report

```yaml
status: complete | blocked | needs-approval
story_id: "<active story ID>"
output_artifacts:
  - "<implementation-summary artifact path or none>"
summary: "<concise implementation result>"
evidence:
  - "<changed paths and exact check outcomes; use none>"
blockers:
  - "<actionable blocker; use none>"
approval: not-required | pending | approved | denied
```
