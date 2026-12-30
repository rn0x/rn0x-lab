---
license: apache-2.0
language:
- af
- am
- ar
- as
- az
- ba
- be
- bg
- bn
- bs
- cs
- da
- de
- el
- en
- es
- et
- fa
- fi
- fr
- gu
- he
- hi
- hr
- hu
- hy
- id
- is
- it
- ja
- ka
- kk
- km
- kn
- ko
- ku
- ky
- lo
- lt
- lv
- mk
- ml
- mn
- mr
- ms
- my
- nb
- nl
- nn
- or
- pa
- pl
- pt
- ro
- ru
- si
- sk
- sl
- sq
- sr
- sv
- ta
- te
- tg
- th
- tk
- tr
- tt
- uk
- ur
- uz
- vi
- yue
- zh
base_model: TelegramMessenger/TinyASR
base_model_relation: quantized
pipeline_tag: automatic-speech-recognition
library_name: transcribe.cpp
tags:
- gguf
- transcribe.cpp
- tinyasr
---

# TinyASR GGUF (Apache-2.0)

GGUF conversions of the official Apache-2.0 [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR) weights, covering all 38 official language packs (75 languages and script variants).

Source revision: `0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239`.

Conversion uses an extended version of `audio.cpp`'s `tools/gguf/tinyasr_convert.py` that also handles the Zapformer packs, with Q4_0 storage and license/provenance metadata updated to Apache-2.0. Conversion changes only the container and storage encoding; the weights were not retrained.

## Fixed-precision presets (`en-es-it-pt`)

The reference and fixed-precision run below is produced with the upstream
`transcribe.cpp` TinyASR port and its quantization policy from the same
official source revision. These files use the upstream ASR-only GGUF layout
(771 tensors); the earlier 38 `q4_0` packs keep the original `audio.cpp`
container and are unchanged.

| File | Preset | Size |
|---|---|---|
| `tinyasr-en-es-it-pt-f32.gguf` | F32 reference | 236 MB |
| `tinyasr-en-es-it-pt-f16.gguf` | F16 | 120 MB |
| `tinyasr-en-es-it-pt-q8_0.gguf` | Q8_0 | 67 MB |
| `tinyasr-en-es-it-pt-q6_k.gguf` | Q6_K | 58 MB |
| `tinyasr-en-es-it-pt-q5_k_m.gguf` | Q5_K_M | 56 MB |
| `tinyasr-en-es-it-pt-q4_k_m.gguf` | Q4_K_M | 53 MB |

Example:

```bash
transcribe-cli -q -m tinyasr-en-es-it-pt-q4_k_m.gguf samples/jfk.wav
```

## Files

| File | Pack | Languages |
|---|---|---|
| `tinyasr-am-q4_0.gguf` | am | am |
| `tinyasr-ar-q4_0.gguf` | ar | ar |
| `tinyasr-be-q4_0.gguf` | be | be |
| `tinyasr-bg-sr-hr-bs-sl-mk-q4_0.gguf` | bg-sr-hr-bs-sl-mk | bg, sr, sr-latn, hr, bs, sl, mk |
| `tinyasr-bn-q4_0.gguf` | bn | bn |
| `tinyasr-el-q4_0.gguf` | el | el |
| `tinyasr-en-es-it-pt-q4_0.gguf` | en-es-it-pt | en, es, it, pt |
| `tinyasr-en-fa-q4_0.gguf` | en-fa | en, fa |
| `tinyasr-en-km-q4_0.gguf` | en-km | en, km |
| `tinyasr-en-ru-uk-q4_0.gguf` | en-ru-uk | en, ru, uk |
| `tinyasr-fa-q4_0.gguf` | fa | fa |
| `tinyasr-fr-de-q4_0.gguf` | fr-de | fr, de |
| `tinyasr-gu-bn-pa-si-or-as-q4_0.gguf` | gu-bn-pa-si-or-as | gu, bn, pa, si, or, as |
| `tinyasr-he-q4_0.gguf` | he | he |
| `tinyasr-hi-mr-ur-q4_0.gguf` | hi-mr-ur | hi, mr, ur |
| `tinyasr-hu-fi-et-q4_0.gguf` | hu-fi-et | hu, fi, et |
| `tinyasr-id-ms-q4_0.gguf` | id-ms | id, ms |
| `tinyasr-ja-q4_0.gguf` | ja | ja |
| `tinyasr-ka-hy-q4_0.gguf` | ka-hy | ka, hy |
| `tinyasr-kk-ky-q4_0.gguf` | kk-ky | kk, ky |
| `tinyasr-ko-q4_0.gguf` | ko | ko |
| `tinyasr-ku-q4_0.gguf` | ku | ku |
| `tinyasr-lt-lv-q4_0.gguf` | lt-lv | lt, lv |
| `tinyasr-mn-q4_0.gguf` | mn | mn |
| `tinyasr-my-q4_0.gguf` | my | my |
| `tinyasr-nl-sv-no-da-is-af-q4_0.gguf` | nl-sv-no-da-is-af | nl, sv, nb, nn, da, is, af |
| `tinyasr-pl-cs-sk-q4_0.gguf` | pl-cs-sk | pl, cs, sk |
| `tinyasr-ro-sq-q4_0.gguf` | ro-sq | ro, sq |
| `tinyasr-ta-te-kn-ml-q4_0.gguf` | ta-te-kn-ml | ta, te, kn, ml |
| `tinyasr-tg-q4_0.gguf` | tg | tg |
| `tinyasr-th-lo-q4_0.gguf` | th-lo | th, lo |
| `tinyasr-tk-q4_0.gguf` | tk | tk |
| `tinyasr-tr-az-q4_0.gguf` | tr-az | tr, az |
| `tinyasr-tt-ba-q4_0.gguf` | tt-ba | tt, ba |
| `tinyasr-uz-q4_0.gguf` | uz | en, uz |
| `tinyasr-vi-q4_0.gguf` | vi | vi |
| `tinyasr-yue-q4_0.gguf` | yue | yue |
| `tinyasr-zh-q4_0.gguf` | zh | zh |

`SHA256SUMS` holds the converted GGUF digests; `SOURCE_SHA256SUMS` holds the official source pack digests.

## Language lookup

`manifest.json` is the machine-readable index. Use this table to find the pack
for a language; most packs have only `Q4_0`, while `en-es-it-pt` also has the
upstream fixed-precision presets.

| Language | Pack(s) | Fixed-precision packs |
|---|---|---|
| `af` | `nl-sv-no-da-is-af` | — |
| `am` | `am` | — |
| `ar` | `ar` | — |
| `as` | `gu-bn-pa-si-or-as` | — |
| `az` | `tr-az` | — |
| `ba` | `tt-ba` | — |
| `be` | `be` | — |
| `bg` | `bg-sr-hr-bs-sl-mk` | — |
| `bn` | `bn`, `gu-bn-pa-si-or-as` | — |
| `bs` | `bg-sr-hr-bs-sl-mk` | — |
| `cs` | `pl-cs-sk` | — |
| `da` | `nl-sv-no-da-is-af` | — |
| `de` | `fr-de` | — |
| `el` | `el` | — |
| `en` | `en-es-it-pt`, `en-fa`, `en-km`, `en-ru-uk`, `uz` | `en-es-it-pt` |
| `es` | `en-es-it-pt` | `en-es-it-pt` |
| `et` | `hu-fi-et` | — |
| `fa` | `en-fa`, `fa` | — |
| `fi` | `hu-fi-et` | — |
| `fr` | `fr-de` | — |
| `gu` | `gu-bn-pa-si-or-as` | — |
| `he` | `he` | — |
| `hi` | `hi-mr-ur` | — |
| `hr` | `bg-sr-hr-bs-sl-mk` | — |
| `hu` | `hu-fi-et` | — |
| `hy` | `ka-hy` | — |
| `id` | `id-ms` | — |
| `is` | `nl-sv-no-da-is-af` | — |
| `it` | `en-es-it-pt` | `en-es-it-pt` |
| `ja` | `ja` | — |
| `ka` | `ka-hy` | — |
| `kk` | `kk-ky` | — |
| `km` | `en-km` | — |
| `kn` | `ta-te-kn-ml` | — |
| `ko` | `ko` | — |
| `ku` | `ku` | — |
| `ky` | `kk-ky` | — |
| `lo` | `th-lo` | — |
| `lt` | `lt-lv` | — |
| `lv` | `lt-lv` | — |
| `mk` | `bg-sr-hr-bs-sl-mk` | — |
| `ml` | `ta-te-kn-ml` | — |
| `mn` | `mn` | — |
| `mr` | `hi-mr-ur` | — |
| `ms` | `id-ms` | — |
| `my` | `my` | — |
| `nb` | `nl-sv-no-da-is-af` | — |
| `nl` | `nl-sv-no-da-is-af` | — |
| `nn` | `nl-sv-no-da-is-af` | — |
| `or` | `gu-bn-pa-si-or-as` | — |
| `pa` | `gu-bn-pa-si-or-as` | — |
| `pl` | `pl-cs-sk` | — |
| `pt` | `en-es-it-pt` | `en-es-it-pt` |
| `ro` | `ro-sq` | — |
| `ru` | `en-ru-uk` | — |
| `si` | `gu-bn-pa-si-or-as` | — |
| `sk` | `pl-cs-sk` | — |
| `sl` | `bg-sr-hr-bs-sl-mk` | — |
| `sq` | `ro-sq` | — |
| `sr` | `bg-sr-hr-bs-sl-mk` | — |
| `sr-latn` | `bg-sr-hr-bs-sl-mk` | — |
| `sv` | `nl-sv-no-da-is-af` | — |
| `ta` | `ta-te-kn-ml` | — |
| `te` | `ta-te-kn-ml` | — |
| `tg` | `tg` | — |
| `th` | `th-lo` | — |
| `tk` | `tk` | — |
| `tr` | `tr-az` | — |
| `tt` | `tt-ba` | — |
| `uk` | `en-ru-uk` | — |
| `ur` | `hi-mr-ur` | — |
| `uz` | `uz` | — |
| `vi` | `vi` | — |
| `yue` | `yue` | — |
| `zh` | `zh` | — |

A language can appear in several packs (for example English); choose the pack
that covers the rest of your audio, or use the pack-specific file. A single
GGUF cannot represent all 38 packs because their tokenizers, vocabularies, and
encoder checkpoints differ.


## Validation

`en-es-it-pt` on FLEURS English test (647 utterances), `transcribe-cli`
CPU, batch size 8, greedy decode, ITN off, engine `4c4eae29`:

| Preset | WER | 95% CI |
|---|---:|---|
| Reference oracle (author runtime, F32) | 8.96% | 8.21–9.75% |
| F32 | 8.63% | 7.98–9.35% |
| F16 | 8.64% | 7.99–9.36% |
| Q8_0 | 8.57% | 7.92–9.29% |
| Q6_K | 8.61% | 7.96–9.32% |
| Q5_K_M | 8.58% | 7.94–9.28% |
| Q4_K_M | 8.66% | 8.00–9.38% |

Quantized text can still differ from F32 in punctuation and casing without
moving WER; see the upstream transcribe.cpp TinyASR porting report for the
per-preset text-diff counts.

## License

TinyASR code and official model weights are Apache-2.0 (`LICENSE`); the TinyASR author publicly confirmed free Apache-2.0 use on Dec 29, 2026. The original `q4_0` packs embed Silero VAD weights under MIT (from `snakers4/silero-vad`); the upstream fixed-precision presets are ASR-only.

`SHA256SUMS` covers all GGUF files in this repository, including both the original `q4_0` packs and the fixed-precision presets.
