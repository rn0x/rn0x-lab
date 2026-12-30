"""Kokoro-82M (English) benchmark worker — ONNX Runtime on CPU."""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from bench_common import load_prompts, prompts_for  # noqa: E402

MODEL_DIR = ROOT / "models" / "kokoro-onnx"
ONNX_PATH = MODEL_DIR / "kokoro-v1.0.int8.onnx"
VOICES_PATH = MODEL_DIR / "voices-v1.0.bin"
VOICE = "am_onyx"
WARMUP = "This is a short warm-up sentence for the speech engine."


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--metrics-out", required=True)
    ap.add_argument("--tasks", default="")
    args = ap.parse_args()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    prompts = load_prompts()
    task_ids = [x for x in args.tasks.split(",") if x] or None
    tasks = prompts_for(prompts, task_ids)

    import soundfile as sf
    from kokoro_onnx import Kokoro

    t0 = time.perf_counter()
    kokoro = Kokoro(str(ONNX_PATH), str(VOICES_PATH))
    load_s = time.perf_counter() - t0

    t0 = time.perf_counter()
    wav, sr = kokoro.create(WARMUP, voice=VOICE, speed=1.0, lang="en-us")
    warmup_s = time.perf_counter() - t0

    results = {}
    for task in tasks:
        t0 = time.perf_counter()
        wav, sr = kokoro.create(task["text"], voice=VOICE, speed=1.0, lang="en-us")
        wall = time.perf_counter() - t0
        wav = wav.astype("float32")
        path = out_dir / f"{task['id']}.wav"
        sf.write(path, wav, sr, subtype="PCM_16")
        duration = len(wav) / sr
        results[task["id"]] = {
            "wav": str(path),
            "wall_ms": round(wall * 1000, 3),
            "audio_duration_s": round(duration, 4),
            "sample_rate": int(sr),
            "rtf": round(wall / duration, 4) if duration else None,
            "seed": None,
        }
        print(f"{task['id']}: {wall:.3f}s for {duration:.2f}s audio", flush=True)

    metrics = {
        "model_id": "kokoro_82m",
        "load_ms": round(load_s * 1000, 2),
        "warmup_ms": round(warmup_s * 1000, 2),
        "voice": VOICE,
        "tasks": results,
    }
    Path(args.metrics_out).write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
