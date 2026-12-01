# Runs every check for this repository. Light work only: no Docker, no model, no network
# unless -External is given. Run from the repository root:
#   powershell -ExecutionPolicy Bypass -File scripts\check.ps1
# The same commands work on macOS and Linux with "python".
param(
    [switch]$External,      # also request each external link once
    [switch]$RegistryOnly   # skip the source files (what CI does)
)

$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
$failed = @()

function Invoke-Step {
    param([string]$Name, [string[]]$Command)
    Write-Host "`n== $Name"
    & $Command[0] $Command[1..($Command.Length - 1)]
    if ($LASTEXITCODE -ne 0) { $script:failed += "$Name (exit $LASTEXITCODE)" }
}

Invoke-Step 'Lint (ruff check)' @('python', '-m', 'ruff', 'check', '.')
Invoke-Step 'Format (ruff format --check)' @('python', '-m', 'ruff', 'format', '--check', '.')
Invoke-Step 'Tests (pytest, coverage gate 70%)' @('python', '-m', 'pytest')
Invoke-Step 'Cost model output is current' @('python', 'tools/cost_model.py', '--check')
Invoke-Step 'Use-case ranking is current' @('python', 'tools/portfolio_score.py', '--check')

$links = @('python', 'tools/check_links.py')
if ($External) { $links += '--external' }
Invoke-Step 'Links' $links

$numbers = @('python', 'tools/verify_numbers.py')
if ($RegistryOnly) { $numbers += '--registry-only' }
Invoke-Step 'Numbers against their sources' $numbers

Write-Host ''
if ($failed.Count -gt 0) {
    Write-Host "FAILED: $($failed -join '; ')"
    exit 1
}
Write-Host 'ALL CHECKS PASSED'
