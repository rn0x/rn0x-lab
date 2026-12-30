# Nissan D22 Plate Servo

التحكم بلوحة سيارة **نيسان ددسن (Nissan D22)** عبر سيرفو **DSSERVO RDS3218 20KG** ولوحة **ESP32**، مع صفحة تحكم من الجوال عبر شبكة واي فاي خاصة باللوحة (Access Point). يحرّك السيرفو اللوحة بين وضع الظهور تحت الصدام ووضع الإخفاء خلفه.

**الصفحة:** <https://lab.i8x.net/nissan-d22-plate-servo/>

<img src="media/photos/01-servo-bracket-install.jpg" width="320" alt="السيرفو والبراكيت مثبتان خلف الصدام">

## الفكرة

- يُثبَّت السيرفو على براكيت معدني خلف الصدام الأمامي، وتُربط ذراعه بمحور اللوحة.
- الكود يحرّك السيرفو بين زاويتين محددتين (A و B) بسرعة ومنحنى حركة قابلين للضبط.
- عند الوصول إلى الطرف المقابل تتوقف الحركة، ويمكن تفعيل التكرار (ذهاب وعودة) مع زمن توقف بين الحركتين.
- صفحة الويب المدمجة في ESP32 تعرض الزاوية الحالية لحظيًا وتتيح التحكم اليدوي والتشغيل والإيقاف المؤقت والمعايرة، مع حفظ الإعدادات في ذاكرة اللوحة.

## الأدوات والمكوّنات

| المكوّن | التفاصيل | الصورة |
|---|---|---|
| لوحة ESP32 | ESP32 DevKit — تتحكم بالسيرفو وتشغّل نقطة الواي فاي وصفحة الويب | [عرض](media/photos/07-esp32-devkit.jpg) |
| سيرفو | DSSERVO RDS3218 20KG رقمي | [عرض](media/photos/04-dsservo-rds3218-20kg.jpg) |
| براكيت تثبيت | براكيت معدني لتثبيت السيرفو على الصدام | [عرض](media/photos/01-servo-bracket-install.jpg) |
| محوّل جهد | 15W DC-DC Converter: إدخال 12/24V ← خرج 5V 3A | [عرض](media/photos/06-dc-dc-converter-12v-5v.jpg) |
| أسلاك توصيل | Dupont Jumper Wire 20cm | [عرض](media/photos/05-dupont-jumper-wires.jpg) |
| مصدر الطاقة | بطارية السيارة 12V | — |
| مكتبة برمجية | ESP32Servo (تُثبَّت من Arduino Library Manager) | — |

## التوصيل

<img src="media/photos/08-wiring-diagram.jpg" width="720" alt="مخطط التوصيل: بطارية 12V إلى محوّل 5V 3A إلى ESP32 والسيرفو">

| الطرف | يتصل بـ |
|---|---|
| بطارية السيارة + (12V) | مدخل المحوّل DC-DC (+12V) |
| بطارية السيارة − (GND) | مدخل المحوّل DC-DC (−) |
| خرج المحوّل 5V (+) | `VIN` في ESP32 + سلك VCC (أحمر) في السيرفو |
| خرج المحوّل GND (−) | `GND` في ESP32 + سلك GND (بني/أسود) في السيرفو |
| إشارة السيرفو (برتقالي/أصفر) | `D18` في ESP32 |

ملاحظات التوصيل:

- الأرضي مشترك بين ESP32 والسيرفو ومخرج المحوّل.
- السيرفو RDS3218 يسحب تيارًا كبيرًا (حتى نحو 2.5A)؛ لا تغذِّه من منفذ USB ولا من 5V الخاص بلوحة ESP32. استخدم المحوّل الخارجي (5V 3A) كما في المخطط.
- إذا حدثت رجفة أو إعادة تشغيل عند الحركة أضف مكثفًا 470–1000µF بين + و− قرب السيرفو.
- القيم الافتراضية للنبضات `minUs = 500` و`maxUs = 2500`؛ إذا طنّ السيرفو عند الطرفين فقرّب القيم (مثلًا 600 / 2400) من تبويب «معايرة».

## الكود والتشغيل

الكود في [`firmware/servo_esp32/servo_esp32.ino`](firmware/servo_esp32/servo_esp32.ino)، والشرح التفصيلي في [`firmware/README.md`](firmware/README.md).

1. افتح Arduino IDE وثبّت مكتبة **ESP32Servo** من Library Manager.
2. اختر اللوحة **ESP32 Dev Module** وارفع `servo_esp32.ino`.
3. من الجوال: اتصل بشبكة `Servo-ESP32` (كلمة المرور `12345678`) ثم افتح `http://192.168.4.1` — أو اضغط إشعار «تسجيل الدخول للشبكة» إن ظهر.
4. من الصفحة:
   - تبويب **تحكم**: تشغيل، إيقاف مؤقت/استئناف، إيقاف، اتجاه الحركة، التكرار، والتحريك اليدوي.
   - تبويب **الحركة**: الزاويتان A و B، السرعة أو المدة، منحنى الحركة، زمن التوقف.
   - تبويب **معايرة**: أقصى زاوية وحدود النبضات (تُحفظ في ذاكرة ESP32).

يمكن تغيير اسم الشبكة وكلمة المرور من `AP_SSID` و`AP_PASS` في أعلى الكود.

## الصور

<table>
<tr>
<td width="50%" align="center"><img src="media/photos/02-app-control-tab.jpg" width="260" alt="صفحة التحكم: تبويب تحكم"><br><sub>صفحة التحكم — تبويب «تحكم»</sub></td>
<td width="50%" align="center"><img src="media/photos/03-app-motion-tab.jpg" width="260" alt="صفحة التحكم: تبويب الحركة"><br><sub>صفحة التحكم — تبويب «الحركة»</sub></td>
</tr>
</table>

<table>
<tr>
<td width="25%" align="center"><img src="media/photos/07-esp32-devkit.jpg" width="180" alt="لوحة ESP32 DevKit"><br><sub>ESP32 DevKit</sub></td>
<td width="25%" align="center"><img src="media/photos/04-dsservo-rds3218-20kg.jpg" width="180" alt="سيرفو DSSERVO RDS3218"><br><sub>DSSERVO RDS3218</sub></td>
<td width="25%" align="center"><img src="media/photos/06-dc-dc-converter-12v-5v.jpg" width="180" alt="محوّل جهد 12/24V إلى 5V 3A"><br><sub>محوّل 12/24V ← 5V 3A</sub></td>
<td width="25%" align="center"><img src="media/photos/05-dupont-jumper-wires.jpg" width="180" alt="أسلاك Dupont"><br><sub>أسلاك Dupont</sub></td>
</tr>
</table>

## الفيديو

معاينات متحركة (GIF) — اضغط على أي معاينة لتشغيل الفيديو الكامل بصيغة MP4:

<table>
<tr>
<td width="33%" align="center"><a href="media/videos/03-plate-show-hide-front-view.mp4"><img src="media/videos/previews/03-plate-show-hide-front-view.gif" alt="ظهور اللوحة واختفاؤها من بعيد" width="240"></a><br><sub>ظهور اللوحة واختفاؤها — من بعيد</sub></td>
<td width="33%" align="center"><a href="media/videos/01-front-plate-motion-closeup.mp4"><img src="media/videos/previews/01-front-plate-motion-closeup.gif" alt="حركة اللوحة — لقطة قريبة" width="240"></a><br><sub>حركة اللوحة — لقطة قريبة</sub></td>
<td width="33%" align="center"><a href="media/videos/02-plate-mechanism-side-view.mp4"><img src="media/videos/previews/02-plate-mechanism-side-view.gif" alt="آلية السيرفو من الجانب" width="240"></a><br><sub>الآلية من الجانب</sub></td>
</tr>
</table>

| الفيديو الكامل (MP4) | المدة | الحجم |
|---|---|---|
| [ظهور اللوحة واختفاؤها — من بعيد](media/videos/03-plate-show-hide-front-view.mp4) | 14 ثانية | 1.0 MB |
| [حركة اللوحة — لقطة قريبة](media/videos/01-front-plate-motion-closeup.mp4) | 5.5 ثانية | 243 KB |
| [آلية السيرفو من الجانب](media/videos/02-plate-mechanism-side-view.mp4) | 6 ثوانٍ | 683 KB |

> الفيديوهات مضغوطة بصيغة H.264 (بجودة مناسبة للتوثيق) وتُشغَّل مباشرة من صفحة المشروع: <https://lab.i8x.net/nissan-d22-plate-servo/#videos>

## بنية المجلد

```text
nissan-d22-plate-servo/
├── project.json
├── README.md
├── index.html            # صفحة المشروع على lab.i8x.net
├── firmware/
│   ├── README.md
│   └── servo_esp32/
│       └── servo_esp32.ino
└── media/
    ├── og-cover.jpg      # صورة المشاركة (SEO / Open Graph)
    ├── photos/           # 8 صور (القطع، صفحة التحكم، المخطط، التثبيت)
    └── videos/
        ├── *.mp4         # 3 فيديوهات مضغوطة H.264
        ├── previews/     # معاينات GIF للتوثيق
        └── posters/      # صور غلاف للفيديوهات
```

## ملاحظات

- التزم بأنظمة المرور المحلية عند استخدام النظام على الطرق العامة.
- الصور والفيديو من تنفيذ المشروع وتخضع لترخيص محتوى المكتبة (CC BY 4.0).
- مكتبة `ESP32Servo` تُثبَّت من Arduino Library Manager ولا تُضمَّن في المستودع؛ راجع [`../NOTICE.md`](../NOTICE.md).
