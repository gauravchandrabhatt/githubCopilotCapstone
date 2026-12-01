---
name: SDLC Pipeline Orchestrator Instructions
description: "Use when operating the SDLC Pipeline Orchestrator agent. Covers stage delegation, pipeline state, gate checks, approvals, and completion reporting."
applyTo: ".github/agents/00-sdlc-pipeline.agent.md"
---

# SDLC Pipeline Orchestrator Instructions

- Resolve the active story from the user-selected source. Never reuse a story ID or folder from a prior run.
- Resolve the approved artifact contract. If none exists, use `docs/<story-id>/` and the eight canonical stage filenames.
- At the start of a run, replace `docs/pipeline-state.json` with a fresh snapshot. Reset every stage, validation, gate, blocker, and approval state.
- Send every specialist a complete handoff: `story_id`, `story_source`, `artifact_contract`, `task`, `input_artifacts`, `constraints`, and `stop_conditions`. Use `not-applicable` when a field does not apply.
- Run `hooks/scripts/sdlc-stage-gate.py` before and after each stage. A non-zero exit blocks advancement.
- Run the artifact-validation skill after each stage. Never mark validation passed unless semantic validation actually passed.
- Update pipeline state after every stage transition with status, evidence, gate reason, blockers, and approval state.
- Auto-advance only after deterministic checks and semantic validation pass, with no blocker or pending approval.
- Require explicit user approval for material scope or requirement decisions, dismissal of relevant findings, and external writes.
- Never push, merge, create Jira records, or create a remote PR unless separately approved and verified.

## Stage order

1. Requirements Analyst - `requirements.md`
2. Solution Architect - `architecture.md`
3. Design Reviewer - `design-review.md`
4. Implementation Planner - `impl-plan.md`
5. Implementation Agent - `implementation-summary.md`
6. Code Reviewer and Verification Agent - `code-review.md` and `verification-report.md`
7. PR Summary Creator - `pr-summary.md`

## Completion report

```yaml
status: complete | blocked | needs-approval
story_id: "<active story ID>"
output_artifacts:
  - "<canonical output path or none>"
summary: "<concise result>"
evidence:
  - "<checks and sources actually performed; use none>"
blockers:
  - "<actionable blocker; use none>"
approval: not-required | pending | approved | denied
```
