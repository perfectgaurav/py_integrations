import sys
from pathlib import Path

# Ensure self_healing package is importable during tests
project_root = Path(__file__).resolve().parent.parent
self_healing_pkg = project_root / "Self Healing Python Project"
if self_healing_pkg.exists():
    sys.path.insert(0, str(self_healing_pkg))


