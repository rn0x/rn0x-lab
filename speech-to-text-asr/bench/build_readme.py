"""Generate README.md (Arabic) from results/summary.json."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

HEAD = """# ASR Lab 2026 — أفضل نماذج تحويل الكلام إلى نص خفيفة (عربي + إنجليزي)

تقرير بحثي وتقييم عملي مستقل لنماذج ASR الخفيفة التي تدعم العربية والإنجليزية، مع قياس فعلي للدقة (WER/CER) والسرعة على المعالج والذاكرة والحجم.

- **التقرير الكامل (افتحه في المتصفح):** [`index.html`](index.html) — صفحة عربية RTL تفاعلية برسوم بيانية وبطاقات لكل نموذج وأمثلة حقيقية مع تمييز الأخطاء.
- **البيانات الخام:** `results/<model>.json` (نص كل مقطع لكل نموذج) و`results/summary.json`.
- **الأكواد:** `bench/` (سكربتات التنزيل والتشغيل والتقييم وبناء الصفحة).

## المنهجية باختصار

- **الاختبار:** FLEURS test — العربية `ar_eg` (30 مقطعًا، 328.3 ث) والإنجليزية `en_us` (30 مقطعًا، 276.3 ث)، نفس المقاطع لكل النماذج، اختيار موزّع بانتظام من كامل المجموعة.
- **العتاد:** Intel Core i5-12450H (8 أنوية/12 خيطًا، التردد مقيد عند 2.0GHz في بيئة الاختبار)، 24GB RAM، Windows 11، Python 3.14، **CPU فقط** (RTX 2050 غير مستخدمة).
- **الإعداد:** 4 خيوط CPU لكل نموذج (استثناء: Sirocco على 16 خيطًا لأنه 2.1B ولا يعمل عمليًا على جهاز محدود)، فك ترميز جشع، بدون VAD (ما لم يكن مدمجًا في النموذج)، بدون GPU.
- **WER (قياسي):** إزالة الترقيم وحالة الأحرف، للعربية إزالة التشكيل/التطويل وتوحيد الألف والياء والتاء المربوطة (ى→ي، ة→ه، ؤ→و، ئ→ي)، وتوسيع الأرقام إلى كلمات («100%» = «one hundred percent»).
- **WER (خفيف):** بدون طيّ الياء/التاء وبدون توسيع الأرقام. **WER (خام):** مع الترقيم وحالة الأحرف.
- **السرعة:** ×الزمن الحقيقي = ثواني الصوت / ثواني المعالجة (أعلى = أسرع)، بعد تسخين، بدون زمن تحميل النموذج.

## النتائج (مختصرة)

"""

def pct(v):
    return "—" if v is None else f"{v*100:.2f}%"

def main():
    s = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
    models = s["models"]
    lines = [HEAD]
    # arabic table sorted by wer
    for lang, title in (("ar", "### العربية (FLEURS ar_eg)"), ("en", "### الإنجليزية (FLEURS en_us)")):
        arr = [m for m in models if m.get(lang)]
        arr.sort(key=lambda m: m[lang]["wer_eval"])
        lines.append(title + "\n")
        lines.append("| # | النموذج | الحجم | الكمّ | WER | CER | WER خفيف | WER خام | ×الزمن الحقيقي | p50 | ذروة الذاكرة | الترخيص |")
        lines.append("|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|")
        for i, m in enumerate(arr, 1):
            d = m[lang]
            th = "*" if m.get("threads", 4) != 4 else ""
            lines.append(f"| {i} | {m['name']} | {m['size_mb']:.0f} MB | {m['quant'] or '—'} | **{pct(d['wer_eval'])}** | {pct(d['cer_eval'])} | {pct(d['wer_light'])} | {pct(d['wer_raw'])} | {d['rtfx']:.1f}×{th} | {d['p50_ms']:.0f} ms | {m['mem_peak_mb'] or 0:.0f} MB | {m['license']} |")
        lines.append("")
    lines.append("`*` Sirocco: 16 خيطًا وذاكرة ~9GB. · Vosk AR: قيس على 10 مقاطع موزّعة (115.8 ث) بدل 30 بسبب بطئه الشديد.\n")
    lines.append("""## توصيات سريعة

- **أفضل دقة عربية/إنجليزية بحجم صغير:** Cohere Transcribe 2 Nano (Q8_0 ~528MB أو Q4_K_M ~335MB).
- **أفضل خيار فائق الخفة (هاتف/متصفح/WASM):** TinyASR (~31MB، INT4) — عربي 4.05% وإنجليزي 15.77% بسرعة 25–56×.
- **أفضل دقة مطلقة:** Cohere Transcribe 2.0 (2B) — لكنه أثقل وأبطأ (~3× على 4 خيوط).
- **إنجليزية فقط:** Parakeet TDT 0.6B v3 (5.36%) أو SenseVoice Small (7.41%، 13×) أو Moonshine streaming tiny (19%، 36×، 50MB).
- **عربي بأقل ذاكرة وسرعة قصوى:** TinyASR AR (31MB) وNawah 60M ONNX (72MB، 25×) وMoonshine base Arabic (78MB، 11×).
- **تجنّب على العربية:** Whisper tiny/base (63%/44%) وWhisper small (27%) وVosk AR (25% وبطيء).

## بنية المشروع

```
index.html              # التقرير التفاعلي (افتحه في المتصفح)
report/template.html    # قالب الصفحة (CSS/JS)
bench/                  # سكربتات التنزيل والتشغيل والتقييم وبناء التقرير
  specs.py              # تعريف النماذج وطريقة تشغيلها
  run_one.py            # تشغيل نموذج واحد وقياسه
  run_batch.py          # تشغيل عدة نماذج بالتسلسل
  textnorm.py           # التطبيع وحساب WER/CER
  combine.py            # تجميع النتائج -> summary.json
  build_report.py       # بناء index.html
results/                # نتائج كل نموذج (JSON) + summary.json
models/                 # أوزان النماذج المنزلة (تُنزَّل عبر bench/download_models.py)
audio/                  # مقاطع FLEURS المستخدمة في الاختبار
```

## إعادة الإنتاج

```bash
python bench/download_models.py        # تنزيل النماذج (GGUF/CT2/ONNX/…)
python bench/run_one.py cohere-nano-q8 # تشغيل نموذج واحد (يحفظ في results/)
python bench/run_batch.py fw-small ... # تشغيل عدة نماذج
python bench/combine.py && python bench/build_report.py && python bench/build_readme.py
```

> ملاحظة: بعض النماذج تحتاج حزمًا إضافية: `tinyasr` (الرسمي)، `transcribe-cpp`، `faster-whisper`، `sherpa-onnx`، `vosk`، `kaldi-native-fbank`، `onnxruntime`، `cactus-compute`، `julius` (لـ Sirocco)، `num2words`.
""")
    out = ROOT / "README.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print("wrote", out, len("\n".join(lines)), "chars")

if __name__ == "__main__":
    main()
