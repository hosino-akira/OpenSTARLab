"""Check that every OpenSTARLab package in packages/ is installed and importable."""
import importlib
import importlib.metadata as md
import sys

PACKAGES = [
    # (import name, distribution name)
    ("preprocessing", "openstarlab_preprocessing"),
    ("event", "openstarlab_event"),
    ("spaceeval", "openstarlab-spaceEval"),
    ("rlearn", "openstarlab_rlearn"),
    ("phase", "openstarlab-phaselearn"),
]

print(f"Python {sys.version.split()[0]}")
ok = True
for mod, dist in PACKAGES:
    try:
        version = md.version(dist)
        importlib.import_module(mod)
        print(f"  [OK]   {dist:28s} {version}")
    except Exception as e:  # noqa: BLE001
        ok = False
        print(f"  [FAIL] {dist:28s} {type(e).__name__}: {e}")

try:
    import torch
    print(f"  torch {torch.__version__}  (CUDA available: {torch.cuda.is_available()})")
except ImportError:
    print("  torch not installed")

sys.exit(0 if ok else 1)
