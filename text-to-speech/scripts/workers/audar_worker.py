"""Audar-TTS-V1-Flash (553M, GGUF Q4_K_M) benchmark worker — CPU only.

Pipeline: reference audio -> NeuCodec codes -> llama.cpp prompt -> speech codes
-> NeuCodec decoder -> 24 kHz WAV.  Runs in the dedicated .venv-audar venv.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from bench_common import load_prompts, prompts_for  # noqa: E402

MODEL_PATH = ROOT / "models" / "audar-flash" / "Audar-TTS-V1-Flash-Q4_K_M.gguf"
# Deep male synthetic reference from Audar's gallery (13.4 s, F0 median ≈110 Hz).
# demo_male_1 (the first draft reference) measured ≈248 Hz, i.e. not a deep voice.
REF_PATH = ROOT / "models" / "audar-flash" / "samples" / "demo_male_3_source.wav"
REF_TEXT = (
    "يا هلا والله شفيك بعد الحفل اللي صار في نون؟ "
    "سمعت إن واحد من الجمهور صار يتنبأ بالمستقبل بعد سماع الناي."
)
CODEC_CKPT = ROOT / "models" / "neucodec" / "pytorch_model.bin"
WARMUP = "مرحباً بكم في هذا الاختبار الصوتي القصير."


def load_codec():
    import torch
    from neucodec import NeuCodec

    torch.set_num_threads(8)
    codec = NeuCodec(24000, 480)
    sd = torch.load(CODEC_CKPT, map_location="cpu", weights_only=True)
    ignore = ["fc_post_s", "SemanticDecoder"]
    sd = {k: v for k, v in sd.items() if not any(i in k for i in ignore)}
    codec.load_state_dict(sd, strict=False)
    codec.eval()
    return codec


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
    tasks = prompts_for(prompts, task_ids or None)

    import numpy as np
    import soundfile as sf
    import torch
    from llama_cpp import Llama
    from scipy.signal import resample_poly

    t0 = time.perf_counter()
    codec = load_codec()
    llm = Llama(
        model_path=str(MODEL_PATH),
        n_ctx=4096,
        n_threads=8,
        n_gpu_layers=0,
        seed=42,
        verbose=False,
    )
    # Reference audio: clean studio clip of Audar's built-in synthetic male voice.
    ref_wav, ref_sr = sf.read(str(REF_PATH), dtype="float32", always_2d=False)
    if ref_wav.ndim > 1:
        ref_wav = ref_wav.mean(axis=1)
    if ref_sr != 16000:
        ref_wav = resample_poly(ref_wav, 16000, ref_sr).astype("float32")
    with torch.inference_mode():
        ref_codes = codec.encode_code(torch.from_numpy(ref_wav)[None, None, :]).squeeze().tolist()
    ref_speech = "".join(f"<|speech_{c}|>" for c in ref_codes)
    load_s = time.perf_counter() - t0

    tce = llm.tokenize(b"<|TARGET_CODES_END|>", add_bos=False, special=True)[0]

    def synthesize(text: str):
        prompt = (
            "user: Convert the text to speech:"
            f"<|REF_TEXT_START|>{REF_TEXT}<|REF_TEXT_END|>"
            f"<|REF_SPEECH_START|>{ref_speech}<|REF_SPEECH_END|>"
            f"<|TARGET_TEXT_START|>{text}<|TARGET_TEXT_END|>"
            "\nassistant:<|TARGET_CODES_START|>"
        )
        toks = llm.tokenize(prompt.encode("utf-8"), add_bos=False, special=True)
        ids = []
        for tid in llm.generate(
            toks, temp=1.0, top_k=40, top_p=0.9, repeat_penalty=1.1
        ):
            if tid == tce or len(ids) >= 2000:
                break
            ids.append(tid)
        decoded = "".join(
            llm.detokenize([t], special=True).decode("utf-8", "ignore") for t in ids
        )
        codes = [int(x) for x in re.findall(r"<\|speech_(\d+)\|>", decoded)]
        if not codes:
            return np.zeros(2400, dtype=np.float32), 0
        with torch.inference_mode():
            wav = (
                codec.decode_code(torch.tensor(codes)[None, None, :])
                .cpu()
                .numpy()
                .reshape(-1)
                .astype("float32")
            )
        return wav, len(codes)

    t0 = time.perf_counter()
    synthesize(WARMUP)
    warmup_s = time.perf_counter() - t0

    results = {}
    for task in tasks:
        t0 = time.perf_counter()
        wav, n_codes = synthesize(task["text"])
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
            "codes": n_codes,
            "seed": 42,
        }
        print(f"{task['id']}: {wall:.2f}s for {duration:.2f}s audio ({n_codes} codes)", flush=True)

    metrics = {
        "model_id": "audar_flash",
        "load_ms": round(load_s * 1000, 2),
        "warmup_ms": round(warmup_s * 1000, 2),
        "voice": "demo_male_1 (built-in synthetic voice, zero-shot clone)",
        "reference_audio": str(REF_PATH),
        "reference_text": REF_TEXT,
        "quantization": "GGUF Q4_K_M",
        "tasks": results,
    }
    Path(args.metrics_out).write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
