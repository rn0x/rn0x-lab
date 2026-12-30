---
license: other
license_name: audarai-community-license-v1.0
license_link: https://www.audarai.com/license/audarai-community-license-v1.0

language:
  - ar
  - en

pipeline_tag: automatic-speech-recognition
library_name: mlx

tags:
  - audarai
  - audar
  - audar-asr
  - asr
  - speech-recognition
  - speech-to-text
  - arabic
  - arabic-asr
  - arabic-speech-recognition
  - dialectal-arabic
  - modern-standard-arabic
  - emirati-arabic
  - saudi-arabic
  - gulf-arabic
  - levantine-arabic
  - egyptian-arabic
  - multilingual-asr
  - code-switching
  - medical-asr
  - clinical-asr
  - on-device
  - on-device-asr
  - edge-ai
  - edge-asr
  - offline-asr
  - local-inference
  - apple-silicon
  - metal
  - mlx
  - sglang-omni
  - pytorch
  - streaming
  - realtime
  - low-latency
  - quantized

metrics:
  - wer
  - cer

model-index:
  - name: Audar-ASR-V2-Edge
    results:
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          type: open-universal-arabic-asr
          name: Open Universal Arabic ASR Benchmark (6 Datasets, 46,848 Clips)
          split: test
        metrics:
          - type: wer
            name: Average WER (%)
            value: 17.60
          - type: cer
            name: Average CER (%)
            value: 6.84
          - type: wer_no_ta_ya
            name: Average WER (%) with no_ta_ya Normalization
            value: 16.09

      - task:
          type: automatic-speech-recognition
          name: Arabic Dialect Recognition
        dataset:
          type: casablanca
          name: Casablanca - Emirati Arabic (813 Clips)
          split: test
        metrics:
          - type: wer
            name: WER (%)
            value: 16.31
          - type: cer
            name: CER (%)
            value: 5.08

      - task:
          type: automatic-speech-recognition
          name: Arabic Dialect Recognition
        dataset:
          type: sada
          name: SADA - Saudi Arabic (6,188 Clips)
          split: test
        metrics:
          - type: wer
            name: WER (%)
            value: 26.89
          - type: cer
            name: CER (%)
            value: 12.23

      - task:
          type: automatic-speech-recognition
          name: Clinical Speech Recognition
        dataset:
          type: SullyHQ/open-clinical-conversations-ar
          name: Open Clinical Conversations - UAE Arabic (10 Clinics)
        metrics:
          - type: wer
            name: Clinical Arabic WER (%)
            value: 10.15
---

<div align="center">

# Audar-ASR-V2-Edge

## World's Best Arabic Speech Recognition. Now Under 2 GB.

**17.60% Average WER · 1.73 GiB · Fully Offline · Apple Silicon**

[![Website](https://img.shields.io/badge/Website-AudarAI-111111)](https://www.audarai.com/)
[![Hugging Face](https://img.shields.io/badge/Models-AudarAI-FFD21E)](https://huggingface.co/audarai)
[![License](https://img.shields.io/badge/License-AudarAI%20Community%20v1.0-blue)](https://www.audarai.com/license/audarai-community-license-v1.0)
[![Platform](https://img.shields.io/badge/Platform-Apple%20Silicon-black)](#deployment)
[![Platform](https://img.shields.io/badge/Platform-NVIDIA%20CUDA-76B900)](#deployment)

[Overview](#overview) ·
[Quick Start](#quick-start) ·
[Benchmarks](#benchmarks) ·
[Arabic Dialects](#arabic-dialect-recognition) ·
[Clinical ASR](#clinical-speech-recognition) ·
[Deployment](#deployment) ·
[Architecture](#architecture) ·
[Evaluation](#evaluation-and-reproducibility) ·
[License](#license)

**AudarAI · Leading Arabic Voice Intelligence**

</div>

---

<!-- Insert existing accuracy vs. model size visualization here. -->

## Overview

**Audar-ASR-V2-Edge** is AudarAI's next-generation speech recognition model, bringing frontier Arabic transcription accuracy directly to your device.

Designed for Arabic as it is spoken, V2-Edge supports Modern Standard Arabic, regional dialects, English, and Arabic-English conversations. Its compact **1.73 GiB** checkpoint enables fully offline inference on Apple Silicon, bringing advanced speech intelligence to privacy-sensitive and resource-constrained applications.

In AudarAI's internal evaluation across **46,848 utterances** from six Arabic ASR benchmarks, V2-Edge achieves **17.60% average word error rate (WER)**, surpassing the best published result in the December 9, 2026 Open Universal Arabic ASR Leaderboard snapshot.

This represents a **24.0% relative WER reduction** over Audar-ASR-V1-Turbo.

V2-Edge combines Arabic dialect specialization, compact model architecture, and hardware-optimized inference to make high-quality speech recognition accessible beyond the cloud.

### Highlights

| | |
|:---|:---|
| **Leading Arabic Accuracy** | 17.60% average WER and 6.84% average CER across six Arabic ASR benchmarks. |
| **Designed for the Edge** | A compact 1.73 GiB checkpoint with native Apple Silicon support. |
| **Arabic Dialect Intelligence** | Recognition across Gulf, Levantine, Egyptian, North African, and other Arabic dialects. |
| **Fully Offline** | Process speech locally without sending audio to an external inference service. |
| **High-Speed Inference** | Up to 10.5× real-time transcription in native Apple Silicon serving tests. |
| **Clinical Speech Recognition** | 10.15% average WER across ten evaluated UAE clinical conversations using reference segmentation. |
| **Flexible Deployment** | Native C++20, Python MLX, and PyTorch CUDA runtimes. |
| **Reproducible Evaluation** | Evaluation scripts, decoding configurations, and machine-readable results included. |

> The headline accuracy result was measured using the Python MLX reference runtime. Native C++ inference speed was measured separately. See [Deployment](#deployment) and [Evaluation and Reproducibility](#evaluation-and-reproducibility) for details.

## Model Specifications

| Property | Details |
|:---|:---|
| **Model Name** | Audar-ASR-V2-Edge |
| **Developer** | [AudarAI](https://www.audarai.com/) |
| **Model Family** | Audar-ASR |
| **Generation** | V2 |
| **Variant** | Edge |
| **Task** | Automatic Speech Recognition |
| **Languages** | Arabic and English |
| **Arabic Coverage** | Modern Standard Arabic and regional dialects |
| **Checkpoint Size** | 1.73 GiB (~1.86 GB) |
| **Weight Format** | Safetensors |
| **Quantization** | Mixed precision, including 4-bit and 6-bit tensors |
| **Primary Platform** | Apple Silicon |
| **Additional Platform** | NVIDIA GPUs |
| **Inference Frameworks** | MLX, Native C++20, PyTorch |
| **Reference Audio Input** | 16 kHz mono WAV |
| **Offline Inference** | Supported |
| **Streaming** | Supported through the provided servers |
| **API** | OpenAI-compatible transcription endpoint |
| **Release** | December 2026 |
| **License** | [AudarAI Community License v1.0](https://www.audarai.com/license/audarai-community-license-v1.0) |

---

## Quick Start

Run Audar-ASR-V2-Edge locally on an Apple Silicon Mac using the Python MLX runtime.

### 1. Download the model

```bash
pip install -U huggingface_hub

hf download audarai/Audar-ASR-V2-Edge \
  --local-dir ./Audar-ASR-V2-Edge

cd Audar-ASR-V2-Edge
```

### 2. Install dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate

python -m pip install -r requirements.txt
```

### 3. Transcribe audio

Prepare a 16 kHz mono WAV file named `sample_16k.wav`.

```bash
python -m examples.transcribe sample_16k.wav \
  --mode ar \
  --beam 4
```

### 4. Launch the local web interface

```bash
python -m pip install -r requirements-server.txt
sh serve.sh
```

Open [http://127.0.0.1:8891](http://127.0.0.1:8891) to access the local interface and microphone transcription.

Once the model and dependencies are installed, inference can run entirely offline.

For native C++ serving and NVIDIA GPU deployment, see [Deployment](#deployment).

---

## Benchmarks

### Arabic Speech Recognition

Audar-ASR-V2-Edge achieves **17.60% average WER** and **6.84% average CER** across six Arabic speech recognition benchmarks, covering formal speech, conversational Arabic, noisy recordings, and regional dialects.

<!-- Insert existing Arabic ASR leaderboard visualization here. -->

### Overall Performance

| Model | Organization | Average WER ↓ | Average CER ↓ |
|:---|:---|---:|---:|
| **Audar-ASR-V2-Edge** | **AudarAI** | **17.60%** | **6.84%** |
| Sirocco-ASR-v1 | AI71 | 19.34% | 6.91% |
| Cohere Transcribe 2.0 | Cohere | 19.96% | 7.35% |
| Cohere Transcribe 2.0 Nano | Cohere | 22.29% | 8.51% |
| Jais-ASR | IFM | 22.82% | 8.31% |
| Sygma-ASR-Arabic | Community | 23.01% | 9.52% |
| Audar-ASR-V1-Turbo | AudarAI | 23.17% | 9.23% |
| Cohere Transcribe Arabic 07-2026 | Cohere | 24.19% | 9.52% |
| OmniASR-LLM-7B | Meta | 28.32% | 12.52% |
| Nawah Arabic ASR 1.1 | Oddadmix | 29.72% | 11.50% |
| Qwen3-Omni-30B-A3B-Instruct | Alibaba | 30.71% | 13.67% |
| Gemma 4 E4B IT | Google | 32.98% | 13.71% |
| Voxtral Small 24B | Mistral AI | 34.47% | 15.29% |
| Whisper Large v3 | OpenAI | 36.86% | — |
| Nemotron 3.5 Transcribe 30B | NVIDIA | 37.55% | — |

**Lower is better.** WER denotes Word Error Rate. CER denotes Character Error Rate.

> **Evaluation methodology:** Audar-ASR-V2-Edge results were measured internally by AudarAI using the full Hugging Face test splits and the `elm_eval.py` normalization procedure. Published baseline results are taken from the December 9, 2026 [Open Universal Arabic ASR Leaderboard](https://huggingface.co/spaces/elmresearchcenter/open_universal_arabic_asr_leaderboard) snapshot. The evaluation clip lists may differ slightly. These results have not been independently verified by the leaderboard maintainers.

### Performance Improvements

| Compared with | Absolute WER Reduction | Relative WER Reduction |
|:---|---:|---:|
| Sirocco-ASR-v1 | 1.74 pp | **9.0%** |
| Cohere Transcribe 2.0 | 2.36 pp | **11.8%** |
| Cohere Transcribe 2.0 Nano | 4.69 pp | **21.0%** |
| Jais-ASR | 5.22 pp | **22.9%** |
| Audar-ASR-V1-Turbo | 5.57 pp | **24.0%** |
| Whisper Large v3 | 19.26 pp | **52.3%** |

Relative improvements are calculated from the reported average WER values above.

### Per-Dataset Performance

| Dataset | Test Clips | Audar V2 Edge | Sirocco v1 | Cohere 2.0 | Jais-ASR | Audar V1 Turbo |
|:---|---:|---:|---:|---:|---:|---:|
| Common Voice 18 | 10,471 | 5.59% | 4.93% | **4.27%** | 8.59% | 8.09% |
| MASC Clean | 8,612 | **8.78%** | 14.82% | 14.98% | 16.14% | 16.73% |
| MASC Noisy | 9,394 | **19.75%** | 22.19% | 22.75% | 25.47% | 27.19% |
| MGB-2 | 5,365 | 10.72% | **7.38%** | 8.46% | 9.60% | 11.08% |
| SADA | 6,188 | 26.89% | **26.26%** | 26.89% | 30.52% | 28.92% |
| Casablanca | 6,818 | **33.86%** | 40.46% | 42.42% | 46.61% | 47.02% |
| **Macro Average** | **46,848** | **17.60%** | **19.34%** | **19.96%** | **22.82%** | **23.17%** |

The macro average gives equal weight to each of the six evaluation datasets.

V2-Edge shows particularly strong results on noisy speech and dialectal Arabic, with a **6.60 percentage-point improvement** over Sirocco-ASR-v1 on Casablanca and an **8.56 percentage-point improvement** over Cohere Transcribe 2.0.

<details>
<summary><strong>Additional Evaluation Metrics</strong></summary>

| Metric | Result |
|:---|---:|
| Average WER | **17.60%** |
| Average CER | **6.84%** |
| Average WER with `no_ta_ya` normalization | **16.09%** |
| Evaluation datasets | 6 |
| Evaluated utterances | 46,848 |
| Reference runtime | Python MLX |
| Decoding mode | `ar` |
| Beam size | 4 |

Machine-readable results are available in:

- [`eval/results/arabic_open_asr_46848.json`](eval/results/arabic_open_asr_46848.json)
- [`eval/metrics.json`](eval/metrics.json)

</details>

---

## Arabic Dialect Recognition

### Built for Arabic as It Is Spoken.

Arabic speech varies substantially across regions, communities, and conversational settings. V2-Edge is designed to recognize these variations while preserving a compact deployment footprint.

Its acoustic routing architecture dynamically selects specialized speech representations without requiring the user to specify a regional dialect for standard Arabic transcription.

<!-- Insert existing Arabic dialect performance visualization here. -->

### Regional Performance

| Region | Dataset | Clips | WER ↓ | CER ↓ |
|:---|:---|---:|---:|---:|
| 🇯🇴 Jordan | Casablanca | — | **14.97%** | 4.10% |
| 🇦🇪 United Arab Emirates | Casablanca | 813 | **16.31%** | 5.08% |
| 🇵🇸 Palestine | Casablanca | 667 | **20.16%** | 6.75% |
| 🇪🇬 Egypt | Casablanca | 846 | **21.78%** | 8.70% |
| 🇸🇦 Saudi Arabia | SADA | 6,188 | **26.89%** | 12.23% |
| 🇾🇪 Yemen | Casablanca | 803 | 37.24% | 13.00% |
| 🇲🇦 Morocco | Casablanca | 1,045 | 44.35% | 15.10% |
| 🇩🇿 Algeria | Casablanca | 843 | 50.45% | 18.20% |
| 🇲🇷 Mauritania | Casablanca | 953 | 60.39% | 25.99% |

All results were obtained without external regional dialect hints.

Performance varies across dialects, acoustic environments, and recording conditions. North African dialects remain an important area for further improvement.

<details>
<summary><strong>Additional Normalized WER Results</strong></summary>

| Region | Standard WER | `no_ta_ya` WER |
|:---|---:|---:|
| United Arab Emirates | 16.31% | 15.68% |
| Palestine | 20.16% | 19.68% |
| Egypt | 21.78% | 19.71% |
| Saudi Arabia | 26.89% | 26.53% |
| Yemen | 37.24% | 34.13% |
| Morocco | 44.35% | 43.99% |
| Algeria | 50.45% | 50.12% |
| Mauritania | 60.39% | 59.87% |

</details>

---

## Clinical Speech Recognition

### Arabic Voice Intelligence for Privacy-Sensitive Environments

Healthcare conversations present a challenging combination of regional dialects, specialized terminology, spontaneous speech, and multilingual expressions.

We evaluated Audar-ASR-V2-Edge on Arabic clinical conversations from the UAE and Saudi Arabia using the [Open Clinical Conversations Arabic dataset](https://huggingface.co/datasets/SullyHQ/open-clinical-conversations-ar).

V2-Edge runs locally, allowing sensitive audio to remain within the deployment environment.

<!-- Insert existing clinical ASR benchmark visualization here. -->

### Clinical Benchmark Results

| Evaluation | Audar V2 Edge | Deepgram Nova-3 | Sully API | Edge Speed |
|:---|---:|---:|---:|---:|
| UAE — 10 clinical conversations | **10.15%** | 19.22% | 20.85% | 5.0× RT |
| Saudi Arabia — Riyadh, Najdi Arabic | **11.45%** | 26.90% | — | 5.7× RT |

WER is reported on Arabic speech turns. Lower is better.

> **Protocol difference:** Audar-ASR-V2-Edge was evaluated on reference-segmented Arabic turns. The Deepgram Nova-3 and Sully API results are published whole-file baselines from the dataset. Reference segmentation can materially affect recognition performance, so the comparison should be interpreted as indicative. A matched-input evaluation is required to establish direct model superiority.

<details>
<summary><strong>Complete Results Across 11 Clinical Conversations</strong></summary>

| Location | Specialty | Audar V2 Edge | Deepgram Nova-3 | Sully API |
|:---|:---|---:|---:|---:|
| Dubai | Sports Medicine | **7.93%** | 32.60% | 27.10% |
| Al Ain | Emergency Medicine | **8.12%** | 13.80% | 18.80% |
| Ajman | Mental Health | **9.26%** | 16.60% | 19.50% |
| Fujairah | Pediatric Dermatology | **9.98%** | 12.90% | 18.10% |
| Abu Dhabi | Obstetrics | **10.39%** | 14.60% | 13.90% |
| Dubai | Urgent Care | **10.77%** | 14.20% | 18.50% |
| Dubai | Geriatrics | **10.81%** | 24.80% | 22.20% |
| Ras Al Khaimah | Family Medicine | **10.87%** | 23.20% | 22.90% |
| Abu Dhabi | Family Medicine | **11.10%** | 18.90% | 23.20% |
| Sharjah | Pediatrics | **12.32%** | 20.60% | 24.30% |
| Riyadh | Diabetes and Ramadan | **11.45%** | 26.90% | — |

The published API baselines are available in the dataset's `annotations/*/baseline_asr.json` and `sully_asr.json` files, dated December 1, 2026.

Audar-ASR-V2-Edge was evaluated using standalone local inference without external recognition models.

</details>

Clinical evaluation measures transcription accuracy. Medical terminology, medication names, dosages, and other clinically significant information require qualified human review.

---

## Deployment

### One Model. Multiple Deployment Options.

Audar-ASR-V2-Edge supports local applications, native inference servers, and GPU-based processing through three runtime options.

| Runtime | Platform | Recommended Use |
|:---|:---|:---|
| **Python MLX** | Apple Silicon | Reference inference, evaluation, and development |
| **Native C++20** | Apple Silicon | Lightweight local applications and embedded services |
| **PyTorch CUDA** | NVIDIA GPUs | Batch inference and GPU-based processing |

### A. Native C++20 on Apple Silicon

The native runtime provides a lightweight C++20 inference server powered by MLX and Metal, with no Python or PyTorch dependency at runtime.

<!-- Insert existing native Apple Silicon performance visualization here. -->

#### Native Runtime Performance

| Metric | Reported Result |
|:---|---:|
| Native server binary | 1.7 MB |
| Cold start | 1.26 seconds |
| Active memory | 1.81 GB |
| Idle memory | 0.08 GB |
| Transcription speed, beam 4 | 6.3× real time |
| Transcription speed, beam 1 | 10.5× real time |
| Runtime | C++20 / MLX / Metal |
| MLX version | 0.32.5 |

Performance depends on hardware, recording duration, decoding configuration, and system workload. Memory figures describe the reported runtime measurements, excluding a universal minimum system-memory requirement.

#### Build Requirements

- macOS on Apple Silicon
- Git
- CMake
- Xcode Command Line Tools
- MLX 0.32.5 C++ SDK

The build script uses `MLX_ROOT` when configured. Otherwise, it checks for a compatible Homebrew MLX installation and falls back to building the pinned MLX source commit.

Building MLX from source requires full Xcode with the Metal toolchain.

#### Build and Launch

From the downloaded model directory:

```bash
bash sglang_omni_mlx_native/build.sh
bash sglang_omni_mlx_native/start_native_edge.sh
```

The native server starts at:

```text
http://127.0.0.1:8892
```

#### Transcribe Audio via HTTP

```bash
curl -s http://127.0.0.1:8892/v1/audio/transcriptions \
  -F "file=@sample_16k.wav" \
  -F "mode=ar" \
  -F "beam=4"
```

#### Available API Endpoints

| Endpoint | Method | Description |
|:---|:---|:---|
| `/v1/audio/transcriptions` | POST | Audio transcription |
| `/v1/models` | GET | Available models |
| `/health` | GET | Server health |

The native runtime supports HTTP and Server-Sent Events (SSE) for compatible applications.

> **Accuracy note:** The native server currently produces different transcripts from the Python MLX reference runtime on some inputs. Use Python MLX when reproducing the headline benchmark results.

### B. Python MLX

The Python MLX runtime is the reference implementation for the published Arabic ASR evaluation.

#### Install

```bash
python -m pip install -r requirements.txt
```

#### Arabic Transcription

```bash
python -m examples.transcribe sample_16k.wav \
  --mode ar \
  --beam 4
```

#### English Transcription

```bash
python -m examples.transcribe sample_16k.wav \
  --mode en \
  --beam 4
```

#### Automatic Language Selection

```bash
python -m examples.transcribe sample_16k.wav \
  --mode auto \
  --beam 4
```

#### Local Web Interface and Streaming

```bash
python -m pip install -r requirements-server.txt
sh serve.sh
```

The local interface is available at:

```text
http://127.0.0.1:8891
```

The server supports local microphone input and WebSocket streaming.

### C. PyTorch on NVIDIA GPUs

The PyTorch runtime loads the same `weights/` directory and unpacks the 4-bit and 6-bit tensors at initialization.

Specialist adapters are applied independently. Batched decoding shares tensor computation while maintaining a separate search for each audio clip.

#### Install

```bash
python3 -m pip install -r gpu/requirements.txt
```

#### Single-GPU Evaluation

```bash
python3 eval/reproduce_arabic_elm_46848.py \
  --manifest /path/to/manifest.jsonl \
  --model-dir . \
  --runtime torch \
  --device cuda \
  --beam 4 \
  --batch-size 8 \
  --pred-jsonl preds.jsonl
```

<details>
<summary><strong>Multi-GPU Evaluation</strong></summary>

Launch one process per GPU and combine the predictions for scoring.

```bash
for i in 0 1 2 3; do
  CUDA_VISIBLE_DEVICES=$i \
  python3 eval/reproduce_arabic_elm_46848.py \
    --manifest /path/to/manifest.jsonl \
    --model-dir . \
    --runtime torch \
    --device cuda \
    --beam 4 \
    --batch-size 8 \
    --shard "$i/4" \
    --pred-jsonl "preds_$i.jsonl" &
done

wait

python3 eval/reproduce_arabic_elm_46848.py \
  --manifest /path/to/manifest.jsonl \
  --score-only \
  --pred-jsonl 'preds_*.jsonl'
```

</details>

#### GPU Performance

The following measurements were collected on a 180-clip evaluation subset, with 30 clips per dataset, using an NVIDIA A100 shared with other workloads.

| Configuration | Macro WER ↓ | Speed | GPU Memory |
|:---|---:|---:|---:|
| PyTorch BF16, batch size 1 | 16.34% | 2.5× RT | ~7 GB |
| PyTorch BF16, batch size 8 | 16.76% | 9.6× RT | ~8 GB |
| Python MLX reference | 16.04% | — | — |

All configurations used `mode=ar` and `beam=4`.

These measurements represent a smaller runtime comparison subset and should be distinguished from the full six-dataset benchmark.

In float32 testing, batched and individual decoding produced identical transcripts across all 180 clips. BF16 decoding can introduce small differences depending on batch composition, batch size, and hardware.

### Decoding Modes

| Mode | Description | Recommended Use |
|:---|:---|:---|
| `ar` | Arabic decoding with all Arabic specialists enabled. | General Arabic transcription and benchmark evaluation. |
| `auto` | Automatic English detection followed by English or Arabic decoding in Python MLX. | Audio collections containing Arabic and English. |
| `en` | English decoding. | English speech. |
| `natural_live` | Conversational decoding with the formal Arabic specialist disabled. | Live conversational captions. |
| `emirati` | Conversational decoding optimized for Gulf speech. | Emirati and Gulf conversations. |

**Runtime-specific behaviour**

- Python MLX supports automatic English detection.
- The native C++ server treats `auto` as `ar`.
- The PyTorch runtime does not provide automatic English detection.
- Batched PyTorch decoding supports Arabic modes.
- `natural_live` and `emirati` can reduce accuracy on formal Arabic speech.

For reproducible Arabic benchmark results, use:

```text
Runtime: Python MLX
Mode: ar
Beam size: 4
```

---

## Architecture

Audar-ASR-V2-Edge combines acoustic modeling, specialized speech recognition, adaptive routing, and efficient generative decoding within a compact on-device checkpoint.

### Acoustic Encoder

A Conformer-based acoustic front end uses relative-position attention to represent speech features, including rapid phonetic transitions, consonant gemination, and dialectal prosody.

### Acoustic Specialist Routing

An acoustic routing mechanism selects specialized representations according to the characteristics of the incoming speech.

The architecture includes specialization for:

- Emirati and Saudi Arabic
- Regional Arabic dialects
- Formal and broadcast Arabic
- English speech

Standard Arabic decoding does not require an explicit regional dialect prompt.

### Adaptive Latent Conditioning

A lightweight conditioning mechanism aligns acoustic representations with the generative decoder, supporting efficient speech recognition within a compact model footprint.

### Efficient Decoding

The inference architecture incorporates:

- Confidence-gated speculative decoding
- Adaptive beam search
- Monotonic CTC verification
- Quantized model weights
- Hardware-optimized Metal execution
- Specialized acoustic adapters

These components are designed to balance transcription accuracy, computational efficiency, and memory consumption.

---

## Evaluation and Reproducibility

Audar-ASR-V2-Edge includes evaluation scripts and machine-readable results to support external review and reproduction.

### Arabic ASR Benchmark

The evaluation covers six Arabic speech recognition datasets.

| Dataset | Utterances |
|:---|---:|
| Common Voice 18 | 10,471 |
| MASC Clean | 8,612 |
| MASC Noisy | 9,394 |
| MGB-2 | 5,365 |
| SADA | 6,188 |
| Casablanca | 6,818 |
| **Total** | **46,848** |

The reported average WER is the unweighted arithmetic mean of the six individual dataset WER values.

```text
Macro WER = (WER₁ + WER₂ + WER₃ + WER₄ + WER₅ + WER₆) / 6
```

### Reproduce Arabic ASR Results

Prepare the evaluation datasets and a JSONL manifest, then run:

```bash
python3 eval/reproduce_arabic_elm_46848.py \
  --manifest /path/to/official_arabic_fullboard_manifest.jsonl \
  --model-dir . \
  --device gpu \
  --beam 4
```

Each manifest entry should contain the audio path, reference transcription, and dataset identifier.

```json
{"audio": "/path/to/clip.wav", "target": "النص المرجعي", "tag": "cv18"}
```

Supported dataset identifiers:

```text
cv18
masc_clean
masc_noisy
mgb2
sada
casablanca
```

The evaluation harness uses the Arabic `ar` decoding configuration and the `elm_eval.py` normalization procedure.

### Reproduce Clinical ASR Results

Download the [Open Clinical Conversations Arabic dataset](https://huggingface.co/datasets/SullyHQ/open-clinical-conversations-ar) and run:

```bash
python3 eval/reproduce_sully_arabic_medical.py \
  --sully-dir /path/to/open-clinical-conversations-ar \
  --device gpu \
  --tier clean \
  --beam 4
```

### Evaluation Artifacts

| Resource | Location |
|:---|:---|
| Evaluation scripts | [`eval/`](eval/) |
| Machine-readable results | [`eval/results/`](eval/results/) |
| Summary metrics | [`eval/metrics.json`](eval/metrics.json) |
| Six-dataset Arabic results | [`eval/results/arabic_open_asr_46848.json`](eval/results/arabic_open_asr_46848.json) |
| Model weights | [`weights/`](weights/) |

### Runtime Consistency

Different inference implementations may produce different outputs due to precision, decoding behaviour, and runtime-specific optimizations.

A 180-clip comparison using `beam=4` produced the following results.

| Runtime | Macro WER ↓ |
|:---|---:|
| Python MLX reference | 16.04% |
| Native C++20 | 19.55% |
| PyTorch BF16, batch size 1 | 16.34% |
| PyTorch BF16, batch size 8 | 16.76% |

The native C++ implementation produced identical transcripts to Python MLX on 96 of the 180 evaluated clips.

Use the Python MLX runtime with `--model-dir .` when reproducing the headline benchmark results.

### Evaluation Scope and Disclosures

**Benchmark status**

The results for this checkpoint were measured internally by AudarAI. They do not constitute an official leaderboard submission or endorsement by the benchmark maintainers.

**Dataset coverage**

The 46,848 evaluated utterances correspond to the complete Hugging Face test splits used in this evaluation. The leaderboard maintainers' evaluation list may differ slightly, including previously reported totals of 46,757 utterances.

**Training data**

Training sources include research-restricted material, including MASC, SADA, and MGB-2. These datasets are also represented in the evaluation suite. Readers should consider this when interpreting the reported results. See the repository's [NOTICE](NOTICE) for further information.

**Clinical evaluation**

Clinical transcription was evaluated on reference-segmented Arabic turns. Published API baselines used whole-file inputs. Differences in segmentation and evaluation protocol should be considered when comparing performance.

**Performance measurements**

Inference speed and memory consumption vary with hardware, precision, beam size, recording duration, and system workload. Reported measurements describe the tested configurations.

---

## Intended Use

Audar-ASR-V2-Edge is designed for applications that benefit from compact, private, and locally deployable speech recognition.

### Personal Productivity

- Voice dictation
- Meeting and lecture transcription
- Voice notes
- Local desktop assistants
- Searchable audio archives

### Enterprise Applications

- Private speech processing
- On-premises transcription
- Arabic document and workflow automation
- Customer interaction analysis
- Internal knowledge management

### Edge and Embedded Applications

- Offline speech-enabled applications
- Voice interfaces
- Local accessibility tools
- Connected devices with sufficient computing resources
- Mobile and embedded research

### Research and Development

- Arabic speech recognition
- Dialectal speech modeling
- Low-resource speech processing
- Model compression and quantization
- Efficient inference
- Multilingual speech interfaces

Commercial applications are subject to the applicable licensing terms.

## Limitations

As with other automatic speech recognition systems, transcription quality depends on audio characteristics and the target application.

Known limitations include:

- Recognition accuracy varies across Arabic dialects and regional accents.
- Overlapping speakers, background noise, and low-quality recordings can reduce accuracy.
- Specialized vocabulary, proper names, numbers, and technical terminology may require additional validation.
- Arabic-English code-switching may produce inconsistent language or script selection.
- Different runtime implementations and numerical precision settings may produce different transcripts.
- The current release does not establish equivalent performance across all mobile or embedded platforms.
- Transcription output may contain omissions, substitutions, or generated text unsupported by the original audio.
- High-stakes applications require appropriate human review and domain-specific evaluation.

Users should evaluate the model on representative audio from their intended deployment environment.

---

## Release Notes

<details>
<summary><strong>December 18, 2026 — Runtime and Evaluation Updates</strong></summary>

### Python MLX

- Updated `auto` mode to use the same Arabic decoding behaviour as `ar` when English is not detected.
- Improved consistency on formal Arabic speech.
- Changed the default beam size from 1 to 4 for `EdgeRuntime.transcribe`, `python -m edge`, and `examples/transcribe.py`.
- Added configurable beam size to the local HTTP transcription server.

Users who evaluated earlier snapshots with `mode=auto` should rerun their evaluation with the updated runtime or explicitly select `mode=ar`.

### Native Runtime

- Improved clean-machine build support.
- Updated shell scripts to work without preserved executable permissions.
- Maintained compatibility with the pinned native MLX implementation.

### Evaluation

- Updated both evaluation harnesses to request `mode=ar` explicitly.
- Improved consistency across local and server-based evaluation paths.

</details>

---

## Explore AudarAI

### From Speech Recognition to Conversational Intelligence

AudarAI develops Arabic-first voice intelligence technologies spanning speech recognition, speech generation, real-time conversation, and direct speech understanding.

| Model Family | Capabilities |
|:---|:---|
| **Audar ASR** | Accurate multilingual and dialect-aware speech recognition. |
| **Audar TTS** | Natural, expressive, and multilingual speech synthesis. |
| **Audar Live** | Real-time conversational voice intelligence. |
| **Audar Speech2Action** | Direct speech-to-action intelligence for interactive applications. |
| **Audar Capture** | Voice capture, transcription, summarization, and workflow intelligence. |

Explore our models, research, and products.

[**AudarAI Website**](https://www.audarai.com/) ·
[**Hugging Face Models**](https://huggingface.co/audarai) ·
[**Voice Platform**](https://voice.audarai.com/)

### Related Models

| Model | Description |
|:---|:---|
| [Audar-ASR-V2-Edge](https://huggingface.co/audarai/Audar-ASR-V2-Edge) | Next-generation compact Arabic ASR for on-device inference. |
| [Audar-ASR-V1-Turbo](https://huggingface.co/audarai/Audar-ASR-V1-Turbo) | High-performance Arabic speech recognition with multiple deployment formats. |
| [Explore all AudarAI models](https://huggingface.co/audarai) | Discover additional speech and voice intelligence models. |

---

## Enterprise Solutions

AudarAI provides voice intelligence infrastructure for organizations requiring private deployment, specialized models, and control over their data.

Our enterprise capabilities include:

- **On-premises deployment** — Run voice intelligence within your own infrastructure.
- **Sovereign AI infrastructure** — Support data residency and local processing requirements.
- **Domain adaptation** — Customize speech recognition for specialized terminology, industries, and dialects.
- **Real-time APIs** — Integrate low-latency speech recognition and voice intelligence into existing applications.
- **Speaker diarization** — Extend transcription with speaker identification capabilities.
- **Dedicated inference** — Deploy optimized inference infrastructure for high-volume workloads.
- **Enterprise support** — Access integration assistance, optimization, and dedicated support.

For commercial licensing, custom model development, and enterprise deployment, visit [AudarAI](https://www.audarai.com/).

---

## License

Audar-ASR-V2-Edge is released under the [AudarAI Community License v1.0](https://www.audarai.com/license/audarai-community-license-v1.0).

The license supports research, education, evaluation, prototyping, and limited commercial use by qualifying Community Entities, subject to its terms and conditions.

Enterprise deployments, commercial applications exceeding the Community Entity thresholds, and Model-as-a-Service offerings require an AudarAI Enterprise License or a separate written commercial agreement.

Please review the complete licensing terms and applicable third-party notices before using, modifying, or distributing the model.

- [AudarAI Community License v1.0](https://www.audarai.com/license/audarai-community-license-v1.0)
- [Repository License](LICENSE)
- [Third-Party Notices](NOTICE)

For enterprise licensing and commercial inquiries, please contact [AudarAI](https://www.audarai.com/).

---

## Citation

If you use Audar-ASR-V2-Edge in your research or applications, please cite the model using the following BibTeX entry.

```bibtex
@misc{audarai2026asrv2edge,
  title        = {Audar-ASR-V2-Edge: Frontier Arabic Speech Recognition on Device},
  author       = {{AudarAI Labs}},
  year         = {2026},
  month        = {December},
  publisher    = {AudarAI},
  howpublished = {Hugging Face},
  url          = {https://huggingface.co/audarai/Audar-ASR-V2-Edge}
}
```

---

<p align="center">
  <strong>AudarAI</strong>
  <br>
  <sub>Leading Arabic Voice Intelligence</sub>
</p>

<p align="center">
  <strong>Speak with Everyone. Interact with Everything.</strong>
</p>

<p align="center">
  Creating advanced conversational AI systems that enable natural,<br>
  human-like interactions across languages and applications.
</p>

<p align="center">
  <a href="https://www.audarai.com/">Website</a>
  &nbsp;·&nbsp;
  <a href="https://app.audarai.com/">Voice Platform</a>
  &nbsp;·&nbsp;
  <a href="https://huggingface.co/audarai">Hugging Face</a>
  &nbsp;·&nbsp;
  <a href="https://www.audarai.com/license/audarai-community-license-v1.0">License</a>
</p>

<p align="center">
  <sub>© 2026 AUDARAI PTE. LTD. All rights reserved.</sub>
</p>