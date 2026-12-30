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

مكتبة تقنية شخصية أجمع فيها ما أبنيه وأحتاج الرجوع إليه: مشاريع، أكواد وسكربتات، أدوات، تجارب وقياسات، ملفات وملاحظات. لكل مشروع مجلد مستقل داخل المستودع، وله صفحة منشورة إن كان له صفحة.

- **الموقع:** [lab.i8x.net](https://lab.i8x.net/)
- **المستودع:** [github.com/rn0x/rn0x-lab](https://github.com/rn0x/rn0x-lab)

## <img src="assets/readme/icons/projects.svg" width="22" height="22" alt=""> المشاريع

<table>
<tr>
<td width="50%" valign="top" dir="rtl">
  <a href="https://lab.i8x.net/speech-to-text-asr/"><img src="assets/readme/card-asr.svg" alt="ASR Lab 2026" width="100%"></a>
  <p><strong>ASR Lab 2026</strong> — تقييم عملي لنماذج تحويل الكلام إلى نص بالعربية والإنجليزية: الدقة والسرعة والذاكرة.</p>
  <p>
    <a href="https://lab.i8x.net/speech-to-text-asr/">الصفحة</a> ·
    <a href="speech-to-text-asr/">المجلد</a> ·
    <a href="speech-to-text-asr/README.md">التفاصيل</a>
  </p>
</td>
<td width="50%" valign="top" dir="rtl">
  <a href="https://lab.i8x.net/text-to-speech/"><img src="assets/readme/card-tts.svg" alt="Nabr TTS" width="100%"></a>
  <p><strong>نَبْر — Nabr TTS</strong> — اختبار عملي لنماذج تحويل النص إلى كلام بالعربية والإنجليزية: الوضوح والسرعة والذاكرة ومختبر استماع.</p>
  <p>
    <a href="https://lab.i8x.net/text-to-speech/">الصفحة</a> ·
    <a href="text-to-speech/">المجلد</a> ·
    <a href="text-to-speech/README.md">التفاصيل</a>
  </p>
</td>
</tr>
</table>

## <img src="assets/readme/icons/structure.svg" width="22" height="22" alt=""> هيكل المكتبة

```text
rn0x-lab/
├── index.html          # بوابة المكتبة المنشورة على GitHub Pages
├── assets/readme/      # صور وأيقونات هذا الملف
├── docs/               # أدلة المكتبة (إضافة مشروع، النشر)
├── speech-to-text-asr/ # مشروع مستقل
└── text-to-speech/     # مشروع مستقل
```

المكتبة تستوعب أي نوع من المشاريع: كود وسكربتات، أدوات، تطبيقات، تجارب وقياسات، ملفات وملاحظات. لا تفرض المكتبة بنية موحّدة داخل المجلدات؛ كل مشروع يضم ما يناسبه من ملفات، ويُستحسن أن يحتوي `README.md` يشرح محتواه وطريقة استخدامه.

## <img src="assets/readme/icons/usage.svg" width="22" height="22" alt=""> كيف تستخدم المكتبة

1. **اختر مشروعًا:** من جدول المشاريع أعلاه أو من مجلدات المستودع؛ إن كانت للمشروع صفحة منشورة فافتحها، وإلا فابدأ من `README.md` داخل مجلده.
2. **اقرأ وثائق المشروع:** كل مشروع يوثّق ما يحتاجه في ملفاته: الوصف، الاستخدام، المتطلبات، والملفات الموجودة.
3. **الملفات الكبيرة:** أي ملفات كبيرة أو خارجية لا تُرفع إلى Git يوضّح المشروع طريقة الحصول عليها، عبر رابط أو سكربت أو خطوات مكتوبة.

## <img src="assets/readme/icons/add.svg" width="22" height="22" alt=""> إضافة مشروع جديد

أضف مجلدًا مستقلًا في جذر المستودع وضع فيه ما يحتاجه المشروع من كود وملفات ووثائق. يُستحسن أن يحتوي المشروع `README.md` يشرحه، وأن تُسجَّل المشاريع الجديدة في قسم المشاريع أعلاه وفي البوابة. القواعد والقوالب في:

- [`docs/ADDING-A-PROJECT.md`](docs/ADDING-A-PROJECT.md)

## <img src="assets/readme/icons/publish.svg" width="22" height="22" alt=""> النشر

- GitHub Pages من الفرع `main` في جذر المستودع مع ملف `.nojekyll`.
- الدومين المخصص `lab.i8x.net` عبر ملف `CNAME`.
- خطوات التفعيل و DNS و HTTPS في [`docs/PUBLISHING.md`](docs/PUBLISHING.md).

## <img src="assets/readme/icons/license.svg" width="22" height="22" alt=""> التراخيص

| النطاق | الترخيص | الملف |
|---|---|---|
| الأكواد والسكربتات | MIT | [`LICENSE`](LICENSE) |
| المحتوى والتقارير والوثائق | CC BY 4.0 | [`LICENSE-CONTENT`](LICENSE-CONTENT) |
| المكوّنات الخارجية (نماذج، بيانات، أدوات، مكتبات) | تراخيص أصحابها | [`NOTICE.md`](NOTICE.md) |

- الملفات الكبيرة أو الخارجية لا تُرفع عادةً إلى المستودع؛ لكل مشروع طريقة للحصول عليها.
- بعض المكوّنات الخارجية قد تكون غير تجارية أو لها شروط استخدام؛ التفاصيل في `NOTICE.md`.

## ملاحظات

- هذا مستودع شخصي مرجعي؛ الاقتباس وإعادة الاستخدام مسموحان وفق التراخيص أعلاه مع الإسناد.

---

<div align="center">
  <sub>rn0x · 2026 · <a href="https://lab.i8x.net/">lab.i8x.net</a> · <a href="https://github.com/rn0x/rn0x-lab">GitHub</a></sub>
</div>
