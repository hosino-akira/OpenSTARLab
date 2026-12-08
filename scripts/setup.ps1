# OpenSTARLab environment setup for Windows (PowerShell)
# Usage (in the project root):  powershell -ExecutionPolicy Bypass -File scripts\setup.ps1
# Options:  -Gpu   install the CUDA 12.6 build of PyTorch instead of the CPU build

param([switch]$Gpu)
$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)

if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Host "[1/4] uv not found. Installing uv (https://docs.astral.sh/uv/) ..."
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    $env:Path = "$env:USERPROFILE\.local\bin;$env:Path"
} else {
    Write-Host "[1/4] uv found: $(uv --version)"
}

# OpenSTARLab pins scipy==1.10.1, which only supports Python 3.8-3.11. RLearn needs >=3.10.
Write-Host "[2/4] Creating .venv with Python 3.10 ..."
uv venv -p 3.10 .venv

Write-Host "[3/4] Installing PyTorch ..."
if ($Gpu) {
    uv pip install --python .venv torch --index-url https://download.pytorch.org/whl/cu126
} else {
    uv pip install --python .venv torch
}

Write-Host "[4/4] Installing OpenSTARLab packages in editable mode (packages\*) ..."
uv pip install --python .venv `
    -e packages\PreProcessing `
    -e packages\Event `
    -e packages\spaceEval `
    -e packages\RLearn `
    -e packages\PhaseLearn

Write-Host ""
.venv\Scripts\python.exe examples\00_check_install.py
Write-Host ""
Write-Host "Done. Activate the environment with:  .venv\Scripts\Activate.ps1"
