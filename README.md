<div align="center">

# rn0x-lab — مكتبة rn0x التقنية

**مستودع مرجعي دائم: تجارب، قياسات، أكواد، وتقارير تفاعلية قابلة لإعادة الإنتاج — كل شيء في مكان واحد.**

[![License: MIT](https://img.shields.io/badge/Code-MIT-3da639.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-b58a2e.svg)](LICENSE-CONTENT)
[![Pages](https://img.shields.io/badge/Live-lab.i8x.net-2f81f7.svg)](https://lab.i8x.net/)

**[🌐 lab.i8x.net](https://lab.i8x.net/)** · [GitHub](https://github.com/rn0x/rn0x-lab)

</div>

---

## ما هذه المكتبة؟

`rn0x-lab` هي المكتبة الشخصية التقنية لـ **rn0x**: كل مشروع يُوثَّق هنا كتجربة مستقلة قابلة للتتبع — الفكرة، المنهجية، الأكواد، البيانات الخام، النتائج، وصفحة تقرير تفاعلية تُنشر على GitHub Pages. الأوزان الثقيلة (النماذج) لا تُرفع للمستودع؛ لكل مشروع دليل وسكربت لاستعادتها بأمر واحد.

**المبدأ:** أي نتيجة تراها هنا يمكن إعادة إنتاجها، وأي رقم يمكن الرجوع إلى مصدره.

## المشاريع

| المشروع | المجلد | التقرير المباشر | ماذا فيه |
|---|---|---|---|
| **ASR Lab 2026** — تحويل الكلام إلى نص | [`speech-to-text-asr/`](speech-to-text-asr/) | [lab.i8x.net/speech-to-text-asr](https://lab.i8x.net/speech-to-text-asr/) | تقييم عملي لـ 26 تشغيلًا لنماذج ASR خفيفة (عربي + إنجليزي) على CPU: WER/CER، السرعة ×الزمن الحقيقي، الذاكرة، أمثلة حقيقية مع تمييز الأخطاء |
| **نَبْر** — تحويل النص إلى كلام | [`text-to-speech/`](text-to-speech/) | [lab.i8x.net/text-to-speech](https://lab.i8x.net/text-to-speech/) | اختبار 8 نماذج TTS خفيفة على CPU فقط: 45 عيّنة صوتية، مختبر استماع تفاعلي، WER/RTF/F0/الذاكرة |

### لمحة سريعة من النتائج

**ASR Lab 2026** — FLEURS (30 مقطعًا عربيًا + 30 إنجليزيًا)، Intel Core i5-12450H، 24GB RAM، CPU فقط:

- **أفضل دقة بحجم صغير (عربي + إنجليزي):** Cohere Transcribe 2 Nano (Q8_0، ‎528MB) — WER **2.87%** عربي و**4.57%** إنجليزي.
- **الأخف والأسرع:** TinyASR (‎31MB، INT4) — WER 4.05% عربي و15.77% إنجليزي بسرعة 25–56× الزمن الحقيقي.
- **تجنَّب على العربية:** Whisper tiny/base (63%/44%) وVosk AR (22.8% وبطيء).

**نَبْر** — 8 نماذج TTS، 45 عيّنة، 8 خيوط CPU:

- **أفضل بداية للعربية:** Phonon 40M — ‎2.5× أسرع من الزمن الحقيقي، ذروة 527MB، WER 0% في الفصحى العادية.
- **الأخف للغتين:** Supertonic 3 (‎286MB، ‎3.3×) — إنجليزية ممتازة (WER 3.4%) وعربية جيدة، لكنه ضعيف في الأرقام والخلط اللغوي.
- **الوحيد الذي يستنسخ الصوت:** Audar Flash — لكنه ‎5.2GB وأبطأ من الزمن الحقيقي (0.57×).

> التفاصيل الكاملة والجداول والرسوم في التقارير المباشرة أعلاه.

## هيكل المستودع

```text
rn0x-lab/
├── index.html                      # بوابة المكتبة (GitHub Pages)
├── CNAME                           # الدومين المخصص: lab.i8x.net
├── README.md
├── LICENSE                         # MIT — الأكواد والسكربتات
├── LICENSE-CONTENT                 # CC BY 4.0 — التقارير والمحتوى والوثائق
├── NOTICE.md                       # تراخيص النماذج والبيانات والأدوات الخارجية
├── docs/
│   ├── ADDING-A-PROJECT.md         # دليل إضافة مشروع جديد إلى المكتبة
│   └── PUBLISHING.md               # دليل النشر على GitHub Pages وربط الدومين
├── speech-to-text-asr/             # المشروع 1: ASR Lab 2026
│   ├── index.html                  # التقرير التفاعلي (ملف واحد، يعمل دون خادم)
│   ├── README.md · MODELS.md
│   ├── bench/                      # سكربتات التنزيل والتشغيل والتقييم وبناء التقرير
│   ├── results/                    # نتائج كل نموذج JSON + summary.json
│   ├── research/                   # ملاحظات بحثية عن النماذج
│   ├── report/template.html        # قالب التقرير
│   └── audio/                      # 60 مقطع FLEURS المستخدمة (عربي + إنجليزي)
└── text-to-speech/                 # المشروع 2: نَبْر
    ├── index.html                  # التقرير التفاعلي
    ├── README.md · MODELS.md
    ├── assets/                     # CSS/JS/خطوط/بيانات التقرير المدمجة
    ├── audio/                      # 45 عيّنة أساسية + 10 عيّنات مختبر الاستماع
    ├── evidence/                   # لقطات تحقق (سطح المكتب والهاتف)
    ├── scripts/                    # التشغيل والتقييم والبناء + download_models.py
    ├── results/                    # evaluation.json + السجلات الخام لكل نموذج
    └── tools/                      # مواصفات audio.cpp + كود tiny-voca (بدون أوزان/تنفيذيات)
```

## كيف تستخدم المكتبة؟

### 1) تصفّح التقارير

- مباشرة من المتصفح: **[lab.i8x.net](https://lab.i8x.net/)**
- أو محليًا: افتح `index.html` في جذر أي مشروع (كل التقارير صفحات ثابتة تعمل دون خادم؛ صفحة ASR تحمّل خطوطها من Google Fonts فقط).

### 2) استعِد النماذج (غير مرفوعة في Git)

النماذج والبيئات الافتراضية والأدوات التنفيذية مستبعدة من المستودع (‎~26GB)، وتُحمَّل إلى `<المشروع>/models/` عبر السكربتات:

```powershell
# ASR Lab 2026
python -m pip install -r speech-to-text-asr/bench/requirements.txt
python speech-to-text-asr/bench/download_models.py

# نَبْر (TTS)
python -m pip install huggingface_hub
python text-to-speech/scripts/download_models.py
```

لكل مشروع ملف **`MODELS.md`** فيه قائمة النماذج، مصادرها، أحجامها، وتراخيصها، مع تفاصيل إعداد البيئة وإعادة التشغيل:

- [`speech-to-text-asr/MODELS.md`](speech-to-text-asr/MODELS.md)
- [`text-to-speech/MODELS.md`](text-to-speech/MODELS.md)

### 3) أعد إنتاج التجربة

كل مشروع يحتوي `README.md` خاصًا به: المنهجية، الأوامر، بنية الملفات، وحدود القراءة.

## إضافة مشروع جديد

المكتبة مبنية لتكبر: أي تجربة جديدة تأخذ مجلدًا مستقلًا في الجذر، صفحة `index.html` خاصة بها، `README.md` و`MODELS.md`، وتُسجَّل في جدول المشاريع أعلاه وفي بوابة `index.html`. الخطوات الكاملة والقوالب في:

- **[docs/ADDING-A-PROJECT.md](docs/ADDING-A-PROJECT.md)**

## النشر والاستضافة

- **GitHub Pages** من الفرع `main` في جذر المستودع، مع ملف `.nojekyll` لتعطيل معالجة Jekyll.
- **الدومين المخصص:** `lab.i8x.net` (ملف [`CNAME`](CNAME)) — يتطلب سجل DNS من نوع `CNAME` باسم `lab` يشير إلى `rn0x.github.io`.
- **روابط المشاريع:** `https://lab.i8x.net/<اسم-المجلد>/`.

خطوات النشر الأولى وتفعيل HTTPS بالتفصيل في **[docs/PUBLISHING.md](docs/PUBLISHING.md)**.

## التراخيص والحقوق

| النطاق | الترخيص |
|---|---|
| الأكواد والسكربتات في هذا المستودع | [MIT](LICENSE) |
| التقارير والمحتوى والوثائق (نصوص، جداول، رسوم، صفحات HTML) | [CC BY 4.0](LICENSE-CONTENT) |
| النماذج والأوزان وأدوات التشغيل الخارجية والبيانات المضمّنة | تراخيص أصحابها — انظر [`NOTICE.md`](NOTICE.md) |

- **النماذج غير مضمّنة** في المستودع؛ سكربتات التحميل تجلبها من مصادرها الرسمية على Hugging Face وGitHub وفق تراخيص كل نموذج.
- بعض النماذج **غير تجارية** (مثل Sirocco-ASR-v1 وPhonon 40M وFasih-TTS-V1)؛ راجع `NOTICE.md` قبل أي استخدام تجاري للمخرجات.
- مقاطع FLEURS الـ60 المضمّنة في `speech-to-text-asr/audio/` جزء من مجموعة FLEURS (Google، رخصة CC BY 4.0).
- أصوات TTS المولّدة في `text-to-speech/audio/` و`results/raw/` نتجت عن النماذج المذكورة، وتخضع تراخيصُ النماذج لاستخدامها.

## ملاحظات

- كل الأرقام قياسات على جهاز الاختبار تحديدًا (Intel Core i5-12450H، 24GB RAM، Windows 11، CPU فقط دون GPU) وقد تختلف على عتاد آخر.
- التقارير ذاتية المحتوى ولا تعتمد على خادم؛ البيانات المدمجة في `index.html` / `assets/data/benchmark.js` مولّدة من ملفات `results/` الخام.
- هذا مستودع شخصي مرجعي؛ الاستخدام والاقتباس مسموح وفق التراخيص أعلاه مع الإسناد.

<div align="center">

**صُنع بـ ☕ و CPU فقط — rn0x © 2026**

</div>
