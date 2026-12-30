"""CPU-only benchmark orchestrator for the Arabic/English TTS comparison.

Runs each model in its own process (clean memory accounting), sequentially, with
8 CPU threads.  No GPU backend is ever selected: audio.cpp is invoked with
`--backend cpu` and PyTorch/ONNX use CPU execution providers.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Any

import psutil

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from bench_common import load_prompts, prompts_for  # noqa: E402

PY = str(ROOT / ".venv" / "Scripts" / "python.exe")
PY_AUDAR = str(ROOT / ".venv-audar" / "Scripts" / "python.exe")
PY_FASIH = str(ROOT / ".venv-fasih" / "Scripts" / "python.exe")
CLI = str(ROOT / "tools" / "audio.cpp" / "audiocpp_cli.exe")
CPP_CWD = str(ROOT / "tools" / "audio.cpp")
RAW = ROOT / "results" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

P = lambda *parts: str(ROOT.joinpath(*parts))  # noqa: E731

ARABIC_IDS = ["ar_msa", "ar_tashkeel", "ar_numbers", "ar_code_switch", "ar_long"]
ENGLISH_IDS = ["en_core", "en_numbers", "en_long", "en_expressive"]
ALL_IDS = ARABIC_IDS + ENGLISH_IDS

MODELS: dict[str, dict[str, Any]] = {
    "phonon_ar_40m": {
        "runner": "audiocpp",
        "family": "gradium_phonon",
        "model": P("models", "Gradium-Phonon-GGUF", "40m-ar"),
        "tasks": ARABIC_IDS,
        "voice_embedding": P("models", "Gradium-Phonon-GGUF", "40m-ar", "embeddings", "bilal.safetensors"),
        "meta": {
            "name": "Phonon 40M Arabic",
            "name_ar": "فونون 40M — العربية",
            "vendor": "Gradium",
            "params": "≈40M",
            "languages": ["ar"],
            "voice": "Bilal",
            "voice_id": "bilal",
            "license": "CC BY-NC 4.0",
            "commercial": False,
            "cloning": "عبر Gradium Studio (خارجي)",
            "runtime": "audio.cpp 0.9.10 · GGUF Q8_0 · CPU",
            "url": "https://huggingface.co/gradium/phonon-40m-ar",
            "source_note": "اختُبر عبر تحويل GGUF الرسمي من audio.cpp (الوزن الأصلي على HF يحتاج قبول بوابة).",
            "tone": "#f0b35b",
            "released": "ديسمبر 2026",
            "tasks": ARABIC_IDS,
        },
    },
    "phonon_en_31m": {
        "runner": "audiocpp",
        "family": "gradium_phonon",
        "model": P("models", "phonon-31m-en"),
        "tasks": ENGLISH_IDS,
        "voice_embedding": P("models", "phonon-31m-en", "embeddings", "preston.safetensors"),
        "meta": {
            "name": "Phonon 31M English",
            "name_ar": "فونون 31M — الإنجليزية",
            "vendor": "Gradium",
            "params": "≈31M",
            "languages": ["en"],
            "voice": "Preston",
            "voice_id": "preston",
            "license": "Apache 2.0",
            "commercial": True,
            "cloning": "لا (أصوات جاهزة + Voice Builder سابقًا)",
            "runtime": "audio.cpp 0.9.10 · GGUF Q8_0 · CPU",
            "url": "https://huggingface.co/gradium/phonon-31m-en",
            "source_note": "الوزن الأصلي مفتوح (Apache 2.0) ويُحمّل دون بوابة.",
            "tone": "#f0b35b",
            "released": "أكتوبر 2026",
            "tasks": ENGLISH_IDS,
        },
    },
    "phonon_en_40m": {
        "runner": "audiocpp",
        "family": "gradium_phonon",
        "model": P("models", "Gradium-Phonon-GGUF", "40m-en"),
        "tasks": ENGLISH_IDS,
        "voice_embedding": P("models", "Gradium-Phonon-GGUF", "40m-en", "embeddings", "preston.safetensors"),
        "meta": {
            "name": "Phonon 40M English",
            "name_ar": "فونون 40M — الإنجليزية",
            "vendor": "Gradium",
            "params": "≈40M",
            "languages": ["en"],
            "voice": "Preston",
            "voice_id": "preston",
            "license": "CC BY-NC 4.0",
            "commercial": False,
            "cloning": "عبر Gradium Studio (خارجي)",
            "runtime": "audio.cpp 0.9.10 · GGUF Q8_0 · CPU",
            "url": "https://huggingface.co/gradium/phonon-40m-en",
            "source_note": "اختُبر عبر تحويل GGUF الرسمي من audio.cpp.",
            "tone": "#f0b35b",
            "released": "أكتوبر 2026",
            "tasks": ENGLISH_IDS,
        },
    },
    "supertonic_3": {
        "runner": "audiocpp",
        "family": "supertonic",
        "model": P("models", "Supertonic-3-GGUF", "supertonic-3-q8_0.gguf"),
        "tasks": ALL_IDS,
        "supertonic_voice": "M2",
        "meta": {
            "name": "Supertonic 3",
            "name_ar": "سوبرتونيك 3",
            "vendor": "Supertone (مؤرشف)",
            "params": "99M",
            "languages": ["ar", "en"],
            "voice": "M2 (ذكر عميق ≈88Hz)",
            "voice_id": "M2",
            "license": "OpenRAIL-M",
            "commercial": True,
            "cloning": "لا يوجد استنساخ محلي رسمي",
            "runtime": "audio.cpp 0.9.10 · GGUF Q8_0 · CPU",
            "url": "https://huggingface.co/supertone-oss-archive/supertonic-3",
            "source_note": "المستودع مؤرشف (أغسطس 2026) لكن الأوزان تعمل؛ اخترنا M2 بعد قياس F0 للأصوات M1–M5.",
            "tone": "#67d6c2",
            "released": "أبريل 2026",
            "tasks": ALL_IDS,
        },
    },
    "kokoro_82m": {
        "runner": "audiocpp",
        "family": "kokoro_tts",
        "model": P("models", "Kokoro-82M-GGUF", "kokoro-82m-q8_0.gguf"),
        "tasks": ENGLISH_IDS,
        "kokoro_voice": "am_onyx",
        "meta": {
            "name": "Kokoro 82M",
            "name_ar": "كوكورو 82M",
            "vendor": "hexgrad",
            "params": "82M",
            "languages": ["en"],
            "voice": "am_onyx",
            "voice_id": "am_onyx",
            "license": "Apache 2.0",
            "commercial": True,
            "cloning": "لا",
            "runtime": "audio.cpp 0.9.10 · GGUF Q8_0 + eSpeak-ng · CPU",
            "url": "https://huggingface.co/hexgrad/Kokoro-82M",
            "source_note": "لا يدعم العربية؛ يُستخدم كخط أساس إنجليزي خفيف. يتطلب مكتبة eSpeak-ng للتحويل الصوتي.",
            "tone": "#8fb8ff",
            "released": "يناير 2025",
            "tasks": ENGLISH_IDS,
        },
    },
    "tiny_voca_ar": {
        "runner": "worker",
        "python": PY,
        "script": P("scripts", "workers", "tiny_voca_worker.py"),
        "tasks": ARABIC_IDS,
        "meta": {
            "name": "tiny-voca-arabic",
            "name_ar": "تايني فوكا — العربية",
            "vendor": "oddadmix",
            "params": "4.5M",
            "languages": ["ar"],
            "voice": "a000 (صوت فصحى واحد)",
            "voice_id": "a000",
            "license": "Apache 2.0",
            "commercial": True,
            "cloning": "لا",
            "runtime": "ONNX Runtime · 21MB · CATT diacritizer · CPU",
            "url": "https://huggingface.co/oddadmix/tiny-voca-arabic",
            "source_note": "النموذج 21MB، لكن معه مشكّل CATT (~86MB) الذي يضيف زمنًا على CPU.",
            "tone": "#d5a6ff",
            "released": "نوفمبر 2026",
            "tasks": ARABIC_IDS,
        },
    },
    "audar_flash": {
        "runner": "worker",
        "python": PY_AUDAR,
        "script": P("scripts", "workers", "audar_worker.py"),
        "tasks": ALL_IDS,
        "meta": {
            "name": "Audar-TTS-V1-Flash",
            "name_ar": "أودار فلاش",
            "vendor": "AudarAI",
            "params": "553M",
            "languages": ["ar", "en"],
            "voice": "demo_male_3 (استنساخ)",
            "voice_id": "demo_male_3",
            "license": "AudarAI Open License v1.0",
            "commercial": True,
            "cloning": "نعم — 5–15 ثانية",
            "runtime": "llama.cpp GGUF Q4_K_M + NeuCodec · CPU",
            "url": "https://huggingface.co/audarai/Audar-TTS-V1-Flash",
            "source_note": "استنساخ من عيّنة صوت deep male اصطناعية من معرض Audar (demo_male_3، 13.4ث)؛ التوليد والترميز على CPU.",
            "tone": "#ff8b7a",
            "released": "يوليو 2026",
            "tasks": ALL_IDS,
        },
    },
    "fasih_tts_v1": {
        "runner": "worker",
        "python": PY_FASIH,
        "script": P("scripts", "workers", "fasih_worker.py"),
        "tasks": ARABIC_IDS,
        "meta": {
            "name": "Fasih-TTS-V1",
            "name_ar": "فصيح — V1",
            "vendor": "NightPrince",
            "params": "467M",
            "languages": ["ar"],
            "voice": "Muslim (صوت مذيع فصحى ثابت)",
            "voice_id": "muslim",
            "license": "CPML (غير تجاري)",
            "commercial": False,
            "cloning": "لا (صوت واحد)",
            "runtime": "Coqui XTTS-v2 · PyTorch CPU",
            "url": "https://huggingface.co/NightPrince/Fasih-TTS-V1",
            "source_note": "أفضل صوت فصحى رجالي جاهز في الاختبار، لكنه ثقيل على CPU وغير تجاري.",
            "tone": "#f5d77a",
            "released": "2026",
            "tasks": ARABIC_IDS,
        },
    },
}

WARMUP_TEXT = {
    "ar": "مرحباً بكم في هذا الاختبار الصوتي القصير.",
    "en": "This is a short warm-up sentence for the speech engine.",
}


def peak_rss_tree(pid: int) -> float:
    try:
        proc = psutil.Process(pid)
        total = proc.memory_info().rss
        for child in proc.children(recursive=True):
            try:
                total += child.memory_info().rss
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        return total
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        return 0.0


def run_with_memory(cmd: list[str], cwd: str | None = None, env: dict[str, str] | None = None, timeout: int = 1800) -> tuple[int, str, float, float, bool]:
    """Run a command, capture combined output, poll peak RSS of the process tree."""
    t0 = time.perf_counter()
    proc = subprocess.Popen(
        cmd,
        cwd=cwd,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        bufsize=1,
    )
    lines: list[str] = []
    stop = threading.Event()

    def reader():
        assert proc.stdout is not None
        for line in proc.stdout:
            lines.append(line)

    def poller():
        nonlocal peak
        while not stop.is_set():
            rss = peak_rss_tree(proc.pid)
            if rss > peak:
                peak = rss
            time.sleep(0.03)

    peak = 0.0
    rt = threading.Thread(target=reader, daemon=True)
    pt = threading.Thread(target=poller, daemon=True)
    rt.start()
    pt.start()
    timed_out = False
    try:
        code = proc.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        proc.kill()
        code = -9
    stop.set()
    rt.join(timeout=3)
    pt.join(timeout=3)
    wall = time.perf_counter() - t0
    return code, "".join(lines), wall, peak / (1024 * 1024), timed_out


def run_audiocpp(model_id: str, spec: dict[str, Any], tasks: list[dict[str, Any]]) -> dict[str, Any]:
    out_dir = RAW / model_id
    out_dir.mkdir(parents=True, exist_ok=True)
    req_dir = ROOT / "results" / "requests"
    req_dir.mkdir(parents=True, exist_ok=True)
    reqs = []
    langs = sorted({t["lang"] for t in tasks})
    for lang in langs:
        req = {"id": f"_warmup_{lang}", "text": WARMUP_TEXT[lang], "seed": 42}
        if spec["family"] == "supertonic":
            req.update({"language": lang, "voice_id": spec.get("supertonic_voice", "M2")})
        elif spec["family"] == "kokoro_tts":
            req.update({"language": "en-us", "voice_id": spec.get("kokoro_voice", "am_onyx")})
        elif spec["family"] == "gradium_phonon":
            req["options"] = {"voice_embedding_file": spec["voice_embedding"].replace("\\", "/")}
        reqs.append(req)
    for task in tasks:
        req = {"id": task["id"], "text": task["text"], "seed": 42}
        if spec["family"] == "supertonic":
            req.update({"language": task["lang"], "voice_id": spec.get("supertonic_voice", "M2")})
        elif spec["family"] == "kokoro_tts":
            req.update({"language": "en-us", "voice_id": spec.get("kokoro_voice", "am_onyx")})
        elif spec["family"] == "gradium_phonon":
            req["options"] = {"voice_embedding_file": spec["voice_embedding"].replace("\\", "/")}
        reqs.append(req)

    req_path = req_dir / f"{model_id}.json"
    req_path.write_text(json.dumps({"requests": reqs}, ensure_ascii=False, indent=2), encoding="utf-8")
    cmd = [
        CLI, "--task", "tts", "--family", spec["family"], "--model", spec["model"],
        "--backend", "cpu", "--threads", "8",
        "--request-sequence", str(req_path), "--out-dir", str(out_dir), "--metrics",
    ]
    env = os.environ.copy()
    env["ESPEAK_DATA_PATH"] = str(ROOT / "tools" / "audio.cpp" / "espeak-ng-data")
    env["PATH"] = str(ROOT / "tools" / "audio.cpp") + os.pathsep + env.get("PATH", "")
    code, output, wall, peak_mb, timed_out = run_with_memory(cmd, cwd=CPP_CWD, env=env, timeout=1800)
    (RAW / f"{model_id}.log").write_text(output, encoding="utf-8", errors="replace")
    print(output[-2500:], flush=True)
    if code != 0:
        raise RuntimeError(f"audio.cpp exited {code} (timeout={timed_out})\n{output[-1500:]}")
    # parse `metrics[id].key=value`
    parsed: dict[str, dict[str, str]] = {}
    for m in re.finditer(r"^metrics\[([^\]]+)\]\.([\w.]+)=(.+)$", output, flags=re.M):
        parsed.setdefault(m.group(1), {})[m.group(2)] = m.group(3).strip()
    results = {}
    warmups = []
    for req in reqs:
        rid = req["id"]
        vals = parsed.get(rid)
        if vals is None:
            raise RuntimeError(f"missing metrics for request {rid}")
        wav = out_dir / f"{rid}.wav"
        entry = {
            "wav": str(wav),
            "wall_ms": round(float(vals["wall_ms"]), 3),
            "audio_duration_s": round(float(vals["audio_duration_ms"]) / 1000.0, 4),
            "sample_rate": int(float(vals["sample_rate"])),
            "rtf": round(float(vals["rtf"]), 4),
            "seed": 42,
        }
        if rid.startswith("_warmup"):
            warmups.append(entry)
        else:
            results[rid] = entry
    missing = [t["id"] for t in tasks if t["id"] not in results]
    if missing:
        raise RuntimeError(f"missing outputs for {missing}")
    total_req_s = sum(e["wall_ms"] for e in (list(results.values()) + warmups)) / 1000.0
    mem_vals = []
    for req in reqs:
        v = parsed.get(req["id"], {}).get("memory.peak_rss_mb")
        if v:
            mem_vals.append(float(v))
    return {
        "model_id": model_id,
        "runner": "audiocpp",
        "load_ms": round(max(0.0, wall - total_req_s) * 1000, 2),
        "total_wall_s": round(wall, 3),
        "peak_rss_mb": round(max([peak_mb] + mem_vals), 1) if mem_vals else round(peak_mb, 1),
        "warmups": warmups,
        "tasks": results,
    }


def run_worker(model_id: str, spec: dict[str, Any], tasks: list[dict[str, Any]]) -> dict[str, Any]:
    out_dir = RAW / model_id
    out_dir.mkdir(parents=True, exist_ok=True)
    metrics_path = RAW / f"{model_id}.metrics.json"
    if metrics_path.exists():
        metrics_path.unlink()
    cmd = [
        spec["python"], spec["script"],
        "--out-dir", str(out_dir), "--metrics-out", str(metrics_path),
        "--tasks", ",".join(t["id"] for t in tasks),
    ]
    env = os.environ.copy()
    env.update({"PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8", "OMP_NUM_THREADS": "8"})
    code, output, wall, peak_mb, timed_out = run_with_memory(cmd, cwd=str(ROOT), env=env, timeout=2400)
    (RAW / f"{model_id}.log").write_text(output, encoding="utf-8", errors="replace")
    print(output[-2500:], flush=True)
    if code != 0 or not metrics_path.exists():
        raise RuntimeError(f"worker {model_id} exited {code} (timeout={timed_out})\n{output[-2000:]}")
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    metrics["runner"] = "worker"
    metrics["total_wall_s"] = round(wall, 3)
    metrics["peak_rss_mb"] = round(peak_mb, 1)
    missing = [t["id"] for t in tasks if t["id"] not in metrics["tasks"]]
    if missing:
        raise RuntimeError(f"worker {model_id} missing tasks {missing}")
    return metrics


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", help="comma-separated model ids")
    ap.add_argument("--force", action="store_true", help="re-run even if results exist")
    args = ap.parse_args()
    wanted = [x for x in args.only.split(",") if x] or list(MODELS)
    prompts = load_prompts()
    index_path = RAW / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8")) if index_path.exists() else {}
    for model_id in wanted:
        spec = MODELS[model_id]
        if model_id not in MODELS:
            raise SystemExit(f"unknown model {model_id}")
        run_path = RAW / f"{model_id}.run.json"
        if run_path.exists() and not args.force:
            print(f"SKIP {model_id} (already has {run_path.name})", flush=True)
            index[model_id] = json.loads(run_path.read_text(encoding="utf-8"))
            continue
        tasks = prompts_for(prompts, spec["tasks"])
        print(f"\n===== {model_id} ({len(tasks)} tasks) =====", flush=True)
        t0 = time.perf_counter()
        try:
            if spec["runner"] == "audiocpp":
                run = run_audiocpp(model_id, spec, tasks)
            else:
                run = run_worker(model_id, spec, tasks)
            run["meta"] = spec["meta"]
            run["error"] = None
        except Exception as exc:  # noqa: BLE001
            run = {
                "model_id": model_id,
                "meta": spec["meta"],
                "error": str(exc),
                "tasks": {},
            }
            print(f"FAILED {model_id}: {exc}", flush=True)
        run["elapsed_s"] = round(time.perf_counter() - t0, 2)
        run_path.write_text(json.dumps(run, ensure_ascii=False, indent=2), encoding="utf-8")
        index[model_id] = run
        index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"DONE {model_id} in {run['elapsed_s']}s", flush=True)


if __name__ == "__main__":
    main()
