---
language:
- ar
- arb
- afb
- ars
- acw
- arz
- apc
- ary
- arq
- mey
- ayn
- acq
- acm
license: cc-by-nc-4.0
library_name: transformers
pipeline_tag: automatic-speech-recognition
tags:
- arabic
- asr
- stt
- speech-to-text
- speech-recognition
- automatic-speech-recognition
- arabic-asr
- transcription
- arabic-dialects
- modern-standard-arabic
- msa
- gulf-arabic
- emirati-arabic
- saudi-arabic
- egyptian-arabic
- levantine-arabic
- maghrebi-arabic
- darija
- iraqi-arabic
- yemeni-arabic
- code-switching
- word-timestamps
- encoder-decoder
- ctc
- sirocco
metrics:
- wer
- cer
model-index:
- name: "Sirocco-ASR-v1"
  results:
  - task:
      type: automatic-speech-recognition
      name: Automatic Speech Recognition
    dataset:
      name: Open Universal Arabic ASR Leaderboard, average of its six test sets
      type: open_universal_arabic_asr_leaderboard
    metrics:
    - type: wer
      value: 19.35
      name: WER
    - type: cer
      value: 6.91
      name: CER
    source:
      name: Open Universal Arabic ASR Leaderboard evaluation script, run by the authors
      url: https://github.com/Natural-Language-Processing-Elm/open_universal_arabic_asr_leaderboard
  - task:
      type: automatic-speech-recognition
      name: Automatic Speech Recognition
    dataset:
      name: SADA 2022 (test)
      type: sada2022
      split: test
    metrics:
    - type: wer
      value: 26.21
      name: WER
    - type: cer
      value: 12.73
      name: CER
    source:
      name: Open Universal Arabic ASR Leaderboard evaluation script, run by the authors
      url: https://github.com/Natural-Language-Processing-Elm/open_universal_arabic_asr_leaderboard
  - task:
      type: automatic-speech-recognition
      name: Automatic Speech Recognition
    dataset:
      name: Common Voice 18.0, Arabic (test)
      type: common_voice_18_0
      split: test
    metrics:
    - type: wer
      value: 4.92
      name: WER
    - type: cer
      value: 1.44
      name: CER
    source:
      name: Open Universal Arabic ASR Leaderboard evaluation script, run by the authors
      url: https://github.com/Natural-Language-Processing-Elm/open_universal_arabic_asr_leaderboard
  - task:
      type: automatic-speech-recognition
      name: Automatic Speech Recognition
    dataset:
      name: MASC (clean test)
      type: pain/MASC
      split: test
    metrics:
    - type: wer
      value: 14.81
      name: WER
    - type: cer
      value: 3.35
      name: CER
    source:
      name: Open Universal Arabic ASR Leaderboard evaluation script, run by the authors
      url: https://github.com/Natural-Language-Processing-Elm/open_universal_arabic_asr_leaderboard
  - task:
      type: automatic-speech-recognition
      name: Automatic Speech Recognition
    dataset:
      name: MASC (noisy test)
      type: pain/MASC
      split: test
    metrics:
    - type: wer
      value: 22.22
      name: WER
    - type: cer
      value: 6.25
      name: CER
    source:
      name: Open Universal Arabic ASR Leaderboard evaluation script, run by the authors
      url: https://github.com/Natural-Language-Processing-Elm/open_universal_arabic_asr_leaderboard
  - task:
      type: automatic-speech-recognition
      name: Automatic Speech Recognition
    dataset:
      name: MGB-2 (test)
      type: mgb2
      split: test
    metrics:
    - type: wer
      value: 7.40
      name: WER
    - type: cer
      value: 3.01
      name: CER
    source:
      name: Open Universal Arabic ASR Leaderboard evaluation script, run by the authors
      url: https://github.com/Natural-Language-Processing-Elm/open_universal_arabic_asr_leaderboard
  - task:
      type: automatic-speech-recognition
      name: Automatic Speech Recognition
    dataset:
      name: Casablanca (test)
      type: UBC-NLP/Casablanca
      split: test
    metrics:
    - type: wer
      value: 40.57
      name: WER
    - type: cer
      value: 14.67
      name: CER
    source:
      name: Open Universal Arabic ASR Leaderboard evaluation script, run by the authors
      url: https://github.com/Natural-Language-Processing-Elm/open_universal_arabic_asr_leaderboard
  - task:
      type: automatic-speech-recognition
      name: Automatic Speech Recognition
    dataset:
      name: FLEURS, Arabic (test)
      type: google/fleurs
      config: ar_eg
      split: test
    metrics:
    - type: wer
      value: 5.81
      name: WER
    - type: cer
      value: 3.54
      name: CER
    source:
      name: Open Universal Arabic ASR Leaderboard evaluation script, run by the authors (FLEURS is outside the leaderboard's six sets)
      url: https://github.com/Natural-Language-Processing-Elm/open_universal_arabic_asr_leaderboard
---

<p align="center">
<img class="dark:hidden" src="assets/banner.png" alt="ai71. Sirocco-ASR-v1: speech recognition for Arabic, as it is spoken. Arabic, the way we speak it. العربية كما نتكلّمها. Speech to text" width="100%">
<img class="hidden dark:block" src="assets/banner_dark.png" alt="ai71. Sirocco-ASR-v1: speech recognition for Arabic, as it is spoken. Arabic, the way we speak it. العربية كما نتكلّمها. Speech to text" width="100%">
</p>

<p align="center">
<a href="https://huggingface.co/spaces/hugging-apps/sirocco-asr-v1"><img class="dark:hidden" src="https://huggingface.co/datasets/huggingface/badges/resolve/main/open-in-hf-spaces-xl-dark.svg" alt="Open the Sirocco-ASR-v1 demo in Hugging Face Spaces"><img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/badges/resolve/main/open-in-hf-spaces-xl.svg" alt="Open the Sirocco-ASR-v1 demo in Hugging Face Spaces"></a>
</p>

<p align="center">🎙️ <b>Try it in your browser:</b> upload a file or record from your microphone.</p>

# Sirocco-ASR-v1

**Sirocco-ASR-v1 is a 2.1-billion-parameter speech-to-text model for Arabic, released with open weights under CC BY-NC 4.0.** On the six test sets of the [Open Universal Arabic ASR Leaderboard](https://huggingface.co/spaces/elmresearchcenter/open_universal_arabic_asr_leaderboard) it averages 19.35% word error rate, the lowest of the twelve systems we compared, four commercial services among them.

It is a [fine-tuned](#licence-and-base-model) encoder-decoder with an added CTC head that transcribes Modern Standard Arabic and six dialect groups without being told the dialect, and writes punctuated text, with optional word timestamps and a confidence score. It works on recorded audio, not on a live stream.

**Sirocco** is ai71's new family of audio models, and Sirocco-ASR-v1 is its first member. A sirocco is the warm wind that crosses the Mediterranean from the Sahara; the word comes from Arabic.

| | |
|---|---|
| **Speech covered** | Modern Standard Arabic and six dialect groups: Gulf, Egyptian, Levantine, Maghrebi, Yemeni and Iraqi (no separate Iraqi result). English and French words inside Arabic speech |
| **Input** | 16 kHz audio (other rates are converted); up to 35 seconds in one pass, longer recordings split at quiet points |
| **Output** | Punctuated Arabic text, without diacritics. Optional: numbers as digits, more Latin script, word timestamps, a confidence score |
| **Licence** | CC BY-NC 4.0 (non-commercial use); for commercial use, write to [contact@ai71.ai](mailto:contact@ai71.ai) |

<p align="center">
<img class="dark:hidden" src="assets/at_a_glance.png" alt="19.35% average word error rate on the six test sets of the Open Universal Arabic ASR Leaderboard; 6.91% average character error rate on the same sets; the lowest averages of the 12 systems we compared, 8 open-weights models and 4 commercial services, as of 8 December 2026; about 36,000 hours of Arabic speech in our fine-tuning data, none of it from the leaderboard's datasets" width="100%">
<img class="hidden dark:block" src="assets/at_a_glance_dark.png" alt="19.35% average word error rate on the six test sets of the Open Universal Arabic ASR Leaderboard; 6.91% average character error rate on the same sets; the lowest averages of the 12 systems we compared, 8 open-weights models and 4 commercial services, as of 8 December 2026; about 36,000 hours of Arabic speech in our fine-tuning data, none of it from the leaderboard's datasets" width="100%">
</p>

[Quick start](#quick-start) · [Results](#results) · [By dialect](#results-by-dialect) · [Beyond the average](#beyond-the-average) · [What it can do](#what-it-can-do) · [Serving](#serving) · [How it was built](#how-it-was-built) · [Intended use](#intended-use) · [Limitations](#limitations-and-what-comes-next) · [Licence](#licence-and-base-model) · [Citation](#citation)

## Highlights

- **19.35% average WER on the leaderboard's six test sets**, and 6.91% CER, scored with the leaderboard's script. The 40 other models listed there on 30 November 2026 start at 22.82% and 8.31%. The leaderboard's maintainers ran this repository's files themselves and reported 19.34% and 6.91% (26 November 2026).
- **The lowest average of twelve systems, four of them commercial services.** On the same clips, Microsoft MAI-Transcribe-2, ElevenLabs Scribe v3, OpenAI GPT-Transcribe and Google Gemini 3.5 Transcribe average 20.70% to 24.30% WER (our runs, November 2026).
- **Dialects, not only standard Arabic.** Of the eight open-weights models we ran, Sirocco-ASR-v1 has the lowest WER in four of five dialect groups and on Modern Standard Arabic, and the lowest CER in all of them.
- **43.3% of the test clips have no word error** (29.5 to 40.7% for the eleven other systems we ran), and 14.3% have half the words wrong or more (15.7 to 32.2%).
- **Self-trained with [convention tags](#how-it-was-built), on data kept apart from the benchmark.** An earlier model of ours transcribed part of the training speech, and none of the leaderboard's data is in our training data for either model.

## Quick start

To try the model before you install anything, open the [demo](https://huggingface.co/spaces/hugging-apps/sirocco-asr-v1).

```bash
pip install torch "transformers==5.14.1" librosa soundfile julius
```

```python
from transformers import AutoModelForSpeechSeq2Seq

model = AutoModelForSpeechSeq2Seq.from_pretrained(
    "AI71ai/Sirocco-ASR-v1", trust_remote_code=True
).to("cuda")

print(model.transcribe("audio.wav"))               # one file
print(model.transcribe(["a.wav", "b.flac"]))       # several files, decoded in batches
print(model.transcribe("audio.wav", digits=True))  # numbers as digits
print(model.transcribe("audio.wav", latin=True))   # more foreign words in Latin letters

out = model.transcribe("audio.wav", word_timestamps=True, confidence=True)
print(out["text"], out["confidence"])              # the same text, a score from 0 to 1
print(out["words"][0])                             # word, start and end in seconds
```

Or as a pipeline:

```python
from transformers import pipeline

asr = pipeline(
    "automatic-speech-recognition", model="AI71ai/Sirocco-ASR-v1",
    trust_remote_code=True, device="cuda",
)
print(asr("audio.wav")["text"])
```

<details>
<summary><b>Input, output and loading details</b></summary>

- **Checked with:** Python 3.12, PyTorch 2.11, transformers 5.14.1 and 5.23.0.
- **Input:** a file path (any format soundfile reads), a 16 kHz mono array of floats between -1 and 1, or a dict with `array` and `sampling_rate`. Other sampling rates are converted to 16 kHz, 8 kHz telephone recordings included; no test set on this card is a telephone corpus, though SADA includes callers on the phone. A stereo file is averaged into one channel. An integer array is not rescaled: divide 16-bit samples by 32768 first. Audio up to 35 seconds is decoded in one piece; longer audio is split at quiet points and decoded with plain beam search.
- **Output:** Arabic text with punctuation and without diacritics, numbers as words unless `digits=True`. An input of up to 35 seconds without speech usually gives an empty string (16 of 18 synthetic recordings in our test); a longer one can come back as invented words (see [Limitations](#limitations-and-what-comes-next)). With `word_timestamps=True` or `confidence=True` the result is a dict with `text`; `word_timestamps=True` adds `words` and `confidence=True` adds `confidence`.
- **Best input:** one utterance or one passage per input, cut at pauses. A long recording can also be cut at quiet points into pieces of up to 35 seconds and passed as a list: every piece then goes through the model's full decoder and gets a confidence score.
- **`trust_remote_code=True`** runs `modeling_hybrid.py` from this repository, our reimplementation of the decoder behind the results on this card, and, with `pipeline()`, also `pipeline_hybrid.py`; no other file runs as remote code. Without it, transformers loads only the encoder and the attention decoder, warns that the CTC head's weights are unused, and `generate()` gives plain beam search or greedy decoding, which is not the decoder behind the results.
- **Precision, device and batches:** the model loads in bfloat16, and a GPU is recommended. `transcribe([...])` decodes a list in batches of 16; a smaller `batch_size` needs less GPU memory. On CPU, add `dtype=torch.float32` to `from_pretrained` (after `import torch`) and leave out `.to("cuda")`; it is slow (about 4 seconds of audio per second on 16 threads in our test), and a few transcripts can differ from the GPU's.
- **Pipeline:** the optional settings work there too, for example `asr("audio.wav", digits=True, latin=True)`. `asr("audio.wav", return_timestamps="word")` returns the words as `chunks`, and `confidence=True` adds the score. With either of these two and several inputs in one call (a list, a generator or a dataset), leave the pipeline's `batch_size` at 1: a larger value raises a TypeError. For many files with word timestamps or a confidence score, call `model.transcribe([...])`, which batches them itself.
- **Serving:** see [Serving](#serving) for the OpenAI-compatible server and for vLLM.
- **Files:** `model.safetensors` (one file of 4.3 GB: the encoder and decoder in bfloat16, the CTC head in float32), `modeling_hybrid.py` (the model class and its `transcribe()`), `pipeline_hybrid.py` (the pipeline), `server.py` (the server), `handler.py` and `requirements.txt` (managed endpoints).

</details>

## Results

<p align="center">
<img class="dark:hidden" src="assets/results_average.png" alt="Average WER on the leaderboard's six test sets for 12 systems. Sirocco-ASR-v1: 19.35. The seven other open-weights models: 22.83 to 36.89. The four commercial services: 20.70 to 24.30. All run by ai71 between July and December 2026" width="100%">
<img class="hidden dark:block" src="assets/results_average_dark.png" alt="Average WER on the leaderboard's six test sets for 12 systems. Sirocco-ASR-v1: 19.35. The seven other open-weights models: 22.83 to 36.89. The four commercial services: 20.70 to 24.30. All run by ai71 between July and December 2026" width="100%">
</p>

| WER (%) | Sirocco-ASR-v1 | Lowest of the other open-weights models compared | Lowest of the four commercial services |
|---|---|---|---|
| **Average of the six sets** | **19.35** | **22.83 Jais-ASR** | **20.70 MAI-Transcribe-2** |
| **Average, Mistral AI's normaliser** | **16.22** | **19.16 Sygma-ASR-Arabic** | **17.44 MAI-Transcribe-2** |
| SADA | 26.21 | 28.84 Audar-ASR-V1-Turbo | **24.49** MAI-Transcribe-2 |
| Common Voice 18 | **4.92** | 5.27 Sygma-ASR-Arabic | 6.53 MAI-Transcribe-2 |
| MASC clean | 14.81 | 15.97 Sygma-ASR-Arabic | **14.65** ≈ Gemini 3.5 Transcribe |
| MASC noisy | **22.22** | 25.12 Sygma-ASR-Arabic | 22.45 ≈ Gemini 3.5 Transcribe |
| MGB-2 | **7.40** | 9.63 Jais-ASR | 10.36 GPT-Transcribe |
| Casablanca | 40.57 | 44.84 Sygma-ASR-Arabic | **40.45** ≈ MAI-Transcribe-2 |
| FLEURS Arabic · outside the leaderboard | 5.81 | 4.78 cohere-transcribe-arabic-07-2026 (base model) | **4.03** Gemini 3.5 Transcribe |

The two averages are in bold throughout; in the other rows, bold: lowest of the systems compared. ≈: level with Sirocco-ASR-v1 (the clip-level 95% interval of the difference includes zero; six sets only).

- **Measured by us**, July to December 2026: every system on the [leaderboard](https://huggingface.co/spaces/elmresearchcenter/open_universal_arabic_asr_leaderboard)'s 46,757 clips, scored with its script ([`eval.py`](https://github.com/Natural-Language-Processing-Elm/open_universal_arabic_asr_leaderboard/blob/8fce8595b49057c98bafc2ba41b69c331cb5176e/eval.py), version of 27 July 2026); Sirocco-ASR-v1 on 11 November 2026, at its default settings.
- **Second scoring** (16.22% WER and 6.24% CER): the same transcripts and references under Mistral AI's normaliser ([`normalization.py`](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-Arabic/blob/7c60cf2acb1ceb823efe937ddbc88e5e7b6e7dc2/normalization.py), revision 7c60cf2), which accepts more spelling variants.
- **Number format:** the six sets' references spell numbers out (all but four), as Sirocco-ASR-v1 does by default, and eight other systems write digits in 1.0% to 3.7% of their transcripts, which count as errors. On clips without such digits Sirocco-ASR-v1 keeps the lowest average; its gap to MAI-Transcribe-2, the closest, is 0.77 points instead of 1.35.
- **FLEURS Arabic** (428 clips): 5.81% WER by default; seven systems are lower, the base model among them. Its references write digits in 55 clips, where the default output writes words: `digits=True` gives 4.72%, and three services stay lower.
- **MASC:** one model outside the twelve, listed on 30 November 2026 with a 30.67% average, is lower on both sets (8.66 and 19.01).

<details>
<summary><b>Exact figures: WER / CER (%) per test set, under both scorings</b></summary>

**Scored with the leaderboard's script.** Every row is our own run, scored with the script's version of 27 July 2026; "Listed average" is the leaderboard's own figure on 30 November 2026. Sirocco-ASR-v1 was not listed on that date. In each column but "Listed average", the lowest WER and the lowest CER are in bold.

| System | Average | SADA | Common Voice 18 | MASC clean | MASC noisy | MGB-2 | Casablanca | FLEURS Arabic (outside the six) | Listed average |
|---|---|---|---|---|---|---|---|---|---|
| *Open weights* | | | | | | | | | |
| **Sirocco-ASR-v1** | **19.35** / **6.91** | 26.21 / 12.73 | **4.92** / **1.44** | 14.81 / **3.35** | **22.22** / **6.25** | **7.40** / **3.01** | 40.57 / **14.67** | 5.81 / 3.54 | |
| IFM/Jais-ASR | 22.83 / 8.34 | 30.88 / 14.36 | 8.55 / 2.67 | 16.14 / 3.76 | 25.45 / 7.50 | 9.63 / 3.96 | 46.36 / 17.80 | 7.11 / 3.96 | 22.82 / 8.31 |
| abedbanna/Sygma-ASR-Arabic | 23.06 / 9.52 | 33.64 / 17.53 | 5.27 / 1.58 | 15.97 / 5.11 | 25.12 / 9.12 | 13.54 / 6.32 | 44.84 / 17.44 | 4.81 / 2.12 | 23.01 / 9.52 |
| audarai/Audar-ASR-V1-Turbo | 23.17 / 9.15 | 28.84 / 13.28 | 8.11 / 2.47 | 16.77 / 5.33 | 27.28 / 9.83 | 11.11 / 5.67 | 46.90 / 18.28 | 6.47 / 2.80 | 23.17 / 9.23 |
| CohereLabs/cohere-transcribe-arabic-07-2026 (base model) | 24.40 / 11.76 | 37.67 / 24.69 | 5.36 / 1.59 | 16.43 / 5.67 | 25.71 / 9.75 | 15.35 / 8.46 | 45.84 / 20.39 | 4.78 / 2.18 | 24.19 / 11.46 |
| mistralai/Voxtral-Mini-4B-Realtime-Arabic ‖ | 26.86 / 11.39 | 35.74 / 19.64 | 12.74 / 4.14 | 18.69 / 5.62 | 29.86 / 10.54 | 13.38 / 6.33 | 50.73 / 22.06 | 7.72 / 3.15 | not listed |
| omnilingual-asr/omniASR_LLM_7B | 26.50 / 12.30 | 40.84 / 24.95 | 8.17 / 2.66 | 16.65 / 5.44 | 28.11 / 10.47 | 12.64 / 6.91 | 52.60 / 23.38 | 5.53 / 2.22 | 28.32 / 12.52 |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | 36.89 / 20.33 | 57.48 / 38.93 | 12.35 / 4.74 | 24.34 / 9.83 | 39.16 / 18.29 | 14.03 / 6.22 | 73.98 / 43.96 | 7.45 / 4.15 | 37.55 / 20.80 |
| *Commercial services* | | | | | | | | | |
| Microsoft MAI-Transcribe-2 | 20.70 / 7.98 | **24.49** / **11.05** | 6.53 / 2.19 | 16.14 / 4.97 | 24.14 / 7.90 | 12.45 / 6.75 | **40.45** / 14.99 | 4.28 / **1.92** | not listed |
| ElevenLabs Scribe v3 ‡ | 23.36 / 9.54 | 31.42 / 16.00 | 6.78 / 2.44 | 16.14 / 4.03 | 26.44 / 9.16 | 12.41 / 5.94 | 46.99 / 19.65 | 4.33 / 2.08 | not listed |
| OpenAI GPT-Transcribe | 23.79 / 10.61 | 34.65 / 20.21 | 7.80 / 2.46 | 16.52 / 4.48 | 25.69 / 8.58 | 10.36 / 5.23 | 47.74 / 22.69 | 5.38 / 2.53 | not listed |
| Google Gemini 3.5 Transcribe ¶ | 24.30 / 10.69 | 37.94 / 19.65 | 8.48 / 2.82 | **14.65** / 4.62 | 22.45 / 7.74 | 14.51 / 6.43 | 47.75 / 22.88 | **4.03** / 1.95 | not listed |

**Second scoring: Mistral AI's normaliser.** The same transcripts and references, with [`normalization.py`](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-Arabic/blob/7c60cf2acb1ceb823efe937ddbc88e5e7b6e7dc2/normalization.py) in place of the leaderboard script's normalisation and the same error counting. Mistral AI published the file with Voxtral-Mini-4B-Realtime-Arabic and co-developed it with Morocco's MTNRA; it is used unchanged (revision 7c60cf2, 12 October 2026). It is a different policy, not a looser copy of the leaderboard's script: it folds more spelling variants (final ة and ه‎, ذ and د‎, ث and ت, split clitics, Darija and loanword spellings) and turns some spoken numbers into digits (compound ones only in part), but it does not attach a free-standing و to the next word, as the leaderboard's script does. So a figure can also rise: Casablanca does for five of the twelve systems. MASC moves most (MASC clean falls by 6.3 to 8.7 points for every system): its 18,006 references never write ة, and the leaderboard's script does not treat ة and ه alike. Figures under the two scorings are not comparable with each other. Mistral AI reports CER with it; the WER figures are ours.

| System | Average | SADA | Common Voice 18 | MASC clean | MASC noisy | MGB-2 | Casablanca | FLEURS Arabic (outside the six) |
|---|---|---|---|---|---|---|---|---|
| *Open weights* | | | | | | | | |
| **Sirocco-ASR-v1** | **16.22** / **6.24** | 25.73 / 12.70 | **4.86** / **1.36** | **6.54** / **1.61** | **12.74** / **4.36** | **6.93** / **2.99** | **40.52** / **14.42** | 5.02 / 2.55 |
| IFM/Jais-ASR | 19.74 / 7.69 | 30.38 / 14.35 | 8.47 / 2.60 | 7.87 / 2.03 | 16.03 / 5.60 | 9.15 / 3.94 | 46.55 / 17.63 | 6.42 / 3.02 |
| abedbanna/Sygma-ASR-Arabic | 19.16 / 8.46 | 31.21 / 16.99 | 5.09 / 1.48 | 7.26 / 2.77 | 15.72 / 6.73 | 11.69 / 5.60 | 44.01 / 17.16 | 4.44 / 1.99 |
| audarai/Audar-ASR-V1-Turbo | 19.98 / 8.16 | 28.41 / 13.25 | 7.96 / 2.37 | 8.19 / 3.00 | 17.91 / 7.41 | 10.35 / 4.85 | 47.06 / 18.11 | 6.26 / 2.55 |
| CohereLabs/cohere-transcribe-arabic-07-2026 (base model) | 20.63 / 10.70 | 35.54 / 24.22 | 5.17 / 1.49 | 7.75 / 3.32 | 16.38 / 7.37 | 13.46 / 7.64 | 45.48 / 20.13 | 4.46 / 2.06 |
| mistralai/Voxtral-Mini-4B-Realtime-Arabic ‖ | 23.57 / 10.31 | 34.98 / 19.34 | 12.49 / 3.97 | 10.49 / 3.26 | 20.73 / 8.14 | 12.30 / 5.45 | 50.45 / 21.70 | 7.32 / 3.00 |
| omnilingual-asr/omniASR_LLM_7B | 23.36 / 11.25 | 40.23 / 24.63 | 7.98 / 2.53 | 8.26 / 3.12 | 18.76 / 8.06 | 12.52 / 6.16 | 52.41 / 22.98 | 5.26 / 2.11 |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | 33.97 / 19.69 | 57.27 / 38.76 | 12.24 / 4.66 | 16.20 / 8.14 | 30.68 / 16.60 | 13.56 / 6.24 | 73.85 / 43.77 | 6.69 / 3.21 |
| *Commercial services* | | | | | | | | |
| Microsoft MAI-Transcribe-2 | 17.44 / 6.83 | **23.83** / **10.79** | 6.34 / 2.00 | 7.81 / 2.45 | 14.57 / 5.36 | 11.38 / 5.83 | 40.73 / 14.54 | 4.04 / **1.82** |
| ElevenLabs Scribe v3 ‡ | 20.44 / 8.83 | 31.49 / 15.89 | 6.72 / 2.35 | 7.83 / 2.28 | 17.40 / 7.22 | 11.90 / 5.81 | 47.29 / 19.41 | 4.07 / 1.96 |
| OpenAI GPT-Transcribe | 20.72 / 9.77 | 34.20 / 20.15 | 7.74 / 2.38 | 8.28 / 2.40 | 16.26 / 6.37 | 9.62 / 4.75 | 48.23 / 22.59 | 4.99 / 2.23 |
| Google Gemini 3.5 Transcribe ¶ | 20.58 / 9.46 | 34.77 / 18.74 | 7.78 / 2.55 | 8.40 / 2.54 | 15.72 / 5.82 | 9.75 / 4.84 | 47.03 / 22.25 | **3.75** / 1.83 |

‡ `numbers_format=words` on the six sets and the default number format on FLEURS (see the next block).

‖ A streaming model, decoded offline on whole clips (see the next block).

¶ One SADA transcript of 3,967 words adds 0.77 points to its average (see the next block).

</details>

<details>
<summary><b>How each system was run: ids, dates, settings</b></summary>

The same clips for every system: the leaderboard's clip lists for its six test sets (46,757 clips) and the FLEURS Arabic test set (428 clips, CC BY 4.0). One transcript per clip, and each set's figure comes from a single run, with no averaging over runs; where a system was run with more than one setting, the table and the notes below say which run the tables use. Every clip was answered, and an empty transcript counts as errors. Scoring: the normalisation and error counting of the leaderboard's [`eval.py`](https://github.com/Natural-Language-Processing-Elm/open_universal_arabic_asr_leaderboard/blob/8fce8595b49057c98bafc2ba41b69c331cb5176e/eval.py); for the second scoring, Mistral AI's [`normalization.py`](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-Arabic/blob/7c60cf2acb1ceb823efe937ddbc88e5e7b6e7dc2/normalization.py) in place of that normalisation, with the same error counting. Dates are UTC. The seven other open-weights models are the five with the lowest listed average on 30 November 2026 and two published in October 2026, Voxtral-Mini-4B-Realtime-Arabic and Nemotron 3.5 Transcribe; the four services are the ones we chose to run, not every Arabic speech service. We have also run other makers' models, among them earlier ones from some of the same makers; those runs are not shown, and none of them has a lower six-set average than Sirocco-ASR-v1. One of them is the listed model of the MASC note above: in our own run it has 5.42% and 17.82% on the two MASC sets.

| System | Id and access | Run | Settings |
|---|---|---|---|
| Sirocco-ASR-v1 | this repository | 11 November 2026 (FLEURS: 13 November) | our training code's decoder, which `modeling_hybrid.py` in this repository reimplements, at this repository's default settings, bfloat16, batch size 16 |
| IFM/Jais-ASR | public weights, revision `1323995` | 21 October 2026 | the leaderboard repository's recipe: greedy, up to 256 new tokens, repetition penalty 1.05 |
| abedbanna/Sygma-ASR-Arabic | public decoding code, revision `d9c4166`, on the weights of CohereLabs/cohere-transcribe-arabic-07-2026 (revision `c3e911b`) | 21 October 2026 | its own script in its default benchmark mode (8-best beam search) |
| audarai/Audar-ASR-V1-Turbo | public weights, revision `371428b` | 15 October 2026 | its card's benchmark path: language Arabic, greedy, up to 256 new tokens |
| CohereLabs/cohere-transcribe-arabic-07-2026 (base model) | public weights (gated repository), revision `c3e911b` | 23 July 2026 | language `ar`, punctuation on, greedy, up to 440 new tokens |
| mistralai/Voxtral-Mini-4B-Realtime-Arabic ‖ | public weights, revision `7c60cf2` | 15 October 2026 | a streaming model, decoded offline on whole clips: greedy, its default delay of 480 ms |
| omnilingual-asr/omniASR_LLM_7B | public weights, package `omnilingual-asr` 0.2.0 | 8 December 2026 | its documentation's call: language `arb_Arab`, one clip per call, the pipeline's default decoding (a beam of one), bfloat16; the one clip over its 40-second limit in two halves |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | public weights, revision `c176676` | 25 November 2026 | its card's transcription prompt with `Language: Arabic`, greedy, the card's loop clean-up, bfloat16 |
| Microsoft MAI-Transcribe-2 | MAI-Transcribe-2 | 25 November 2026 | `language=ar`, no prompt, no temperature sent |
| ElevenLabs Scribe v3 ‡ | `scribe_v3` | 30 November 2026 (FLEURS: 24 November) | `language_code=ara`, no audio tags, no diarisation; `numbers_format=words` on the six sets |
| OpenAI GPT-Transcribe | `gpt-transcribe` | 30 November 2026 (Common Voice 18 and MASC clean: 26 and 27 November) | `language=ar` (OpenAI's guide, as read on 30 November 2026, names this field `languages` for this model; the singular form was sent and accepted), no prompt, no temperature sent |
| Google Gemini 3.5 Transcribe ¶ | `gemini-3.5-transcribe` | 25 November 2026 | `language=ar`, no prompt, no temperature sent |

- **Services:** one clip per request, as 16 kHz mono 16-bit WAV. Our requests carried neither a prompt nor a temperature, so a service that samples can answer differently on a second run. We stored no version id with the answers: each figure describes the service as it answered on those dates.
- **‖ Voxtral-Mini-4B-Realtime-Arabic** is a streaming model, made to write the text as the audio arrives; we decoded it offline on whole clips. Mistral AI's own card (revision 7c60cf2) reports lower character error rates for it than our run gives under the same normaliser on four of the five test sets both report, most of all on SADA. In our run 1,381 of its 46,757 transcripts are empty, 915 of them on clips shorter than 2 seconds. Checked on 30 November 2026 on 50 of the clips with an empty transcript: all 50 came back empty again with each of the two ways of running it that its card documents.
- **Nemotron 3.5 Transcribe:** with its card's default prompt (language "as spoken") it averages 41.41%. Two other wordings of the prompt, tried on SADA and Casablanca on 30 November 2026, gave 56.05% to 56.69% and 70.79% to 71.24% there, against 57.48% and 73.98% with its card's prompt set to `Language: Arabic`, which the tables use. Its card (revision c176676) gives a separate prompt for FLEURS (numbers in their standard written form), which this run did not use. On dialect speech it often answered in another language or script, although its prompt names Arabic: 2,632 of its 6,189 SADA transcripts and 1,905 of its 6,726 Casablanca transcripts hold text but no Arabic letter.
- **The base model:** with up to 128 new tokens it averages 24.96%; the tables use the run with up to 440.
- **‡ Scribe v3** is shown in the number format that gives it the lower WER on each set with the leaderboard's script: words on the six sets and its default on FLEURS. It is the only system whose figures in the tables come from two settings.
- **¶ Gemini 3.5 Transcribe:** one SADA transcript of 3,967 words for a 51-word reference, on a 30-second clip with several speakers, adds 0.77 points to its average (23.53% without that clip). It returned no text for 139 clips, 117 of them 2 seconds or longer; like every empty transcript, they count as errors.
- **Number format:** the references of the six sets hold no digit (four Casablanca clips apart), and under the leaderboard's script a number written in digits counts as errors. Sirocco-ASR-v1, Jais-ASR, Nemotron 3.5 Transcribe and Scribe v3 (set to words) write numbers as words: 0, 35, 5 and 12 of their 46,757 transcripts hold a digit. The other eight systems write digits in 490 to 1,715 transcripts. On the clips where the other system wrote no digit, Sirocco-ASR-v1's six-set average is lower against each of the eleven, by 0.77 points against MAI-Transcribe-2 (95% interval 0.65 to 0.90; 1.35 on all clips) and by 3.36 or more against the seven other open-weights models we ran. MAI-Transcribe-2's margin in the five dialect groups is 0.21 to 1.27 points on such clips, against 0.02 to 0.89 on all. Mistral AI's normaliser turns only some spoken numbers into digits (compound ones only in part), so the second scoring does not remove the effect.
- **Sirocco-ASR-v1:** the pass of 11 November was decoded by our training code from the weights released here (`model.safetensors`, SHA-256 `7fe8d227e8ced21377f3f27133c4d1ae43ef7a3303899c7eba6649ff4e42bf8d`); `modeling_hybrid.py` in this repository reimplements that decoder.
- **Sirocco-ASR-v1 on FLEURS:** no FLEURS split is in our fine-tuning data, and its test clips served in our development checks. At the default settings its WER is 20.07% on the 55 clips whose references write digits and 3.40% on the other 373, where the base model has 3.95% and the lowest system, Gemini 3.5 Transcribe, 3.35%. With `digits=True` (decoded on 30 November 2026) it is 11.07% and 3.64%, and 4.72% on all 428 clips; three systems stay lower, all of them commercial services.
- **Intervals:** 95%, from resampling clips 2,000 times, the two systems on the same draws; ≈ marks a difference whose interval includes zero at one or more of five resampling seeds (the three marks of the Results table at all five). On the six-set average Sirocco-ASR-v1 is 3.48 points below Jais-ASR (3.30 to 3.72) and 1.35 below MAI-Transcribe-2 (1.23 to 1.47), at the first seed. The intervals treat clips as independent, which clips of one recording or speaker are not, so they are too narrow; they do not cover the variation of a service between two runs, or a difference in number format.

</details>

## Results by dialect

<p align="center">
<img class="dark:hidden" src="assets/results_by_dialect.png" alt="Word and character error rate by dialect group, on the leaderboard's test clips that carry a dialect label plus Common Voice as Modern Standard Arabic, for Sirocco-ASR-v1, the lowest of the seven other open-weights models we ran and the lowest of the four commercial services on each group; the exact figures are in the tables below" width="100%">
<img class="hidden dark:block" src="assets/results_by_dialect_dark.png" alt="Word and character error rate by dialect group, on the leaderboard's test clips that carry a dialect label plus Common Voice as Modern Standard Arabic, for Sirocco-ASR-v1, the lowest of the seven other open-weights models we ran and the lowest of the four commercial services on each group; the exact figures are in the tables below" width="100%">
</p>

The leaderboard's test clips by dialect: five dialect groups from the clips' labels, and Modern Standard Arabic (mostly Common Voice), scored with the leaderboard's script; CER stands beside WER because dialects have no fixed spelling.

- **Among the eight open-weights models we ran:** the lowest WER in four of the five dialect groups, on Modern Standard Arabic and in nine of the eleven countries and regional dialects shown, and the lowest CER in all of them. The exceptions are Egyptian speech (Sygma-ASR-Arabic, 25.7% WER against 26.0%) and Moroccan clips (Voxtral-Mini-4B-Realtime-Arabic, 47.9% against 48.7%).
- **Against the four services:** Sirocco-ASR-v1 is lower on Modern Standard Arabic (5.3% against 6.8%), and lower than MAI-Transcribe-2 on Emirati (26.7% against 28.8%) and Algerian clips. MAI-Transcribe-2 has a lower WER in all five dialect groups; the other three services have a higher WER, Gemini 3.5 Transcribe level on Egyptian speech.

<details>
<summary><b>Exact figures: WER / CER (%) by dialect group and by country or regional dialect, the twelve systems we ran</b></summary>

Casablanca is grouped by country, SADA by its dialect field, and the whole of Common Voice counts as Modern Standard Arabic (its self-reported accent field is blank on 98% of the clips and is not used); clip counts are in the column heads. Iraqi speech has no column: no SADA test clip and none of Casablanca's eight countries carries that label, and the five Common Voice clips whose two speakers give Iraqi as their accent count as Modern Standard Arabic. A country or regional dialect has a column of its own from 100 clips up: SADA's Egyptian (96 clips), Shamali (18, in Gulf and Saudi) and Yemeni (7) clips are counted in their groups only. Every system was run by us and scored with the leaderboard's script.

| System | Gulf and Saudi (4,493) | Egyptian (921) | Levantine (1,515) | Maghrebi (2,836) | Yemeni (744) | Modern Standard Arabic (10,628) |
|---|---|---|---|---|---|---|
| *Open weights* | | | | | | |
| **Sirocco-ASR-v1** | 24.14 / 9.92 | 26.00 / 9.74 | 24.97 / 7.95 | 57.31 / 21.65 | 44.80 / 15.86 | 5.33 / 1.64 |
| IFM/Jais-ASR | 28.82 / 11.44 | 30.95 / 12.10 | 30.02 / 10.11 | 62.90 / 25.63 | 49.79 / 17.93 | 8.84 / 2.84 |
| abedbanna/Sygma-ASR-Arabic | 30.53 / 13.30 | 25.69 / 10.32 | 26.55 / 8.93 | 64.62 / 26.32 | 47.56 / 18.09 | 6.06 / 1.89 |
| audarai/Audar-ASR-V1-Turbo | 26.03 / 10.26 | 31.56 / 12.30 | 27.74 / 9.30 | 67.84 / 28.17 | 47.44 / 17.25 | 8.43 / 2.68 |
| CohereLabs/cohere-transcribe-arabic-07-2026 (base model) | 33.52 / 19.67 | 28.20 / 14.81 | 27.05 / 11.53 | 65.31 / 28.88 | 48.39 / 25.69 | 6.15 / 1.97 |
| mistralai/Voxtral-Mini-4B-Realtime-Arabic | 34.95 / 16.90 | 43.61 / 20.63 | 37.28 / 13.85 | 62.50 / 29.11 | 54.19 / 21.47 | 13.01 / 4.35 |
| omnilingual-asr/omniASR_LLM_7B | 36.44 / 18.77 | 35.76 / 15.47 | 33.92 / 12.56 | 72.64 / 34.77 | 52.51 / 22.45 | 8.67 / 2.97 |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | 59.83 / 39.18 | 53.00 / 31.22 | 50.49 / 25.58 | 99.42 / 63.90 | 67.04 / 34.88 | 13.19 / 5.48 |
| *Commercial services* | | | | | | |
| Microsoft MAI-Transcribe-2 | 23.25 / 9.19 | 25.47 / 9.47 | 24.19 / 7.78 | 57.29 / 22.70 | 44.07 / 15.22 | 6.80 / 2.31 |
| ElevenLabs Scribe v3 ‡ | 30.77 / 14.54 | 30.39 / 12.64 | 27.45 / 9.53 | 66.28 / 29.90 | 50.67 / 19.77 | 7.27 / 2.68 |
| OpenAI GPT-Transcribe | 32.52 / 16.17 | 32.60 / 15.38 | 29.64 / 10.85 | 66.21 / 34.51 | 48.83 / 21.13 | 8.27 / 2.77 |
| Google Gemini 3.5 Transcribe | 33.19 / 15.06 | 26.36 / 9.83 | 31.31 / 10.87 | 67.25 / 36.90 | 47.78 / 21.04 | 9.08 / 3.06 |

| System | Emirati (Casablanca UAE) (813) | Najdi (SADA) (1,703) | Hijazi (SADA) (809) | Khaliji (SADA) (1,150) | Egypt (Casablanca) (825) | Jordan (Casablanca) (848) | Palestine (Casablanca) (667) |
|---|---|---|---|---|---|---|---|
| *Open weights* | | | | | | | |
| **Sirocco-ASR-v1** | 26.72 / 8.41 | 21.67 / 9.49 | 22.46 / 9.83 | 27.99 / 12.14 | 25.96 / 9.65 | 20.87 / 6.10 | 29.13 / 9.79 |
| IFM/Jais-ASR | 36.46 / 12.38 | 25.03 / 10.25 | 25.28 / 10.59 | 32.56 / 13.76 | 30.94 / 12.06 | 25.27 / 7.87 | 34.84 / 12.33 |
| abedbanna/Sygma-ASR-Arabic | 33.10 / 11.18 | 28.10 / 12.85 | 29.33 / 13.70 | 33.97 / 15.71 | 25.27 / 10.18 | 22.63 / 7.15 | 30.51 / 10.70 |
| audarai/Audar-ASR-V1-Turbo | 30.05 / 9.66 | 23.26 / 9.66 | 23.80 / 9.91 | 29.69 / 12.30 | 31.51 / 12.24 | 22.07 / 6.77 | 33.48 / 11.82 |
| CohereLabs/cohere-transcribe-arabic-07-2026 (base model) | 34.89 / 12.54 | 30.61 / 22.16 | 32.09 / 18.54 | 39.18 / 22.55 | 27.64 / 13.23 | 23.35 / 9.91 | 30.79 / 13.13 |
| mistralai/Voxtral-Mini-4B-Realtime-Arabic | 41.68 / 16.22 | 30.61 / 15.31 | 33.13 / 17.51 | 38.86 / 20.06 | 43.83 / 20.54 | 32.58 / 12.11 | 42.03 / 15.58 |
| omnilingual-asr/omniASR_LLM_7B | 40.19 / 15.82 | 33.67 / 19.54 | 35.37 / 18.94 | 39.38 / 19.85 | 35.84 / 15.06 | 28.87 / 10.14 | 39.03 / 14.95 |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | 64.87 / 35.91 | 52.56 / 34.96 | 57.34 / 39.77 | 70.05 / 48.50 | 52.45 / 30.38 | 45.65 / 23.21 | 55.39 / 27.94 |
| *Commercial services* | | | | | | | |
| Microsoft MAI-Transcribe-2 | 28.81 / 8.83 | 20.55 / 8.81 | 20.99 / 8.73 | 25.51 / 10.69 | 25.30 / 9.32 | 19.13 / 5.65 | 29.31 / 9.88 |
| ElevenLabs Scribe v3 ‡ | 35.55 / 12.53 | 27.96 / 12.74 | 27.21 / 16.82 | 35.16 / 17.56 | 30.00 / 12.31 | 23.44 / 7.74 | 31.51 / 11.31 |
| OpenAI GPT-Transcribe | 36.72 / 15.33 | 29.07 / 15.00 | 29.40 / 15.30 | 38.28 / 20.11 | 32.55 / 15.29 | 25.72 / 9.04 | 33.61 / 12.64 |
| Google Gemini 3.5 Transcribe | 38.60 / 15.25 | 29.56 / 13.71 | 30.29 / 13.89 | 37.74 / 18.51 | 25.98 / 9.58 | 26.42 / 8.52 | 36.25 / 13.21 |

| System | Morocco (Casablanca) (1,045) | Algeria (Casablanca) (843) | Mauritania (Casablanca) (948) | Yemen (Casablanca) (737) |
|---|---|---|---|---|
| *Open weights* | | | | |
| **Sirocco-ASR-v1** | 48.67 / 15.05 | 55.84 / 19.78 | 68.80 / 31.51 | 44.75 / 15.83 |
| IFM/Jais-ASR | 53.85 / 19.97 | 62.84 / 23.93 | 73.73 / 34.17 | 49.75 / 17.90 |
| abedbanna/Sygma-ASR-Arabic | 55.33 / 17.65 | 64.57 / 24.05 | 75.74 / 39.14 | 47.57 / 18.09 |
| audarai/Audar-ASR-V1-Turbo | 63.11 / 23.83 | 67.39 / 26.71 | 73.84 / 34.86 | 47.44 / 17.24 |
| CohereLabs/cohere-transcribe-arabic-07-2026 (base model) | 53.97 / 17.57 | 62.61 / 25.52 | 81.01 / 45.95 | 48.30 / 24.65 |
| mistralai/Voxtral-Mini-4B-Realtime-Arabic | 47.94 / 18.75 | 65.05 / 28.97 | 77.79 / 42.12 | 54.14 / 21.38 |
| omnilingual-asr/omniASR_LLM_7B | 70.87 / 32.52 | 70.67 / 33.24 | 76.32 / 38.92 | 52.50 / 22.44 |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | 98.09 / 60.85 | 104.14 / 67.48 | 97.22 / 64.52 | 66.91 / 34.69 |
| *Commercial services* | | | | |
| Microsoft MAI-Transcribe-2 | 46.70 / 16.34 | 58.82 / 23.82 | 68.68 / 29.63 | 44.06 / 15.20 |
| ElevenLabs Scribe v3 ‡ | 56.88 / 23.92 | 66.78 / 29.08 | 77.06 / 38.07 | 50.64 / 19.73 |
| OpenAI GPT-Transcribe | 59.64 / 27.67 | 62.41 / 29.17 | 77.11 / 47.76 | 48.76 / 21.02 |
| Google Gemini 3.5 Transcribe | 56.23 / 26.55 | 66.90 / 34.57 | 80.66 / 51.84 | 47.67 / 20.96 |

‡ `numbers_format=words`, as in the Results tables.

</details>

## Beyond the average

An average hides how a model fails. Counted on the stored transcripts of the twelve systems we ran, 46,757 test clips each:

<p align="center">
<img class="dark:hidden" src="assets/beyond_the_average.png" alt="Sirocco-ASR-v1 and, on each count, the leading other open-weights model and the leading commercial service. Clips with no word error: Sirocco-ASR-v1 43.3%, MAI-Transcribe-2 40.7%, Sygma-ASR-Arabic 40.2%. Clips with half the words wrong or more: 14.3%, 15.7% and 17.5%. Rise in WER from MASC clean to MASC noisy: 7.4 points, Gemini 3.5 Transcribe 7.8, level with Sirocco-ASR-v1 (the 95% interval of the difference includes zero at one of five resampling seeds), and Sygma-ASR-Arabic 9.2" width="100%">
<img class="hidden dark:block" src="assets/beyond_the_average_dark.png" alt="Sirocco-ASR-v1 and, on each count, the leading other open-weights model and the leading commercial service. Clips with no word error: Sirocco-ASR-v1 43.3%, MAI-Transcribe-2 40.7%, Sygma-ASR-Arabic 40.2%. Clips with half the words wrong or more: 14.3%, 15.7% and 17.5%. Rise in WER from MASC clean to MASC noisy: 7.4 points, Gemini 3.5 Transcribe 7.8, level with Sirocco-ASR-v1 (the 95% interval of the difference includes zero at one of five resampling seeds), and Sygma-ASR-Arabic 9.2" width="100%">
</p>

- **Two counts where others do better:** three systems have fewer transcripts that run far past the speech (over twice the reference's words plus five: 4 to 7 against 13), and seven have fewer empty ones (0 to 18 against 46).

Counted after scoring; none of it was planned before the results were known.

## What it can do

| Capability | What to expect |
|---|---|
| **Code-switching** | Where speakers switch often, French words stay in Latin letters: on our two Tunisian-French development sets, Latin-script words are 67% to 97% as frequent as in the references. |
| **Output settings** | `digits=True` writes numbers as digits; `latin=True` writes more foreign words in Latin letters, at a cost on some speech. |
| **Word timestamps** | `word_timestamps=True` returns start and end times per word, with the transcript unchanged. Against an independent aligner, word starts differ by a median of 74 ms. |
| **Confidence score** | `confidence=True` returns a score from 0 to 1 that ranks transcripts: keeping each development set's more confident half cut WER from 27.7% to 23.6%. |
| **Silence and noise** | 16 of 18 synthetic recordings of silence, noise and tones (5 and 20 seconds) came back empty. |
| **Long recordings** | Audio longer than 35 seconds is split at quiet points and transcribed piece by piece: a 10-minute and a 30-minute file joined from short clips came out 0.2 and 0.5 WER points above the same clips decoded one by one. |
| **Not in this version** | Speaker labels, streaming, translation and custom vocabulary. |

One recording under two settings (a sentence of the FLEURS corpus, CC BY 4.0):

| Setting | Transcript |
|---|---|
| default | <p dir="rtl">تم التصويت له في سنة ألف وتسعمائة وخمسة وتسعين كأفضل لاعب في تاريخ البارتيزان.</p> |
| `digits=True` | <p dir="rtl">تم التصويت له في سنة 1995 كأفضل لاعب في تاريخ البارتيزان.</p> |

Another FLEURS sentence with `word_timestamps=True` and `digits=True`:

<p align="center">
<img class="dark:hidden" src="assets/word_timestamps.png" alt="word_timestamps=True with digits=True: one sentence of 9.3 seconds, with a bar from the start to the end of each of its 16 words under the recording's waveform" width="100%">
<img class="hidden dark:block" src="assets/word_timestamps_dark.png" alt="word_timestamps=True with digits=True: one sentence of 9.3 seconds, with a bar from the start to the end of each of its 16 words under the recording's waveform" width="100%">
</p>

<details>
<summary><b>The two optional settings, with what we measured</b></summary>

The default settings are the ones behind the results above. Both settings are off by default, work in `transcribe()` and in the pipeline, and can be combined. The figures come from our development sets, with WER under a simple text normalisation (not the leaderboard's).

**`digits=True`**: numbers as digits instead of words.
- Gain: on read speech, digits came out in 80% of the clips whose references write numbers in digits, and on those clips WER fell from 18.6 to 8.4. On conversational Gulf speech, digits came out in 33% of such clips (WER 34.9 to 31.5).
- Cost: in conversational dialect speech many numbers stay words. Against references that write numbers as words, WER rises (Tunisian-French conversation: 19.2 to 20.2).
- Digit script: mostly Western digits (1940); on the FLEURS test set 38 transcripts came out with Western digits and 11 with Eastern Arabic digits (١٩٦٣), none with both. The leaderboard's script treats the two alike.

**`latin=True`**: more foreign words in Latin letters. Use it only if you need more Latin-script words than the default gives.
- Gain: on Tunisian-French voice commands, Latin-script words rose from 15.3 to 19.0 per 100 words (references: 22.9) and WER fell from 35.6 to 31.9. In Arabic-dominant broadcast and Gulf speech, Latin-script words nearly doubled (20 to 38 over 800 clips), with WER about 0.1 higher.
- Cost: it also changes spelling habits (ة instead of ه at word ends, "ال" written apart from a following Latin word). On Emirati-English conversation, whose references write ه and whose recordings are mostly also in the training data, WER rose from 30.1 to 38.5. Tunisian-French conversation showed no clear change (19.2 to 19.7). Single foreign words inside Arabic speech still mostly come out in Arabic letters, and a few come out mixed (Optionال, for "optional").

</details>

<details>
<summary><b>Word timestamps and the confidence score, with what we measured</b></summary>

Both are off by default. With either one, `transcribe()` returns a dict instead of a string, and its `text` is the transcript the plain call returns.

**`word_timestamps=True`**: `words`, a list of `{"word", "start", "end"}` in seconds.
- How: the CTC head already scores every transcript against the audio, and the same scores place each word, so the model is not run again for audio up to 35 seconds; the only extra work is a short alignment per clip. Times move in steps of 80 ms.
- Accuracy: on 157,064 words of 10,027 development clips, word starts were a median of 74 ms from an independent forced aligner's and word ends 75 ms; 53.2% of starts were within 80 ms, 84.5% within 160 ms and 95.6% within 240 ms.
- The transcript does not change: on all 11,053 clips of our development sets the text with the option on is the text without it.
- Limits: times are less exact for the first and the last word of a clip (medians of 89 and 91 ms), next to long pauses, for numbers written as digits and near the joins of audio longer than 35 seconds. A very short word can be one step long, and a wrong word is timed as it was written. When a very short clip gets a long transcript the words cannot be placed and `words` is `None` (1 of 11,053 clips). The times were compared with an aligner, not with word boundaries marked by people.
- It works with `digits=True` and `latin=True`, and with long recordings, where every piece is timed by itself.

**`confidence=True`**: `confidence`, a score from 0 to 1 for the transcript.
- What it is: the decoder's own joint score of the transcript it returned, per token. It ranks transcripts; it is not the probability that a transcript is right.
- What it does: on 598 development clips, WER by fifth from the most to the least confident was 12.9, 24.6, 28.9, 36.7 and 48.0%. The more confident half had 20.1% WER against 27.7% for all clips; when the more confident half is taken inside each development set, the gain is smaller (23.6%).
- Limits: no score for audio longer than 35 seconds. An empty transcript scores near 0 even when silence is the right answer: set empty transcripts aside before you apply a threshold.

</details>

## Serving

Two ways to put the model behind an API on your own hardware.

| | Decoder | Transcripts | Optional settings | Seconds of audio per second, one GPU |
|---|---|---|---|---|
| `model.transcribe()`, called directly | the model's own | the ones behind this card | all | 287 in batches of 16 |
| **`server.py`**, OpenAI-compatible | the model's own | the same: WER within 0.02 of a direct call over all 11,053 development clips | all | 135 with 16 requests at a time, 230 with 64 |
| **vLLM**, branch `vllm` | greedy, without the CTC head | WER +0.6 to +0.8 on our development sets | none | 436 with 16 requests at a time, 626 with 32, 800 with 64 |

Use `server.py` when the transcripts must be the model's own, and vLLM when throughput matters more than the last 0.6 to 0.8 points of WER.

<details>
<summary><b>server.py: an OpenAI-compatible server with the model's own decoder</b></summary>

`server.py` in this repository answers `POST /v1/audio/transcriptions`. Every request goes through `transcribe()`, and requests that arrive together are decoded in one batch.

```bash
pip install torch "transformers==5.14.1" librosa soundfile julius fastapi uvicorn python-multipart
hf download AI71ai/Sirocco-ASR-v1 server.py --local-dir .
python server.py --model AI71ai/Sirocco-ASR-v1        # http://127.0.0.1:8000; --host, --port, --max-batch 16
```

```python
from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:8000/v1", api_key="unused")
with open("audio.wav", "rb") as f:
    out = client.audio.transcriptions.create(model="AI71ai/Sirocco-ASR-v1", file=f)
print(out.text)

with open("audio.wav", "rb") as f:  # word times, numbers as digits, a confidence score
    out = client.audio.transcriptions.create(
        model="AI71ai/Sirocco-ASR-v1",
        file=f,
        response_format="verbose_json",
        timestamp_granularities=["word"],
        extra_body={"digits": True, "confidence": True},
    )
print(out.text, out.words[:3], out.model_extra["confidence"])
```

```bash
curl http://127.0.0.1:8000/v1/audio/transcriptions -F file=@audio.wav
```

- **The transcripts are the model's own.** Sent one request at a time, 647 of 647 development clips came back identical to `model.transcribe(file)`, and so did the outputs with `digits`, `latin`, word timestamps and confidence (100 of 100 clips each). With many requests at once a clip shares its batch with other clips, and in bfloat16 that changes some transcripts, exactly as a direct batched call does: over 11,053 development clips, 779 transcripts (7.0%) differed from one direct batched call's with 16 requests at a time and 765 (6.9%) with 64, while WER moved by +0.005 points with 16 requests at a time (95% interval -0.03 to +0.04) and by -0.01 with 64 (-0.05 to +0.02). `--max-batch 1` decodes every request alone.
- **Speed on one GPU**, bfloat16, development clips of 8 seconds on average, the client on the same machine: 135 seconds of audio per second with 16 requests at a time (median latency 0.88 s) and 230 with 64 (2.12 s); one request at a time, 42. A direct call reaches 44.5 one file at a time and 287 over the whole list, which it can sort by length.
- **Fields:** `file`, `response_format` (`json`, `text`, `verbose_json`), `timestamp_granularities[]=word`, and the model's own `digits`, `latin` and `confidence`. `GET /health` answers once the model is loaded.
- **Not included:** streaming, segment timestamps and subtitle formats, authentication and upload limits (put it behind a reverse proxy), more than one GPU per process.
- **Managed endpoints:** `handler.py` and `requirements.txt` run the same decoder on Hugging Face Inference Endpoints, one request at a time. The handler was checked locally, the way the service's toolkit calls it, not on the managed service itself.

</details>

<details>
<summary><b>vLLM: higher throughput, greedy decoding, lower accuracy</b></summary>

vLLM 0.34.0 cannot run Sirocco-ASR-v1's decoder: it has no place for the CTC head. As served below, it decodes greedily with the attention decoder. The branch [`vllm`](https://huggingface.co/AI71ai/Sirocco-ASR-v1/tree/vllm) of this repository holds the encoder and the attention decoder in the form vLLM 0.34.0 loads; its README has the full measurements.

```bash
uv venv --python 3.12 vllm-env    # vLLM needs an environment of its own
source vllm-env/bin/activate
uv pip install "vllm[audio]==0.34.0" --torch-backend=auto
# 0.1674 was 16 GiB on our test GPU: use the share that is 16 GiB on yours,
# and keep about 7 GiB free above it (about 2 GiB with --enforce-eager)
vllm serve AI71ai/Sirocco-ASR-v1 --revision vllm --served-model-name sirocco-asr-v1 \
    --gpu-memory-utilization 0.1674 --max-num-batched-tokens 2048
```

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="EMPTY")
with open("audio.wav", "rb") as f:
    out = client.audio.transcriptions.create(
        model="sirocco-asr-v1", file=f, language="ar", temperature=0.0
    )
print(out.text.strip())  # vLLM's text starts with a space
```

- **Always send `language="ar"`.** Without it vLLM decodes with an English prompt.
- **What is lost.** On 11,053 development clips, WER is 0.62 points higher than with the model's own decoder in eager mode (95% interval +0.51 to +0.73; 0.62 to 0.74 over eight eager runs) and 0.66 to 0.77 over four compiled-mode runs: the two modes do not differ beyond the variation between repeated runs. The loss is largest on mixed-dialect and code-switched speech (+2.7 on one set in the eager run behind the 0.62; up to +5.6 in a compiled-mode run where one clip came back as a long repetition) and small on Standard Arabic (+0.2, +0.1). It is what greedy decoding gives up against beam search with CTC rescoring; none of the vLLM 0.34.0 settings we measured recovers it.
- **Settings that keep the loss this low.** The branch sets a repetition penalty of 1.03 as the server's default, and its README shows the per-request length limit. Without them the loss is 0.92 points and 3 of 11,053 clips came back as a long repetition.
- **Speed on one GPU**, compiled mode (the command above): 436, 626 and 800 seconds of audio per second with 16, 32 and 64 requests at a time. With `--enforce-eager`: 276, 399 and 585, measured with the environment variable `TORCH_COMPILE_DISABLE=1` also set (with the flag alone, vLLM 0.34.0 still compiles the audio feature extractor). Both modes need a C and C++ compiler on the machine.
- **GPU memory.** Set `--gpu-memory-utilization` (the branch's README explains the flag): every figure here was measured with it set for 16 GiB. vLLM sizes its cache from the setting and does not treat it as a limit: memory reached about 23 GiB in compiled mode and 18 GiB with `--enforce-eager` and `TORCH_COMPILE_DISABLE=1`. Without the flag, vLLM gave its cache nearly all of the GPU's free memory in our tests, and 2 of the 7 servers we started that way and sent 64 requests at a time ran out of GPU memory and stopped.
- **Not available under vLLM:** `digits`, `latin`, word timestamps, the confidence score. The results on this card were measured with the model's own decoder and do not describe this branch.

</details>

## How it was built

- **Speech at scale, weighted towards dialects.** About 36,000 hours of Arabic speech in 9.6 million utterances; dialect speech counts for more than its share of the hours.
- **Self-training.** An earlier model of ours transcribed the machine-labelled part of the training speech.
- **Two decoding branches.** A CTC head is trained with the model and used when decoding: it proposes its own transcript and scores every candidate against the audio, and a length guard stops transcripts that outrun the audio.
- **Convention tags.** Training transcripts carry tags for how they are written: digits or words, punctuation, spelling, Latin-script words. The model learns the tags as controls, and two are offered as settings. The benchmark results use one default setting for every test set.
- **Training data kept apart from the benchmark.** Every training clip of both models was checked against the leaderboard's datasets, and the final training set was audited. The base model's own training data is not public.
- **A lesson that made it better.** The tags also hint at where a transcript came from. Designing them with that in mind improved accuracy in our experiments; a technical post and a paper will give the details.

<p align="center">
<img class="dark:hidden" src="assets/architecture.png" alt="Audio goes through a speech encoder; an attention decoder (beam search with a length guard) and a CTC head read the encoder's output; their candidates are rescored jointly to give the text" width="100%">
<img class="hidden dark:block" src="assets/architecture_dark.png" alt="Audio goes through a speech encoder; an attention decoder (beam search with a length guard) and a CTC head read the encoder's output; their candidates are rescored jointly to give the text" width="100%">
</p>

<details>
<summary><b>Training settings</b></summary>

- A full fine-tune: every weight of the base model was trained, together with a CTC head on the encoder output. The head was first trained on the frozen base model. The loss is 0.7 times the attention decoder's cross-entropy plus 0.3 times the CTC loss, each averaged over tokens.
- AdamW (β1 0.9, β2 0.98, weight decay 0.01) with a peak learning rate of 1.2e-4 and a layer-wise decay of 0.9 (3e-4 for the CTC head), 1,000 warm-up steps and a cosine decay to zero; gradients clipped at 1.0; bfloat16 mixed precision.
- SpecAugment (two frequency masks and up to ten time masks); about 3.5 hours of audio per optimiser step; 17,033 steps in a single run.
- The released weights are that run's final checkpoint, with no checkpoint averaging or model merging. The decoder's settings were chosen on our own development sets.
- Size: 2.07 billion parameters in the encoder and attention decoder, 34 million in the CTC head.

</details>

<details>
<summary><b>Training data</b></summary>

- About 36,000 hours of 16 kHz speech in 9.6 million utterances: Modern Standard Arabic (about 25,000 hours) and Egyptian, Maghrebi, Gulf, Levantine, Iraqi and Yemeni dialects.
- Transcripts: about 1,200 hours written by people, about 19,600 hours supplied by the data owners and about 15,100 hours machine-generated.
- Audio was resampled to 16 kHz and cut at word boundaries into segments of up to 35 seconds. Transcripts were normalised (diacritics removed), with markup and annotation remnants removed; clips with an unintelligible span were dropped.
- Every clip was aligned to its transcript by an independent aligner and checked automatically against the audio, and about 4,100 hours that failed these checks were kept out of training. Supplied transcripts were also screened against independent recognition passes, and rows they clearly contradicted were dropped.
- Known duplicates were removed, and so were six training videos that copy held-out audio: five that copy many clips of our development sets, and one that carries held-out audio under transcripts that do not match it. Other overlaps with our development sets stay in training, through the same corpus's training split or through another collection. Known sources of synthetic (text-to-speech) speech were kept out of this training set.

</details>

<details>
<summary><b>How the check and the audit work</b></summary>

- **Firewall.** Every prepared clip was checked against the six leaderboard datasets: their test sets (46,757 clips) and their training and development audio, including copies of that audio found inside other public collections. Two checks ran: an audio fingerprint, which in our tests finds whole clips and excerpts of 2 seconds or more with a recall of 0.9989, and a text match (an exact match of five words or more, and a 6-gram match). An audio match removed the clip's whole video, recording or speaker group; a text match removed the clip. Collections that are themselves copies of benchmark sets were not used at all.
- **Audit.** An automated audit of 16 checks, which first had to catch 17 planted violations, ran on the final training set: no training clip matches the test audio or the training and development audio of the six datasets.
- **Scope.** These checks cover our fine-tuning data. The base model's training data is not public. They remove the benchmark's recordings and their copies, not other recordings from the same kinds of source, and they do not cover our own development sets.

</details>

## Intended use

- **Made for:** transcribing recorded Arabic speech, in Modern Standard Arabic and in dialect, for research and other non-commercial work: subtitles, searchable archives, transcripts of meetings, calls and broadcasts, and the evaluation of speech systems.
- **Not made for:** live (streaming) transcription, languages other than Arabic, translation, or telling speakers apart.
- **Use with care:** a transcript can be wrong, most often on Maghrebi speech, very short clips and noisy audio. Have a person check it where a wrong word matters, such as medical or legal records, and do not decide about a person from a transcript alone. Transcribe recordings of people only with the consent the law requires where you are.

## Limitations and what comes next

- **Maghrebi and Yemeni speech is still hard.** WER is 45% on Yemeni, 49% on Moroccan, 56% on Algerian and 69% on Mauritanian clips.
- **Very short and unclear audio.** Clips under 2 seconds and unclear speech are weak inputs: 46 of the 46,757 test clips came back empty, 37 of them under 2 seconds.
- **Long recordings use a simpler decoder.** Past 35 seconds the model decodes piece by piece with plain beam search: all but 2 of the 46,757 test clips are shorter, a minute of silence or noise can come back as invented words (up to 132 in our tests), and there is no confidence score. Cut long silences out, or pass pieces under 35 seconds as a list.
- **Numbers, addresses and single loanwords.** Numbers are words unless `digits=True`, and that setting misses many numbers in conversation. Email and web addresses come out in spoken form. A single foreign word inside Arabic speech is mostly written in Arabic letters.
- **No separate result.** The dialect results have no Iraqi, Syrian, Lebanese, Tunisian, Libyan or Sudanese group.

### What comes next

The next versions focus on:

- the Maghrebi dialects and very short clips;
- one decoder for short and long audio, so that long silences stay empty;
- numbers, addresses and loanwords written the way a reader expects;
- the model's own decoder at vLLM's throughput.

## Licence and base model

- This repository (the model weights, the code files `modeling_hybrid.py`, `pipeline_hybrid.py`, `server.py` and `handler.py`, the pictures and this card): [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (`LICENSE`). You may use, share and adapt them for non-commercial purposes, with attribution.
- **Commercial use** is not covered by this licence: write to [contact@ai71.ai](mailto:contact@ai71.ai).
- Sirocco-ASR-v1 is a fine-tuned version of [cohere-transcribe-arabic-07-2026](https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026), developed by Cohere and Cohere Labs and licensed under the Apache License 2.0 (copy in `LICENSE-APACHE-2.0.txt`); its weights were trained further and its configuration and tokeniser files changed by ai71, and this release is not affiliated with or endorsed by Cohere.

## Citation

Authors: [Abdelrahman Sharaf](https://huggingface.co/AbdelrahmanSharaf) (abdelrahman.ibrahim@ai71.ai) and [Mamoun Alaoui](https://huggingface.co/Mamounalaoui97) (mamoun.alaoui@ai71.ai), ai71. For commercial use, write to [contact@ai71.ai](mailto:contact@ai71.ai).

```bibtex
@misc{ai71_sirocco_asr_v1_2026,
  title        = {Sirocco-ASR-v1: Arabic Speech Recognition for Modern Standard Arabic
                  and Dialects},
  author       = {Sharaf, Abdelrahman and Alaoui, Mamoun},
  organization = {{ai71}},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://huggingface.co/AI71ai/Sirocco-ASR-v1}},
  note         = {Model release}
}
```

