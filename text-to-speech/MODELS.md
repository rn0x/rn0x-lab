# النماذج والأدوات — نَبْر (TTS)

> **الأوزان والبيئات الافتراضية والأدوات التنفيذية غير مضمّنة في المستودع** (‎~9GB + بيئات pip).
> هذا الدليل + `scripts/download_models.py` يعيدان كل شيء إلى مكانه الصحيح.
> النتائج الخام (`results/`) والعيّنات الصوتية (`audio/`) والتقرير (`index.html`) مضمّنة وجاهزة.

## 1) تنزيل كل شيء بأمر واحد

```powershell
# من جذر المستودع rn0x-lab
python -m pip install huggingface_hub
python text-to-speech/scripts/download_models.py
```

- **المجلدات المستهدفة:** `text-to-speech/models/` و`text-to-speech/tools/` (كلها مُستثناة في `.gitignore`).
- التحميل الكامل ‎~9GB. يمكن تحديد مجموعات فقط:

```powershell
python text-to-speech/scripts/download_models.py --list
python text-to-speech/scripts/download_models.py --only phonon audar qwen3-asr   # نماذج محددة
python text-to-speech/scripts/download_models.py --only tools                     # الأدوات فقط
python text-to-speech/scripts/download_models.py --no-tools                       # النماذج فقط
```

المجموعات المتاحة: `phonon` · `phonon31` · `supertonic` · `kokoro` · `qwen3-asr` · `audar` · `neucodec` · `fasih` · `tiny-voca` · `tools`.

## 2) قائمة النماذج

| النموذج | مكان الحفظ المحلي | الحجم | المصدر (Hugging Face) | الترخيص |
|---|---|---:|---|---|
| Phonon 40M Arabic (Q8_0) | `models/Gradium-Phonon-GGUF/40m-ar/` | ~92 MB + أصوات | `audio-cpp/audio.cpp-gguf` (الأصل: `gradium/phonon-40m-ar`) | CC BY-NC 4.0 (غير تجاري) |
| Phonon 40M English (Q8_0) | `models/Gradium-Phonon-GGUF/40m-en/` | ~92 MB + أصوات | `audio-cpp/audio.cpp-gguf` (الأصل: `gradium/phonon-40m-en`) | CC BY-NC 4.0 (غير تجاري) |
| Phonon 31M English (Q8_0) | `models/phonon-31m-en/` | ~82 MB + أصوات | `gradium/phonon-31m-en-audiocpp` | Apache-2.0 |
| أصوات Phonon (ammar, bilal, suhaib, preston, sterling, trevor) | `.../embeddings/<name>.safetensors` | ~1 MB/صوت | `gradium/phonon-voices` (تُعاد تسميتها من أسماء مجزّأة) | Apache-2.0 |
| Supertonic 3 (Q8_0) | `models/Supertonic-3-GGUF/supertonic-3-q8_0.gguf` | 184 MB | `audio-cpp/audio.cpp-gguf` (الأصل: `supertone-oss-archive/supertonic-3`) | OpenRAIL-M |
| Kokoro 82M (Q8_0 GGUF) | `models/Kokoro-82M-GGUF/kokoro-82m-q8_0.gguf` | 181 MB | `audio-cpp/audio.cpp-gguf` (الأصل: `hexgrad/Kokoro-82M`) | Apache-2.0 |
| Qwen3-ASR 0.6B (قاضي التقييم) | `models/Qwen3-ASR-0.6B-GGUF/qwen3-asr-0.6b-q8_0.gguf` | 1098 MB | `audio-cpp/audio.cpp-gguf` (الأصل: `Qwen/Qwen3-ASR-0.6B`) | Apache-2.0 |
| Audar-TTS-V1-Flash (Q4_K_M) | `models/audar-flash/` | 444 MB + عيّنة مرجعية | `audarai/Audar-TTS-V1-Flash` | AudarAI Open License v1.0 |
| NeuCodec (لـ Audar) | `models/neucodec/` | 1107 MB | `neuphonic/neucodec` | Apache-2.0 |
| Fasih-TTS-V1 (XTTS-v2 fine-tune) | `models/fasih-tts-v1/` | 1791 MB | `NightPrince/Fasih-TTS-V1` | CPML (غير تجاري) |
| tiny-voca-arabic (ONNX) | `tools/tiny-voca-arabic-space/model.onnx` + `model.json` | 21 MB | `oddadmix/tiny-voca-arabic` (`onnx/`) | Apache-2.0 |

> التراخيص الكاملة وإشعارات الطرف الثالث في [`../NOTICE.md`](../NOTICE.md). النماذج غير التجارية (Phonon 40M، Fasih-TTS-V1) لا يجوز استخدام مخرجاتها تجاريًا.

## 3) الأدوات (`--only tools`)

| الأداة | مكان الحفظ | الحجم | المصدر | الترخيص |
|---|---|---:|---|---|
| audio.cpp build (Windows x64 CPU) | `tools/audio.cpp/` (‏`audiocpp_cli.exe`, `audiocpp_gguf.exe`, DLLs, `model_specs/`, `tools/`) | 41 MB (مضغوط) | [0xShug0/audio.cpp](https://github.com/0xShug0/audio.cpp) — الإصدار `v0.9.10-preview` | Apache-2.0 |
| eSpeak-NG data | `tools/audio.cpp/espeak-ng-data/` | ~18 MB | [espeak-ng/espeak-ng](https://github.com/espeak-ng/espeak-ng) (فرع `master`) | GPLv3+ |
| CATT diacritizer (ONNX) | `tools/tiny-voca-arabic-space/catt_tashkeel/onnx_models/ed_model/` | ~86 MB | [abjadai/catt](https://github.com/abjadai/catt) — `v2/ed_model_onnx.zip` | Apache-2.0 |

- `eSpeak-NG data` مطلوب لـ Kokoro عبر audio.cpp (`ESPEAK_DATA_PATH` في `scripts/run_benchmarks.py`).
- المشروع يحتوي في Git فقط: `tools/audio.cpp/model_specs/` + `tools/audio.cpp/LICENSE` + كود `tiny-voca-arabic-space` النصي (`app.py`, `tiny_voca_ar/`, `catt_tashkeel/`).

## 4) بيئات إعادة الإنتاج

```powershell
# من مجلد text-to-speech/
# 1) البيئة الأساسية (التشغيل الخفيف + التقييم): Python 3.12 + uv
uv venv --python 3.12 .venv
uv pip install --python .venv\Scripts\python.exe -r scripts\requirements.txt
#    أو: python -m pip install -r scripts\requirements.txt (داخل .venv)

# 2) بيئة Audar: تحتاج torch + neucodec + llama-cpp-python==0.3.19 + scipy + soundfile + numpy
#    (كانت .venv-audar في بيئة التطوير: Audar + NeuCodec + llama-cpp-python 0.3.19)
# 3) بيئة Fasih: coqui-tts==0.27.5 + torch 2.11 + transformers 4.57.1 + soundfile + numpy
#    (كانت .venv-fasih في بيئة التطوير)
```

- `scripts/run_benchmarks.py` و`run_lab.py` يفترضان مسارات Windows: `.venv\Scripts\python.exe`، `.venv-audar`، `.venv-fasih`، و`tools/audio.cpp/audiocpp_cli.exe`. على Linux/macOS عدّل `PY`/`PY_AUDAR`/`PY_FASIH`/`CLI` في أعلى `scripts/run_benchmarks.py` (و`CLI` في `run_lab.py`).
- تفاصيل الاعتماديات الفعلية محفوظة في `results/raw/*.log` وسجلات التشغيل.
- قاضي ASR المستخدم في `scripts/evaluate.py`: `Qwen3-ASR-0.6B-GGUF` عبر `audiocpp_cli.exe` (مجموعة `qwen3-asr`).

## 5) إعادة تشغيل القياس

```powershell
.venv\Scripts\python.exe scripts\run_benchmarks.py --force      # التشغيل (طويل: ~25-30 دقيقة)
.venv\Scripts\python.exe scripts\run_lab.py                     # أصوات مختبر الاستماع الإضافية
.venv\Scripts\python.exe scripts\evaluate.py --force-asr        # ASR + المقاييس الصوتية
.venv\Scripts\python.exe scripts\build_site.py                  # توليد assets/data/benchmark.js ونسخ الصوتيات
```

- لتشغيل نموذج واحد: `.venv\Scripts\python.exe scripts\run_benchmarks.py --only phonon_ar_40m --force`.
- كل شيء CPU فقط (`--backend cpu`، `CPUExecutionProvider`، `n_gpu_layers=0`).

## 6) ملاحظات

- `models/` و`tools/audio.cpp/*.exe|*.dll` و`tools/.../onnx_models/` كلها في `.gitignore`؛ لا ترفعها.
- عند إضافة نموذج جديد: أضفه إلى `scripts/run_benchmarks.py` (`MODELS`) + مجموعة في `scripts/download_models.py` + جدول `NOTICE.md` ثم أعد التشغيل والبناء.
