#!/usr/bin/env pwsh
$RepoRoot = Split-Path -Parent $PSScriptRoot
& (Join-Path $RepoRoot "install.ps1") @args
exit $LASTEXITCODE
