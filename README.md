<div align="center">
  <a href="https://lab.i8x.net/"><img src="assets/readme/banner.svg" alt="rn0x-lab — Personal Technical Library" width="100%"></a>
</div>

<div align="center">
  <a href="https://lab.i8x.net/"><img src="assets/readme/badge-live.svg" alt="Live site: lab.i8x.net"></a>
  <a href="LICENSE"><img src="assets/readme/badge-mit.svg" alt="Code license: MIT"></a>
  <a href="LICENSE-CONTENT"><img src="assets/readme/badge-ccby.svg" alt="Content license: CC BY 4.0"></a>
  <a href="NOTICE.md"><img src="assets/readme/badge-notice.svg" alt="Third-party notices"></a>
</div>

<br>

مكتبة تقنية شخصية تجمع المشاريع والتجارب التقنية في مستودع واحد. لكل مشروع مجلد مستقل يحتوي على تقرير تفاعلي ثابت، والأكواد، والبيانات الخام، والنتائج، ودليل لاستعادة النماذج والأوزان التي لا تُرفع إلى Git.

- **الموقع:** [lab.i8x.net](https://lab.i8x.net/)
- **المستودع:** [github.com/rn0x/rn0x-lab](https://github.com/rn0x/rn0x-lab)
- **المواضيع:** `speech-to-text` · `text-to-speech` · `asr` · `tts` · `arabic-nlp` · `cpu-inference` · `benchmark` · `reproducible-research`

## <img src="assets/readme/icons/projects.svg" width="22" height="22" alt=""> المشاريع

<table>
<tr>
<td width="50%" valign="top" dir="rtl">
  <a href="https://lab.i8x.net/speech-to-text-asr/"><img src="assets/readme/card-asr.svg" alt="ASR Lab 2026" width="100%"></a>
  <p><strong>ASR Lab 2026</strong> — تقييم عملي لنماذج تحويل الكلام إلى نص الخفيفة بالعربية والإنجليزية على المعالج: الدقة، السرعة، والذاكرة.</p>
  <p>
    <a href="https://lab.i8x.net/speech-to-text-asr/">التقرير المباشر</a> ·
    <a href="speech-to-text-asr/">المجلد</a> ·
    <a href="speech-to-text-asr/README.md">المنهجية</a> ·
    <a href="speech-to-text-asr/MODELS.md">دليل النماذج</a>
  </p>
</td>
<td width="50%" valign="top" dir="rtl">
  <a href="https://lab.i8x.net/text-to-speech/"><img src="assets/readme/card-tts.svg" alt="Nabr TTS" width="100%"></a>
  <p><strong>نَبْر — Nabr TTS</strong> — اختبار عملي لنماذج تحويل النص إلى كلام الخفيفة بالعربية والإنجليزية على المعالج: الوضوح، السرعة، الذاكرة، ومختبر استماع.</p>
  <p>
    <a href="https://lab.i8x.net/text-to-speech/">التقرير المباشر</a> ·
    <a href="text-to-speech/">المجلد</a> ·
    <a href="text-to-speech/README.md">المنهجية</a> ·
    <a href="text-to-speech/MODELS.md">دليل النماذج</a>
  </p>
</td>
</tr>
</table>

## <img src="assets/readme/icons/structure.svg" width="22" height="22" alt=""> هيكل المكتبة

```text
rn0x-lab/
├── index.html              # بوابة المكتبة المنشورة على GitHub Pages
├── assets/readme/          # صور وأيقونات هذا الملف
├── docs/                   # أدلة المكتبة (إضافة مشروع، النشر)
├── speech-to-text-asr/     # مشروع مستقل: تقرير + أكواد + نتائج + دليل نماذج
└── text-to-speech/         # مشروع مستقل: تقرير + أكواد + نتائج + دليل نماذج
```

كل مشروع يتبع البنية نفسها:

| المكوّن | الوصف |
|---|---|
| `index.html` | التقرير التفاعلي — صفحة ثابتة تعمل على GitHub Pages أو محليًا |
| `README.md` | نظرة عامة، المنهجية، إعادة الإنتاج، حدود القراءة |
| `MODELS.md` | مصادر النماذج وأحجامها وتراخيصها وخطوات استعادتها |
| `scripts/` أو `bench/` | سكربتات التنزيل والتشغيل والتقييم والبناء |
| `results/` | النتائج الخام (JSON/سجلات) التي تُبنى منها التقارير |
| `models/` | الأوزان المنزّلة — غير مرفوعة في Git، يُنشئها سكربت التحميل |

## <img src="assets/readme/icons/usage.svg" width="22" height="22" alt=""> كيف تستخدم المكتبة

1. **تصفّح التقارير:** افتح [lab.i8x.net](https://lab.i8x.net/) أو صفحة `index.html` داخل مجلد المشروع مباشرة؛ التقارير صفحات ثابتة لا تحتاج خادمًا.
2. **راجع المنهجية والنتائج:** لكل مشروع `README.md` يشرح طريقة القياس، و`results/` يحتوي البيانات الخام التي بُني عليها التقرير.
3. **استعِد النماذج:** الأوزان الثقيلة مستبعدة من المستودع. لكل مشروع `MODELS.md` يوضح المصادر والتراخيص وأمر التحميل.

## <img src="assets/readme/icons/add.svg" width="22" height="22" alt=""> إضافة مشروع جديد

المشروع الجديد يُضاف كمجلد مستقل في جذر المستودع، ويُسجَّل في جدول المشاريع أعلاه وفي بوابة `index.html`، مع تحديث `NOTICE.md` عند استخدام نماذج أو بيانات أو أدوات خارجية. القواعد والقوالب خطوة بخطوة في:

- [`docs/ADDING-A-PROJECT.md`](docs/ADDING-A-PROJECT.md)

## <img src="assets/readme/icons/publish.svg" width="22" height="22" alt=""> النشر

- GitHub Pages من الفرع `main` في جذر المستودع مع ملف `.nojekyll`.
- الدومين المخصص `lab.i8x.net` عبر ملف `CNAME`.
- خطوات التفعيل و DNS و HTTPS في [`docs/PUBLISHING.md`](docs/PUBLISHING.md).

## <img src="assets/readme/icons/license.svg" width="22" height="22" alt=""> التراخيص

| النطاق | الترخيص | الملف |
|---|---|---|
| الأكواد والسكربتات | MIT | [`LICENSE`](LICENSE) |
| التقارير والمحتوى والوثائق | CC BY 4.0 | [`LICENSE-CONTENT`](LICENSE-CONTENT) |
| النماذج والأوزان والبيانات والأدوات الخارجية | تراخيص أصحابها | [`NOTICE.md`](NOTICE.md) |

- النماذج والأوزان غير مضمّنة في المستودع؛ تُحمَّل من مصادرها الأصلية وفق تراخيصها.
- بعض النماذج غير تجارية، وبعض الأصوات المولّدة تخضع لتراخيص النماذج المنتِجة لها؛ التفاصيل في `NOTICE.md`.

## ملاحظات

- القياسات مرتبطة بجهاز الاختبار ومذكورة منهجيًا في `README.md` لكل مشروع، وقد تختلف على عتاد آخر.
- هذا مستودع شخصي مرجعي؛ الاقتباس وإعادة الاستخدام مسموحان وفق التراخيص أعلاه مع الإسناد.

---

<div align="center">
  <sub>rn0x · 2026 · <a href="https://lab.i8x.net/">lab.i8x.net</a> · <a href="https://github.com/rn0x/rn0x-lab">GitHub</a></sub>
</div>
