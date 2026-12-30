"""tiny-voca-arabic (4.5M) benchmark worker — ONNX Runtime on CPU."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPACE = ROOT / "tools" / "tiny-voca-arabic-space"
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(SPACE))

os.environ.setdefault("CATT_THREADS", "8")

from bench_common import load_prompts, prompts_for  # noqa: E402

SENTENCE_END = re.compile(r"(?<=[.!?؟۔])\s+(?=\S)")
CLAUSE_END = re.compile(r"(?<=[،,;؛:])\s+")
WARMUP = "مرحباً بكم في هذا الاختبار الصوتي القصير."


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

    import numpy as np
    import onnxruntime as ort
    import soundfile as sf
    from tiny_voca_ar import arabic_frontend
    from tiny_voca_ar.numbers import expand_numbers
    from tiny_voca_ar.text import NothingToPronounce, phonemize

    meta = json.loads((SPACE / "model.json").read_text(encoding="utf-8"))
    rate, max_tokens = meta["sample_rate"], meta["max_tokens"] - 12

    t0 = time.perf_counter()
    opts = ort.SessionOptions()
    opts.intra_op_num_threads = 8
    opts.inter_op_num_threads = 1
    session = ort.InferenceSession(
        str(SPACE / "model.onnx"), opts, providers=["CPUExecutionProvider"]
    )
    arabic_frontend.diacritize([WARMUP])  # load and warm the CATT diacritizer
    load_s = time.perf_counter() - t0

    def run_piece(phones, speed=1.0, pitch_shift=0.0, pitch_range=1.0):
        one = lambda v: np.array([v], dtype=np.float32)  # noqa: E731
        audio, _ = session.run(
            None,
            {
                "tokens": np.array([phones.ids], dtype=np.int64),
                "stress": np.array([phones.stress], dtype=np.int64),
                "voice": np.array([0], dtype=np.int64),
                "speed": one(speed),
                "pitch_shift": one(pitch_shift),
                "pitch_range": one(pitch_range),
            },
        )
        return audio[0]

    def pieces(text: str):
        parts = [p for p in CLAUSE_END.split(text) if p.strip()]
        if len(parts) > 1:
            return parts
        words = text.split()
        if len(words) < 2:
            return []
        half = len(words) // 2
        return [" ".join(words[:half]), " ".join(words[half:])]

    def speak(text: str, speed=1.0, pitch_shift=0.0, pitch_range=1.0):
        text = text.strip()
        if text[-1] not in ".!?؟۔":
            text += "."
        waves, dias = [], []
        gap = np.zeros(int(0.12 * rate), dtype=np.float32)

        def read(piece: str):
            try:
                phones = phonemize(piece)
            except NothingToPronounce:
                return
            if len(phones) <= max_tokens:
                waves.extend([run_piece(phones, speed, pitch_shift * 0.058, pitch_range), gap])
                dias.append(" ".join(phones.diacritized))
                return
            for part in pieces(piece):
                read(part)

        for sentence in SENTENCE_END.split(expand_numbers(text)):
            read(sentence)
        if not waves:
            return np.zeros(int(0.3 * rate), dtype=np.float32), ""
        return np.concatenate(waves[:-1]).astype(np.float32), " ".join(dias)

    t0 = time.perf_counter()
    speak(WARMUP)
    warmup_s = time.perf_counter() - t0

    results = {}
    for task in tasks:
        t0 = time.perf_counter()
        wav, diacritized = speak(task["text"])
        wall = time.perf_counter() - t0
        path = out_dir / f"{task['id']}.wav"
        sf.write(path, wav, rate, subtype="PCM_16")
        duration = len(wav) / rate
        results[task["id"]] = {
            "wav": str(path),
            "wall_ms": round(wall * 1000, 3),
            "audio_duration_s": round(duration, 4),
            "sample_rate": int(rate),
            "rtf": round(wall / duration, 4) if duration else None,
            "seed": None,
            "diacritized": diacritized,
        }
        print(f"{task['id']}: {wall:.3f}s for {duration:.2f}s audio", flush=True)

    metrics = {
        "model_id": "tiny_voca_ar",
        "load_ms": round(load_s * 1000, 2),
        "warmup_ms": round(warmup_s * 1000, 2),
        "voice": "a000 (single synthetic MSA voice)",
        "tasks": results,
    }
    Path(args.metrics_out).write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
