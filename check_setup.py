"""BPY301 setup check.

Run it from your bpy301 folder:
    uv run python check_setup.py
"""
import sys
from importlib import metadata

PACKAGES = ["numpy", "pandas", "pyarrow", "openpyxl", "matplotlib", "seaborn",
            "requests", "sqlalchemy", "flask", "scikit-learn", "jupyterlab", "ipykernel"]

all_ok = True
print("Python", sys.version.split()[0])
if sys.version_info[:2] != (3, 13) or ".venv" not in sys.prefix:
    print("  This is not the course Python. Run me with: uv run python check_setup.py")
    all_ok = False

for name in PACKAGES:
    try:
        print(f"  OK       {name} {metadata.version(name)}")
    except metadata.PackageNotFoundError:
        print(f"  MISSING  {name}")
        all_ok = False

print()
print("All good! You are ready for BPY301." if all_ok
      else "Something is missing. Show this screen to your trainer.")
