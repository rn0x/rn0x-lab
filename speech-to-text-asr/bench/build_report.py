"""Build index.html from results/summary.json + report/template.html."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def main():
    summary = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
    tpl = (ROOT / "report" / "template.html").read_text(encoding="utf-8")
    payload = "window.BENCH = " + json.dumps(summary, ensure_ascii=False) + ";"
    html = tpl.replace("/*__BENCH__*/", payload)
    out = ROOT / "index.html"
    out.write_text(html, encoding="utf-8")
    print("wrote", out, f"{out.stat().st_size/1024:.0f} KB", "models:", len(summary["models"]))

if __name__ == "__main__":
    main()
