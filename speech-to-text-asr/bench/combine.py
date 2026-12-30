"""Aggregate results/<id>.json into results/summary.json (+ summary.js for the HTML report)."""
import json, time, os, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
MODELS = ROOT / "models"

def dir_size_mb(p: Path, all_files: bool = False) -> float:
    if p.is_file():
        return round(p.stat().st_size / 1e6, 1)
    total = 0
    exts = {".gguf", ".bin", ".onnx", ".safetensors", ".pt", ".npz", ".onnx.data", ".txt", ".json", ".model", ".spm", ".data"}
    for f in p.rglob("*"):
        if f.is_file() and not f.name.startswith(".") and ".cache" not in f.parts:
            if all_files or f.suffix.lower() in exts or f.suffix == "":
                total += f.stat().st_size
    return round(total / 1e6, 1)

def model_size(spec) -> float:
    eng = spec["engine"]
    if eng == "tcpp":
        return dir_size_mb(ROOT / spec["gguf"])
    if eng == "tinyasr":
        try:
            from tinyasr import _models
            a = _models.ASSETS.get(spec["tinyasr_model"], {})
            return round(a.get("size", 0) / 1e6, 1)
        except Exception:
            return 0.0
    if eng == "cactus":
        return 16.9
    if eng == "sirocco":
        return dir_size_mb(ROOT / spec["model_dir"] / "model.safetensors")
    if eng == "nawah":
        d = ROOT / spec["model_dir"]
        return round(sum((d / f).stat().st_size for f in ("encoder.int8.onnx", "decoder.onnx", "joiner.onnx") if (d / f).exists()) / 1e6, 1)
    if eng == "sherpa_omni":
        return dir_size_mb(ROOT / spec["model_dir"] / "model.int8.onnx")
    if eng == "faster_whisper":
        return dir_size_mb(ROOT / spec["model_dir"] / "model.bin")
    if eng == "vosk":
        return dir_size_mb(ROOT / spec["model_dir"], all_files=True)
    return 0.0

def main():
    models = []
    for f in sorted(RES.glob("*.json")):
        if f.name.startswith("pilot_") or f.name == "summary.json":
            continue
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception as e:
            print("skip", f.name, e)
            continue
        spec = d["spec"]
        langs = {}
        for lg in ("ar", "en"):
            if lg in d.get("langs", {}):
                m = d["langs"][lg]["metrics"]
                langs[lg] = {k: m.get(k) for k in (
                    "wer_eval", "wer_light", "wer_raw", "cer_eval", "wer_sentence_mean",
                    "n", "audio_s", "proc_s", "rtf", "rtfx", "p50_ms", "p95_ms", "mean_ms",
                    "median_clip_rtf", "empty_rate")}
                langs[lg]["clips"] = d["langs"][lg]["clips"]
        m = {
            "id": d["id"], "name": spec["name"], "short": spec["short"], "family": spec["family"],
            "params_m": spec.get("params_m"), "params_note": spec.get("params_note", ""),
            "quant": spec.get("quant"), "engine": spec["engine"], "license": spec.get("license", ""),
            "repo": spec.get("repo", ""), "hf_url": spec.get("hf_url", ""), "github": spec.get("github", ""),
            "tags": spec.get("tags", []), "notes": spec.get("notes", ""),
            "size_mb": model_size(spec), "load_s": d.get("load_s"), "threads": d.get("threads", 4),
            "mem_loaded_mb": d.get("mem_loaded_mb"), "mem_peak_mb": d.get("mem_peak_mb"),
            "ar": langs.get("ar"), "en": langs.get("en"),
            "adapter_info": d.get("adapter_info", {}),
        }
        models.append(m)

    # order: by family then id
    summary = {
        "generated": time.strftime("%Y-%m-%d %H:%M"),
        "system": {"cpu": "Intel Core i5-12450H (8C/12T)", "ram_gb": 24, "gpu": "RTX 2050 4GB (not used)",
                   "threads": 4, "os": "Windows 11", "python": "3.14"},
        "testset": {
            "ar": {"name": "FLEURS ar_eg (test)", "n": 30, "audio_s": 328.3},
            "en": {"name": "FLEURS en_us (test)", "n": 30, "audio_s": 276.3},
        },
        "models": models,
    }
    (RES / "summary.json").write_text(json.dumps(summary, ensure_ascii=False), encoding="utf-8")
    (RES / "summary.js").write_text("window.BENCH = " + json.dumps(summary, ensure_ascii=False) + ";", encoding="utf-8")
    print(f"models={len(models)}")
    for m in sorted(models, key=lambda x: (x["ar"]["wer_eval"] if x["ar"] else 9)):
        ar = f"AR WER {m['ar']['wer_eval']*100:5.2f}% RTF {m['ar']['rtf']:.3f}" if m["ar"] else "AR  -"
        en = f"EN WER {m['en']['wer_eval']*100:5.2f}% RTF {m['en']['rtf']:.3f}" if m["en"] else "EN  -"
        print(f"{m['id']:<22} {m['size_mb']:7.1f}MB  {ar:<30} {en:<30}")

if __name__ == "__main__":
    main()
