param(
    [Parameter(Mandatory = $true)]
    [string]$StoryId,

    [Parameter(Mandatory = $true)]
    [string]$Artifact,

    [string[]]$RequiredMarker = @(),

    [ValidateSet("not-run", "passed", "failed")]
    [string]$SemanticValidation = "not-run",

    [string]$SemanticReason
)

$ErrorActionPreference = "Stop"

if ($SemanticValidation -eq "failed" -and [string]::IsNullOrWhiteSpace($SemanticReason)) {
    throw "Provide -SemanticReason when semantic validation failed."
}

$repositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$gateArgs = @(
    (Join-Path $PSScriptRoot "sdlc-stage-gate.py"),
    "post",
    "--story-id", $StoryId,
    "--artifact", $Artifact,
    "--state", "docs/pipeline-state.json",
    "--semantic-validation", $SemanticValidation,
    "--record"
)

foreach ($marker in $RequiredMarker) {
    $gateArgs += @("--require-marker", $marker)
}

if ($SemanticValidation -eq "failed") {
    $gateArgs += @("--semantic-reason", $SemanticReason)
}

Push-Location $repositoryRoot
try {
    $result = & python @gateArgs
    $exitCode = $LASTEXITCODE
    $result

    if ($exitCode -ne 0) {
        throw "Post-step gate failed (exit code $exitCode). Stop the pipeline and resolve the reported blocker."
    }
}
finally {
    Pop-Location
}
