"""Benchmark model catalogue: metadata + how to run each entry."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THREADS = 4

def M(**kw):
    d = dict(
        engine="tcpp", params_m=None, params_note="", quant=None, license="",
        repo="", hf_url="", github="", ar=True, en=True, notes="",
        gguf=None, lang_arg=None, bench_langs=None, group="", tags=[],
    )
    d.update(kw)
    if d["bench_langs"] is None:
        d["bench_langs"] = [x for x in ("ar", "en") if d.get(x)]
    return d

SPECS = {}
def add(key, **kw):
    SPECS[key] = M(key=key, **kw)

# --- Cohere Transcribe 2 ---------------------------------------------------
add("cohere-nano-q8",
    name="Cohere Transcribe 2 Nano (Q8_0)", short="Cohere 2 Nano Q8",
    family="Cohere Transcribe 2", params_m=456, quant="Q8_0", engine="tcpp",
    license="Apache-2.0", repo="handy-computer/cohere-transcribe-2.0-nano-gguf",
    gguf="models/cohere-nano/cohere-transcribe-2.0-nano-Q8_0.gguf",
    hf_url="https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano",
    tags=["multilingual", "word-timestamps", "encoder-decoder"],
    notes="450M معامل، مشفّر Conformer وفك ترميز Transformer، 14 لغة منها العربية، مع طوابع زمنية للكلمات ومحاذاة وكشف لغة تلقائي. أصغر شقيق لـ Cohere Transcribe 2.")
add("cohere-nano-q4",
    name="Cohere Transcribe 2 Nano (Q4_K_M)", short="Cohere 2 Nano Q4",
    family="Cohere Transcribe 2", params_m=456, quant="Q4_K_M", engine="tcpp",
    license="Apache-2.0", repo="handy-computer/cohere-transcribe-2.0-nano-gguf",
    gguf="models/cohere-nano/cohere-transcribe-2.0-nano-Q4_K_M.gguf",
    hf_url="https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano",
    tags=["multilingual", "quantized"],
    notes="نفس النموذج بأصغر تكميم عملي (Q4_K_M) — يقيس مقدار الخسارة في الدقة مقابل الربح في الحجم والسرعة.")
add("cohere2-q4",
    name="Cohere Transcribe 2 (Q4_K_M)", short="Cohere 2 Q4",
    family="Cohere Transcribe 2", params_m=2100, quant="Q4_K_M", engine="tcpp",
    license="Apache-2.0", repo="handy-computer/cohere-transcribe-2.0-gguf",
    gguf="models/cohere2/cohere-transcribe-2.0-Q4_K_M.gguf",
    hf_url="https://huggingface.co/CohereLabs/cohere-transcribe-2.0",
    tags=["multilingual", "word-timestamps", "encoder-decoder"],
    notes="النموذج الأكبر 2B والأعلى دقة: تصدّر Open ASR Leaderboard للنماذج المفتوحة عند إصداره (ديسمبر 2026)، 14 لغة مع طوابع زمنية وأنماط نص خام/نظيف.")
add("cohere-ar-q4",
    name="Cohere Transcribe Arabic 07-2026 (Q4_K_M)", short="Cohere Arabic Q4",
    family="Cohere Transcribe", params_m=2000, quant="Q4_K_M", engine="tcpp",
    license="Apache-2.0", repo="handy-computer/cohere-transcribe-arabic-07-2026-gguf",
    gguf="models/cohere-ar/cohere-transcribe-arabic-07-2026-Q4_K_M.gguf",
    hf_url="https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026",
    tags=["arabic", "dialects", "code-switching"], en=False,
    notes="إعادة تدريب 2B متخصصة بالعربية: فصحى ولهجات وتناوب لغوي عربي-إنجليزي، مع إنجليزية كلغة ثانوية. الترخيص Apache-2.0.")

# --- Qwen3-ASR ----------------------------------------------------------------
add("qwen3-06-q8",
    name="Qwen3-ASR 0.6B (Q8_0)", short="Qwen3-ASR 0.6B Q8",
    family="Qwen3-ASR", params_m=782, quant="Q8_0", engine="tcpp",
    license="Apache-2.0", repo="handy-computer/Qwen3-ASR-0.6B-gguf",
    gguf="models/qwen06/Qwen3-ASR-0.6B-Q8_0.gguf",
    hf_url="https://huggingface.co/Qwen/Qwen3-ASR-0.6B",
    tags=["multilingual", "audio-llm", "auto-langid"],
    notes="نموذج audio-LLM من علي بابا (سلالة Qwen3-Omni): 52 لغة ولهجة، كشف لغة مدمج، ودعم للسياق والكلمات الساخنة. مرشح قوي للأجهزة المتوسطة.")
add("qwen3-17-q4",
    name="Qwen3-ASR 1.7B (Q4_K_M)", short="Qwen3-ASR 1.7B Q4",
    family="Qwen3-ASR", params_m=2000, quant="Q4_K_M", engine="tcpp",
    license="Apache-2.0", repo="handy-computer/Qwen3-ASR-1.7B-gguf",
    gguf="models/qwen17/Qwen3-ASR-1.7B-Q4_K_M.gguf",
    hf_url="https://huggingface.co/Qwen/Qwen3-ASR-1.7B",
    tags=["multilingual", "audio-llm", "auto-langid"],
    notes="النسخة الأكبر من Qwen3-ASR؛ دقة أعلى خصوصًا في اللغات الصعبة لكنها تحتاج ضعف الذاكرة والوقت تقريبًا.")

# --- NVIDIA Nemotron 3.5 --------------------------------------------------------
add("nemotron-06-q8",
    name="Nemotron 3.5 ASR Streaming 0.6B (Q8_0)", short="Nemotron 3.5 0.6B",
    family="Nemotron 3.5 ASR", params_m=600, quant="Q8_0", engine="tcpp",
    license="OpenMDW-1.1", repo="handy-computer/nemotron-3.5-asr-streaming-0.6b-gguf",
    gguf="models/nemotron/nemotron-3.5-asr-streaming-0.6b-Q8_0.gguf",
    hf_url="https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b",
    lang_arg={"ar": "ar-AR", "en": "en-US"},
    tags=["multilingual", "streaming", "rnnt", "cache-aware"],
    notes="FastConformer-Transducer بذاكرة متدفقة cache-aware: 32 لغة/لهجة منها العربية، يدعم البث بكمون منخفض (0.08–1.12 ث) والوضع الكامل، مع ترقيم وعلامات ترقيم أصلية.")

# --- Whisper family via transcribe.cpp -------------------------------------------
add("whisper-turbo-q8",
    name="Whisper large-v3-turbo (Q8_0, transcribe.cpp)", short="Whisper Turbo Q8",
    family="Whisper", params_m=809, quant="Q8_0", engine="tcpp",
    license="MIT", repo="handy-computer/whisper-large-v3-turbo-gguf",
    gguf="models/whisper-turbo-tcpp/whisper-large-v3-turbo-Q8_0.gguf",
    hf_url="https://huggingface.co/openai/whisper-large-v3-turbo",
    tags=["multilingual", "encoder-decoder", "100-langs"],
    notes="أفضل نسخ Whisper توازنًا بين الدقة والسرعة (809M، مفكك 4 طبقات فقط)، 100 لغة. الأكثر شيوعًا وأمانًا في الأدوات والمكتبات.")
add("whisper-small-q8",
    name="Whisper small (Q8_0, transcribe.cpp)", short="Whisper small Q8",
    family="Whisper", params_m=242, quant="Q8_0", engine="tcpp",
    license="MIT", repo="handy-computer/whisper-small-gguf",
    gguf="models/whisper-small-tcpp/whisper-small-Q8_0.gguf",
    hf_url="https://huggingface.co/openai/whisper-small",
    tags=["multilingual", "encoder-decoder", "100-langs"],
    notes="Whisper الكلاسيكي 244M — هنا عبر محرك ggml (transcribe.cpp) لمقارنة المحركات مع faster-whisper على نفس النموذج.")
add("whisper-small-ar-q8",
    name="Whisper small Arabic dialectal v2 (Q8_0)", short="Whisper small AR-ft",
    family="Whisper fine-tune", params_m=242, quant="Q8_0", engine="tcpp",
    license="بطاقة النموذج", repo="GhaythMahadin/whisper-small-arabic-dialectal-v2-gguf",
    gguf="models/whisper-small-ar-dialectal/whisper-small-arabic-dialectal-v2-Q8_0.gguf",
    hf_url="https://huggingface.co/oddadmix/whisper-small-arabic-dialectal-v2",
    en=False, tags=["arabic", "dialects", "fine-tune"],
    notes="صقل مجتمعي لـ Whisper small على اللهجات العربية (oddadmix dialectal-v2) محوّل إلى GGUF بنفس حجم Whisper small.")

# --- Moonshine ---------------------------------------------------------------------
add("moonshine-tiny-q8",
    name="Moonshine streaming tiny (Q8_0)", short="Moonshine stream-tiny",
    family="Moonshine", params_m=27, quant="Q8_0", engine="tcpp",
    license="MIT", repo="handy-computer/moonshine-streaming-tiny-gguf",
    gguf="models/moonshine-stream-tiny/moonshine-streaming-tiny-Q8_0.gguf",
    hf_url="https://huggingface.co/moonshine-ai/moonshine-streaming-tiny",
    ar=False, tags=["english", "streaming", "tiny"],
    notes="27M معامل إنجليزي فقط من Moonshine AI: مشفّر يقرأ الصوت الخام مباشرة (بدون mel)، مصمم للبث وزمن استجابة منخفض للغاية على الحافة.")
add("moonshine-base-ar-q8",
    name="Moonshine base Arabic (Q8_0)", short="Moonshine base-AR",
    family="Moonshine", params_m=62, quant="Q8_0", engine="tcpp",
    license="Moonshine AI Community", repo="handy-computer/moonshine-base-ar-gguf",
    gguf="models/moonshine-base-ar/moonshine-base-ar-Q8_0.gguf",
    hf_url="https://huggingface.co/moonshine-ai/moonshine-base-ar",
    en=False, tags=["arabic", "tiny", "non-commercial"],
    notes="62M معامل عربي أحادي اللغة من صقل Moonshine؛ خفيف جدًا لكن ترخيصه مجتمعي غير تجاري وأرقامه أضعف من الجيل الجديد.")

# --- Others via transcribe.cpp ---------------------------------------------------------
add("parakeet-v3-q8",
    name="Parakeet TDT 0.6B v3 (Q8_0)", short="Parakeet TDT 0.6B v3",
    family="Parakeet", params_m=600, quant="Q8_0", engine="tcpp",
    license="CC-BY-4.0", repo="handy-computer/parakeet-tdt-0.6b-v3-gguf",
    gguf="models/parakeet-v3/parakeet-tdt-0.6b-v3-Q8_0.gguf",
    hf_url="https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3",
    lang_arg="auto", ar=False, tags=["english", "european", "tdt", "fast"],
    notes="FastConformer-TDT من NVIDIA: 25 لغة أوروبية (بدون العربية)، من أسرع النماذج على CPU وأعلاها دقة للإنجليزية.")
add("sensevoice-small-q8",
    name="SenseVoice Small (Q8_0)", short="SenseVoice Small",
    family="SenseVoice", params_m=234, quant="Q8_0", engine="tcpp",
    license="Apache-2.0", repo="handy-computer/SenseVoiceSmall-gguf",
    gguf="models/sensevoice/SenseVoiceSmall-Q8_0.gguf",
    hf_url="https://huggingface.co/FunAudioLLM/SenseVoiceSmall",
    ar=False, tags=["english", "chinese", "non-autoregressive", "fast"],
    notes="نموذج غير توليدي (CTC) من علي بابا للصينية والإنجليزية وغيرها (بدون عربية)، مشهور بزمن استجابة منخفض جدًا وكشف المشاعر/الأحداث الصوتية.")

# --- TinyASR (official pip runtime) -----------------------------------------------------
add("tinyasr-ar",
    name="TinyASR Arabic (INT4, official)", short="TinyASR AR",
    family="TinyASR", params_m=60, params_note="~60M (Zipformer)",
    quant="INT4 (tzf.gz)", engine="tinyasr",
    license="Apache-2.0", repo="TelegramMessenger/TinyASR",
    hf_url="https://huggingface.co/TelegramMessenger/TinyASR",
    github="https://github.com/dkaraush/tinyasr",
    tinyasr_model="ar", en=False, tags=["arabic", "ultra-light", "streaming", "wasm"],
    notes="TinyASR من تيليجرام (ديسمبر 2026): حزمة Zipformer بكمّ INT4 بحجم ~30MB، بث حي + تمريرة ثانية، VAD وترقيم مدمجان، تعمل على الهواتف وأندرويد وداخل المتصفح (WASM).")
add("tinyasr-en",
    name="TinyASR English (INT4, official)", short="TinyASR EN",
    family="TinyASR", params_m=60, params_note="~60M (Zipformer)",
    quant="INT4 (tzf.gz)", engine="tinyasr",
    license="Apache-2.0", repo="TelegramMessenger/TinyASR",
    hf_url="https://huggingface.co/TelegramMessenger/TinyASR",
    github="https://github.com/dkaraush/tinyasr",
    tinyasr_model="en-es-it-pt", ar=False, tags=["english", "ultra-light", "streaming", "wasm"],
    notes="حزمة TinyASR الإنجليزية (en-es-it-pt) بنفس المحرك: ~30MB ذاكرة عمل صغيرة وسرعة تتجاوز 40× الزمن الحقيقي على CPU عادي.")

# --- faster-whisper (CTranslate2) ---------------------------------------------------------
add("fw-turbo",
    name="Whisper large-v3-turbo (int8, faster-whisper)", short="Whisper Turbo (FW)",
    family="Whisper", params_m=809, quant="int8 (CT2)", engine="faster_whisper",
    license="MIT", repo="deepdml/faster-whisper-large-v3-turbo-ct2",
    model_dir="models/fw-turbo",
    hf_url="https://huggingface.co/openai/whisper-large-v3-turbo",
    tags=["multilingual", "encoder-decoder", "ctranslate2"],
    notes="نفس Whisper Turbo عبر CTranslate2 — المكدّس الافتراضي في بايثون لتشغيل Whisper محليًا. سرعته متغيرة جدًا على جهاز الاختبار (0.4×–0.7×) لأنه يرمّز نافذة 30 ثانية كاملة لكل مقطع.")
add("fw-turbo-ar",
    name="Whisper Turbo Arabic fine-tune (int8, faster-whisper)", short="Whisper Turbo AR-ft",
    family="Whisper fine-tune", params_m=809, quant="int8 (CT2)", engine="faster_whisper",
    license="بطاقة النموذج", repo="dev-ahmedhany/whisper-large-v3-turbo-arabic-ft-ct2-int8",
    model_dir="models/fw-turbo-ar",
    hf_url="https://huggingface.co/dev-ahmedhany/whisper-large-v3-turbo-arabic-ft-ct2-int8",
    en=False, tags=["arabic", "fine-tune"],
    notes="صقل مجتمعي عربي لـ Whisper Turbo مُصدَّر جاهزًا بصيغة CT2 int8 (820MB) — يقيس هل الصقل يحسّن العربية فعلًا على FLEURS.")
add("fw-small",
    name="Whisper small (int8, faster-whisper)", short="Whisper small (FW)",
    family="Whisper", params_m=242, quant="int8 (CT2)", engine="faster_whisper",
    license="MIT", repo="Systran/faster-whisper-small", model_dir="models/fw-small",
    hf_url="https://huggingface.co/openai/whisper-small",
    tags=["multilingual", "encoder-decoder", "ctranslate2"],
    notes="Whisper الكلاسيكي 244M عبر faster-whisper (int8) — الخيار الأكثر استخدامًا محليًا.")
add("fw-base",
    name="Whisper base (int8, faster-whisper)", short="Whisper base (FW)",
    family="Whisper", params_m=73, quant="int8 (CT2)", engine="faster_whisper",
    license="MIT", repo="Systran/faster-whisper-base", model_dir="models/fw-base",
    hf_url="https://huggingface.co/openai/whisper-base",
    tags=["multilingual", "encoder-decoder", "ctranslate2"],
    notes="73M معامل — أصغر Whisper متعدد اللغات لا يزال قابلًا للاستخدام، سريع جدًا على CPU.")
add("fw-tiny",
    name="Whisper tiny (int8, faster-whisper)", short="Whisper tiny (FW)",
    family="Whisper", params_m=38, quant="int8 (CT2)", engine="faster_whisper",
    license="MIT", repo="Systran/faster-whisper-tiny", model_dir="models/fw-tiny",
    hf_url="https://huggingface.co/openai/whisper-tiny",
    tags=["multilingual", "encoder-decoder", "ctranslate2"],
    notes="38M معامل — نقطة مرجعية لـ«أصغر Whisper ممكن»؛ سريع لكن دقته العربية محدودة.")

# --- Arabic specialists -------------------------------------------------------------------
add("nawah-onnx",
    name="Nawah ASR 60M Max Arabic (ONNX int8)", short="Nawah 60M ONNX",
    family="Nawah", params_m=62.7, quant="int8 (ONNX)", engine="nawah",
    license="بطاقة النموذج", repo="oddadmix/Nawah-ASR-60M-Max-Arabic-ONNX",
    model_dir="models/nawah-onnx",
    hf_url="https://huggingface.co/oddadmix/Nawah-ASR-60M-Max-Arabic-ONNX",
    en=False, tags=["arabic", "ultra-light", "tdt", "browser"],
    notes="62.7M معامل FastConformer-TDT مدرَّب من الصفر على 8723 ساعة عربية؛ 29.86% متوسط WER على OAAL (الرابع من 38 نظامًا!). مشفّره int8 بحجم 59MB ويعمل في المتصفح.")
add("sirocco",
    name="Sirocco-ASR-v1 (2.1B, Arabic specialist)", short="Sirocco v1",
    family="Sirocco", params_m=2100, quant="bf16", engine="sirocco",
    license="CC-BY-NC-4.0", repo="AI71ai/Sirocco-ASR-v1", model_dir="models/sirocco",
    hf_url="https://huggingface.co/AI71ai/Sirocco-ASR-v1", threads=16,
    en=False, tags=["arabic", "dialects", "code-switching"],
    notes="نموذج AI71 العربي 2.1B: الأفضل مفتوح الأوزان على لوحة OAAL (19.35% متوسط WER عبر 6 مجموعات، فصحى ولهجات خليجية/مصرية/شامية/مغاربية). ترخيص CC-BY-NC غير تجاري.")

# --- Omnilingual / Vosk / Whistle -----------------------------------------------------------
add("omnilingual-300m",
    name="Omnilingual ASR CTC 300M (int8 ONNX)", short="Omnilingual 300M",
    family="Omnilingual ASR", params_m=325, quant="int8 (ONNX)", engine="sherpa_omni",
    license="Apache-2.0", repo="csukuangfj/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12",
    model_dir="models/omnilingual",
    hf_url="https://huggingface.co/facebook/omnilingual-asr",
    tags=["1600-languages", "ctc", "sherpa-onnx"],
    notes="Omnilingual ASR من Meta (نوفمبر 2025): 1600+ لغة، نسخة CTC 300M تعمل عبر ONNX Runtime/sherpa-onnx — تغطية لغوية لا مثيل لها لكن دقة العربية متوسطة.")
add("vosk-ar",
    name="Vosk Arabic MGB-2 0.4", short="Vosk AR",
    family="Vosk", params_m=None, quant="Kaldi", engine="vosk",
    license="Apache-2.0", repo="alphacephei.com/vosk", model_dir="models/vosk/vosk-model-ar-mgb2-0.4",
    hf_url="https://alphacephei.com/vosk/models",
    en=False, tags=["arabic", "streaming", "kaldi"],
    notes="نموذج Kaldi كلاسيكي خفيف للعربية الفصحى (بيانات بث MGB-2)؛ بث حي بلا علامات ترقيم، دقته متأخرة عن جيل 2026 وبطيء جدًا (قياس على 10 مقاطع موزّعة بدل 30).")
add("vosk-en",
    name="Vosk English small 0.15", short="Vosk EN small",
    family="Vosk", params_m=None, quant="Kaldi", engine="vosk",
    license="Apache-2.0", repo="alphacephei.com/vosk", model_dir="models/vosk/vosk-model-small-en-us-0.15",
    hf_url="https://alphacephei.com/vosk/models",
    ar=False, tags=["english", "streaming", "kaldi"],
    notes="نموذج Kaldi إنجليزي بحجم 40MB — خط الأساس القديم للتشغيل المحلي على الأجهزة المحدودة (بث حي، بدون ترقيم).")
add("whistle",
    name="Cactus Whistle (16.9MB, English)", short="Cactus Whistle",
    family="Whistle", params_m=None, quant="Cactus QAT", engine="cactus",
    license="Apache-2.0", repo="Cactus-Compute/whistle",
    hf_url="https://huggingface.co/Cactus-Compute/whistle",
    ar=False, tags=["english", "ultra-light", "wasm", "edge"],
    notes="نموذج Cactus بحجم 16.9MB (سبتمبر 2026) للهواتف والمتصفح: تفريغ + طوابع زمنية + تضمينات صوتية، 7 لغات (بدون العربية)، مصمم لأنظمة الوكلاء الصوتيين.")
