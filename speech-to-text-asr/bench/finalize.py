"""Rescore -> combine -> build report + README."""
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
for script in ("rescore.py", "combine.py", "build_report.py", "build_readme.py"):
    print(f"--- {script}", flush=True)
    env = {**__import__("os").environ, "PYTHONIOENCODING": "utf-8"}
    subprocess.run([sys.executable, str(ROOT / "bench" / script)], cwd=str(ROOT), env=env, check=True)
