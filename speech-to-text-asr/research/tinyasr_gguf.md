---
license: gpl-3.0
language:
- ar
- az
- cs
- de
- en
- es
- fa
- fr
- hi
- id
- it
- km
- mr
- ms
- pl
- pt
- ru
- sk
- tr
- uk
- ur
- uz
- zh
base_model: TelegramMessenger/TinyASR
base_model_relation: quantized
pipeline_tag: automatic-speech-recognition
library_name: audio.cpp
tags:
- gguf
- audio.cpp
- tinyasr
- zipformer
- transducer
- speech-recognition
- cpu
---

# TinyASR (23 languages): GGUF for audio.cpp

The 12 Zipformer2 packs of [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR) converted to GGUF for [audio.cpp](https://github.com/0xShug0/audio.cpp), family `tinyasr`: offline speech recognition with punctuation, 63M parameters and 39 to 55 MB in Q4_0 for each pack of 1 to 4 languages.

> Support is in the audio.cpp `main` branch since 2026-12-26 ([#1886](https://github.com/0xShug0/audio.cpp/pull/1886)) and not in a release yet: v0.9.9 is older, so build from source. Tested on CPU, CUDA, Vulkan and Metal. Known limit: Chinese word timestamps can put a whole sentence into one entry.

## Quick start

```bash
git clone --depth 1 https://github.com/0xShug0/audio.cpp
cd audio.cpp
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DAUDIOCPP_MODEL_SET=custom -DAUDIOCPP_MODELS=tinyasr
cmake --build build -j 8 --target audiocpp_cli

hf download amx-community/TinyASR-GGUF tinyasr-en-ru-uk-q4_0.gguf --local-dir .
build/bin/audiocpp_cli --task asr --family tinyasr --model tinyasr-en-ru-uk-q4_0.gguf \
  --backend cpu --threads 4 --audio speech.wav --language en
```

The language must be given and must be one of the pack's. On x86-64 with GCC or Clang `--backend-impl optimized_v1` is faster and changes a few words without a measurable change of the WER.

## Files

| File | Size | Contents |
|---|---:|---|
| `tinyasr-en-ru-uk-q4_0.gguf` | 42.7 MB | **the default**: the published 4-bit values, repacked without another quantization; tensors that do not fit ggml's blocks are Q8_0 or F16 |
| `tinyasr-en-ru-uk-q8_0.gguf` | 71.8 MB | the same values quantized again to 8 bits; no better texts, the fastest one on a Xeon with AMX and `optimized_v1` |
| `tinyasr-en-ru-uk-f16.gguf` | 129.8 MB | the same values as F16 |
| `tinyasr-en-ru-uk-f32.gguf` | 254.4 MB | the same values as F32, for checks |

The other packs, `q4_0` only:

| File | Size | Languages |
|---|---:|---|
| `tinyasr-ar-q4_0.gguf` | 52.7 MB | `ar`, and regional codes such as `ar-EG` |
| `tinyasr-en-es-it-pt-q4_0.gguf` | 41.3 MB | `en`, `es`, `it`, `pt` |
| `tinyasr-en-fa-q4_0.gguf` | 38.9 MB | `en`, `fa` |
| `tinyasr-en-km-q4_0.gguf` | 38.9 MB | `en`, `km` |
| `tinyasr-fr-de-q4_0.gguf` | 41.4 MB | `fr`, `de` |
| `tinyasr-hi-mr-ur-q4_0.gguf` | 47.7 MB | `hi`, `mr`, `ur`; `hi-Deva` and `mr-Deva` write everything in Devanagari |
| `tinyasr-id-ms-q4_0.gguf` | 41.4 MB | `id`, `ms` |
| `tinyasr-pl-cs-sk-q4_0.gguf` | 44.3 MB | `pl`, `cs`, `sk` |
| `tinyasr-tr-az-q4_0.gguf` | 41.4 MB | `tr`, `az` |
| `tinyasr-uz-q4_0.gguf` | 43.7 MB | `uz` (`uz-Latn`), `uz-Cyrl`, `en` |
| `tinyasr-zh-q4_0.gguf` | 55.0 MB | `zh` (`zh-Hans`), `zh-Hant` |

The other 26 packs of the original repository use another encoder (Zapformer) and are not supported.

Each file also holds the Silero VAD weights published with TinyASR. `SHA256SUMS` has the hashes. The files were replaced on 2026-12-26 with a newer model spec; the tensors are the same. The session option `tinyasr.pipeline` is now `tinyasr.pipeline_overlap`, and because the spec is stored in the GGUF, files downloaded earlier reject the new name. Without that option the earlier files work as before.

## Accuracy

FLEURS test sets, WER in percent, 4 beams, Whisper text normalization with `ё` counted as `е`:

| | en (647 clips) | ru (775) | uk (750) |
|---|---:|---:|---:|
| Published TinyASR recognizer | 7.54 | 5.89 | 6.64 |
| audio.cpp, `q4_0` | 7.46 | 5.97 | 6.69 |

The 95 % intervals of the difference include zero in all three languages. The other 20 languages were compared with the published recognizer too, on 120 to 1015 clips each, and no interval leaves out zero either; the table is in the [model documentation](https://github.com/0xShug0/audio.cpp/blob/main/docs/models/tinyasr.md).

## License and changes

The weights are under **GPL-3.0** (the TinyASR project states GPL-3.0-or-later), and so are these GGUF files; see `LICENSE`. The Silero VAD weights inside are MIT, see `LICENSE.silero-vad`.

These are modified files, converted on 2026-12-26 by amx-community. Source: `models/<pack>.tzf.gz` and `models/silero_vad.onnx.gz` of the original repository at revision [`7a22af6`](https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d), which also has the float32 checkpoint and the training files. The conversion changes the container and the storage type of the tensors, not the training. It can be repeated with [`tools/gguf/tinyasr_convert.py`](https://github.com/0xShug0/audio.cpp/blob/main/tools/gguf/tinyasr_convert.py). The license, the source revision and the source hashes are in the GGUF metadata too.

This is an unofficial conversion, not made or endorsed by the TinyASR authors.
