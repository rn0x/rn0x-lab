"""Shared helpers for the CPU-only Arabic/English TTS benchmark."""
from __future__ import annotations

import json
import math
import re
import unicodedata
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PROMPTS_PATH = ROOT / "scripts" / "prompts.json"


def load_prompts() -> list[dict[str, Any]]:
    with open(PROMPTS_PATH, encoding="utf-8") as f:
        return json.load(f)["tasks"]


def prompts_for(tasks: list[dict[str, Any]], ids: list[str] | None = None) -> list[dict[str, Any]]:
    if ids is None:
        return list(tasks)
    wanted = set(ids)
    return [t for t in tasks if t["id"] in wanted]


_AR_DIACRITICS = re.compile(
    r"[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]"
)
_AR_TRANSLATE = str.maketrans(
    {
        "أ": "ا",
        "إ": "ا",
        "آ": "ا",
        "ٱ": "ا",
        "ى": "ي",
        "ة": "ه",
        "ؤ": "و",
        "ئ": "ي",
    }
)


def normalize_arabic(text: str) -> str:
    text = _AR_DIACRITICS.sub("", text)
    text = text.translate(_AR_TRANSLATE)
    text = re.sub(r"[\u0660-\u0669]", lambda m: str(ord(m.group(0)) - 0x0660), text)
    text = re.sub(r"[\u06F0-\u06F9]", lambda m: str(ord(m.group(0)) - 0x06F0), text)
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text, flags=re.UNICODE)
    return re.sub(r"\s+", " ", text).strip()


def normalize_english(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).lower()
    text = text.replace("’", "'").replace("“", '"').replace("”", '"')
    text = text.replace("%", " percent ").replace("&", " and ")
    text = re.sub(r"(?<=\d),(?=\d)", "", text)  # 25,000 -> 25000
    text = re.sub(r"[^\w\s.]", " ", text, flags=re.UNICODE)
    text = re.sub(r"(?<!\d)\.|\.(?!\d)", " ", text)  # keep decimal points only
    return re.sub(r"\s+", " ", text).strip()


def normalize_text(text: str, lang: str) -> str:
    return normalize_arabic(text) if lang == "ar" else normalize_english(text)


def score_transcript(ref_variants: list[str], hypothesis: str, lang: str) -> dict[str, Any]:
    """WER/CER against the best matching reference variant.

    Numeric and code-switch prompts carry several accepted readings so a model
    is not punished when the ASR writes numbers as digits instead of words.
    """
    from jiwer import cer as jiwer_cer
    from jiwer import process_words

    hyp_norm = normalize_text(hypothesis or "", lang)
    best: dict[str, Any] | None = None
    for variant in ref_variants:
        ref_norm = normalize_text(variant, lang)
        if not hyp_norm:
            out = process_words(ref_norm, " ")
            wer = 1.0 if ref_norm else 0.0
            c = 1.0 if ref_norm else 0.0
            details = {
                "hits": 0,
                "substitutions": 0,
                "deletions": len(ref_norm.split()),
                "insertions": 0,
            }
        else:
            out = process_words(ref_norm, hyp_norm)
            wer = float(out.wer)
            c = float(jiwer_cer(ref_norm, hyp_norm))
            details = {
                "hits": int(out.hits),
                "substitutions": int(out.substitutions),
                "deletions": int(out.deletions),
                "insertions": int(out.insertions),
            }
        cand = {
            "wer": round(min(1.0, max(0.0, wer)), 4),
            "cer": round(min(1.0, max(0.0, c)), 4),
            "best_ref": variant,
            "normalized_ref": ref_norm,
            "normalized_hyp": hyp_norm,
            **details,
        }
        if best is None or (cand["wer"], cand["cer"]) < (best["wer"], best["cer"]):
            best = cand
    assert best is not None
    return best


def audio_metrics(path: str | Path, words: int | None = None) -> dict[str, Any]:
    """Objective acoustic and quality metrics for one generated WAV."""
    import librosa
    import soundfile as sf

    path = str(path)
    info = sf.info(path)
    y, sr = sf.read(path, dtype="float32", always_2d=False)
    if y.ndim > 1:
        y = y.mean(axis=1)
    duration = len(y) / sr if sr else 0.0
    peak = float(np.max(np.abs(y))) if len(y) else 0.0
    rms = float(np.sqrt(np.mean(np.square(y)))) if len(y) else 0.0
    peak_dbfs = 20 * math.log10(max(peak, 1e-9))
    rms_dbfs = 20 * math.log10(max(rms, 1e-9))
    clipping_pct = float(np.mean(np.abs(y) >= 0.995) * 100.0) if len(y) else 0.0

    y16 = y
    if sr != 16000 and len(y):
        y16 = librosa.resample(y, orig_sr=sr, target_sr=16000)
    else:
        sr16 = sr
    # trim long silence for pitch metrics only
    if len(y16):
        y_trim, _ = librosa.effects.trim(y16, top_db=35)
        if len(y_trim) < 1600:
            y_trim = y16
    else:
        y_trim = y16

    f0_med = f0_p10 = f0_p90 = voiced_ratio = None
    try:
        if len(y_trim) >= 2048:
            f0, voiced_flag, _ = librosa.pyin(
                y_trim.astype(np.float32),
                fmin=50,
                fmax=350,
                sr=16000,
                frame_length=1024,
                hop_length=160,
            )
            vals = f0[~np.isnan(f0)]
            if len(vals):
                f0_med = float(np.median(vals))
                f0_p10 = float(np.percentile(vals, 10))
                f0_p90 = float(np.percentile(vals, 90))
                voiced_ratio = float(len(vals) / max(1, len(f0)))
    except Exception:
        pass

    centroid = flatness = None
    try:
        if len(y_trim) >= 1024:
            centroid = float(np.mean(librosa.feature.spectral_centroid(y=y_trim, sr=16000)))
            flatness = float(np.mean(librosa.feature.spectral_flatness(y=y_trim)))
    except Exception:
        pass

    wpm = None
    if words and duration > 0:
        wpm = round(words / (duration / 60.0), 1)

    return {
        "duration_s": round(duration, 3),
        "sample_rate": int(sr),
        "peak_dbfs": round(peak_dbfs, 2),
        "rms_dbfs": round(rms_dbfs, 2),
        "clipping_pct": round(clipping_pct, 3),
        "f0_median_hz": round(f0_med, 1) if f0_med is not None else None,
        "f0_p10_hz": round(f0_p10, 1) if f0_p10 is not None else None,
        "f0_p90_hz": round(f0_p90, 1) if f0_p90 is not None else None,
        "voiced_ratio": round(voiced_ratio, 3) if voiced_ratio is not None else None,
        "spectral_centroid_hz": round(centroid, 0) if centroid is not None else None,
        "spectral_flatness": round(flatness, 4) if flatness is not None else None,
        "wpm": wpm,
    }
