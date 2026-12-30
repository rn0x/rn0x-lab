"""Evaluate generated audio: ASR intelligibility (WER/CER) + acoustic metrics.

ASR judge: Qwen3-ASR-0.6B (GGUF Q8_0, audio.cpp, CPU, greedy) — strong on both
Arabic and English, fast enough for a 45-clip CPU-only study.  The Whisper
large-v3-turbo transcriptions in results/raw/asr_whisper/ (if present) are
stored for reference but not used for the headline scores.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from bench_common import audio_metrics, load_prompts, prompts_for, score_transcript  # noqa: E402

RAW = ROOT / "results" / "raw"
CLI = str(ROOT / "tools" / "audio.cpp" / "audiocpp_cli.exe")
ASR_MODEL = str(ROOT / "models" / "Qwen3-ASR-0.6B-GGUF" / "qwen3-asr-0.6b-q8_0.gguf")
ASR_DIR = RAW / "asr" / "qwen3_asr"


def project_rel(path: str | Path) -> str:
    """Store paths relative to the project root so results stay portable across machines."""
    try:
        return Path(path).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def run_qwen_asr(audio_path: str, lang: str | None, out_txt: Path, timeout: int = 180) -> tuple[str, float, str | None]:
    out_txt.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    cmd = [
        CLI, "--task", "asr", "--family", "qwen3_asr", "--model", ASR_MODEL,
        "--backend", "cpu", "--threads", "8", "--audio", audio_path,
        "--text", "", "--text-out", str(out_txt),
    ]
    if lang in ("ar", "en"):
        cmd += ["--language", "Arabic" if lang == "ar" else "English"]
    try:
        proc = subprocess.run(
            cmd, cwd=str(ROOT / "tools" / "audio.cpp"),
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, encoding="utf-8", errors="replace", timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return "", time.perf_counter() - t0, "ASR timeout"
    wall = time.perf_counter() - t0
    if proc.returncode != 0 or not out_txt.exists():
        return "", wall, f"ASR exit {proc.returncode}: {(proc.stderr or proc.stdout)[-300:]}"
    text = out_txt.read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"\s+", " ", text).strip()
    return text, wall, None


def aggregate(tasks: list[dict[str, Any]]) -> dict[str, Any]:
    ok = [t for t in tasks if t.get("asr")]
    ar = [t for t in tasks if t["lang"] == "ar" and t.get("asr")]
    en = [t for t in tasks if t["lang"] == "en" and t.get("asr")]

    def mean(vals):
        vals = [v for v in vals if v is not None and not (isinstance(v, float) and math.isnan(v))]
        return float(np.mean(vals)) if vals else None

    def med(vals):
        vals = [v for v in vals if v is not None]
        return float(np.median(vals)) if vals else None

    # success: recognized speech and WER <= 30% (normally a usable render)
    success = sum(1 for t in ok if t["wer"] <= 0.30)
    result = {
        "n_tasks": len(tasks),
        "n_scored": len(ok),
        "wer_mean": mean([t["wer"] for t in ok]),
        "cer_mean": mean([t["cer"] for t in ok]),
        "wer_arabic": mean([t["wer"] for t in ar]),
        "wer_english": mean([t["wer"] for t in en]),
        "cer_arabic": mean([t["cer"] for t in ar]),
        "cer_english": mean([t["cer"] for t in en]),
        "wer_median": med([t["wer"] for t in ok]),
        "rtf_mean": mean([t["rtf"] for t in ok]),
        "rtf_median": med([t["rtf"] for t in ok]),
        "x_realtime_mean": mean([1.0 / t["rtf"] for t in ok if t.get("rtf")]),
        "latency_mean_s": mean([t["wall_s"] for t in ok]),
        "latency_median_s": med([t["wall_s"] for t in ok]),
        "audio_duration_mean_s": mean([t["audio_duration_s"] for t in ok]),
        "success": success,
        "success_rate": success / len(ok) if ok else 0.0,
        "wer_by_kind": {},
    }
    for group in ("arabic", "english"):
        for kind in ("standard", "tashkeel", "numbers", "code-switch", "long", "expressive"):
            vals = [t["wer"] for t in ok if t["lang"] == ("ar" if group == "arabic" else "en") and t["kind"] == kind]
            if vals:
                result["wer_by_kind"][f"{group}:{kind}"] = mean(vals)
    return result


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force-asr", action="store_true")
    ap.add_argument("--skip-audio-metrics", action="store_true")
    args = ap.parse_args()
    prompts = {t["id"]: t for t in load_prompts()}
    index = json.loads((RAW / "index.json").read_text(encoding="utf-8"))
    eval_models: dict[str, Any] = {}
    total = 0
    for model_id, run in index.items():
        if run.get("error"):
            eval_models[model_id] = {"model_id": model_id, "error": run["error"], "tasks": {}}
            continue
        tasks_out = []
        for task_id, r in run["tasks"].items():
            task = prompts[task_id]
            wav_path = Path(r["wav"])
            if not wav_path.is_absolute():
                wav_path = ROOT / wav_path
            wav = str(wav_path)
            asr_lang = task.get("asr_lang")
            cache_dir = ASR_DIR / model_id
            txt_path = cache_dir / f"{task_id}.txt"
            if args.force_asr or not txt_path.exists():
                hyp, asr_wall, asr_err = run_qwen_asr(wav, asr_lang, txt_path)
            else:
                hyp = re.sub(r"\s+", " ", txt_path.read_text(encoding="utf-8", errors="replace")).strip()
                asr_wall, asr_err = None, None
            score = score_transcript(task["ref_variants"], hyp, task["lang"])
            am = {} if args.skip_audio_metrics else audio_metrics(wav)
            wall_s = float(r["wall_ms"]) / 1000.0
            duration = float(r.get("audio_duration_s") or am.get("duration_s") or 0.0)
            entry = {
                "id": task_id,
                "lang": task["lang"],
                "group": task["group"],
                "kind": task["kind"],
                "title_ar": task["title_ar"],
                "title_en": task["title_en"],
                "text": task["text"],
                "asr_lang": asr_lang,
                "hypothesis": hyp,
                "asr": bool(hyp),
                "asr_error": asr_err,
                "asr_wall_s": round(asr_wall, 2) if asr_wall is not None else None,
                "audio": project_rel(wav),
                "wall_s": round(wall_s, 3),
                "audio_duration_s": round(duration, 3),
                "sample_rate": r.get("sample_rate"),
                "rtf": round(wall_s / duration, 4) if duration else None,
                "x_realtime": round(duration / wall_s, 2) if wall_s else None,
                **score,
                **am,
            }
            # auto flags
            flags = []
            if not hyp:
                flags.append("no_speech")
            elif score["wer"] > 0.5:
                flags.append("high_wer")
            elif score["wer"] > 0.25:
                flags.append("medium_wer")
            if entry["rtf"] and entry["rtf"] > 1.0:
                flags.append("slower_than_realtime")
            if am.get("clipping_pct", 0) and am["clipping_pct"] > 1.0:
                flags.append("clipping")
            if duration and abs(duration - (float(task.get("expected_s", 0)) or duration)) > 999:
                pass
            entry["flags"] = flags
            tasks_out.append(entry)
            print(f"{model_id:16s} {task_id:15s} WER={score['wer']*100:5.1f}% CER={score['cer']*100:5.1f}% RTF={entry['rtf']} | {hyp[:90]}", flush=True)
            total += 1
        eval_models[model_id] = {
            "model_id": model_id,
            "meta": run.get("meta", {}),
            "run": {
                "load_ms": run.get("load_ms"),
                "total_wall_s": run.get("total_wall_s"),
                "peak_rss_mb": run.get("peak_rss_mb"),
                "voice": run.get("voice"),
                "warmups": run.get("warmups", []),
                "warmup_ms": run.get("warmup_ms"),
            },
            "aggregate": aggregate(tasks_out),
            "tasks": tasks_out,
        }

    # Lab samples: acoustic metrics only
    lab_path = RAW / "lab" / "lab.json"
    lab_out = []
    if lab_path.exists():
        lab = json.loads(lab_path.read_text(encoding="utf-8"))
        for lid, info in lab.items():
            am = {} if args.skip_audio_metrics else audio_metrics(info["wav"])
            lab_out.append({"id": lid, **info, **am})
            print(f"LAB {lid}: F0={am.get('f0_median_hz')}Hz dur={am.get('duration_s')}s", flush=True)

    prompts_payload = []
    for t in load_prompts():
        prompts_payload.append({k: v for k, v in t.items() if k != "ref_variants"} | {"ref_variants": t["ref_variants"]})
    out = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "models": eval_models,
        "lab": lab_out,
        "prompts": prompts_payload,
        "asr_judge": "Qwen3-ASR-0.6B (GGUF Q8_0, audio.cpp, CPU, greedy)",
        "scored_clips": total,
    }
    (ROOT / "results" / "evaluation.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"wrote results/evaluation.json ({total} clips)")


if __name__ == "__main__":
    main()
