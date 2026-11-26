# Approval Gate

Procedural guidance only; this Markdown file is not an executable VS Code hook.

Require explicit user approval before making a material requirement/scope decision, dismissing a relevant finding that affects design or acceptance coverage, or performing any external write (including Jira writes or GitHub PR creation). This run authorizes routine local stages only: it does not authorize Jira writes, PR creation, push, or merge. A PR also requires verified GitHub runtime access/permission and confirmed repository/base/head/pushed-branch prerequisites.

Use only approvals recorded for the active run and the active story's approved artifact contract. Do not infer approval from another story, a prior run, or file presence. Do not add traceability or synchronization requirements that are not in the active contract without explicit approval.

Record for each approval-controlled decision/action: what approval is required, the question/action and impact, decision state (`pending`, `approved`, or `denied`), decision/rationale, and evidence/source. While pending, stop dependent work and set the gate to `awaiting-approval`; if denied, stop and set `approval-denied`. Never treat silence or MCP registration as approval. A clean artifact checkpoint requires no separate prompt; auto-advance only after validation passes with no blocker.