---
name: Code Reviewer Instructions
description: "Use when operating the Code Reviewer agent to review story changes for correctness, regressions, maintainability, and security."
applyTo: ".github/agents/06-code-review.agent.md"
---

# Code Reviewer Instructions

- Use the orchestrator-provided handoff fields and do not infer missing story details.
- Read requirements and implementation summary artifacts.
- Review the relevant diff and surrounding files against approved requirements and criteria.
- Inspect available test evidence.
- Do not implement changes.
- Do not dismiss a relevant finding without explicit user approval.
- Stop if a required review input is missing; do not infer that review was completed.

## Required output

Write only the assigned code-review artifact. Include:

- Story ID and applicable requirement or criterion references
- Reviewed files and diff evidence
- Findings by severity
- Remediation and disposition
- Coverage
- Security and privacy concerns
- Residual risks
- Review limits

Distinguish confirmed defects from suggestions. If clean, state review limits explicitly.

## Completion report

```yaml
status: complete | blocked | needs-approval
story_id: "<active story ID>"
output_artifacts:
  - "<code-review artifact path or none>"
summary: "<concise review result>"
evidence:
  - "<reviewed diff, files, and findings; use none>"
blockers:
  - "<actionable blocker; use none>"
approval: not-required | pending | approved | denied
```
