# tools/ — أدوات المشروع (بدون أوزان أو تنفيذيات)

هذا المجلد يحتفظ في Git بالملفات الصغيرة اللازمة للفهم وإعادة الإنتاج فقط. الأوزان والتنفيذيات الثقيلة تُنزَّل عبر:

```powershell
python text-to-speech/scripts/download_models.py --only tools
```

## المحتوى المضمّن في المستودع

| المسار | الوصف | الترخيص |
|---|---|---|
| `audio.cpp/model_specs/` | مواصفات عائلات النماذج وطريقة تنزيلها من مشروع audio.cpp (مرجع لمصادر الأوزان) | Apache-2.0 |
| `audio.cpp/LICENSE` | ترخيص audio.cpp (© ShugoAI LLC) | Apache-2.0 |
| `tiny-voca-arabic-space/app.py` · `requirements.txt` · `README.md` · `LICENSE` | تطبيق مساحة العرض الأصلية لـ tiny-voca-arabic | Apache-2.0 |
| `tiny-voca-arabic-space/tiny_voca_ar/*.py` | كود الواجهة العربية (أرقام، تشكيل، فونيمات) | Apache-2.0 |
| `tiny-voca-arabic-space/catt_tashkeel/*.py` | نسخة مضمّنة من مشكّل CATT | Apache-2.0 |

## ما يُنزَّل ولا يُرفع

| المسار بعد التنزيل | المصدر | الحجم |
|---|---|---:|
| `audio.cpp/audiocpp_cli.exe` · `audiocpp_gguf.exe` · `audiocpp_server.exe` · DLLs · `tools/` · `model_specs/` | [0xShug0/audio.cpp](https://github.com/0xShug0/audio.cpp) — الإصدار `v0.9.10-preview` (بناء Windows x64 CPU) | 41 MB مضغوط |
| `audio.cpp/espeak-ng-data/` | [espeak-ng/espeak-ng](https://github.com/espeak-ng/espeak-ng) | ~18 MB |
| `tiny-voca-arabic-space/model.onnx` + `model.json` | [oddadmix/tiny-voca-arabic](https://huggingface.co/oddadmix/tiny-voca-arabic) (`onnx/`) | 21 MB |
| `tiny-voca-arabic-space/catt_tashkeel/onnx_models/ed_model/` | [abjadai/catt](https://github.com/abjadai/catt) — `releases/download/v2/ed_model_onnx.zip` | ~86 MB |

- `audio.cpp` يُستخدم لتشغيل Kokoro وPhonon وSupertonic وQwen3-ASR (قاضي التقييم) عبر `--task tts` / `--task asr`.
- `espeak-ng-data` مطلوب لـ Kokoro (متغير البيئة `ESPEAK_DATA_PATH` في `scripts/run_benchmarks.py`).
- تفاصيل النماذج وأحجامها وتراخيصها في [`../MODELS.md`](../MODELS.md) و[`../../NOTICE.md`](../../NOTICE.md).
