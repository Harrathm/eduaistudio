#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2 — Unit 5: مولد الترجمة (Subtitles Generator)
====================================================================
يبني SRT وASS من توقيتات الكلمات في voice/voice.json (ناتج الوحدة 3)
مع start كل مشهد من storyboard.json — الترجمة متزامنة مع الكلام فعلياً.

سياسة تجزئة السطر (v2.2 — مستوحاة من قواعد wezz-2d-story make_caps):
  - حد أقصى للعرض الحرفي maxchars (42 افتراضياً) لا مجرد عدد الكلمات
  - لا ينتهي سطر على كلمة ربط (عربية: في/من/على — فرنسية: de/le/à — إنجليزية: the/of/to) — تنزل للسطر التالي
  - إعادة توازن الأيتام: ذيل الكلمة/الكلمتين يُدمج أو يُعاد توزيعه مع السطر السابق
  - نافذة قراءة دنيا 0.6 ث بلا تراكب مع السطر التالي
الحد الأقصى 12 كلمة يبقى (قاعدة الحمل المعرفي).

النمط (v3.0 — charte 2026): نص أبيض، حدّ Navy 85 #1A2E4A، ظل كحلي —
الخط آلي حسب لغة الدرس: Inter للفرنسية/الإنجليزية، Cairo للعربية.
(البانو الكامل بfilet برتقالي 3px مُنفَّذ في مكوّن LowerThird بـ Remotion
لأن صيغة ASS لا تدعم شريطاً سفلياً ملوّناً في Style واحد.)

الاستعمال:
    python engines/mastering/subtitles.py output/<slug>
    python engines/mastering/subtitles.py output/<slug> --maxchars 42

اللغة (v2.3): تُقرأ تلقائياً من storyboard.voiceoverLanguage (ar/fr/en) —
لاحقة الملفات وكلمات الربط كلها تتبع لغة الدرس.

النواتج في output/<slug>/master/:
    <slug>_ar.srt / _ar.ass   ترجمة عربية (الافتراضية) — RTL بخط Cairo
    <slug>_fr.srt / _fr.ass   درس فرنسي — Inter وLTR
    <slug>_en.srt / _en.ass   درس إنجليزي
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
from lang_utils import resolve_lang, glue_words  # noqa: E402  (v2.3)
THEME_PATH = os.path.join(ROOT, "config", "eduai.theme.json")

# v2.3: فاصلة لاتينية و«؛» اللاتينية أضيفتا للعربية والفرنسية والإنجليزية معاً
BREAK_CHARS = "،؛:.,!?;!?"

# كلمات الربط: لكل لغة قائمتها في scripts/lang_utils.py (v2.3) — لا قائمة صلبة هنا


def log(msg):
    print(f"subs ▸ {msg}")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _ass_bgr(hex_color: str, alpha_hex: str = "00") -> str:
    """hex (#RRGGBB) → لون ASS بصيغة &HAABBGGRR (القنوات معكوسة)."""
    h = hex_color.lstrip("#")
    r, g, b = h[0:2], h[2:4], h[4:6]
    return f"&H{alpha_hex}{b}{g}{r}"


def ass_header(lang: str = "ar") -> str:
    """رأس ASS بنمط charte 2026 — الألوان من config/eduai.theme.json.

    الخط: Cairo للعربية (Bold)، Inter للفرنسية/الإنجليزية (Regular≈Medium).
    الألوان: نص أبيض · حدّ Navy 85 · ظل Navy 100 شفاف · ثانوي برتقالي 100.
    """
    theme = load_json(THEME_PATH)
    c = theme["colors"]
    font = "Cairo" if lang == "ar" else "Inter"
    bold = -1 if lang == "ar" else 0
    primary = _ass_bgr(c["text"]["primary"])                    # أبيض
    secondary = _ass_bgr(c["brand"]["primary"])                 # برتقالي 100
    outline = _ass_bgr(c["bg"]["surface"])                      # كحلي 85
    back = _ass_bgr(c["bg"]["deep"], alpha_hex="80")            # كحلي 100 شفاف
    return f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: EDUAI,{font},54,{primary},{secondary},{outline},{back},{bold},0,0,0,100,100,0,0,1,2.4,1.2,2,90,90,64,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def fmt_ts_srt(seconds):
    if seconds < 0:
        seconds = 0
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def fmt_ts_ass(seconds):
    ms = int(round(seconds * 1000))
    if ms < 0:
        ms = 0
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:d}:{m:02d}:{s:02d}.{ms // 10:02d}"


def line_chars(line):
    """العرض الحرفي لسطر ترجمة (مع المسافات)."""
    return len(" ".join(w["w"] for w in line))


def ends_with_break(text):
    return any(c in text for c in BREAK_CHARS)


def is_glue(word_text, lang="ar"):
    """كلمة ربط للغة الدرس (v2.3) — القوائم في lang_utils.GLUE_WORDS."""
    return word_text.rstrip("،؛:.,!?").strip().lower() in glue_words(lang)


def group_words(words, max_words=12, maxchars=42, target_words=6, lang="ar"):
    """يجمع الكلمات في أسطر ترجمة بقطع طبيعي واعٍ بالعرض.

    التسلسل: قطع عند الترقيم بعد بلوغ الطول الهدف، أو عند تجاوز العرض
    الحرفي/عدد الكلمات الأقصى — ثم تمريرات إعادة التوازن (إدمج الأيتام،
    انزل كلمات الربط، وزّع ذيل الكلمتين) ومنع التراكب زمنياً.
    """
    lines, current = [], []
    for w in words:
        if current:
            projected = line_chars(current + [w])
            if (len(current) >= target_words and ends_with_break(current[-1]["w"])) \
                    or len(current) >= max_words \
                    or projected > maxchars:
                lines.append(current)
                current = []
        current.append(w)
    if current:
        lines.append(current)

    # تمريرة 1: ذيل قصير (≤ كلمتين) يُدمج بالسطر السابق إن سمح العرض
    balanced = []
    for line in lines:
        if (balanced and 1 <= len(line) <= 2
                and line_chars(balanced[-1]) + line_chars(line) + 1 <= maxchars + 6
                and len(balanced[-1]) + len(line) <= max_words
                and not ends_with_break(balanced[-1][-1]["w"])):
            balanced[-1].extend(line)
        else:
            balanced.append(line)

    # تمريرة 2: كلمة ربط في نهاية سطر له سطر تالٍ → تنزل معه
    for i in range(len(balanced) - 1):
        moves = 0
        while (len(balanced[i]) >= 2 and moves < 2
               and is_glue(balanced[i][-1]["w"], lang)
               and line_chars([balanced[i][-1]] + balanced[i + 1]) <= maxchars + 6):
            balanced[i + 1].insert(0, balanced[i].pop())
            moves += 1

    # تمريرة 3: إعادة توازن ذيل كلمتين بعد سطر طويل (مثل 6+2 → 4+4)
    for i in range(1, len(balanced)):
        prev, cur = balanced[i - 1], balanced[i]
        if len(cur) == 2 and len(prev) >= 4 and not ends_with_break(prev[-1]["w"]):
            cand_prev, cand_cur = prev[:-1], [prev[-1]] + cur
            if (line_chars(cand_cur) <= maxchars
                    and abs(line_chars(cand_prev) - line_chars(cand_cur))
                    < abs(line_chars(prev) - line_chars(cur))):
                balanced[i - 1], balanced[i] = cand_prev, cand_cur

    lines = [l for l in balanced if l]
    # تحويل كل سطر إلى {start, end, text}
    out = []
    for line in lines:
        out.append({
            "start": line[0]["start"],
            "end": max(line[-1]["end"], line[0]["start"] + 0.6),  # حد أدنى للقراءة
            "text": " ".join(w["w"] for w in line),
        })
    # منع التراكب بين الأسطر
    for i in range(len(out) - 1):
        if out[i]["end"] > out[i + 1]["start"]:
            out[i]["end"] = out[i + 1]["start"]
    return out


def build_cues(storyboard, voice_manifest, max_words=12, maxchars=42,
               target_words=6, lang="ar"):
    """يدمج توقيتات الكلمات مع أزمنة المشاهد → قوائم ترجمة مطلقة الزمن."""
    scene_starts = {s["id"]: s.get("start", 0.0) for s in storyboard["scenes"]}
    cues = []
    for entry in voice_manifest.get("scenes", []):
        sid = entry.get("sceneId")
        # v2.2: أزمنة فعلية من sync_asr.py (تسجيل كامل) تُقدَّم على الستوري بورد
        offset = entry.get("sceneStart", scene_starts.get(sid, 0.0))
        words = entry.get("words", [])
        if not words:
            continue
        for line in group_words(words, max_words, maxchars, target_words, lang):
            cues.append({
                "start": offset + line["start"],
                "end": offset + line["end"],
                "text": line["text"],
            })
    cues.sort(key=lambda c: c["start"])
    return cues


def write_srt(cues, path, slug):
    with open(path, "w", encoding="utf-8") as f:
        for i, c in enumerate(cues, 1):
            f.write(f"{i}\n{fmt_ts_srt(c['start'])} --> {fmt_ts_srt(c['end'])}\n{c['text']}\n\n")
    log(f"SRT: {path} ({len(cues)} سطراً)")


def write_ass(cues, path, lang="ar"):
    """ASS بنمط charte 2026: خط الدرس (Inter/Cairo) حجم 54، محاذاة سفلية
    وسطى (an2)، حدّ كحلي وثانوي برتقالي — الألوان من الثيم.
    libass يعرض العربية RTL تلقائياً (bidi) واللاتينية LTR — جاهز للحرق."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(ass_header(lang))
        for c in cues:
            text = c["text"].replace("\n", "\\N")
            f.write(f"Dialogue: 0,{fmt_ts_ass(c['start'])},{fmt_ts_ass(c['end'])},"
                    f"EDUAI,,0,0,0,,{text}\n")
    font = "Cairo" if lang == "ar" else "Inter"
    direction = "RTL" if lang == "ar" else "LTR"
    log(f"ASS: {path} ({direction}، خط {font})")


def main():
    ap = argparse.ArgumentParser(description="مولد الترجمة المتزامنة EDUAI v2")
    ap.add_argument("lesson_dir")
    ap.add_argument("--max-words", type=int, default=12)
    ap.add_argument("--target-words", type=int, default=6)
    ap.add_argument("--maxchars", type=int, default=42,
                    help="العرض الحرفي الأقصى للسطر (42 افتراضياً)")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) else os.path.join(ROOT, args.lesson_dir)
    sb = load_json(os.path.join(lesson_dir, "storyboard.json"))
    vj_path = os.path.join(lesson_dir, "voice", "voice.json")
    if not os.path.exists(vj_path):
        log("خطأ: voice/voice.json غير موجود — شغّل الوحدة 3 أولاً (sync.py)")
        sys.exit(1)

    manifest = load_json(vj_path)
    if not any(e.get("words") for e in manifest.get("scenes", [])):
        log("خطأ: لا توقيتات كلمات في البيان — شغّل: python engines/voice/sync.py "
            + os.path.relpath(lesson_dir, ROOT))
        sys.exit(1)

    # v2.3: لغة الترجمة من الستوري بورد — ثم وسم البيان إن وجد
    lang_key = resolve_lang(sb)
    if manifest.get("languageKey") in ("ar", "fr", "en"):
        lang_key = manifest["languageKey"]
    log(f"لغة الترجمة: {lang_key}")

    cues = build_cues(sb, manifest, args.max_words, args.maxchars,
                      args.target_words, lang_key)
    if not cues:
        log("لا أسطر ترجمة ناتجة")
        sys.exit(1)

    master_dir = os.path.join(lesson_dir, "master")
    os.makedirs(master_dir, exist_ok=True)
    slug = sb["slug"]
    write_srt(cues, os.path.join(master_dir, f"{slug}_{lang_key}.srt"), slug)
    write_ass(cues, os.path.join(master_dir, f"{slug}_{lang_key}.ass"), lang_key)

    dur = cues[-1]["end"]
    log(f"المدة المغطاة: {fmt_ts_srt(dur)} — الاستعمال: YouTube يدعم SRT مباشرة،"
        f" وللحرق: ffmpeg -vf subtitles=<ass> (profile burned-ar بلغة الدرس)")


if __name__ == "__main__":
    main()
