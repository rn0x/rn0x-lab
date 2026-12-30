---
language:
- ar
pipeline_tag: automatic-speech-recognition
library_name: onnxruntime
base_model: oddadmix/Nawah-ASR-60M-Max-Arabic
tags:
- automatic-speech-recognition
- arabic
- onnx
- transducer
- tdt
- fastconformer
- onnxruntime-web
---

# Nawah-ASR-60M-Max-Arabic — ONNX

ONNX export of [oddadmix/Nawah-ASR-60M-Max-Arabic](https://huggingface.co/oddadmix/Nawah-ASR-60M-Max-Arabic)
(62.7M-parameter Parakeet-style TDT, FastConformer encoder) for running Arabic ASR fully in the
browser with `onnxruntime-web`, or anywhere else ONNX Runtime runs.

## Files

| File | Size | |
|---|---|---|
| `encoder.int8.onnx` | 59 MB | FastConformer encoder + joint projection, dynamic int8 (MatMul/Gemm). Recommended for CPU/WASM. |
| `encoder.onnx` | 229 MB | Same, fp32. Use for WebGPU. |
| `decoder.onnx` | 8 MB | One step of the 2-layer LSTM predictor. |
| `joiner.onnx` | 1.5 MB | Additive joiner → 1024 token logits + 5 TDT duration logits. |
| `config.json` | | Feature settings, durations, blank id and the `id_to_token` table. |
| `tokenizer_bpe1024.json` | | The original 1024-unit Metaspace BPE. |

## Graphs

```
encoder   features [1, 128, T] float32  ->  encoded [1, ceil(T/8), 384]
decoder   token [1, 1] int64, h [2, 1, 320], c [2, 1, 320]  ->  pred [1, 384], h_out, c_out
joiner    enc [1, 384], pred [1, 384]  ->  logits [1, 1029]   (1024 vocab, then durations [0,1,2,3,4])
```

`features` are Kaldi fbank exactly as `torchaudio.compliance.kaldi.fbank(wav * 32768, num_mel_bins=128,
frame_length=25, frame_shift=10, window_type="povey", snip_edges=False, dither=0)` on 16 kHz mono
audio — they are **not** computed inside the graph.

Decoding is greedy TDT: start the predictor on blank (id 0); at frame `t` take the argmax token
and argmax duration; on blank advance `t` by `max(d, 1)`; on a token emit it, step the predictor
and advance by `d`, capping at 10 symbols per frame. Detokenise by concatenating `id_to_token`
and replacing `▁` with a space.

## Parity

On test clips the fp32 and int8 encoders give the identical transcript to the PyTorch reference
(fp32 encoder max abs diff 3e-4), in Python and in the browser. WER figures are those of the
[base model](https://huggingface.co/oddadmix/Nawah-ASR-60M-Max-Arabic); int8 has not been
re-scored on the full leaderboard.

## In the browser

Used by **Nawah Live**, a fully offline in-browser live transcription app (Silero VAD + live
partials, ~55× real time on 4 WASM threads with the int8 encoder).
