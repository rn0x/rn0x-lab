"""Download the models, weights and tool binaries used by the Nabr TTS benchmark.

Nothing downloaded here is stored in git. Files are placed exactly where the
scripts in ``scripts/`` and ``scripts/workers/`` expect them:

    models/...                                weights, voices, reference samples
    tools/audio.cpp/...                       audio.cpp Windows CPU build + eSpeak-NG data
    tools/tiny-voca-arabic-space/model.onnx   tiny-voca-arabic ONNX + model.json
    tools/tiny-voca-arabic-space/catt_tashkeel/onnx_models/ed_model/   CATT diacritizer

Usage (run from anywhere):
    python text-to-speech/scripts/download_models.py                # everything (~9 GB)
    python text-to-speech/scripts/download_models.py --only phonon audar
    python text-to-speech/scripts/download_models.py --only tools
    python text-to-speech/scripts/download_models.py --no-tools
    python text-to-speech/scripts/download_models.py --list

Requires: Python 3.10+, ``pip install huggingface_hub`` (only for model jobs).
Set ``HF_TOKEN`` if you hit anonymous Hugging Face rate limits.
"""
from __future__ import annotations

import argparse
import shutil
import sys
import traceback
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]          # text-to-speech/
MODELS = ROOT / "models"
TOOLS = ROOT / "tools"
AUDIO_CPP = TOOLS / "audio.cpp"
TINY_VOCA = TOOLS / "tiny-voca-arabic-space"

AUDIO_CPP_TAG = "v0.9.10-preview"
AUDIO_CPP_URL = (
    f"https://github.com/0xShug0/audio.cpp/releases/download/{AUDIO_CPP_TAG}/"
    f"audio-{AUDIO_CPP_TAG}-bin-windows-x64-cpu.zip"
)
ESPEAK_URL = "https://github.com/espeak-ng/espeak-ng/archive/refs/heads/master.zip"
CATT_ED_URL = "https://github.com/abjadai/catt/releases/download/v2/ed_model_onnx.zip"

# ---------------------------------------------------------------------------
# Model files: job -> [(hf repo, path inside repo, path relative to project root)]
# ---------------------------------------------------------------------------
AUDIO_CPP_GGUF = "audio-cpp/audio.cpp-gguf"
PHONON_VOICES = "gradium/phonon-voices"

# gradium/phonon-voices stores voices under hashed file names; the benchmark uses
# these friendly names inside models/<model>/embeddings/<name>.safetensors.
VOICE_MAP = {
    "ammar": "tXOcU3EZ6Iigoooy",
    "bilal": "mEJ34ERFCMzvH7hM",
    "suhaib": "wqZDmYnNtlsuBaDn",
    "preston": "qIxlZ7Ei8KvWlyQH",
    "sterling": "6MFfc37kq0sBjBjy",
    "trevor": "0zLApsZfVLLNaEGl",
}


def _voice(name: str, dest_dir: str) -> tuple[str, str, str]:
    return (PHONON_VOICES, f"voices/{VOICE_MAP[name]}.safetensors", f"{dest_dir}/embeddings/{name}.safetensors")


MODEL_JOBS: dict[str, list[tuple[str, str, str]]] = {
    # Phonon 40M Arabic + English (audio.cpp GGUF Q8_0) and their voice embeddings
    "phonon": [
        (AUDIO_CPP_GGUF, "Gradium-Phonon-GGUF/40m-ar/phonon-40m-ar-q8_0.gguf", "models/Gradium-Phonon-GGUF/40m-ar/phonon-40m-ar-q8_0.gguf"),
        (AUDIO_CPP_GGUF, "Gradium-Phonon-GGUF/40m-ar/default-voice.safetensors", "models/Gradium-Phonon-GGUF/40m-ar/default-voice.safetensors"),
        (AUDIO_CPP_GGUF, "Gradium-Phonon-GGUF/40m-ar/LICENSE", "models/Gradium-Phonon-GGUF/40m-ar/LICENSE"),
        (AUDIO_CPP_GGUF, "Gradium-Phonon-GGUF/40m-ar/README.md", "models/Gradium-Phonon-GGUF/40m-ar/README.md"),
        (AUDIO_CPP_GGUF, "Gradium-Phonon-GGUF/40m-ar/UPSTREAM.md", "models/Gradium-Phonon-GGUF/40m-ar/UPSTREAM.md"),
        (AUDIO_CPP_GGUF, "Gradium-Phonon-GGUF/40m-en/phonon-40m-en-q8_0.gguf", "models/Gradium-Phonon-GGUF/40m-en/phonon-40m-en-q8_0.gguf"),
        (AUDIO_CPP_GGUF, "Gradium-Phonon-GGUF/40m-en/default-voice.safetensors", "models/Gradium-Phonon-GGUF/40m-en/default-voice.safetensors"),
        (AUDIO_CPP_GGUF, "Gradium-Phonon-GGUF/40m-en/LICENSE", "models/Gradium-Phonon-GGUF/40m-en/LICENSE"),
        (AUDIO_CPP_GGUF, "Gradium-Phonon-GGUF/40m-en/README.md", "models/Gradium-Phonon-GGUF/40m-en/README.md"),
        (AUDIO_CPP_GGUF, "Gradium-Phonon-GGUF/40m-en/UPSTREAM.md", "models/Gradium-Phonon-GGUF/40m-en/UPSTREAM.md"),
        _voice("ammar", "models/Gradium-Phonon-GGUF/40m-ar"),
        _voice("bilal", "models/Gradium-Phonon-GGUF/40m-ar"),
        _voice("suhaib", "models/Gradium-Phonon-GGUF/40m-ar"),
        _voice("preston", "models/Gradium-Phonon-GGUF/40m-en"),
        _voice("sterling", "models/Gradium-Phonon-GGUF/40m-en"),
        _voice("trevor", "models/Gradium-Phonon-GGUF/40m-en"),
    ],
    # Phonon 31M English (used by run_lab.py for the voice lab)
    "phonon31": [
        ("gradium/phonon-31m-en-audiocpp", "phonon-31m-en-q8_0.gguf", "models/phonon-31m-en/phonon-31m-en-q8_0.gguf"),
        ("gradium/phonon-31m-en-audiocpp", "default-voice.safetensors", "models/phonon-31m-en/default-voice.safetensors"),
        _voice("preston", "models/phonon-31m-en"),
        _voice("sterling", "models/phonon-31m-en"),
        _voice("trevor", "models/phonon-31m-en"),
    ],
    "supertonic": [
        (AUDIO_CPP_GGUF, "Supertonic-3-GGUF/supertonic-3-q8_0.gguf", "models/Supertonic-3-GGUF/supertonic-3-q8_0.gguf"),
    ],
    "kokoro": [
        (AUDIO_CPP_GGUF, "Kokoro-82M-GGUF/kokoro-82m-q8_0.gguf", "models/Kokoro-82M-GGUF/kokoro-82m-q8_0.gguf"),
    ],
    # Qwen3-ASR 0.6B is the automatic ASR judge used by scripts/evaluate.py
    "qwen3-asr": [
        (AUDIO_CPP_GGUF, "Qwen3-ASR-0.6B-GGUF/qwen3-asr-0.6b-q8_0.gguf", "models/Qwen3-ASR-0.6B-GGUF/qwen3-asr-0.6b-q8_0.gguf"),
    ],
    "audar": [
        ("audarai/Audar-TTS-V1-Flash", "Audar-TTS-V1-Flash-Q4_K_M.gguf", "models/audar-flash/Audar-TTS-V1-Flash-Q4_K_M.gguf"),
        ("audarai/Audar-TTS-V1-Flash", "LICENSE", "models/audar-flash/LICENSE"),
        ("audarai/Audar-TTS-V1-Flash", "README.md", "models/audar-flash/README.md"),
        ("audarai/Audar-TTS-V1-Flash", "samples/demo_male_3_source.wav", "models/audar-flash/samples/demo_male_3_source.wav"),
    ],
    "neucodec": [
        ("neuphonic/neucodec", "pytorch_model.bin", "models/neucodec/pytorch_model.bin"),
        ("neuphonic/neucodec", "config.json", "models/neucodec/config.json"),
        ("neuphonic/neucodec", "meta.yaml", "models/neucodec/meta.yaml"),
    ],
    "fasih": [
        ("NightPrince/Fasih-TTS-V1", "config.json", "models/fasih-tts-v1/config.json"),
        ("NightPrince/Fasih-TTS-V1", "model.pth", "models/fasih-tts-v1/model.pth"),
        ("NightPrince/Fasih-TTS-V1", "vocab.json", "models/fasih-tts-v1/vocab.json"),
        ("NightPrince/Fasih-TTS-V1", "speaker_latents.pt", "models/fasih-tts-v1/speaker_latents.pt"),
        ("NightPrince/Fasih-TTS-V1", "speakers_xtts.pth", "models/fasih-tts-v1/speakers_xtts.pth"),
    ],
    "tiny-voca": [
        ("oddadmix/tiny-voca-arabic", "onnx/model.onnx", "tools/tiny-voca-arabic-space/model.onnx"),
        ("oddadmix/tiny-voca-arabic", "onnx/model.json", "tools/tiny-voca-arabic-space/model.json"),
    ],
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _fmt(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT)).replace("\\", "/")
    except ValueError:
        return str(path)


def hf_fetch(repo: str, remote: str, dest: Path) -> None:
    from huggingface_hub import hf_hub_download

    if dest.exists() and dest.stat().st_size > 0:
        print(f"  [skip] {_fmt(dest)}", flush=True)
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    cached = hf_hub_download(repo_id=repo, filename=remote)
    shutil.copyfile(cached, dest)
    mb = dest.stat().st_size / 1_048_576
    print(f"  [ok]   {_fmt(dest)}  ({mb:.1f} MB)", flush=True)


def download_file(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    print(f"  [get ] {url}", flush=True)
    req = urllib.request.Request(url, headers={"User-Agent": "rn0x-lab-downloader"})
    with urllib.request.urlopen(req, timeout=120) as resp, open(dest, "wb") as out:
        shutil.copyfileobj(resp, out, length=1 << 20)
    print(f"  [ok]   {_fmt(dest)}  ({dest.stat().st_size / 1_048_576:.1f} MB)", flush=True)


def extract_marked_subtree(zip_path: Path, marker: str, dest: Path) -> None:
    """Extract only entries below a marker folder, stripping everything before it."""
    dest.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path) as z:
        for info in z.infolist():
            if info.is_dir():
                continue
            i = info.filename.find(marker)
            if i < 0:
                continue
            rel = PurePosixPath(info.filename[i + len(marker):])
            if not rel.parts or ".." in rel.parts:
                continue
            target = dest.joinpath(*rel.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            with z.open(info) as src, open(target, "wb") as out:
                shutil.copyfileobj(src, out)


def install_tools() -> None:
    # 1) audio.cpp Windows x64 CPU build (CLI + GGUF converter + DLLs + model_specs)
    cli = AUDIO_CPP / "audiocpp_cli.exe"
    if cli.exists():
        print(f"  [skip] {_fmt(cli)}", flush=True)
    else:
        zip_path = TOOLS / "audio.cpp-cpu.zip"
        download_file(AUDIO_CPP_URL, zip_path)
        AUDIO_CPP.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(zip_path) as z:
            z.extractall(AUDIO_CPP)
        zip_path.unlink(missing_ok=True)
        print(f"  [ok]   {_fmt(cli)} + DLLs + espeak-ng.dll", flush=True)

    # 2) eSpeak-NG data (needed by Kokoro inside audio.cpp)
    if (AUDIO_CPP / "espeak-ng-data" / "phontab").exists():
        print("  [skip] tools/audio.cpp/espeak-ng-data", flush=True)
    else:
        zip_path = TOOLS / "espeak-ng-master.zip"
        download_file(ESPEAK_URL, zip_path)
        extract_marked_subtree(zip_path, "/espeak-ng-data/", AUDIO_CPP / "espeak-ng-data")
        zip_path.unlink(missing_ok=True)
        print("  [ok]   tools/audio.cpp/espeak-ng-data", flush=True)

    # 3) CATT Arabic diacritizer ONNX (used by tiny-voca worker)
    catt_dir = TINY_VOCA / "catt_tashkeel" / "onnx_models" / "ed_model"
    if (catt_dir / "encoder.onnx").exists() and (catt_dir / "decoder.onnx").exists():
        print("  [skip] tools/tiny-voca-arabic-space/catt_tashkeel/onnx_models/ed_model", flush=True)
    else:
        zip_path = TOOLS / "ed_model_onnx.zip"
        download_file(CATT_ED_URL, zip_path)
        catt_dir.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(zip_path) as z:
            z.extractall(catt_dir)
        zip_path.unlink(missing_ok=True)
        print("  [ok]   CATT ed_model ONNX", flush=True)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def main() -> None:
    all_jobs = list(MODEL_JOBS) + ["tools"]
    ap = argparse.ArgumentParser(description="Download Nabr TTS benchmark models and tools.")
    ap.add_argument("--only", nargs="+", default=[], metavar="JOB",
                    help="download only these jobs: " + ", ".join(all_jobs))
    ap.add_argument("--no-tools", action="store_true", help="skip the 'tools' job")
    ap.add_argument("--list", action="store_true", help="list jobs and exit")
    args = ap.parse_args()

    if args.list:
        for job, files in MODEL_JOBS.items():
            print(f"{job:12s} {len(files):2d} file(s)")
        print(f"{'tools':12s} audio.cpp v0.9.10-preview (Win x64 CPU) + eSpeak-NG data + CATT ONNX")
        return

    unknown = [j for j in args.only if j not in all_jobs]
    if unknown:
        raise SystemExit("Unknown job(s): " + ", ".join(unknown) + "\nUse --list to see available jobs.")

    chosen = [
        j for j in all_jobs
        if (not args.only or j in args.only) and not (args.no_tools and j == "tools")
    ]
    if any(j != "tools" for j in chosen):
        try:
            import huggingface_hub  # noqa: F401
        except ImportError:
            raise SystemExit("huggingface_hub is required for model jobs:  python -m pip install huggingface_hub")

    print(f"Project root: {ROOT}", flush=True)
    print(f"Jobs: {', '.join(chosen)}", flush=True)
    failures: list[tuple[str, str]] = []

    for job in chosen:
        print(f"\n== {job} ==", flush=True)
        if job == "tools":
            try:
                install_tools()
            except Exception as exc:  # noqa: BLE001
                failures.append((job, str(exc)))
                print(f"  [FAIL] tools: {exc}", flush=True)
                traceback.print_exc()
            continue
        for repo, remote, local in MODEL_JOBS[job]:
            try:
                hf_fetch(repo, remote, ROOT / local)
            except Exception as exc:  # noqa: BLE001
                failures.append((f"{job}:{remote}", str(exc)))
                print(f"  [FAIL] {repo}/{remote}: {exc}", flush=True)

    if failures:
        print("\nSome downloads failed:", flush=True)
        for what, err in failures:
            print(f"  - {what}: {err}", flush=True)
        sys.exit(1)
    print("\nDone. Everything is in place for scripts/run_benchmarks.py.", flush=True)


if __name__ == "__main__":
    main()
