# Runs every check for this repository and stops at the first one that fails, so nothing runs (or is pushed)
# after a failure. Light work only: no Docker, no model, no network unless -External is given. Run from anywhere:
#   powershell -ExecutionPolicy Bypass -File scripts\check.ps1
# The pre-push hook in .githooks runs it before every push (once per clone: git config core.hooksPath .githooks).
# The same commands work on macOS and Linux with "python" (or pwsh -File scripts/check.ps1).
param(
    [switch]$External,      # also request each external link once
    [switch]$RegistryOnly,  # skip the source files (what CI does)
    [switch]$NoMarkdown     # skip markdown lint; only where npx is not installed (CI runs it anyway)
)

$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)
$python = if ($env:CHECK_PYTHON) { $env:CHECK_PYTHON } else { 'python' }

function Invoke-Step {
    param([string]$Name, [string[]]$Command)
    Write-Host "`n== $Name"
    & $Command[0] $Command[1..($Command.Length - 1)]
    if ($LASTEXITCODE -ne 0) {
        Write-Host ''
        Write-Host "FAILED: $Name (exit $LASTEXITCODE). Stopped here; later checks did not run."
        exit 1
    }
}

Invoke-Step 'Lint (ruff check)' @($python, '-m', 'ruff', 'check', '.')
Invoke-Step 'Format (ruff format --check)' @($python, '-m', 'ruff', 'format', '--check', '.')
Invoke-Step 'Tests (pytest, coverage gate 70%)' @($python, '-m', 'pytest')
Invoke-Step 'Cost model output is current' @($python, 'tools/cost_model.py', '--check')
Invoke-Step 'Use-case ranking is current' @($python, 'tools/portfolio_score.py', '--check')
Invoke-Step 'Explorer app shows only what its sources say' @($python, '-m', 'explorer.audit')

$links = @($python, 'tools/check_links.py')
if ($External) { $links += '--external' }
Invoke-Step 'Links' $links

$numbers = @($python, 'tools/verify_numbers.py')
if ($RegistryOnly) { $numbers += '--registry-only' }
Invoke-Step 'Numbers against their sources' $numbers

if (-not $NoMarkdown) {
    $npx = Get-Command npx.cmd -ErrorAction SilentlyContinue  # Windows: the .cmd, not npx.ps1
    if (-not $npx) { $npx = Get-Command npx -ErrorAction SilentlyContinue }
    if (-not $npx) {
        Write-Host ''
        Write-Host 'FAILED: Markdown lint not run: npx is not installed. Install Node.js, or pass -NoMarkdown (CI still runs it).'
        exit 1
    }
    Invoke-Step 'Markdown lint (same version as CI)' @($npx.Source, '--yes', 'markdownlint-cli2@0.24.2', '**/*.md', '#node_modules')
}

Write-Host ''
Write-Host 'ALL CHECKS PASSED'
