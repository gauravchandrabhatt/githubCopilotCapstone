# Agent Workflow Hooks

The Markdown files document the pipeline gates; the deterministic implementation is `scripts/sdlc-stage-gate.py`. The orchestrator invokes the script before and after each specialist and must stop when it returns exit code 2. This repository does not configure automatic VS Code lifecycle hooks; do not claim an automatic event hook is installed.

- `01-pre-step-hook.md`: script checks active story/state, prior gates, required input paths, and output path before delegation.
- `02-approval-hook.md`: require and record approval for material requirement/scope decisions, relevant finding dismissals, and external writes; stop while pending or after denial.
- `03-post-step-hook.md`: calls `scripts/post-step-gate.ps1`, which delegates output checks and state recording to `scripts/sdlc-stage-gate.py`. Semantic checks remain with artifact validation.

Resolve the story folder and exact artifact list from the active story's approved artifact contract; if none exists, use the standard pipeline contract in `docs/README.md`. Do not assume a story ID, criterion format/count, or traceability rule from another run. The single runtime state file is `docs/pipeline-state.json`, outside story folders. A clean transition auto-advances only after script and semantic checks pass and no blocker remains. Keep guidance concise and non-destructive. Never put credentials in hook files.