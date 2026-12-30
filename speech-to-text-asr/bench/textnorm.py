"""Text normalisation + error-rate helpers for the ASR benchmark.

Two variants are produced for every hypothesis:
  * ``eval``  - main score. Punctuation/case stripped; Arabic diacritics and
                tatweel removed; alef/ya/ta-marbuta folded (ا/ي/ه);
                numbers expanded to words (num2words) and "%" read as
                "percent" so that "100%" and "one hundred percent" agree.
  * ``light`` - weaker normalisation: punctuation/case stripped, Arabic
                diacritics/tatweel removed, alef variants unified only.
                No ta/ya folding and no number expansion.
``wer_raw`` keeps punctuation/case (only whitespace collapsed).
"""
import re
import unicodedata
import jiwer
from num2words import num2words

_AR_DIAC = re.compile(r"[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]")
_PUNCT = re.compile(r"[^\w\s]", flags=re.UNICODE)
_WS = re.compile(r"\s+")
_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")
_AR_ALEF = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ـ": ""})
_AR_FOLD = str.maketrans({"ى": "ي", "ة": "ه", "ؤ": "و", "ئ": "ي"})


def _base(s: str) -> str:
    s = unicodedata.normalize("NFKC", s or "")
    s = s.replace("’", "'").replace("‘", "'")
    s = s.replace("\u200f", "").replace("\u200e", "")
    return s


def _expand_en(text: str) -> str:
    text = re.sub(r"(?<=\d)[,](?=\d)", "", text)
    text = text.replace("%", " percent ")

    def rep(m):
        t = m.group(0)
        try:
            if "." in t:
                return num2words(float(t), lang="en")
            if len(t) > 15:
                return t
            return num2words(int(t), lang="en")
        except Exception:
            return t
    return re.sub(r"\d+(?:\.\d+)?", rep, text)


def _expand_ar(text: str) -> str:
    def rep(m):
        t = m.group(0)
        try:
            if len(t) > 12:
                return t
            return num2words(int(t), lang="ar")
        except Exception:
            return t
    return re.sub(r"\d+", rep, text)


def norm_en(s: str, light: bool = False) -> str:
    s = _base(s).lower()
    if not light:
        s = _expand_en(s)
    s = _PUNCT.sub(" ", s)
    return _WS.sub(" ", s).strip()


def norm_ar(s: str, light: bool = False) -> str:
    s = _base(s)
    s = _AR_DIAC.sub("", s)
    s = s.translate(_DIGITS)
    s = s.translate(_AR_ALEF)
    if not light:
        s = s.translate(_AR_FOLD)
        s = _expand_ar(s)
    s = _PUNCT.sub(" ", s)
    return _WS.sub(" ", s).strip()


def normalize(s: str, lang: str, light: bool = False) -> str:
    return norm_ar(s, light) if lang == "ar" else norm_en(s, light)


def raw_norm(s: str) -> str:
    return _WS.sub(" ", _base(s)).strip()


def per_clip(ref: str, hyp: str, lang: str) -> dict:
    out = {}
    for tag, light in (("eval", False), ("light", True)):
        r, h = normalize(ref, lang, light), normalize(hyp, lang, light)
        out[f"ref_{tag}"], out[f"hyp_{tag}"] = r, h
        out[f"wer_{tag}"] = 1.0 if (r and not h) else (0.0 if not r else float(jiwer.wer(r, h)))
    out["wer_raw"] = 1.0 if (raw_norm(ref) and not raw_norm(hyp)) else float(jiwer.wer(raw_norm(ref), raw_norm(hyp)))
    out["empty"] = not normalize(hyp, lang)
    return out


def corpus_scores(refs, hyps, lang: str) -> dict:
    res = {}
    for tag, light in (("eval", False), ("light", True)):
        r = [normalize(x, lang, light) for x in refs]
        h = [normalize(x, lang, light) for x in hyps]
        r2 = [x if x else " " for x in r]
        res[f"wer_{tag}"] = float(jiwer.wer(r2, h))
        res[f"cer_{tag}"] = float(jiwer.cer(r2, h))
        m = jiwer.process_words(r2, h)
        res[f"subs_{tag}"], res[f"dels_{tag}"], res[f"ins_{tag}"] = int(m.substitutions), int(m.deletions), int(m.insertions)
        res[f"n_ref_words_{tag}"] = int(sum(len(x.split()) for x in r2))
    res["wer_raw"] = float(jiwer.wer([raw_norm(x) for x in refs], [raw_norm(x) for x in hyps]))
    return res
