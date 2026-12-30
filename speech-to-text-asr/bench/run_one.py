"""Run the benchmark for one model in an isolated process.

Usage:
  python bench/run_one.py <model-id> [--pilot N] [--force]
"""
import argparse, gc, json, os, statistics, sys, threading, time, traceback, platform
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "bench"))

THREADS = 4
for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, str(THREADS))

import numpy as np
import soundfile as sf
import psutil

from textnorm import per_clip, corpus_scores, normalize
from specs import SPECS

try:
    import soxr
except Exception:
    soxr = None


# --------------------------------------------------------------------------- utils
class MemSampler:
    def __init__(self):
        self.proc = psutil.Process()
        self.peak = self.proc.memory_info().rss
        self._stop = False
        self._t = threading.Thread(target=self._run, daemon=True)
        self._t.start()

    def _run(self):
        while not self._stop:
            try:
                self.peak = max(self.peak, self.proc.memory_info().rss)
            except Exception:
                pass
            time.sleep(0.02)

    def stop(self):
        self._stop = True
        self._t.join(timeout=1)


def read_wav(path):
    data, sr = sf.read(str(ROOT / path), dtype="float32", always_2d=False)
    if data.ndim > 1:
        data = data.mean(axis=1)
    if sr != 16000:
        if soxr is not None:
            data = soxr.resample(data, sr, 16000).astype(np.float32)
        else:
            raise RuntimeError("need soxr for %d Hz" % sr)
    return np.ascontiguousarray(data, dtype=np.float32)


def load_manifest():
    return json.loads((ROOT / "bench" / "manifest.json").read_text(encoding="utf-8"))


# --------------------------------------------------------------------------- adapters
def make_tcpp(spec):
    import transcribe_cpp as t
    model = t.Model(str(ROOT / spec["gguf"]), backend="cpu")
    sess = model.session(n_threads=THREADS)
    caps = model.capabilities() if callable(model.capabilities) else model.capabilities
    arch = model.arch() if callable(model.arch) else model.arch
    info = {
        "arch": arch,
        "model_languages": list(getattr(caps, "languages", []) or [])[:80],
    }
    la = spec.get("lang_arg")
    uses_lang = spec["family"] not in ("Moonshine",)

    def run(clip, lang, pcm):
        kw = {"timestamps": "none"}
        if uses_lang and la != "auto":
            code = lang
            if isinstance(la, dict):
                code = la[lang]
            elif isinstance(la, str):
                code = la
            kw["language"] = code
        try:
            r = sess.run(pcm, **kw)
            return (r.text or "").strip()
        except t.OutputTruncated as e:
            # model hit the generation cap (looping / very long output): keep the partial transcript
            partial = getattr(e, "partial_result", None)
            if partial is not None:
                return (partial.text or "").strip() + " …"
            return ""

    return run, info


def make_faster_whisper(spec):
    from faster_whisper import WhisperModel
    m = WhisperModel(str(ROOT / spec["model_dir"]), device="cpu", compute_type="int8",
                     cpu_threads=THREADS, num_workers=1)

    def run(clip, lang, pcm):
        # deterministic greedy decoding (beam=1, temperature=0): the same policy as the
        # ggml/ONNX engines in this benchmark. (faster-whisper's default temperature
        # fallback re-decodes a failing clip up to 6 times, which we found explodes the
        # runtime on Arabic clips; a greedy repetition loop is reported as-is.)
        segs, info = m.transcribe(
            pcm, language=lang, beam_size=1, best_of=1, temperature=0.0,
            condition_on_previous_text=False, vad_filter=False,
            without_timestamps=True, task="transcribe",
        )
        return "".join(s.text for s in segs).strip()

    return run, {"engine": "faster-whisper"}


def make_tinyasr(spec):
    import tinyasr
    m = tinyasr.Model(spec["tinyasr_model"], threads=THREADS)

    def run(clip, lang, pcm):
        r = m.transcribe(str(ROOT / clip["path"]), language=lang)
        return r.text.strip()

    return run, {"tinyasr_languages": list(m.languages)}


def make_vosk(spec):
    from vosk import Model, KaldiRecognizer, SetLogLevel
    SetLogLevel(-1)
    m = Model(str(ROOT / spec["model_dir"]))

    def run(clip, lang, pcm):
        rec = KaldiRecognizer(m, 16000)
        pcm16 = (np.clip(pcm, -1.0, 1.0) * 32767.0).astype("<i2").tobytes()
        rec.AcceptWaveform(pcm16)
        return json.loads(rec.FinalResult()).get("text", "").strip()

    return run, {}


def make_sherpa_omni(spec):
    import sherpa_onnx
    d = ROOT / spec["model_dir"]
    rec = sherpa_onnx.OfflineRecognizer.from_omnilingual_asr_ctc(
        model=str(d / "model.int8.onnx"), tokens=str(d / "tokens.txt"), num_threads=THREADS)

    def run(clip, lang, pcm):
        s = rec.create_stream()
        s.accept_waveform(16000, pcm)
        rec.decode_stream(s)
        return (s.result.text or "").strip()

    return run, {}


def make_sirocco(spec):
    import torch
    nth = spec.get("threads", THREADS)
    torch.set_num_threads(nth)
    from transformers import AutoModelForSpeechSeq2Seq
    d = ROOT / spec["model_dir"]
    # README: on CPU pass dtype=torch.float32 (bf16 checkpoint)
    m = AutoModelForSpeechSeq2Seq.from_pretrained(str(d), trust_remote_code=True, dtype=torch.float32)
    m.eval()

    def run(clip, lang, pcm):
        out = m.transcribe(str(ROOT / clip["path"]))
        if isinstance(out, dict):
            out = out.get("text", "")
        return str(out).strip()

    return run, {"torch": torch.__version__}


def make_nawah(spec):
    import onnxruntime as ort
    d = ROOT / spec["model_dir"]
    cfg = json.loads((d / "config.json").read_text(encoding="utf-8"))
    so = ort.SessionOptions()
    so.intra_op_num_threads = THREADS
    so.inter_op_num_threads = 1
    so.log_severity_level = 3
    enc = ort.InferenceSession(str(d / "encoder.int8.onnx"), so, providers=["CPUExecutionProvider"])
    dec = ort.InferenceSession(str(d / "decoder.onnx"), so, providers=["CPUExecutionProvider"])
    joi = ort.InferenceSession(str(d / "joiner.onnx"), so, providers=["CPUExecutionProvider"])
    enc_in = [i.name for i in enc.get_inputs()][0]
    dec_in = [i.name for i in dec.get_inputs()]
    joi_in = [i.name for i in joi.get_inputs()]
    id2tok = cfg["id_to_token"]
    blank = int(cfg.get("blank_id", 0))
    vocab = int(cfg.get("vocab_size", 1024))
    durs = cfg.get("durations", [0, 1, 2, 3, 4])
    max_sym = int(cfg.get("max_symbols_per_frame", 10))
    pred_hidden = int(cfg.get("pred_hidden", 320))
    pred_layers = int(cfg.get("pred_layers", 2))
    info = {"enc_inputs": [(i.name, i.shape) for i in enc.get_inputs()],
            "dec_inputs": [(i.name, i.shape) for i in dec.get_inputs()],
            "joi_inputs": [(i.name, i.shape) for i in joi.get_inputs()]}

    import kaldi_native_fbank as knf
    fopts = knf.FbankOptions()
    fopts.frame_opts.samp_freq = 16000
    fopts.frame_opts.window_type = "povey"
    fopts.frame_opts.frame_length_ms = 25.0
    fopts.frame_opts.frame_shift_ms = 10.0
    fopts.frame_opts.dither = 0.0
    fopts.frame_opts.snip_edges = False
    fopts.frame_opts.preemph_coeff = 0.97
    fopts.frame_opts.remove_dc_offset = True
    fopts.mel_opts.num_bins = 128

    def features(pcm):
        fb = knf.OnlineFbank(fopts)
        fb.accept_waveform(16000, (pcm * 32768.0).tolist())
        fb.input_finished()
        n = fb.num_frames_ready
        rows = [fb.get_frame(i) for i in range(n)]
        return np.asarray(rows, dtype=np.float32)

    def run(clip, lang, pcm):
        feats = features(pcm)                      # [T, 128]
        x = feats.T[None, :, :]                    # [1, 128, T]
        h = np.zeros((pred_layers, 1, pred_hidden), dtype=np.float32)
        c = np.zeros_like(h)
        tok_in = np.array([[blank]], dtype=np.int64)
        encoded = enc.run(None, {enc_in: x})[0]    # [1, T', 384]
        T = encoded.shape[1]
        out = []
        t = 0
        while t < T and len(out) < 400:
            pred, h, c = dec.run(None, {
                dec_in[0]: tok_in, dec_in[1]: h, dec_in[2]: c,
            })
            h = np.asarray(h, dtype=np.float32)
            c = np.asarray(c, dtype=np.float32)
            advanced = False
            for _ in range(max_sym):
                logits = joi.run(None, {
                    joi_in[0]: encoded[:, t, :].reshape(1, -1), joi_in[1]: pred.reshape(1, -1),
                })[0]
                logits = np.asarray(logits, dtype=np.float32).reshape(-1)
                tok = int(np.argmax(logits[:vocab]))
                d = durs[int(np.argmax(logits[vocab:vocab + len(durs)]))]
                if tok == blank:
                    t += max(d, 1)
                    advanced = True
                    break
                out.append(tok)
                tok_in = np.array([[tok]], dtype=np.int64)
                pred, h, c = dec.run(None, {dec_in[0]: tok_in, dec_in[1]: h, dec_in[2]: c})
                h = np.asarray(h, dtype=np.float32)
                c = np.asarray(c, dtype=np.float32)
                if d > 0:
                    t += d
                    advanced = True
                    break
            if not advanced:
                t += 1
        text = "".join(id2tok[i] for i in out).replace("\u2581", " ").strip()
        return text

    return run, info


def make_cactus(spec):
    import cactus
    if hasattr(cactus, "set_threads"):
        cactus.set_threads(THREADS)
    # trigger download + load of Whistle once (not timed)
    _w = None
    try:
        _w = cactus.Whistle()
    except Exception as e:
        print("cactus Whistle() preload:", e, flush=True)

    def run(clip, lang, pcm):
        out = cactus.transcribe(pcm)
        if isinstance(out, dict):
            return (out.get("text") or "").strip()
        return str(out).strip()

    return run, {}


MAKERS = {
    "tcpp": make_tcpp,
    "faster_whisper": make_faster_whisper,
    "tinyasr": make_tinyasr,
    "vosk": make_vosk,
    "sherpa_omni": make_sherpa_omni,
    "sirocco": make_sirocco,
    "nawah": make_nawah,
    "cactus": make_cactus,
}


# --------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model")
    ap.add_argument("--pilot", type=int, default=0)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--skip-load", action="store_true")
    ap.add_argument("--langs", default="", help="comma separated subset of languages, e.g. ar or en")
    ap.add_argument("--n", type=int, default=0, help="use an evenly spaced subset of N clips (default: all 30)")
    args = ap.parse_args()

    spec = SPECS[args.model]
    tag = "pilot_" if args.pilot else ""
    out_path = ROOT / "results" / f"{tag}{args.model}.json"
    if out_path.exists() and not args.force and not args.skip_load:
        print(f"[skip] {out_path.name} exists")
        return

    manifest = load_manifest()
    langs = spec["bench_langs"]
    if args.langs:
        langs = [x for x in langs if x in args.langs.split(",")]
    elif args.pilot:
        langs = [spec["bench_langs"][0]]
    clips_by_lang = {}
    for l in langs:
        full = manifest[l]
        if args.pilot:
            clips_by_lang[l] = full[: args.pilot]
        elif args.n and args.n < len(full):
            idx = [round(i * (len(full) - 1) / (args.n - 1)) for i in range(args.n)]
            clips_by_lang[l] = [full[i] for i in idx]
        else:
            clips_by_lang[l] = full
    # preload pcm (outside timing)
    pcm_by_lang = {l: [read_wav(c["path"]) for c in cs] for l, cs in clips_by_lang.items()}

    base_rss = psutil.Process().memory_info().rss
    mem = MemSampler()
    t_load0 = time.perf_counter()
    maker = MAKERS[spec["engine"]]
    run, info = maker(spec)
    load_s = time.perf_counter() - t_load0
    loaded_rss = psutil.Process().memory_info().rss
    nth = spec.get("threads", THREADS)
    print(f"[{args.model}] loaded in {load_s:.1f}s arch={info.get('arch') or info.get('engine') or ''} rss={loaded_rss/1e6:.0f}MB threads={nth}", flush=True)

    result = {
        "id": args.model,
        "spec": spec,
        "threads": nth,
        "pilot": args.pilot or None,
        "system": {
            "cpu": "Intel Core i5-12450H (8C/12T)", "ram_gb": 24, "gpu": "RTX 2050 4GB (unused)",
            "threads": THREADS, "python": platform.python_version(), "os": platform.platform(),
        },
        "load_s": round(load_s, 2),
        "mem_base_mb": round(base_rss / 1e6, 1),
        "mem_loaded_mb": round((loaded_rss - base_rss) / 1e6, 1),
        "adapter_info": info,
        "langs": {},
    }
    if args.skip_load and out_path.exists():
        result["langs"] = json.loads(out_path.read_text(encoding="utf-8")).get("langs", {})

    for lang in langs:
        clips = clips_by_lang[lang]
        pcms = pcm_by_lang[lang]
        # warm-up on first clip (not measured)
        try:
            run(clips[0], lang, pcms[0])
        except Exception:
            print(f"[{args.model}] warmup failed:\n{traceback.format_exc()}", flush=True)
            raise
        hyps, times, rows = [], [], []
        for c, pcm in zip(clips, pcms):
            t0 = time.perf_counter()
            try:
                hyp = run(c, lang, pcm)
            except Exception as e:
                hyp = ""
                print(f"[{args.model}/{lang}] clip {c['id']} failed: {e}", flush=True)
            dt = time.perf_counter() - t0
            hyps.append(hyp)
            times.append(dt)
            sc = per_clip(c["raw"], hyp, lang)
            rows.append({
                "id": c["id"], "dur": c["dur"], "ms": round(dt * 1000, 1),
                "ref": c["raw"], "hyp": hyp,
                "wer_eval": round(sc["wer_eval"], 4), "wer_light": round(sc["wer_light"], 4),
                "wer_raw": round(sc["wer_raw"], 4), "empty": sc["empty"],
            })
            print(f"  {lang} {c['id'][:8]} {c['dur']:5.1f}s {dt:5.2f}s  {hyp[:70]}", flush=True)
        corpus = corpus_scores([c["raw"] for c in clips], hyps, lang)
        audio_s = sum(c["dur"] for c in clips)
        proc_s = sum(times)
        arr = np.array(times) * 1000
        durs = np.array([c["dur"] for c in clips])
        metrics = {
            **{k: round(v, 5) if isinstance(v, float) else v for k, v in corpus.items()},
            "wer_sentence_mean": round(float(np.mean([r["wer_eval"] for r in rows])), 5),
            "empty_rate": round(float(np.mean([r["empty"] for r in rows])), 4),
            "n": len(clips), "audio_s": round(audio_s, 1), "proc_s": round(proc_s, 2),
            "rtf": round(proc_s / audio_s, 4), "rtfx": round(audio_s / proc_s, 2),
            "p50_ms": round(float(np.median(arr)), 1), "p95_ms": round(float(np.percentile(arr, 95)), 1),
            "mean_ms": round(float(np.mean(arr)), 1),
            "median_clip_rtf": round(float(np.median(arr / 1000 / durs)), 4),
        }
        result["langs"][lang] = {"metrics": metrics, "clips": rows}
        print(f"[{args.model}/{lang}] WER={metrics['wer_eval']*100:.2f}% (light {metrics['wer_light']*100:.2f}%, raw {metrics['wer_raw']*100:.2f}%) "
              f"CER={metrics['cer_eval']*100:.2f}% RTF={metrics['rtf']:.3f} RTFx={metrics['rtfx']:.1f} p50={metrics['p50_ms']:.0f}ms", flush=True)
        # save incrementally
        out_path.parent.mkdir(exist_ok=True)
        out_path.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")

    mem.stop()
    result["mem_peak_mb"] = round(mem.peak / 1e6, 1)
    result["mem_delta_peak_mb"] = round((mem.peak - base_rss) / 1e6, 1)
    out_path.parent.mkdir(exist_ok=True)
    out_path.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"[{args.model}] wrote {out_path}  peak_rss={result['mem_peak_mb']}MB", flush=True)


if __name__ == "__main__":
    main()
