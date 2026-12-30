# ASR Lab 2026 — أفضل نماذج تحويل الكلام إلى نص خفيفة (عربي + إنجليزي)

تقرير بحثي وتقييم عملي مستقل لنماذج ASR الخفيفة التي تدعم العربية والإنجليزية، مع قياس فعلي للدقة (WER/CER) والسرعة على المعالج والذاكرة والحجم.

> 🌐 **التقرير المباشر:** <https://lab.i8x.net/speech-to-text-asr/> · **المصدر:** [rn0x-lab/speech-to-text-asr](https://github.com/rn0x/rn0x-lab/tree/main/speech-to-text-asr)

- **التقرير الكامل (يعمل محليًا أيضًا):** [`index.html`](index.html) — صفحة عربية RTL تفاعلية برسوم بيانية وبطاقات لكل نموذج وأمثلة حقيقية مع تمييز الأخطاء.
- **البيانات الخام:** `results/<model>.json` (نص كل مقطع لكل نموذج) و`results/summary.json`.
- **الأكواد:** `bench/` (سكربتات التنزيل والتشغيل والتقييم وبناء الصفحة).
- **النماذج والأوزان:** غير مضمّنة في المستودع (‎~17GB) — دليل التنزيل والتراخيص في [`MODELS.md`](MODELS.md).

## المنهجية باختصار

- **الاختبار:** FLEURS test — العربية `ar_eg` (30 مقطعًا، 328.3 ث) والإنجليزية `en_us` (30 مقطعًا، 276.3 ث)، نفس المقاطع لكل النماذج، اختيار موزّع بانتظام من كامل المجموعة.
- **العتاد:** Intel Core i5-12450H (8 أنوية/12 خيطًا، التردد مقيد عند 2.0GHz في بيئة الاختبار)، 24GB RAM، Windows 11، Python 3.14، **CPU فقط** (RTX 2050 غير مستخدمة).
- **الإعداد:** 4 خيوط CPU لكل نموذج (استثناء: Sirocco على 16 خيطًا لأنه 2.1B ولا يعمل عمليًا على جهاز محدود)، فك ترميز جشع، بدون VAD (ما لم يكن مدمجًا في النموذج)، بدون GPU.
- **WER (قياسي):** إزالة الترقيم وحالة الأحرف، للعربية إزالة التشكيل/التطويل وتوحيد الألف والياء والتاء المربوطة (ى→ي، ة→ه، ؤ→و، ئ→ي)، وتوسيع الأرقام إلى كلمات («100%» = «one hundred percent»).
- **WER (خفيف):** بدون طيّ الياء/التاء وبدون توسيع الأرقام. **WER (خام):** مع الترقيم وحالة الأحرف.
- **السرعة:** ×الزمن الحقيقي = ثواني الصوت / ثواني المعالجة (أعلى = أسرع)، بعد تسخين، بدون زمن تحميل النموذج.

## النتائج (مختصرة)


### العربية (FLEURS ar_eg)

| # | النموذج | الحجم | الكمّ | WER | CER | WER خفيف | WER خام | ×الزمن الحقيقي | p50 | ذروة الذاكرة | الترخيص |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | Cohere Transcribe 2 Nano (Q8_0) | 528 MB | Q8_0 | **2.87%** | 0.62% | 3.40% | 14.36% | 6.4× | 1704 ms | 774 MB | Apache-2.0 |
| 2 | Cohere Transcribe 2 Nano (Q4_K_M) | 335 MB | Q4_K_M | **3.04%** | 0.65% | 3.57% | 14.53% | 7.5× | 1384 ms | 581 MB | Apache-2.0 |
| 3 | Cohere Transcribe 2 (Q4_K_M) | 1405 MB | Q4_K_M | **3.04%** | 0.65% | 3.23% | 14.70% | 2.5× | 4362 ms | 1638 MB | Apache-2.0 |
| 4 | Cohere Transcribe Arabic 07-2026 (Q4_K_M) | 1558 MB | Q4_K_M | **3.72%** | 0.94% | 4.25% | 14.70% | 2.0× | 5294 ms | 2931 MB | Apache-2.0 |
| 5 | TinyASR Arabic (INT4, official) | 31 MB | INT4 (tzf.gz) | **4.05%** | 0.91% | 4.59% | 16.07% | 25.5× | 385 ms | 226 MB | Apache-2.0 |
| 6 | Sirocco-ASR-v1 (2.1B, Arabic specialist) | 4268 MB | bf16 | **4.39%** | 0.97% | 4.25% | 16.41% | 0.4×* | 25872 ms | 9251 MB | CC-BY-NC-4.0 |
| 7 | Nemotron 3.5 ASR Streaming 0.6B (Q8_0) | 751 MB | Q8_0 | **8.78%** | 2.00% | 8.67% | 20.34% | 4.4× | 2526 ms | 1403 MB | OpenMDW-1.1 |
| 8 | Whisper Turbo Arabic fine-tune (int8, faster-whisper) | 820 MB | int8 (CT2) | **9.29%** | 2.41% | 9.69% | 25.13% | 1.0× | 10255 ms | 1712 MB | بطاقة النموذج |
| 9 | Whisper large-v3-turbo (int8, faster-whisper) | 1618 MB | int8 (CT2) | **9.46%** | 2.14% | 10.03% | 25.81% | 0.7× | 15083 ms | 1995 MB | MIT |
| 10 | Qwen3-ASR 1.7B (Q4_K_M) | 1320 MB | Q4_K_M | **10.30%** | 2.55% | 10.88% | 19.66% | 1.6× | 7029 ms | 2051 MB | Apache-2.0 |
| 11 | Moonshine base Arabic (Q8_0) | 78 MB | Q8_0 | **11.99%** | 3.52% | 11.73% | 26.50% | 10.9× | 917 ms | 262 MB | Moonshine AI Community |
| 12 | Qwen3-ASR 0.6B (Q8_0) | 850 MB | Q8_0 | **15.37%** | 4.08% | 16.16% | 25.81% | 3.0× | 3539 ms | 1576 MB | Apache-2.0 |
| 13 | Omnilingual ASR CTC 300M (int8 ONNX) | 365 MB | int8 (ONNX) | **15.88%** | 5.11% | 15.48% | 30.09% | 6.6× | 1625 ms | 1174 MB | Apache-2.0 |
| 14 | Nawah ASR 60M Max Arabic (ONNX int8) | 72 MB | int8 (ONNX) | **16.55%** | 4.81% | 17.01% | 31.62% | 25.3× | 401 ms | 456 MB | بطاقة النموذج |
| 15 | Vosk Arabic MGB-2 0.4 | 698 MB | Kaldi | **22.82%** | 8.51% | 22.06% | 33.83% | 1.3× | 7484 ms | 785 MB | Apache-2.0 |
| 16 | Whisper small Arabic dialectal v2 (Q8_0) | 270 MB | Q8_0 | **22.97%** | 6.22% | 23.81% | 34.70% | 2.2× | 4302 ms | 513 MB | بطاقة النموذج |
| 17 | Whisper small (Q8_0, transcribe.cpp) | 270 MB | Q8_0 | **26.01%** | 6.78% | 27.04% | 37.61% | 2.4× | 4389 ms | 532 MB | MIT |
| 18 | Whisper small (int8, faster-whisper) | 484 MB | int8 (CT2) | **27.20%** | 7.22% | 28.06% | 38.80% | 3.5× | 3090 ms | 745 MB | MIT |
| 19 | Whisper base (int8, faster-whisper) | 145 MB | int8 (CT2) | **44.26%** | 13.59% | 45.24% | 53.67% | 9.1× | 1189 ms | 361 MB | MIT |
| 20 | Whisper tiny (int8, faster-whisper) | 76 MB | int8 (CT2) | **63.01%** | 24.86% | 63.09% | 68.55% | 20.5× | 514 ms | 291 MB | MIT |

### الإنجليزية (FLEURS en_us)

| # | النموذج | الحجم | الكمّ | WER | CER | WER خفيف | WER خام | ×الزمن الحقيقي | p50 | ذروة الذاكرة | الترخيص |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | Cohere Transcribe 2 (Q4_K_M) | 1405 MB | Q4_K_M | **4.26%** | 1.99% | 4.76% | 10.71% | 3.5× | 2488 ms | 1638 MB | Apache-2.0 |
| 2 | Cohere Transcribe 2 Nano (Q8_0) | 528 MB | Q8_0 | **4.57%** | 2.04% | 5.08% | 10.88% | 9.9× | 841 ms | 774 MB | Apache-2.0 |
| 3 | Cohere Transcribe 2 Nano (Q4_K_M) | 335 MB | Q4_K_M | **4.73%** | 2.07% | 5.24% | 10.88% | 7.7× | 1146 ms | 581 MB | Apache-2.0 |
| 4 | Qwen3-ASR 1.7B (Q4_K_M) | 1320 MB | Q4_K_M | **5.05%** | 2.23% | 5.56% | 12.83% | 1.7× | 4972 ms | 2051 MB | Apache-2.0 |
| 5 | Qwen3-ASR 0.6B (Q8_0) | 850 MB | Q8_0 | **5.21%** | 2.26% | 5.71% | 12.50% | 2.4× | 3539 ms | 1576 MB | Apache-2.0 |
| 6 | Parakeet TDT 0.6B v3 (Q8_0) | 740 MB | Q8_0 | **5.36%** | 2.34% | 5.71% | 12.34% | 6.1× | 1247 ms | 1340 MB | CC-BY-4.0 |
| 7 | Whisper large-v3-turbo (int8, faster-whisper) | 1618 MB | int8 (CT2) | **6.47%** | 2.75% | 6.98% | 11.85% | 0.4× | 19837 ms | 1995 MB | MIT |
| 8 | SenseVoice Small (Q8_0) | 253 MB | Q8_0 | **7.41%** | 3.37% | 8.25% | 15.58% | 13.4× | 585 ms | 441 MB | Apache-2.0 |
| 9 | Whisper small (int8, faster-whisper) | 484 MB | int8 (CT2) | **8.67%** | 3.65% | 9.21% | 15.58% | 3.2× | 2421 ms | 745 MB | MIT |
| 10 | Whisper small (Q8_0, transcribe.cpp) | 270 MB | Q8_0 | **8.83%** | 3.67% | 9.37% | 15.58% | 2.7× | 3280 ms | 532 MB | MIT |
| 11 | Nemotron 3.5 ASR Streaming 0.6B (Q8_0) | 751 MB | Q8_0 | **9.15%** | 3.94% | 10.48% | 19.16% | 5.7× | 1546 ms | 1403 MB | OpenMDW-1.1 |
| 12 | Cactus Whistle (16.9MB, English) | 17 MB | Cactus QAT | **12.46%** | 4.90% | 13.65% | 20.46% | 4.8× | 1882 ms | 142 MB | Apache-2.0 |
| 13 | Whisper tiny (int8, faster-whisper) | 76 MB | int8 (CT2) | **14.83%** | 6.15% | 15.40% | 21.43% | 19.9× | 454 ms | 291 MB | MIT |
| 14 | TinyASR English (INT4, official) | 32 MB | INT4 (tzf.gz) | **15.77%** | 10.42% | 16.35% | 23.70% | 56.3× | 131 ms | 206 MB | Apache-2.0 |
| 15 | Moonshine streaming tiny (Q8_0) | 50 MB | Q8_0 | **19.09%** | 10.01% | 20.00% | 25.32% | 35.7× | 227 ms | 290 MB | MIT |
| 16 | Omnilingual ASR CTC 300M (int8 ONNX) | 365 MB | int8 (ONNX) | **21.61%** | 8.46% | 21.11% | 38.47% | 6.2× | 1264 ms | 1174 MB | Apache-2.0 |
| 17 | Vosk English small 0.15 | 71 MB | Kaldi | **22.08%** | 10.75% | 23.81% | 40.75% | 6.8× | 1365 ms | 264 MB | Apache-2.0 |
| 18 | Whisper base (int8, faster-whisper) | 145 MB | int8 (CT2) | **26.18%** | 17.79% | 26.82% | 34.90% | 9.9× | 883 ms | 361 MB | MIT |

`*` Sirocco: 16 خيطًا وذاكرة ~9GB. · Vosk AR: قيس على 10 مقاطع موزّعة (115.8 ث) بدل 30 بسبب بطئه الشديد.

## توصيات سريعة

- **أفضل دقة عربية/إنجليزية بحجم صغير:** Cohere Transcribe 2 Nano (Q8_0 ~528MB أو Q4_K_M ~335MB).
- **أفضل خيار فائق الخفة (هاتف/متصفح/WASM):** TinyASR (~31MB، INT4) — عربي 4.05% وإنجليزي 15.77% بسرعة 25–56×.
- **أفضل دقة مطلقة:** Cohere Transcribe 2.0 (2B) — لكنه أثقل وأبطأ (~3× على 4 خيوط).
- **إنجليزية فقط:** Parakeet TDT 0.6B v3 (5.36%) أو SenseVoice Small (7.41%، 13×) أو Moonshine streaming tiny (19%، 36×، 50MB).
- **عربي بأقل ذاكرة وسرعة قصوى:** TinyASR AR (31MB) وNawah 60M ONNX (72MB، 25×) وMoonshine base Arabic (78MB، 11×).
- **تجنّب على العربية:** Whisper tiny/base (63%/44%) وWhisper small (27%) وVosk AR (25% وبطيء).

## بنية المشروع

```
index.html              # التقرير التفاعلي (افتحه في المتصفح)
report/template.html    # قالب الصفحة (CSS/JS)
bench/                  # سكربتات التنزيل والتشغيل والتقييم وبناء التقرير
  specs.py              # تعريف النماذج وطريقة تشغيلها
  run_one.py            # تشغيل نموذج واحد وقياسه
  run_batch.py          # تشغيل عدة نماذج بالتسلسل
  textnorm.py           # التطبيع وحساب WER/CER
  combine.py            # تجميع النتائج -> summary.json
  build_report.py       # بناء index.html
results/                # نتائج كل نموذج (JSON) + summary.json
research/               # ملاحظات بحثية عن النماذج
audio/                  # 60 مقطع FLEURS المستخدمة فعليًا (ar_eg + en_us) + ملفات TSV
models/                 # (غير مرفوع) تُنزَّل عبر bench/download_models.py — انظر MODELS.md
```

## إعادة الإنتاج

```powershell
python -m pip install -r bench/requirements.txt   # الاعتماديات (Windows / CPU)
python bench/download_models.py                   # تنزيل النماذج (GGUF/CT2/ONNX/Vosk؛ ~17GB)
python bench/run_one.py cohere-nano-q8            # تشغيل نموذج واحد (يحفظ في results/)
python bench/run_batch.py fw-small ...            # تشغيل عدة نماذج بالتسلسل
python bench/combine.py && python bench/build_report.py && python bench/build_readme.py
```

> ملاحظة: الحزم الإضافية المطلوبة مثبتة في `bench/requirements.txt`: `tinyasr` (الرسمي)، `transcribe-cpp`، `faster-whisper`، `sherpa-onnx`، `vosk`، `kaldi-native-fbank`، `onnxruntime`، `cactus-compute`، `julius` (لـ Sirocco)، `num2words`. نماذج Vosk تُنزَّل من alphacephei.com، وأوزان TinyASR وCactus Whistle تُجلب تلقائيًا عبر حزمتَي pip. التفاصيل الكاملة في [`MODELS.md`](MODELS.md).
