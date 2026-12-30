# NOTICE — إشعارات الطرف الثالث

هذا الملف يوضّح تراخيص المكوّنات الخارجية المرتبطة بمشاريع `rn0x-lab`.

- **أكواد وسكربتات `rn0x-lab`** الأصلية مرخّصة بـ **MIT** (انظر [`LICENSE`](LICENSE)).
- **المحتوى الأصلي** (التقارير، النصوص، الجداول، الرسوم، الوثائق) مرخّص بـ **CC BY 4.0** (انظر [`LICENSE-CONTENT`](LICENSE-CONTENT)).
- **النماذج والأوزان** غير مضمّنة في المستودع؛ تُحمَّل عبر سكربتات التحميل من مصادرها الأصلية وتبقى خاضعة لتراخيص أصحابها.
- ترخيص `rn0x-lab` لا يلغي أو يستبدل تراخيص المكوّنات الخارجية أدناه.

---

## 1) نماذج ASR (مشروع ASR Lab 2026)

| العائلة / النموذج | الترخيص | المصدر |
|---|---|---|
| Cohere Transcribe 2 Nano / Cohere Transcribe 2 / Cohere Transcribe Arabic 07-2026 | Apache-2.0 | CohereLabs على Hugging Face |
| Qwen3-ASR 0.6B / 1.7B | Apache-2.0 | Qwen (Alibaba) |
| NVIDIA Nemotron 3.5 ASR Streaming 0.6B | OpenMDW-1.1 | NVIDIA |
| NVIDIA Parakeet TDT 0.6B v3 | CC-BY-4.0 | NVIDIA |
| Whisper large-v3-turbo / small / base / tiny | MIT | OpenAI (وconversions: Systran/faster-whisper، deepdml، moonshine… إلخ) |
| Whisper large-v3-turbo Arabic fine-tune (CT2 int8) | راجع بطاقة النموذج | dev-ahmedhany |
| Whisper small Arabic dialectal v2 | راجع بطاقة النموذج | oddadmix / GhaythMahadin |
| Moonshine streaming tiny | MIT | Moonshine AI |
| Moonshine base Arabic | Moonshine AI Community (غير تجاري) | Moonshine AI |
| TinyASR Arabic / English | Apache-2.0 | TelegramMessenger / dkaraush |
| SenseVoice Small | Apache-2.0 | FunAudioLLM (Alibaba) |
| Omnilingual ASR CTC 300M | Apache-2.0 | Meta (تحويل sherpa-onnx: csukuangfj) |
| Nawah ASR 60M Max Arabic | راجع بطاقة النموذج | oddadmix |
| Sirocco-ASR-v1 | CC-BY-NC-4.0 (غير تجاري) | AI71 |
| Vosk Arabic MGB-2 0.4 / Vosk English small 0.15 | Apache-2.0 | Alpha Cephei |
| Cactus Whistle | Apache-2.0 | Cactus Compute |

نسخ GGUF المستخدمة في القياس من مستودعات مجتمعية على Hugging Face (أبرزها `handy-computer/*` و`audio-cpp/*`)؛ الترخيص المذكور هو ترخيص النموذج الأصلي كما ورد في `bench/specs.py`.

## 2) نماذج TTS (مشروع نَبْر)

| النموذج | الترخيص | المصدر | ملاحظة |
|---|---|---|---|
| Phonon 40M Arabic / 40M English | CC BY-NC 4.0 (غير تجاري) | Gradium | الأوزان ونسخ GGUF عبر `audio-cpp/audio.cpp-gguf` |
| Phonon 31M English | Apache-2.0 | Gradium | نسخة GGUF عبر `gradium/phonon-31m-en-audiocpp` |
| أصوات Phonon (embeddings) | Apache-2.0 | `gradium/phonon-voices` | 165 صوتًا |
| Supertonic 3 | OpenRAIL-M | Supertone (مستودع مؤرشف) | نسخة GGUF عبر `audio-cpp/audio.cpp-gguf` |
| Kokoro 82M | Apache-2.0 | hexgrad | نسخة GGUF عبر `audio-cpp/audio.cpp-gguf` |
| tiny-voca-arabic | Apache-2.0 | oddadmix | نموذج ONNX ‏4.5M |
| CATT (مشكّل عربي) | Apache-2.0 | abjadai/catt | أوزان ONNX تُحمَّل من إصدار GitHub ‏v2 |
| Audar-TTS-V1-Flash | AudarAI Open License v1.0 | AudarAI | يتضمن NeuCodec |
| NeuCodec | Apache-2.0 | Neuphonic | يُستخدم مع Audar Flash |
| Fasih-TTS-V1 | CPML (Coqui Public Model License — غير تجاري) | NightPrince | مبني على Coqui XTTS-v2 |
| Qwen3-ASR 0.6B (قاضي التقييم) | Apache-2.0 | Qwen (Alibaba) | GGUF عبر `audio-cpp/audio.cpp-gguf` |

ملاحظة: الأصوات المولّدة والمحفوظة في `text-to-speech/audio/` و`text-to-speech/results/raw/` نتجت عن النماذج أعلاه؛ استخدامها التجاري يتبع ترخيص النموذج المُنتِج (خصوصًا النماذج غير التجارية مثل Phonon 40M وFasih-TTS-V1).

## 3) الأدوات والبرمجيات الخارجية

| المكوّن | الترخيص | ملاحظة |
|---|---|---|
| audio.cpp (‏0xShug0/audio.cpp) | Apache-2.0 (© ShugoAI LLC) | لا تُرفع التنفيذيات في المستودع؛ يحمّلها `scripts/download_models.py` من إصدار `v0.9.10-preview` |
| eSpeak-NG وبيانات `espeak-ng-data` | GPLv3+ | لا تُرفع في المستودع؛ يحمّلها السكربت من مستودع eSpeak-NG الرسمي (مطلوبة لـ Kokoro عبر audio.cpp) |
| ESP32Servo (Kevin Harrington / John K. Bennett) | GNU LGPL | مكتبة سيرفو لـ ESP32 في مشروع `nissan-d22-plate-servo`؛ تُثبَّت من Arduino Library Manager ولا تُضمَّن في المستودع |
| Arduino-ESP32 core | LGPL-2.1 | نواة ESP32 في Arduino IDE؛ تُثبَّت من Arduino Boards Manager ولا تُضمَّن في المستودع |
| الحزم البرمجية (transcribe-cpp، tinyasr، faster-whisper، sherpa-onnx، vosk، onnxruntime، cactus-compute، llama-cpp-python، coqui-tts، …) | تراخيص مفتوحة خاصة بكل حزمة | تُثبَّت عبر pip ولا يُعاد توزيعها هنا |
| مشروع `tiny-voca-arabic-space` (app.py، tiny_voca_ar، catt_tashkeel) | Apache-2.0 | نسخة من مساحة العرض/المصدر العامَّة لـ oddadmix؛ الأوزان مستبعدة |

## 4) البيانات والمجموعات الصوتية

| المكوّن | الترخيص | ملاحظة |
|---|---|---|
| FLEURS (Google) — 60 مقطعًا (30 `ar_eg` + 30 `en_us`) | CC BY 4.0 | مضمّنة في `speech-to-text-asr/audio/` لإعادة إنتاج القياس؛ المصدر: `google/fleurs` |
| نصوص الاختبار في `text-to-speech/scripts/prompts.json` | من إعداد المشروع | مرخّصة CC BY 4.0 ضمن محتوى المكتبة |
| العيّنات الصوتية المرجعية من `audarai/Audar-TTS-V1-Flash` (`samples/`) | تخضع لترخيص النموذج | يحمّلها السكربت إلى `models/audar-flash/samples/` |
| صور وفيديو مشروع `nissan-d22-plate-servo` | CC BY 4.0 | من إنتاج صاحب المستودع ضمن محتوى المكتبة |
| مخططات الكتالوج (EPC) في دليل `d22-ka24de-coolant-guide` | حقوقها لأصحابها (Nissan) | صور مرجعية من كتالوج قطع Nissan Frontier/Xterra 1998–2004 (KA24DE) |
| دليل ومخططات `d22-ka24de-coolant-guide` (غير مخططات EPC) | CC BY 4.0 | ضمن محتوى المكتبة |

## 5) الخطوط

| الخط | الترخيص | أين |
|---|---|---|
| IBM Plex Sans Arabic / IBM Plex Sans / IBM Plex Mono | SIL Open Font License 1.1 | مضمّنة في `text-to-speech/assets/fonts/` |
| Readex Pro / JetBrains Mono | SIL Open Font License 1.1 | تُحمَّل عبر Google Fonts في صفحة ASR |

---

## الاستخدام العادل والإسناد

عند الاقتباس من هذا المستودع أو إعادة استخدام محتواه:

- أسنِد المحتوى إلى **rn0x-lab** مع رابط المستودع/الصفحة وترخيص CC BY 4.0.
- أبقِ إشعارات تراخيص النماذج والأدوات عند إعادة توزيعها.
- لا تستخدم أسماء أصحاب النماذج أو علاماتهم التجارية للإيحاء برعاية أو تأييد.
- لا تستنسخ صوت شخص حقيقي دون إذنه.

لتصحيح أي إسناد أو ترخيص، افتح Issue في المستودع.
