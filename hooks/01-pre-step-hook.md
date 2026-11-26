# Pre-step Gate

The orchestrator must run the deterministic gate script before delegating a stage. Supply the active story and paths from its approved artifact contract; do not hardcode a story ID or infer paths.

```text
python hooks/scripts/sdlc-stage-gate.py pre --story-id <story-id> --artifact <expected-output> --state docs/pipeline-state.json --input <required-input>
```

Repeat `--input <path>` for each required preceding artifact. The script fails with exit code 2 and a JSON error if the state belongs to another story, the stage is not ready to start, a prior gate failed or did not advance, an approval is pending/denied, a required input is missing/empty, or the output path is outside `docs/`. Do not delegate after a failure. Resolve the reported condition through the normal approval/workflow process; do not bypass the script.

The script checks machine-verifiable conditions only. It does not decide whether requirements are complete or whether artifact content is semantically correct.