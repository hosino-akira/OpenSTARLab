#!/usr/bin/env bash
# OpenSTARLab environment setup for macOS / Linux
# Usage: bash scripts/setup.sh
set -euo pipefail
cd "$(dirname "$0")/.."
command -v uv >/dev/null || { curl -LsSf https://astral.sh/uv/install.sh | sh; export PATH="$HOME/.local/bin:$PATH"; }
uv venv -p 3.10 .venv
uv pip install --python .venv torch
uv pip install --python .venv \
  -e packages/PreProcessing -e packages/Event -e packages/spaceEval \
  -e packages/RLearn -e packages/PhaseLearn
.venv/bin/python examples/00_check_install.py
echo "Done. Activate with: source .venv/bin/activate"
