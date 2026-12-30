"""Build a deterministic FLEURS test manifest (evenly spaced clips)."""
import csv, json
from pathlib import Path
import soundfile as sf

ROOT = Path(__file__).resolve().parent.parent
N = 30

CFG = {
    "ar": {"tsv": ROOT / "audio/fleurs_ar_test.tsv", "dir": ROOT / "audio/fleurs_ar/test"},
    "en": {"tsv": ROOT / "audio/fleurs_en_test.tsv", "dir": ROOT / "audio/fleurs_en/test"},
}

def main():
    manifest = {}
    for lang, c in CFG.items():
        rows = list(csv.reader(open(c["tsv"], encoding="utf-8"), delimiter="\t"))
        n = len(rows)
        idx = [round(i * (n - 1) / (N - 1)) for i in range(N)]
        clips = []
        for i in idx:
            r = rows[i]
            wav = c["dir"] / r[1]
            info = sf.info(str(wav))
            clips.append({
                "id": r[1].replace(".wav", ""),
                "path": str(wav.relative_to(ROOT)).replace("\\", "/"),
                "raw": r[2].strip(),
                "norm": r[3].strip(),
                "dur": round(info.frames / info.samplerate, 3),
                "sr": info.samplerate,
                "channels": info.channels,
                "gender": r[6] if len(r) > 6 else "",
            })
        manifest[lang] = clips
        total = sum(x["dur"] for x in clips)
        print(lang, len(clips), f"total={total:.1f}s mean={total/len(clips):.2f}s sr={clips[0]['sr']} ch={clips[0]['channels']}")
    out = ROOT / "bench/manifest.json"
    out.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", out)

if __name__ == "__main__":
    main()
