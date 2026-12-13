# Sync updated source files from Prototype 1 into CivicGram-Beta
# Preserves CivicGram-Beta's local .venv, data/, non-seed uploads/, and Beta README.md.
$ErrorActionPreference = "Stop"
$RepoDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$SourceDir = Join-Path $RepoDir "Prototype 1"
$BetaDir = Join-Path $RepoDir "CivicGram-Beta"

if (-not (Test-Path $SourceDir)) {
    throw "Source directory not found: $SourceDir"
}
if (-not (Test-Path $BetaDir)) {
    New-Item -ItemType Directory -Path $BetaDir | Out-Null
}

# Copy updated files (without /PURGE so Beta-only experimental files are not deleted)
robocopy $SourceDir $BetaDir /E /XD ".venv" ".pytest_cache" "__pycache__" "data" /XF "preview.html" "README.md" /R:1 /W:1 | Out-Host
if ($LASTEXITCODE -gt 7) {
    throw "robocopy failed with exit code $LASTEXITCODE"
}
$global:LASTEXITCODE = 0

Write-Host "`nSynced latest files from 'Prototype 1' into 'CivicGram-Beta'." -ForegroundColor Green
Write-Host "Review changes with 'git status' and push to the 'beta' branch when ready." -ForegroundColor Cyan
