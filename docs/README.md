# Story Documentation

## Story artifacts

Resolve each story's canonical ID, folder, artifact filenames, and ordering from its approved artifact contract. Do not reuse another story's ID or paths. If no contract is defined, use `docs/<story-id>/` and create the following eight stage artifacts in producing-agent order:

1. `requirements.md`
2. `architecture.md`
3. `design-review.md`
4. `impl-plan.md`
5. `implementation-summary.md`
6. `code-review.md`
7. `verification-report.md`
8. `pr-summary.md`

Follow the active story's approved traceability contract; do not assume a criterion format/count or add broader synchronization rules. The orchestrator maintains the single runtime state file at `docs/pipeline-state.json`, outside story folders; it is not a stage artifact. Reset it to a fresh snapshot at the start of each pipeline run and update it in place at every stage transition. Each transition requires deterministic checks from `hooks/scripts/sdlc-stage-gate.py` and semantic validation of the expected artifact, story identity, applicable requirement/criterion references, evidence, cross-artifact consistency, and blockers. Auto-advance only after all checks pass and no blocker remains; record gate status/reason and approval state. The script is invoked by the orchestrator; the Markdown guidance documents expected behavior but is not itself executable.

Do not create story-specific artifacts until the source story is available. If the source is inaccessible, record that limitation and stop where progress would require guessing.