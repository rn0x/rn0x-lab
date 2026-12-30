import sys, os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent

def find_chrome():
    base = Path(os.environ.get("LOCALAPPDATA", "")) / "ms-playwright"
    cands = sorted(base.glob("chromium-*/chrome-win64/chrome.exe"))
    return str(cands[-1]) if cands else None

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=find_chrome(), headless=True)
    pg = b.new_page(viewport={"width": 1360, "height": 900})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.goto((ROOT / "index.html").as_uri(), wait_until="networkidle")
    pg.wait_for_timeout(500)
    # 1. leaderboard: switch to EN
    pg.click("#lb-lang button[data-lang='en']")
    rows_en = pg.locator("#lb-body tr").count()
    print("EN rows:", rows_en, "| first:", pg.locator("#lb-body tr").first.inner_text()[:60].replace("\n"," "))
    # sort by speed
    pg.click("#lb-head th[data-k='rtfx']")
    first_speed = pg.locator("#lb-body tr").first.inner_text().split("\n")[0]
    print("sorted by speed first:", first_speed[:50])
    # size filter ultra
    pg.click("#lb-size button[data-size='ultra']")
    print("ultra rows:", pg.locator("#lb-body tr").count())
    pg.click("#lb-size button[data-size='all']")
    pg.click("#lb-lang button[data-lang='ar']")
    # search
    pg.fill("#lb-search", "tiny")
    print("search tiny rows:", pg.locator("#lb-body tr").count())
    pg.fill("#lb-search", "")
    # 2. charts lang toggle
    pg.click("#ch-lang button[data-lang='en']")
    print("chart svg count:", pg.locator("#chart-bars svg rect").count())
    pg.click("#ch-lang button[data-lang='ar']")
    # 3. examples: choose each model and both langs
    opts = pg.eval_on_selector_all("#ex-model option", "els => els.map(e => e.value)")
    print("example models:", len(opts))
    bad = []
    for mid in opts[:6]:
        pg.select_option("#ex-model", mid)
        for lang in ("ar","en"):
            btn = pg.locator(f"#ex-lang button[data-lang='{lang}']")
            btn.click()
            txt = pg.locator("#ex-view").inner_text()
            if len(txt) < 30: bad.append((mid, lang))
    print("short example views:", bad)
    # 4. models filter
    pg.click("#models-filter button[data-f='ultra']")
    print("ultra model cards:", pg.locator("#models-grid .mcard").count())
    pg.click("#models-filter button[data-f='all']")
    # 5. jump link
    print("errors:", errs[:8])
    b.close()
