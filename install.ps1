#!/usr/bin/env pwsh
<#
.SYNOPSIS
  Windows installer for Ultimate AI Software Development Toolkit.
.EXAMPLE
  .\install.ps1
  .\install.ps1 -Target C:\Projects\myapp -All -WithUpstream
#>
param(
    [string]$Target = (Get-Location).Path,
    [ValidateSet("project", "global", "plugin")][string]$Scope = "project",
    [switch]$All,
    [string[]]$Categories,
    [switch]$WithUpstream,
    [switch]$DryRun,
    [switch]$Uninstall
)

$ErrorActionPreference = "Stop"
$RepoRoot = $PSScriptRoot
$SetupPy = Join-Path $RepoRoot "scripts\setup.py"

$Python = Get-Command python -ErrorAction SilentlyContinue
if (-not $Python) { $Python = Get-Command python3 -ErrorAction SilentlyContinue }
if (-not $Python) {
    Write-Error "Python 3.10+ is required to run Ultimate Dev Toolkit installer."
    exit 1
}

$ArgsList = @($SetupPy, "--target", $Target, "--scope", $Scope)
if ($All) { $ArgsList += "--all" }
if ($Categories) { $ArgsList += "--categories"; $ArgsList += $Categories }
if ($WithUpstream) { $ArgsList += "--with-upstream" }
if ($DryRun) { $ArgsList += "--dry-run" }
if ($Uninstall) { $ArgsList += "--uninstall" }

& $Python.Source @ArgsList
exit $LASTEXITCODE
