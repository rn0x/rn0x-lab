"""Fasih-TTS-V1 (XTTS-v2 fine-tune, Arabic MSA male voice) — CPU benchmark worker."""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from bench_common import load_prompts, prompts_for  # noqa: E402

MODEL_DIR = ROOT / "models" / "fasih-tts-v1"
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

    import soundfile as sf
    import torch
    from TTS.tts.configs.xtts_config import XttsConfig
    from TTS.tts.models.xtts import Xtts

    torch.set_num_threads(8)
    t0 = time.perf_counter()
    config = XttsConfig()
    config.load_json(str(MODEL_DIR / "config.json"))
    model = Xtts.init_from_config(config)
    model.load_checkpoint(
        config,
        checkpoint_path=str(MODEL_DIR / "model.pth"),
        vocab_path=str(MODEL_DIR / "vocab.json"),
        use_deepspeed=False,
    )
    model.to("cpu").eval()
    lat = torch.load(str(MODEL_DIR / "speaker_latents.pt"), map_location="cpu")
    load_s = time.perf_counter() - t0

    def synthesize(text: str):
        kwargs = dict(
            temperature=0.65,
            repetition_penalty=2.0,
            enable_text_splitting=False,
        )
        if len(text) > 230:
            kwargs["enable_text_splitting"] = True
        out = model.inference(
            text, "ar", lat["gpt_cond_latent"], lat["speaker_embedding"], **kwargs
        )
        return out["wav"]

    t0 = time.perf_counter()
    synthesize(WARMUP)
    warmup_s = time.perf_counter() - t0

    results = {}
    for task in tasks:
        t0 = time.perf_counter()
        wav = synthesize(task["text"])
        wall = time.perf_counter() - t0
        path = out_dir / f"{task['id']}.wav"
        sf.write(path, wav, 24000, subtype="PCM_16")
        duration = len(wav) / 24000
        results[task["id"]] = {
            "wav": str(path),
            "wall_ms": round(wall * 1000, 3),
            "audio_duration_s": round(duration, 4),
            "sample_rate": 24000,
            "rtf": round(wall / duration, 4) if duration else None,
            "seed": None,
        }
        print(f"{task['id']}: {wall:.2f}s for {duration:.2f}s audio", flush=True)

    metrics = {
        "model_id": "fasih_tts_v1",
        "load_ms": round(load_s * 1000, 2),
        "warmup_ms": round(warmup_s * 1000, 2),
        "voice": "single built-in MSA male voice (news-anchor style)",
        "tasks": results,
    }
    Path(args.metrics_out).write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
