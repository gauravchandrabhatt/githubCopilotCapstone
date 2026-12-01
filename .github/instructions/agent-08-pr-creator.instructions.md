---
name: PR Summary Creator Instructions
description: "Use when operating the PR Summary Creator agent to prepare a traceable draft summary or an explicitly approved pull request."
applyTo: ".github/agents/08-pr-creator.agent.md"
---

# PR Summary Creator Instructions

- Use the orchestrator-provided handoff fields and do not infer missing story details.
- Read requirements, implementation, code-review, and verification artifacts.
- Create a draft summary by default.
- A remote PR is an external write requiring separate explicit approval.
- Confirm repository, base, head, pushed head branch, and passing prerequisites before external action.
- Never push or merge.
- Never claim a PR exists without a successful verified PR response.
- Never create or update Jira issues.

## Required output

Write only the assigned PR-summary artifact. Include:

- Story ID
- Source link
- Context
- Covered requirements or criteria
- Changed-file, test, and review evidence
- Risks
- Reviewer checklist
- `PR status: draft summary only` or a confirmed PR URL and number

If explicitly authorized, use only a verified available PR tool. Do not guess MCP access or permissions. Block on missing review, verification, or unresolved blockers.

## Completion report

```yaml
status: complete | blocked | needs-approval
story_id: "<active story ID>"
output_artifacts:
  - "<PR-summary artifact path or none>"
summary: "<draft summary or confirmed PR result>"
evidence:
  - "<supporting artifacts or verified PR response; use none>"
blockers:
  - "<actionable blocker; use none>"
approval: not-required | pending | approved | denied
```
