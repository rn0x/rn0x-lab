import sys, asyncio
from pathlib import Path
from playwright.sync_api import sync_playwright
import glob, os

ROOT = Path(__file__).resolve().parent.parent
out = ROOT / "results" / (sys.argv[1] if len(sys.argv) > 1 else "shot.png")
width = int(sys.argv[2]) if len(sys.argv) > 2 else 1360
height = int(sys.argv[3]) if len(sys.argv) > 3 else 900
full = (sys.argv[4] != "viewport") if len(sys.argv) > 4 else True

def find_chrome():
    base = Path(os.environ.get("LOCALAPPDATA", "")) / "ms-playwright"
    cands = sorted(base.glob("chromium-*/chrome-win64/chrome.exe"))
    return str(cands[-1]) if cands else None

with sync_playwright() as p:
    exe = find_chrome()
    b = p.chromium.launch(executable_path=exe, headless=True) if exe else p.chromium.launch()
    pg = b.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
    errs = []
    pg.on("console", lambda m: errs.append(f"[{m.type}] {m.text}") if m.type in ("error", "warning") else None)
    pg.on("pageerror", lambda e: errs.append(f"[pageerror] {e}"))
    pg.goto((ROOT / "index.html").as_uri(), wait_until="networkidle")
    pg.wait_for_timeout(900)
    # force reveal all for screenshot
    pg.evaluate("document.querySelectorAll('.reveal').forEach(x=>x.classList.add('in'))")
    pg.wait_for_timeout(300)
    sel = sys.argv[5] if len(sys.argv) > 5 else None
    if sel:
        pg.locator(sel).first.screenshot(path=str(out))
    else:
        pg.screenshot(path=str(out), full_page=full)
    print("saved", out, "console:", errs[:10])
    b.close()
