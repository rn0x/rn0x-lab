"""Download every benchmark model into models/<group>/ (excluded from git).

Usage:
  python bench/download_models.py                 # everything (~17 GB)
  python bench/download_models.py cohere-nano qwen06   # selected local subdirs
  python bench/download_models.py vosk            # both Vosk models

Weights are fetched from Hugging Face with huggingface_hub; Vosk models come
from alphacephei.com. TinyASR and Cactus Whistle weights are downloaded by
their pip packages on first run (see MODELS.md).
"""
import sys, time, traceback
from pathlib import Path

from huggingface_hub import hf_hub_download, snapshot_download

ROOT = Path(__file__).resolve().parent.parent / "models"

JOBS = [
    # (local subdir, repo_id, [patterns])
    ("cohere-nano", "handy-computer/cohere-transcribe-2.0-nano-gguf",
     ["cohere-transcribe-2.0-nano-Q8_0.gguf", "cohere-transcribe-2.0-nano-Q4_K_M.gguf"]),
    ("cohere2", "handy-computer/cohere-transcribe-2.0-gguf",
     ["cohere-transcribe-2.0-Q4_K_M.gguf"]),
    ("cohere-ar", "handy-computer/cohere-transcribe-arabic-07-2026-gguf",
     ["cohere-transcribe-arabic-07-2026-Q4_K_M.gguf"]),
    ("qwen06", "handy-computer/Qwen3-ASR-0.6B-gguf",
     ["Qwen3-ASR-0.6B-Q8_0.gguf"]),
    ("qwen17", "handy-computer/Qwen3-ASR-1.7B-gguf",
     ["Qwen3-ASR-1.7B-Q4_K_M.gguf"]),
    ("nemotron", "handy-computer/nemotron-3.5-asr-streaming-0.6b-gguf",
     ["nemotron-3.5-asr-streaming-0.6b-Q8_0.gguf"]),
    ("whisper-turbo-tcpp", "handy-computer/whisper-large-v3-turbo-gguf",
     ["whisper-large-v3-turbo-Q8_0.gguf"]),
    ("whisper-small-tcpp", "handy-computer/whisper-small-gguf",
     ["whisper-small-Q8_0.gguf"]),
    ("moonshine-base-ar", "handy-computer/moonshine-base-ar-gguf",
     ["moonshine-base-ar-Q8_0.gguf"]),
    ("moonshine-stream-tiny", "handy-computer/moonshine-streaming-tiny-gguf",
     ["moonshine-streaming-tiny-Q8_0.gguf"]),
    ("parakeet-v3", "handy-computer/parakeet-tdt-0.6b-v3-gguf",
     ["parakeet-tdt-0.6b-v3-Q8_0.gguf"]),
    ("sensevoice", "handy-computer/SenseVoiceSmall-gguf",
     ["SenseVoiceSmall-Q8_0.gguf"]),
    ("whisper-small-ar-dialectal", "GhaythMahadin/whisper-small-arabic-dialectal-v2-gguf",
     ["whisper-small-arabic-dialectal-v2-Q8_0.gguf"]),
    ("fw-small", "Systran/faster-whisper-small", None),
    ("fw-base", "Systran/faster-whisper-base", None),
    ("fw-tiny", "Systran/faster-whisper-tiny", None),
    ("fw-turbo", "deepdml/faster-whisper-large-v3-turbo-ct2", None),
    ("fw-turbo-ar", "dev-ahmedhany/whisper-large-v3-turbo-arabic-ft-ct2-int8", None),
    ("nawah-onnx", "oddadmix/Nawah-ASR-60M-Max-Arabic-ONNX",
     ["encoder.int8.onnx", "decoder.onnx", "joiner.onnx", "config.json", "tokenizer_bpe1024.json"]),
    ("omnilingual", "csukuangfj/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12",
     ["model.int8.onnx", "tokens.txt"]),
    ("sirocco", "AI71ai/Sirocco-ASR-v1",
     ["*.json", "*.py", "*.safetensors", "*.txt", "*.md", "*.model"]),
]

# Vosk (Kaldi) models are plain zips from alphacephei.com -> models/vosk/<name>/
VOSK_JOBS = [
    ("vosk-ar", "vosk-model-ar-mgb2-0.4", "https://alphacephei.com/vosk/models/vosk-model-ar-mgb2-0.4.zip"),
    ("vosk-en", "vosk-model-small-en-us-0.15", "https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip"),
]


def download_vosk(only):
    import urllib.request, zipfile
    selected = [j for j in VOSK_JOBS if not only or j[0] in only or "vosk" in only]
    for key, name, url in selected:
        dest = ROOT / "vosk" / name
        if dest.exists() and any(dest.iterdir()):
            print(f"[skip ] {name} already present", flush=True)
            continue
        zip_path = ROOT / "vosk" / f"{name}.zip"
        zip_path.parent.mkdir(parents=True, exist_ok=True)
        t0 = time.time()
        print(f"[start] {key} <- {url}", flush=True)
        try:
            urllib.request.urlretrieve(url, zip_path)
            with zipfile.ZipFile(zip_path) as z:
                z.extractall(ROOT / "vosk")
            zip_path.unlink(missing_ok=True)
            print(f"[done ] {name} in {time.time() - t0:.0f}s", flush=True)
        except Exception as e:
            print(f"[FAIL ] {name}: {e}", flush=True)
            traceback.print_exc()
            zip_path.unlink(missing_ok=True)


def main():
    only = set(sys.argv[1:])
    failed = []
    for sub, repo, pats in JOBS:
        if only and sub not in only:
            continue
        t0 = time.time()
        print(f"[start] {sub} <- {repo}", flush=True)
        try:
            if pats is None:
                snapshot_download(repo_id=repo, local_dir=str(ROOT / sub))
            elif any("*" in p for p in pats):
                snapshot_download(repo_id=repo, local_dir=str(ROOT / sub), allow_patterns=pats)
            else:
                for p in pats:
                    hf_hub_download(repo_id=repo, filename=p, local_dir=str(ROOT / sub))
            print(f"[done ] {sub} in {time.time() - t0:.0f}s", flush=True)
        except Exception as e:
            failed.append(sub)
            print(f"[FAIL ] {sub}: {e}", flush=True)
            traceback.print_exc()
    if not only or any(k in only for k in ("vosk", "vosk-ar", "vosk-en")):
        download_vosk(only)
    if failed:
        print("\nFailed groups: " + ", ".join(failed), flush=True)
        sys.exit(1)
    print("\nAll requested models are in " + str(ROOT), flush=True)


if __name__ == "__main__":
    main()
