"""Build the static report: copy audio, compute waveform peaks, emit benchmark.js."""
from __future__ import annotations

import json
import math
import shutil
from pathlib import Path
from typing import Any

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parents[1]
EVAL_PATH = ROOT / "results" / "evaluation.json"
CONTENT_PATH = ROOT / "scripts" / "site_content.json"
OUT_DATA = ROOT / "assets" / "data" / "benchmark.js"
AUDIO_OUT = ROOT / "audio"


def project_path(value: str | Path) -> Path:
    """Resolve a stored path that may be absolute (old runs) or project-relative."""
    p = Path(value)
    return p if p.is_absolute() else ROOT / p

ORDER = [
    "phonon_ar_40m",
    "supertonic_3",
    "tiny_voca_ar",
    "audar_flash",
    "phonon_en_31m",
    "phonon_en_40m",
    "kokoro_82m",
    "fasih_tts_v1",
]


def peaks_for(path: str | Path, buckets: int = 84) -> list[float]:
    y, sr = sf.read(str(path), dtype="float32", always_2d=False)
    if y.ndim > 1:
        y = y.mean(axis=1)
    if len(y) == 0:
        return [0.0] * buckets
    # focus on the active speech portion, keeping a little head/tail air
    nz = np.flatnonzero(np.abs(y) > max(0.002, float(np.max(np.abs(y))) * 0.04))
    if len(nz):
        y = y[max(0, nz[0] - 200): min(len(y), nz[-1] + 200)]
    edges = np.linspace(0, len(y), buckets + 1).astype(int)
    vals = []
    for i in range(buckets):
        a, b = edges[i], max(edges[i] + 1, edges[i + 1])
        seg = y[a:b]
        vals.append(float(np.sqrt(np.mean(seg * seg))) * 0.75 + float(np.max(np.abs(seg))) * 0.25)
    mx = max(vals) or 1.0
    vals = [min(1.0, max(0.04, v / mx)) for v in vals]
    return [round(v, 3) for v in vals]


def safe_mb(path: str | Path) -> float | None:
    p = Path(path)
    if p.exists():
        return round(p.stat().st_size / 1_000_000, 1)
    return None


def main() -> None:
    ev = json.loads(EVAL_PATH.read_text(encoding="utf-8"))
    content = json.loads(CONTENT_PATH.read_text(encoding="utf-8"))
    (AUDIO_OUT / "lab").mkdir(parents=True, exist_ok=True)
    OUT_DATA.parent.mkdir(parents=True, exist_ok=True)

    # ---------- weights sizes ----------
    weights = {
        "phonon_ar_40m": f"{safe_mb(ROOT / 'models' / 'Gradium-Phonon-GGUF' / '40m-ar' / 'phonon-40m-ar-q8_0.gguf')} MB",
        "phonon_en_31m": f"{safe_mb(ROOT / 'models' / 'phonon-31m-en' / 'phonon-31m-en-q8_0.gguf')} MB",
        "phonon_en_40m": f"{safe_mb(ROOT / 'models' / 'Gradium-Phonon-GGUF' / '40m-en' / 'phonon-40m-en-q8_0.gguf')} MB",
        "supertonic_3": f"{safe_mb(ROOT / 'models' / 'Supertonic-3-GGUF' / 'supertonic-3-q8_0.gguf')} MB",
        "kokoro_82m": f"{safe_mb(ROOT / 'models' / 'Kokoro-82M-GGUF' / 'kokoro-82m-q8_0.gguf')} MB",
        "tiny_voca_ar": "21 MB + 86 MB (CATT)",
        "audar_flash": "0.46 GB + 3.4 GB (codec/W2V)",
        "fasih_tts_v1": "1.87 GB",
    }

    # ---------- copy audio + waveform peaks ----------
    models_payload: list[dict[str, Any]] = []
    lab_payload: list[dict[str, Any]] = []
    lab_by_id: dict[str, dict[str, Any]] = {}
    for lid_entry in ev.get("lab", []):
        lid = lid_entry["id"]
        src = project_path(lid_entry.pop("wav"))
        dest_dir = AUDIO_OUT / "lab"
        dest = dest_dir / f"{lid}.wav"
        if src.exists():
            shutil.copy2(src, dest)
        entry = {**lid_entry, "audio_url": f"audio/lab/{lid}.wav", "peaks": peaks_for(src) if src.exists() else [0.04] * 84}
        lab_payload.append(entry)
        lab_by_id[lid] = entry

    for model_id in ORDER:
        m = ev["models"].get(model_id)
        if not m:
            continue
        dest_dir = AUDIO_OUT / model_id
        dest_dir.mkdir(parents=True, exist_ok=True)
        tasks_out: dict[str, Any] = {}
        for t in m.get("tasks", []):
            src = project_path(t.pop("audio"))
            dest = dest_dir / f"{t['id']}.wav"
            if src.exists():
                shutil.copy2(src, dest)
            # compute per-language stats later
            tasks_out[t["id"]] = {
                **t,
                "audio_url": f"audio/{model_id}/{t['id']}.wav",
                "peaks": peaks_for(src) if src.exists() else [0.04] * 84,
            }
        # language-specific aggregates
        lang_stats = {}
        for lang in ("ar", "en"):
            subset = [t for t in tasks_out.values() if t["lang"] == lang and t.get("asr")]
            if subset:
                lang_stats[lang] = {
                    "n": len(subset),
                    "wer": round(float(np.mean([t["wer"] for t in subset])), 4),
                    "cer": round(float(np.mean([t["cer"] for t in subset])), 4),
                    "xrt": round(float(np.mean([t["x_realtime"] for t in subset if t.get("x_realtime")])), 2),
                    "rtf": round(float(np.mean([t["rtf"] for t in subset])), 3),
                    "latency_s": round(float(np.mean([t["wall_s"] for t in subset])), 2),
                }
        aggregate = {**m["aggregate"]}
        for k, v in list(aggregate.items()):
            if isinstance(v, float):
                aggregate[k] = round(v, 4)
        models_payload.append(
            {
                "id": model_id,
                **m["meta"],
                "weights": weights.get(model_id, ""),
                "run": {**m["run"], "weights": weights.get(model_id, "")},
                "aggregate": aggregate,
                "lang_stats": lang_stats,
                "tasks": tasks_out,
            }
        )

    # ---------- curated deep-voice strip ----------
    models_by_id = {m["id"]: m for m in models_payload}
    clips = {f"{m['id']}:{tid}": t for m in models_payload for tid, t in m["tasks"].items()}
    clips.update({f"lab:{k}": v for k, v in lab_by_id.items()})
    voices = []
    for item in content.get("voices", []):
        key = item["clip"]
        clip = clips.get(key)
        if not clip:
            continue
        voices.append(
            {
                **item,
                "audio_url": clip["audio_url"],
                "peaks": clip["peaks"],
                "f0": clip.get("f0_median_hz"),
                "f0_p10": clip.get("f0_p10_hz"),
                "f0_p90": clip.get("f0_p90_hz"),
                "duration_s": clip.get("duration_s") or clip.get("audio_duration_s"),
                "wer": clip.get("wer"),
            }
        )

    # strip ref_variants from the browser payload to keep it lean but keep text + titles
    prompts_payload = []
    for p in ev.get("prompts", []):
        prompts_payload.append(
            {
                "id": p["id"],
                "lang": p["lang"],
                "group": p["group"],
                "kind": p["kind"],
                "title_ar": p["title_ar"],
                "title_en": p["title_en"],
                "focus_ar": p["focus_ar"],
                "text": p["text"],
                "accepted_variants": len(p.get("ref_variants", [])),
            }
        )

    payload = {
        "generated_at": ev.get("generated_at"),
        "scored_clips": ev.get("scored_clips"),
        "asr_judge": ev.get("asr_judge"),
        "weights_order": ORDER,
        "models": models_payload,
        "lab": lab_payload,
        "voices": voices,
        "prompts": prompts_payload,
        "editorial": content,
    }
    OUT_DATA.write_text(
        "window.TTS_BENCHMARK = " + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    print(f"built {OUT_DATA} ({OUT_DATA.stat().st_size/1024:.0f} KB), {len(models_payload)} models, {len(lab_payload)} lab clips, {len(voices)} voices")


if __name__ == "__main__":
    main()
