# Repository Copilot Instructions

- Treat user-provided problem statements and stories as authoritative; do not invent missing product requirements.
- Inspect the relevant project files before changing code. Keep changes scoped to the requested story and follow local conventions.
- Resolve each active story's canonical ID and artifact contract from its user-provided or authorized source; never hardcode a story ID or reuse another story's paths. Follow the approved folder, filenames, and ordering. If the story has no artifact contract, use `docs/<story-id>/` and the pipeline's eight stage artifacts: `requirements.md`, `architecture.md`, `design-review.md`, `impl-plan.md`, `implementation-summary.md`, `code-review.md`, `verification-report.md`, and `pr-summary.md`. Do not create aliases or title-derived folders unless the approved contract explicitly requires them.
- In `docs/` and each story folder, list and create artifacts in the same order as their producing agents run. Keep filenames unchanged; reflect order in documentation lists and artifact creation sequence.
- Follow only the active story's approved traceability contract; do not assume an AC format/count or infer unapproved synchronization rules. At the start of each pipeline run, reset `docs/pipeline-state.json` to a fresh snapshot for that run, with the active story identity and artifact paths; update this single file at every stage transition. Invoke `hooks/scripts/sdlc-stage-gate.py` before and after each stage for deterministic path, state, existence, identity, and supplied-marker checks. Use artifact validation for semantic consistency, requirement/criterion coverage, and blockers. Auto-advance only after both checks pass and no blocker remains. Record stage/validation status, gate status and actionable reason, blockers, and required/received approval; never imply success from prior-run data or file presence.
- Use the shared agent handoff contract for every SDLC agent. Each handoff supplies `story_id`, `story_source`, `artifact_contract`, `task`, `input_artifacts`, `constraints`, and `stop_conditions`; use `not-applicable` for fields that do not apply, and do not infer missing story details. Every agent returns the completion report shown in the one-shot example below. That report supplements, rather than replaces, any required artifact. Do not report `complete` unless the output was actually produced and relevant checks were performed.
- One-shot example: send a specialist the complete handoff in one message, replacing every placeholder and including the source content or readable paths it needs. Do not rely on unstated prior chat context.

  ```yaml
  story_id: "<ID from the selected source>"
  story_source: "<URL, workspace path, or complete user-provided story>"
  artifact_contract: "<approved artifact contract path or contract details>"
  task: "Create the architecture artifact for this story. Follow the supplied requirements; do not implement code."
  input_artifacts:
    - "<requirements artifact path>"
  constraints:
    - "Use only facts and decisions in the supplied source and approved artifacts."
    - "Use the output path specified by the artifact contract."
  stop_conditions:
    - "Stop and report a blocker if a required input is missing or a material decision is unresolved."
  ```

  Completion report (use these fields; replace values with actual results):

  ```yaml
  status: complete | blocked | needs-approval
  story_id: "<active story ID>"
  output_artifacts:
    - "<canonical output path or none>"
  summary: "<concise result>"
  evidence:
    - "<check, source, or reviewed material; use none when absent>"
  blockers:
    - "<actionable blocker; use none when absent>"
  approval: not-required | pending | approved | denied
  ```

  This illustrates format only; replace the task, paths, constraints, and evidence for the actual stage. Use `blocked` or `needs-approval` instead of `complete` when appropriate, and never report an output or evidence that does not exist.
- Require user approval for material requirement/scope decisions, dismissal of relevant findings, and external writes. A routine clean local transition needs no extra approval. The current request does not authorize Jira writes, PR creation, push, or merge. Never claim checks or external actions that were not performed. Markdown agent/hook instructions are guidance, not executable enforcement.
- Mark unknowns and blockers plainly. Never report checks, reviews, or external actions that were not performed.
- Avoid secrets, credentials, personal data, and unnecessary copied source content in generated artifacts.
- Follow `.token-optimization.md` to keep context and documentation concise without omitting decisions or verification evidence.