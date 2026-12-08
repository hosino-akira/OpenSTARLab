# Download the upstream sample/test data that is NOT stored in this repo (about 380 MB).
# It is placed in upstream_data\ (git-ignored).
# Usage: powershell -ExecutionPolicy Bypass -File scripts\fetch_sample_data.ps1
$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)
New-Item -ItemType Directory -Force upstream_data | Out-Null
Set-Location upstream_data
foreach ($r in @("PreProcessing", "RLearn")) {
    if (Test-Path $r) { Write-Host "$r already exists, skipping" ; continue }
    git clone --depth 1 "https://github.com/open-starlab/$r.git"
}
Write-Host "Sample data:"
Write-Host "  upstream_data\PreProcessing\data"
Write-Host "  upstream_data\RLearn\test\data"
