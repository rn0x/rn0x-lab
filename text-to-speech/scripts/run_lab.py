"""Generate voice-lab comparisons (deep male voices) one model load per call.

Voice selection in request-sequence mode did not reliably switch Phonon voice
embeddings in our audio.cpp build, so each Phonon voice is synthesized in its own
one-shot CLI invocation with --voice-id. Supertonic likewise uses one-shot calls.
"""
from __future__ import annotations

import json
import re
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = str(ROOT / "tools" / "audio.cpp" / "audiocpp_cli.exe")
LAB = ROOT / "results" / "raw" / "lab"
LAB.mkdir(parents=True, exist_ok=True)
prompts = {t["id"]: t for t in json.loads((ROOT / "scripts" / "prompts.json").read_text(encoding="utf-8"))["tasks"]}

PHONON_AR = str(ROOT / "models" / "Gradium-Phonon-GGUF" / "40m-ar")
PHONON_EN = str(ROOT / "models" / "phonon-31m-en")
SUPER = str(ROOT / "models" / "Supertonic-3-GGUF" / "supertonic-3-q8_0.gguf")

jobs = []
for voice in ["bilal", "ammar", "suhaib"]:
    jobs.append((f"phonon_ar_{voice}", "gradium_phonon", PHONON_AR, prompts["ar_msa"]["text"], voice, None))
for voice in ["preston", "sterling", "trevor"]:
    jobs.append((f"phonon_en_{voice}", "gradium_phonon", PHONON_EN, prompts["en_core"]["text"], voice, None))
for vid, voice in [("supertonic_ar_m2", "M2"), ("supertonic_ar_m5", "M5")]:
    jobs.append((vid, "supertonic", SUPER, prompts["ar_msa"]["text"], voice, "ar"))
for vid, voice in [("supertonic_en_m2", "M2"), ("supertonic_en_m5", "M5")]:
    jobs.append((vid, "supertonic", SUPER, prompts["en_core"]["text"], voice, "en"))

out = {}
for cid, family, model, text, voice, lang in jobs:
    wav = LAB / f"{cid}.wav"
    cmd = [CLI, "--task", "tts", "--family", family, "--model", model, "--backend", "cpu", "--threads", "8",
           "--voice-id", voice, "--text", text, "--out", str(wav), "--metrics"]
    if lang:
        cmd += ["--language", lang]
    t0 = time.perf_counter()
    proc = subprocess.run(cmd, cwd=str(ROOT / "tools" / "audio.cpp"), capture_output=True, text=True, encoding="utf-8", errors="replace")
    elapsed = time.perf_counter() - t0
    (LAB / f"{cid}.log").write_text(proc.stdout + proc.stderr, encoding="utf-8", errors="replace")
    if proc.returncode != 0 or not wav.exists():
        print("FAILED", cid, proc.returncode, proc.stderr[-400:], flush=True)
        continue
    wall = re.search(r"metrics\.wall_ms=([\d.]+)", proc.stdout)
    dur = re.search(r"metrics\.audio_duration_ms=([\d.]+)", proc.stdout)
    out[cid] = {
        "wav": str(wav),
        "wall_ms": float(wall.group(1)) if wall else None,
        "audio_duration_ms": float(dur.group(1)) if dur else None,
        "voice": voice,
        "lang": lang or ("ar" if "ar_" in cid else "en"),
        "key": f"{family}:{voice}",
    }
    print("done", cid, f"{elapsed:.1f}s", flush=True)
(LAB / "lab.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", LAB / "lab.json")
