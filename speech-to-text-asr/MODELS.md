# النماذج والبيانات — ASR Lab 2026

> **النماذج والأوزان غير مضمّنة في المستودع** (‎~17GB). هذا الدليل يشرح كيف تعيد تنزيلها إلى `models/` ثم تعيد تشغيل أي قياس.
> بيانات القياس (60 مقطع FLEURS المستخدمة) **مضمّنة** في `audio/`، والنتائج الخام في `results/`.

## 1) التثبيت والتنزيل

```powershell
# من جذر المستودع rn0x-lab
python -m pip install -r speech-to-text-asr/bench/requirements.txt

# كل النماذج (‎~17GB)
python speech-to-text-asr/bench/download_models.py

# مجموعة أو أكثر فقط (بالاسم المحلي في العمود الأول بالجدول)
python speech-to-text-asr/bench/download_models.py cohere-nano qwen06 fw-small vosk
```

- **مجلد الحفظ:** `speech-to-text-asr/models/<المجموعة>/` (مُستثنى في `.gitignore`).
- السكربت يستخدم `huggingface_hub`؛ يمكن ضبط `HF_TOKEN` لتجنب حدود التحميل المجهولة (اختياري).
- نماذج **Vosk** تُنزَّل من `alphacephei.com` وتُفكّ إلى `models/vosk/`.

## 2) قائمة النماذج

### نماذج GGUF / ONNX / CT2 (تُنزَّل بالسكربت)

| المجموعة المحلية | النموذج | الحجم | المصدر (Hugging Face) | المحرك | الترخيص |
|---|---|---:|---|---|---|
| `cohere-nano` | Cohere Transcribe 2 Nano (Q8_0 + Q4_K_M) | 528 / 335 MB | `handy-computer/cohere-transcribe-2.0-nano-gguf` | transcribe.cpp | Apache-2.0 |
| `cohere2` | Cohere Transcribe 2 (Q4_K_M) | 1405 MB | `handy-computer/cohere-transcribe-2.0-gguf` | transcribe.cpp | Apache-2.0 |
| `cohere-ar` | Cohere Transcribe Arabic 07-2026 (Q4_K_M) | 1558 MB | `handy-computer/cohere-transcribe-arabic-07-2026-gguf` | transcribe.cpp | Apache-2.0 |
| `qwen06` | Qwen3-ASR 0.6B (Q8_0) | 850 MB | `handy-computer/Qwen3-ASR-0.6B-gguf` | transcribe.cpp | Apache-2.0 |
| `qwen17` | Qwen3-ASR 1.7B (Q4_K_M) | 1320 MB | `handy-computer/Qwen3-ASR-1.7B-gguf` | transcribe.cpp | Apache-2.0 |
| `nemotron` | Nemotron 3.5 ASR Streaming 0.6B (Q8_0) | 751 MB | `handy-computer/nemotron-3.5-asr-streaming-0.6b-gguf` | transcribe.cpp | OpenMDW-1.1 |
| `whisper-turbo-tcpp` | Whisper large-v3-turbo (Q8_0) | ~1.6 GB | `handy-computer/whisper-large-v3-turbo-gguf` | transcribe.cpp | MIT |
| `whisper-small-tcpp` | Whisper small (Q8_0) | 270 MB | `handy-computer/whisper-small-gguf` | transcribe.cpp | MIT |
| `whisper-small-ar-dialectal` | Whisper small Arabic dialectal v2 (Q8_0) | 270 MB | `GhaythMahadin/whisper-small-arabic-dialectal-v2-gguf` | transcribe.cpp | بطاقة النموذج |
| `moonshine-base-ar` | Moonshine base Arabic (Q8_0) | 78 MB | `handy-computer/moonshine-base-ar-gguf` | transcribe.cpp | Moonshine AI Community |
| `moonshine-stream-tiny` | Moonshine streaming tiny (Q8_0) | 50 MB | `handy-computer/moonshine-streaming-tiny-gguf` | transcribe.cpp | MIT |
| `parakeet-v3` | Parakeet TDT 0.6B v3 (Q8_0) | 740 MB | `handy-computer/parakeet-tdt-0.6b-v3-gguf` | transcribe.cpp | CC-BY-4.0 |
| `sensevoice` | SenseVoice Small (Q8_0) | 253 MB | `handy-computer/SenseVoiceSmall-gguf` | transcribe.cpp | Apache-2.0 |
| `fw-turbo` | Whisper large-v3-turbo (int8 CT2) | 1618 MB | `deepdml/faster-whisper-large-v3-turbo-ct2` | faster-whisper | MIT |
| `fw-turbo-ar` | Whisper Turbo Arabic fine-tune (int8 CT2) | 820 MB | `dev-ahmedhany/whisper-large-v3-turbo-arabic-ft-ct2-int8` | faster-whisper | بطاقة النموذج |
| `fw-small` | Whisper small (int8 CT2) | 484 MB | `Systran/faster-whisper-small` | faster-whisper | MIT |
| `fw-base` | Whisper base (int8 CT2) | 145 MB | `Systran/faster-whisper-base` | faster-whisper | MIT |
| `fw-tiny` | Whisper tiny (int8 CT2) | 76 MB | `Systran/faster-whisper-tiny` | faster-whisper | MIT |
| `nawah-onnx` | Nawah ASR 60M Max Arabic (int8 ONNX) | 72 MB | `oddadmix/Nawah-ASR-60M-Max-Arabic-ONNX` | onnxruntime | بطاقة النموذج |
| `omnilingual` | Omnilingual ASR CTC 300M (int8 ONNX) | 365 MB | `csukuangfj/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12` | sherpa-onnx | Apache-2.0 |
| `sirocco` | Sirocco-ASR-v1 (2.1B, bf16) | 4268 MB | `AI71ai/Sirocco-ASR-v1` | transformers | CC-BY-NC-4.0 |
| `vosk` | Vosk Arabic MGB-2 0.4 + Vosk English small 0.15 | 698 / 71 MB | `alphacephei.com/vosk/models` | vosk | Apache-2.0 |

### نماذج تُنزَّل تلقائيًا من حزم pip عند أول تشغيل

| النموذج | الحجم | كيف يُجلب | الترخيص |
|---|---:|---|---|
| TinyASR Arabic / English (INT4) | ~31 / 32 MB | تُنزَّل حزمة `tinyasr` الأوزان عند أول `tinyasr.Model(...)` | Apache-2.0 |
| Cactus Whistle (16.9MB) | ~17 MB | تُنزَّل حزمة `cactus-compute` الأوزان عند أول `cactus.Whistle()` | Apache-2.0 |

> التراخيص الكاملة وإشعارات الطرف الثالث في [`../NOTICE.md`](../NOTICE.md). بعض النماذج غير تجارية (Sirocco-ASR-v1، Moonshine base Arabic، وبعض نماذج Whisper المجتمعية) — راجع بطاقاتها قبل الاستخدام التجاري.

## 3) بيانات الاختبار (FLEURS)

- **المضمّن في المستودع:** 60 مقطعًا مستخدمًا فعليًا في القياس (30 `ar_eg` + 30 `en_us`، 16kHz أحادي) في `audio/fleurs_ar/test/` و`audio/fleurs_en/test/`، مع `audio/fleurs_ar_test.tsv` و`audio/fleurs_en_test.tsv`، وقائمة النصوص والتوقيتات في `bench/manifest.json`.
- **كيف اختيرت:** اختيار موزّع بانتظام من كامل مجموعة اختبار FLEURS (انظر `bench/make_manifest.py`).
- **استعادة كامل مجموعة الاختبار (اختياري):**

```powershell
python -m pip install datasets soundfile
python -c "from datasets import load_dataset; ds = load_dataset('google/fleurs', 'ar_eg', split='test')"
```

(المجموعة: `google/fleurs` بترخيص CC BY 4.0.)

## 4) إعادة تشغيل القياس

```powershell
cd speech-to-text-asr

# نموذج واحد — يحفظ النتيجة في results/<id>.json
python bench/run_one.py cohere-nano-q8

# عدة نماذج بالتسلسل (سجلات في bench/logs/)
python bench/run_batch.py fw-small fw-base fw-tiny

# إعادة تجميع الملخص وبناء التقرير والـ README
python bench/combine.py
python bench/build_report.py
python bench/build_readme.py
```

- معرّفات النماذج (`cohere-nano-q8`، `qwen3-06-q8`، …) في `bench/specs.py`.
- النتائج المنشورة في `results/` جاهزة؛ لا تحتاج إعادة التشغيل إلا للتحقق أو إضافة نموذج.
- اختبرت السكربتات على Windows 11 مع Python 3.14 وCPU فقط (4 خيوط، باستثناء Sirocco على 16 خيطًا).

## 5) ملاحظات

- `bench/download_models.py` لا يشمل Sirocco's `transformers` runtime ولا حزم المحركات — ثبّتها من `bench/requirements.txt`.
- عند إضافة نموذج جديد: أضفه إلى `bench/specs.py` + `bench/download_models.py` + `NOTICE.md` ثم شغّل `run_one.py` وأعد البناء.
