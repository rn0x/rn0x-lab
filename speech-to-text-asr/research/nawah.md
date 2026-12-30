---
language:
- ar
library_name: pytorch
pipeline_tag: automatic-speech-recognition
tags:
- arabic
- speech-recognition
---

# Nawah Arabic ASR 1.1-final

Arabic speech recognition: 62.7M parameters, audio in, Arabic text out. One Python file runs it,
on GPU or CPU.

No license is granted.

## Files

| file | size | |
|---|---|---|
| `transcribe.py` | 21 KB | inference: command line and Python API, no other code needed |
| `model.pt` | 251 MB | weights |
| `tokenizer.json` | 43 KB | tokenizer |
| `lm.npz` | 362 MB | language model used by the default decoding |
| `requirements.txt` | | `torch`, `torchaudio`, `tokenizers`, `numpy`, `soundfile` |

## Running it

```bash
hf download oddadmix/nawah-arabic-asr-1.1-final --local-dir nawah-1.1-final
cd nawah-1.1-final
pip install -r requirements.txt

python transcribe.py audio.wav
```

That prints the transcript. With several files it prints one `path<TAB>text` line per file:

```bash
python transcribe.py a.wav b.flac c.ogg
```

For a batch, pass a JSONL manifest and an output path. Each output line is the input line with
`pred_text` added, in the same order.

```bash
python transcribe.py --manifest clips.jsonl --out preds.jsonl
```

```json
{"audio": "/data/a.wav"}
{"audio": "/data/long_recording.wav", "t0": 12.5, "t1": 31.0}
```

`t0` / `t1` (seconds) select a span inside a file. A `duration` field is used if present and
saves opening the file to measure it.

From Python:

```python
from transcribe import ASR

asr = ASR()                                   # device="cuda" or "cpu"; picked automatically if omitted
texts = asr.transcribe(["a.wav", "b.wav"])    # list of strings, same order as the input
fast = asr.transcribe(["a.wav"], greedy=True)
```

### Decoding modes

| | command | notes |
|---|---|---|
| beam search + language model | *(default)* | most accurate; the numbers below |
| greedy | `--greedy` | several times faster, does not need `lm.npz` |

The default is beam 4, language-model weight 0.1, length bonus 1.0
(`--beam`, `--topk`, `--lm-weight`, `--len-bonus`). The language-model weight and the length bonus
interact, so change them together if at all.

### Good to know

- **Input.** Any sample rate and channel count; audio is mixed to mono and resampled to 16 kHz.
  Formats are whatever `libsndfile` reads (wav, flac, ogg, and mp3 on recent builds).
- **Long audio.** Anything longer than 45 s is cut at quiet points into pieces of at most 20 s,
  and the pieces are transcribed separately and joined. `--max-seconds 0` turns this off;
  `--chunk-seconds` sets the piece length.
- **Output.** Arabic text without diacritics. It may include light punctuation (`.` `،` `؟`) and
  Latin letters or digits where the speech has them.
- **Device.** CUDA when available, otherwise CPU; force one with `--device cpu` or `--device cuda`.
- **Batching.** Clips are sorted by length and run in batches of 8. Padding inside a batch changes
  outputs very slightly, so keep `--batch-size 8` to reproduce the numbers below exactly.

## Results

Six Arabic test sets, 46,846 clips and 60.3 hours in total, scored with the text normalisation of
the Open Universal Arabic ASR Leaderboard. Averages are unweighted means over the six sets.

**Default decoding** (beam search + language model)

| test set | clips | WER | WER, ة-folded | CER |
|---|---:|---:|---:|---:|
| SADA | 6,186 | 47.02 | 42.27 | 21.27 |
| Common Voice 18 | 10,471 | 22.94 | 17.83 | 7.19 |
| MASC clean | 8,612 | 12.21 | 9.71 | 3.51 |
| MASC noisy | 9,394 | 24.38 | 22.49 | 8.68 |
| Casablanca | 6,818 | 56.10 | 53.58 | 22.90 |
| MGB-2 | 5,365 | 17.37 | 13.61 | 6.17 |
| **Average** | | **30.00** | **26.58** | **11.62** |

**Greedy decoding** (`--greedy`)

| test set | clips | WER | WER, ة-folded | CER |
|---|---:|---:|---:|---:|
| SADA | 6,186 | 47.87 | 43.35 | 22.11 |
| Common Voice 18 | 10,471 | 23.55 | 18.51 | 7.28 |
| MASC clean | 8,612 | 12.74 | 10.47 | 3.71 |
| MASC noisy | 9,394 | 25.14 | 23.48 | 9.11 |
| Casablanca | 6,818 | 56.77 | 54.32 | 23.47 |
| MGB-2 | 5,365 | 18.46 | 14.29 | 6.81 |
| **Average** | | **30.75** | **27.40** | **12.08** |

*ة-folded* maps ة to ه and ى to ي in both the reference and the hypothesis before scoring. Arabic
transcripts differ in how they spell these word endings, so the folded column shows the error
rate with that spelling difference taken out.

Against the leaderboard as it stood on 2026-09-25 (38 systems), the default-decoding average
would place 6th by WER and 2nd by CER. These are our own measurements, not an official submission.

Accuracy depends heavily on the audio: it is strongest on clean and broadcast speech and weakest
on conversational dialect, as the table shows.
