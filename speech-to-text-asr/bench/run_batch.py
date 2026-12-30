"""Run several benchmark models sequentially, each in its own subprocess."""
import subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGS = ROOT / "bench" / "logs"
LOGS.mkdir(exist_ok=True)

def main():
    ids = sys.argv[1:]
    if not ids:
        print("usage: run_batch.py id [id ...]")
        return
    for mid in ids:
        log = LOGS / f"{mid}.log"
        print(f"=== {mid} ({time.strftime('%H:%M:%S')})", flush=True)
        t0 = time.time()
        with open(log, "w", encoding="utf-8") as f:
            p = subprocess.run([sys.executable, str(ROOT / "bench" / "run_one.py"), mid],
                               stdout=f, stderr=subprocess.STDOUT, cwd=str(ROOT),
                               env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
        dt = time.time() - t0
        tail = ""
        try:
            lines = [l for l in log.read_text(encoding="utf-8", errors="replace").splitlines() if l.startswith(f"[{mid}/") or "Error" in l or "error" in l]
            tail = lines[-1] if lines else ""
        except Exception:
            pass
        print(f"    rc={p.returncode} {dt:.0f}s  {tail[:160]}", flush=True)

if __name__ == "__main__":
    main()
