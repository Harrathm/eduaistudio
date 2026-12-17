#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2.3 — أدوات اللغة المشتركة
=================================================
مصدر الحقيقة الوحيد لقرار لغة الدرس عبر كل المحركات. اللغة تُقرر مرة واحدة
عند /analyze (افتراضياً العربية، وعند الطلب الفرنسية أو الإنجليزية) وتُخزن في:

    lesson.json     →  "language": "ar" | "fr" | "en"        (اختياري)
    storyboard.json →  "voiceoverLanguage": "ar" | "fr" | "en" (إلزامي)
    voice/voice.json → "language": "ar-TN" | "fr-FR" | "en-GB" (وسم كامل)

كل محرك يستدعي resolve_lang(storyboard) بدل أي مفتاح «ar» صلب في كوده.

قاعدة v3.4: الأداء الافتراضي للعربية تونسي (ar-TN) ما لم يحدد
المستعمل نبرة أخرى صراحة — التطبيق موجه أساساً للتونسيين.

الاستعمال من أي سكريبت في المشروع:
    import sys, os
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    from lang_utils import resolve_lang, lang_preset, scene_field
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CONFIG_PATH = os.path.join(ROOT, "config", "video.properties.json")

# اللغات المدعومة: المفتاح القصير → وسم الصوت الكامل (edge-tts/voices.json)
# v3.4: العربية الافتراضية بأداء تونسي ar-TN — نبرة أخرى فقط بطلب صريح
LANG_TAGS = {"ar": "ar-TN", "fr": "fr-FR", "en": "en-GB"}
DEFAULT_LANG = "ar"

# كلمات الربط: لا تصح وحدها في نهاية سطر ترجمة — تُنزل للسطر التالي
GLUE_WORDS = {
    "ar": {
        "في", "من", "على", "عن", "إلى", "الى", "مع", "لو", "حتى", "ان", "أن",
        "هذا", "هذه", "ذلك", "التي", "الذي", "الذين", "ما", "لا", "لم", "لن",
        "يا", "كان", "بين", "قبل", "بعد", "مثل", "كل", "أي", "اي", "أو", "او",
        "ثم", "و", "أم", "لكن", "بل", "حيث", "عند", "دون", "غير", "بها", "به",
        "لها", "له", "منها", "منه", "فيها", "فيه", "عليها", "عليه", "إليها", "إليه",
    },
    "fr": {
        "le", "la", "les", "un", "une", "des", "du", "de", "d'un", "d'une",
        "à", "au", "aux", "en", "dans", "sur", "sous", "avec", "sans", "pour",
        "par", "et", "ou", "mais", "donc", "or", "ni", "car", "que", "qui",
        "ce", "cet", "cette", "ces", "son", "sa", "ses", "leur", "leurs",
        "est", "sont", "plus", "moins", "entre", "chez", "vers", "comme", "tout",
    },
    "en": {
        "the", "a", "an", "of", "to", "in", "on", "at", "by", "for", "with",
        "from", "into", "onto", "over", "under", "and", "or", "but", "so",
        "than", "then", "that", "this", "these", "those", "is", "are", "was",
        "were", "be", "been", "it", "its", "as", "if", "not", "no", "we", "our",
    },
}


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_config():
    if os.path.exists(CONFIG_PATH):
        try:
            return load_json(CONFIG_PATH)
        except Exception:
            pass
    return {}


def _short(tag):
    """«fr-FR» → «fr»، «ar-TN» → «ar» — ويُبقي غير المعروف كما هو."""
    return str(tag).split("-")[0].strip().lower()


def resolve_lang(storyboard=None, config=None):
    """لغة الدرس الفعلية (مفتاح قصير ar/fr/en).

    سلسلة القرار: storyboard.voiceoverLanguage (أو وسم كامل مثل fr-FR)
    ← config.language.default ← «ar». لا تخترع لغة غير مدعومة أبداً.
    """
    for tag in ((storyboard or {}).get("voiceoverLanguage"),):
        if tag:
            base = _short(tag)
            if base in LANG_TAGS:
                return base
    cfg_lang = ((config or {}).get("language") or {}).get("default")
    if cfg_lang and _short(cfg_lang) in LANG_TAGS:
        return _short(cfg_lang)
    return DEFAULT_LANG


def resolve_lang_from_lesson(lesson=None, storyboard=None, config=None):
    """مثل resolve_lang لكن يقدّم lesson.language عند غياب الستوري بورد."""
    if storyboard is None and lesson:
        tag = (lesson or {}).get("language")
        if tag and _short(tag) in LANG_TAGS:
            return _short(tag)
    return resolve_lang(storyboard, config)


def lang_preset(lang, config=None):
    """إعدادات اللغة الموحدة: وسم الصوت، الاتجاه، wpm، مفتاح النص على الشاشة.

    يقرأ config/video.properties.json → language.presets، ومع أي نقص يهبط
    إلى القيم المضمنة أدناه — فلا تنكسر المحركات بملف إعدادات قديم.
    """
    config = config or load_config()
    presets = (config.get("language") or {}).get("presets") or {}
    p = presets.get(lang) or {}
    rtl = (lang == "ar")
    return {
        "lang": lang,
        "label": p.get("label", {"ar": "العربية الفصحى", "fr": "Français",
                                 "en": "English"}.get(lang, lang)),
        "voiceTag": p.get("voiceTag") or LANG_TAGS.get(lang, "ar-TN"),
        "direction": p.get("direction") or ("rtl" if rtl else "ltr"),
        "wpm": int(p.get("wpm") or (130 if rtl else 150)),
        "onScreenKey": p.get("onScreenKey") or lang,
        "assStyle": p.get("assStyle") or ("rtl-bottom-cairo" if rtl
                                          else "ltr-bottom-cairo"),
    }


def voice_tag_for(lang, config=None):
    """وسم الصوت الكامل للغة: ar → ar-TN (أداء تونسي افتراضي)، fr → fr-FR، en → en-GB."""
    return lang_preset(lang, config)["voiceTag"]


def glue_words(lang):
    """مجموعة كلمات الربط للغة (لسطر الترجمة في subtitles.py)."""
    return GLUE_WORDS.get(lang, GLUE_WORDS["en"])


def scene_field(scene, field, lang):
    """يقرأ حقلاً لغوياً من مشهد (voiceover / onScreenText) بمفتاح اللغة الفعلي.

    لا هبوط صامت إلى العربية: إن غاب المفتاح يُعاد نصاً فارغاً ليظهر الخطأ
    في مكانه (بوابة validate.py) بدل توليد صوت بلغة خاطئة.
    """
    d = (scene or {}).get(field) or {}
    return d.get(lang, "") or ""


def storyboard_text_direction(storyboard, config=None):
    """اتجاه النص على الشاشة لهذا الدرس: rtl (عربي) أو ltr (فرنسي/إنجليزي)."""
    return lang_preset(resolve_lang(storyboard, config), config)["direction"]
