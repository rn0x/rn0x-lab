# دليل النشر — GitHub Pages والدومين `lab.i8x.net`

هذا الدليل يشرح كيف يُنشر مستودع `rn0x-lab` على GitHub Pages ويرتبط بالدومين المخصص.

## كيف يعمل النشر؟

- المستودع: `https://github.com/rn0x/rn0x-lab` (عام / Public).
- المصدر: الفرع `main` — المجلد `/` (جذر المستودع).
- الملفات المهمة في الجذر:
  - `index.html` → بوابة المكتبة.
  - `.nojekyll` → تعطيل معالجة Jekyll حتى تُنشر الملفات كما هي.
  - `CNAME` → يحتوي `lab.i8x.net`.
- روابط الصفحات:
  - البوابة: `https://lab.i8x.net/`
  - مشروع ASR: `https://lab.i8x.net/speech-to-text-asr/`
  - مشروع TTS: `https://lab.i8x.net/text-to-speech/`

> في GitHub Pages تُخدم كل الصفحات من جذر النطاق المخصص، وليس من مسار `/rn0x-lab/`؛ لذلك استخدم روابط نسبية داخل الصفحات (`./` و`assets/...`) ولا تستخدم مسارات تبدأ بـ `/`.

## المتطلبات

- Git (موجود) و[GitHub CLI](https://cli.github.com/) (`gh`).
- حساب GitHub: `rn0x`.
- صلاحية إدارة DNS لنطاق `i8x.net`.

## 1) تسجيل الدخول إلى GitHub

```powershell
gh auth login
# اختر: GitHub.com → HTTPS → Login with a web browser (أو token)
gh auth status
```

## 2) إنشاء المستودع ورفع أول commit

```powershell
cd "C:\Users\rn0x\Documents\Default Project\rn0x-lab"
gh repo create rn0x/rn0x-lab --public --source . --remote origin --push
```

إذا كان المستودع موجودًا مسبقًا على GitHub:

```powershell
git remote add origin https://github.com/rn0x/rn0x-lab.git
git push -u origin main
```

## 3) تفعيل GitHub Pages وربط الدومين

```powershell
gh api -X POST repos/rn0x/rn0x-lab/pages `
  -f 'source[branch]=main' `
  -f 'source[path]=/' `
  -f 'cname=lab.i8x.net' `
  -f 'build_type=legacy'
```

لمتابعة حالة النشر:

```powershell
gh api repos/rn0x/rn0x-lab/pages
```

أو راقب سير العمل في تبويب **Actions** (بعنوان `pages build and deployment`).

## 4) إعداد DNS

في مزوّد نطاق `i8x.net` (Cloudflare / Namecheap / غيرهم) أضف السجل التالي:

| النوع | الاسم (Name / Host) | القيمة (Target / Value) | TTL |
|---|---|---|---|
| `CNAME` | `lab` | `rn0x.github.io` | Auto (أو 300) |

ملاحظات:

- إذا كان الدومين على **Cloudflare**، اجعل السجل **DNS only** (سحابة رمادية) مؤقتًا حتى يصدر GitHub شهادة HTTPS، ثم فعّل البروكسي إن رغبت.
- لا تضع `lab.i8x.net` كـ A record؛ GitHub Pages للمستودع البسيط مع دومين مخصص يستخدم `CNAME → rn0x.github.io`.
- انتظر انتشار DNS ثم تحقق:

```powershell
Resolve-DnsName lab.i8x.net -Type CNAME
```

## 5) فرض HTTPS

بعد أن يصبح `https://lab.i8x.net/` يعمل (قد يستغرق إصدار الشهادة من دقائق إلى ساعات):

```powershell
gh api -X PUT repos/rn0x/rn0x-lab/pages -f 'https_enforced=true'
```

أو من واجهة GitHub: **Settings → Pages → Enforce HTTPS**.

## 6) التحديثات اللاحقة

```powershell
git add -A
git commit -m "feat(asr): إضافة ..."
git push
```

كل `push` إلى `main` يعيد نشر الموقع تلقائيًا خلال دقيقة تقريبًا.

## استكشاف الأخطاء

| المشكلة | الحل |
|---|---|
| الصفحة الرئيسية تظهر 404 | تأكد أن `index.html` في جذر الفرع `main` وأن Pages مفعّل من `/` |
| صفحة مشروع فرعية 404 | المسار حساس لحالة الأحرف؛ المجلد `speech-to-text-asr` يُفتح بـ `https://lab.i8x.net/speech-to-text-asr/` |
| الدومين يفتح صفحة GitHub 404 | DNS لم ينتشر بعد، أو `CNAME` غير موجود في جذر المستودع |
| خطأ `Domain is not a valid domain` | تأكد من كتابة `lab.i8x.net` بدون `https://` |
| زر Enforce HTTPS معطّل | الشهادة لم تصدر بعد؛ انتظر ثم أعد المحاولة |
| تعديلات لا تظهر | تحقق من آخر تشغيل في Actions؛ أحيانًا يحتاج المتصفح تحديثًا قويًا (`Ctrl+F5`) |

## التراجع

- إلغاء الدومين المخصص: احذف `CNAME` (أو أعد تعيينه من Settings → Pages) واحذف سجل DNS.
- تعطيل النشر: `gh api -X DELETE repos/rn0x/rn0x-lab/pages` (يبقى المستودع كما هو).

## مراجع سريعة

- صفحات المستودع: `https://github.com/rn0x/rn0x-lab/settings/pages`
- حالة النشر: `https://github.com/rn0x/rn0x-lab/deployments`
- التحقق من الشهادة: `curl.exe -I https://lab.i8x.net/`
