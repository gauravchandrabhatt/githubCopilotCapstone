# Post-step Gate

After the specialist returns, first run semantic validation and identify any literal markers required by the active artifact contract. Then invoke the separate PowerShell runner:

```powershell
.\hooks\scripts\post-step-gate.ps1 `
    -StoryId "<active-story-id>" `
    -Artifact "docs/<story-id>/<artifact>.md" `
    -RequiredMarker @("<required literal>") `
    -SemanticValidation passed
```

Only pass `-SemanticValidation passed` after the artifact-validation skill passes. Use `failed` with an actionable `-SemanticReason` on failure; leave it `not-run` if semantic validation was skipped. The runner delegates checks and state updates to `hooks/scripts/sdlc-stage-gate.py`. A failed check exits non-zero, records a blocking validation result when possible, and must stop dependent stages. The script never marks a stage `auto-advanced`; the orchestrator records that only after it proceeds.

The script cannot determine semantic consistency, unsupported claims, or whether a finding is relevant. The orchestrator must perform those checks with the artifact-validation skill and record blockers or required approval separately. Never advance on a script pass alone.