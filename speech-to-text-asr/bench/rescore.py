"""Recompute scores of already-saved results from stored ref/hyp text (no model runs).

Usage: python bench/rescore.py [--pilot]
"""
import json, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "bench"))
from textnorm import per_clip, corpus_scores

def rescore_file(f: Path):
    d = json.loads(f.read_text(encoding="utf-8"))
    changed = False
    for lang, block in d.get("langs", {}).items():
        clips = block.get("clips", [])
        if not clips:
            continue
        hyps = [c.get("hyp", "") for c in clips]
        refs = [c["ref"] for c in clips]
        for c in clips:
            sc = per_clip(c["ref"], c.get("hyp", ""), lang)
            c["wer_eval"] = round(sc["wer_eval"], 4)
            c["wer_light"] = round(sc["wer_light"], 4)
            c["wer_raw"] = round(sc["wer_raw"], 4)
            c["empty"] = sc["empty"]
        corpus = corpus_scores(refs, hyps, lang)
        m = block["metrics"]
        for k, v in corpus.items():
            m[k] = round(v, 5) if isinstance(v, float) else v
        m["wer_sentence_mean"] = round(float(np.mean([c["wer_eval"] for c in clips])), 5)
        m["empty_rate"] = round(float(np.mean([c["empty"] for c in clips])), 4)
        changed = True
    if changed:
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")

def main():
    pilot = "--pilot" in sys.argv
    files = sorted((ROOT / "results").glob("*.json"))
    for f in files:
        if f.name == "summary.json":
            continue
        if f.name.startswith("pilot_") != pilot:
            continue
        try:
            rescore_file(f)
            d = json.loads(f.read_text(encoding="utf-8"))
            for lang, b in d.get("langs", {}).items():
                mm = b["metrics"]
                print(f"{f.name:<40} {lang} wer={mm['wer_eval']*100:6.2f}% light={mm['wer_light']*100:6.2f}% raw={mm['wer_raw']*100:6.2f}%")
        except Exception as e:
            print("ERR", f.name, e)

if __name__ == "__main__":
    main()
