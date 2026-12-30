# نَبْر — مختبر تحويل النص إلى كلام على CPU

تقرير اختبار عملي (عربي/إنجليزي) لثمانية نماذج TTS خفيفة على **CPU فقط**، بدون GPU.
الصفحة النهائية: `index.html` (تعمل محليًا بفتحها في المتصفح، دون سيرفر أو إنترنت).

> 🌐 **التقرير المباشر:** <https://lab.i8x.net/text-to-speech/> · **المصدر:** [rn0x-lab/text-to-speech](https://github.com/rn0x/rn0x-lab/tree/main/text-to-speech)
>
> **النماذج والأوزان والبيئات والأدوات التنفيذية غير مضمّنة في المستودع** (‎~9GB) — استعدها بأمر واحد عبر `python scripts/download_models.py` وفق [`MODELS.md`](MODELS.md).

## ما تم اختباره

| النموذج | الحجم | اللغة | الترخيص | التشغيل |
|---|---|---|---|---|
| Phonon 40M Arabic | ≈40M | عربي | CC BY-NC 4.0 | audio.cpp · GGUF Q8 |
| Phonon 31M English | ≈31M | إنجليزي | Apache 2.0 | audio.cpp · GGUF Q8 |
| Phonon 40M English | ≈40M | إنجليزي | CC BY-NC 4.0 | audio.cpp · GGUF Q8 |
| Supertonic 3 | 99M | عربي + إنجليزي | OpenRAIL-M | audio.cpp · GGUF Q8 |
| Kokoro 82M | 82M | إنجليزي | Apache 2.0 | audio.cpp · GGUF Q8 + eSpeak |
| tiny-voca-arabic | 4.5M | عربي | Apache 2.0 | ONNX Runtime + CATT |
| Audar-TTS-V1-Flash | 553M | عربي + إنجليزي | AudarAI Open v1.0 | llama.cpp GGUF Q4 + NeuCodec |
| Fasih-TTS-V1 | 467M | عربي | CPML (غير تجاري) | Coqui XTTS-v2 · PyTorch CPU |

**مستبعد وفق شرط الموارد:** VoxCPM2 (2B، ~8GB VRAM)، OmniVoice 0.6B (عمليًا GPU/غير تجاري)، Replica Preview 0.6B (GPU)، Audar Turbo/Pro.

## المنهجية باختصار

- الجهاز: Intel Core i5-12450H (8 أنوية / 12 خيطًا)، 23.7GB RAM، Windows 11، **8 خيوط لكل نموذج**.
- 9 نصوص موحّدة: 5 عربية (فصحى، تشكيل، أرقام/تواريخ/عملة، خلط عربي-إنجليزي، نص طويل) و4 إنجليزية (أساسي، أرقام/تواريخ/اختصارات، نص طويل، تعبير واستفهام).
- 45 عيّنة صوتية (WAV) محفوظة في `audio/`، وكل نموذج شُغّل في عملية منفصلة مع warmup غير محتسب.
- WER/CER: تفريغ آلي بواسطة **Qwen3-ASR-0.6B** (GGUF Q8، CPU) ثم تطبيع عربي/إنجليزي ومقارنة بأفضل قراءة مقبولة (للأرقام والخلط).
- السرعة: RTF = زمن التوليد ÷ مدة الصوت، و×RT = مقلوبه. الذاكرة: ذروة RSS للعملية. F0: وسيط التردد الأساسي عبر `librosa.pyin`.

## إعادة الإنتاج

```powershell
# 0) استعادة النماذج والأدوات (‎~9GB، مرة واحدة) — التفاصيل في MODELS.md
python -m pip install huggingface_hub
python scripts\download_models.py                             # أو: --only phonon audar qwen3-asr tools

# المتطلبات الأساسية: Python 3.12، uv، ffmpeg، ومجلد tools/audio.cpp (يُنزَّل بالسكربت أعلاه)
uv venv --python 3.12 .venv
uv pip install --python .venv\Scripts\python.exe numpy==2.2.6 numba==0.61.2 soundfile librosa faster-whisper psutil huggingface_hub onnxruntime jiwer requests tqdm regex av==16.1.0

.venv\Scripts\python.exe scripts\run_benchmarks.py --force      # التشغيل (طويل: ~25-30 دقيقة)
.venv\Scripts\python.exe scripts\run_lab.py                    # أصوات إضافية لمختبر الصوت العميق
.venv\Scripts\python.exe scripts\evaluate.py --force-asr       # ASR + المقاييس الصوتية
.venv\Scripts\python.exe scripts\build_site.py                 # توليد assets/data/benchmark.js ونسخ الصوتيات
```

- قائمة الحزم نفسها في `scripts/requirements.txt` (استخدمها بـ `pip install -r scripts/requirements.txt` داخل `.venv`).
- بيئات العمل المنفصلة: `.venv` (التقييم والعمال الخفيفون)، `.venv-audar` (Audar + NeuCodec + llama-cpp-python 0.3.19)، `.venv-fasih` (coqui-tts 0.27.5 مع torch 2.11 وtransformers 4.57.1).
- تفاصيل الاعتماديات المثبتة موجودة في `results/raw/*.log` وملفات التشغيل.

## الملفات

- `index.html` — التقرير التفاعلي (RTL، بدون اعتماد على شبكة).
- `assets/css/app.css`، `assets/js/app.js`، `assets/fonts/`، `assets/data/benchmark.js` — الواجهة والبيانات المدمجة.
- `audio/` — 45 عيّنة أساسية + 10 عيّنات مختبر الصوت العميق (WAV).
- `scripts/` — النصوص (`prompts.json`)، التشغيل، التقييم، البناء، محتوى الصفحة (`site_content.json`)، وتحميل النماذج (`download_models.py` + `requirements.txt`).
- `results/evaluation.json` — كل الأرقام والنصوص المفرّغة والملخصات.
- `results/raw/` — السجلات الخام لكل نموذج، ملفات ASR المخزنة، ومخرجات audio.cpp.
- `evidence/` — لقطات شاشة التحقق (سطح المكتب 1440×900 والهاتف 390×844) وسجل التحقق.
- `MODELS.md` — قائمة النماذج والأدوات: المصادر، الأحجام، التراخيص، وطريقة التنزيل وإعداد البيئات.
- `tools/` — `audio.cpp/model_specs/` وترخيصه + كود `tiny-voca-arabic-space` (بدون أوزان أو تنفيذيات — يحمّلها `scripts/download_models.py`).
- `models/` و`.venv*/` — **غير مرفوعة** في Git (مُستثناة في `.gitignore`) وتُستعاد بالسكربتات.

## حدود القراءة

- WER يقيس الوضوح لا الجمال، ولم يُجرَ تقييم MOS بشري موسّع.
- قاضٍ آلي واحد (Qwen3-ASR 0.6B)؛ أخطاء التفريغ تُحتسب على النموذج. راجع النص المفرّغ في «مختبر الاستماع».
- النتائج على هذا الجهاز تحديدًا وقد تختلف على معالجات أخرى.
- الصوتيات والأوزان تخضع لتراخيص أصحابها؛ لا تستنسخ صوت شخص حقيقي دون إذنه.
