#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2 — Unit 3: مزامنة النص والصوت (Word-level Sync)
======================================================================
يبني توقيتات كل كلمة (بداية/نهاية بالثواني داخل مشهدها) لخدمة:
  - KineticText في Remotion (كاريوكي التعاريف)
  - subtitles.py في الوحدة 5 (ترجمة متزامنة)
  - مراجعة الإيقاع في /review

طريقتان:
  1) فعلي: لكل مشهد ملف صوت (voice/Sxx.mp3|wav) → مدة حقيقية بـ ffprobe
     وتوزيع الكلمات تناسبياً مع طولها الحرفي (دقة ≈ ±0.2 ث تكفي للكاريوكي).
  2) تقديري (--estimate): من معادلة الاستوديو wpm + silencePadding
     (تستعمل مع التسجيل البشري قبل توفر الملفات).

الاستعمال:
    python engines/voice/sync.py output/<slug>
    python engines/voice/sync.py output/<slug> --estimate
    python engines/voice/sync.py output/<slug> --only S06
    python engines/voice/sync.py output/<slug> --force
        (يعيد التوزيع التناسبي حتى للمشاهد المزامَنة ASR — انظر sync_asr.py)

الناتج: يحدّث voice/voice.json بإضافة words[] وdurationSeconds لكل مشهد.

v2.2: المشاهد التي زامنها sync_asr.py (asr / asr-aligned / silence-aligned)
تُتخطى تلقائياً حمايةً لدقتها — استعمل --force للرجوع للتوزيع التناسبي.
"""
import argparse
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
try:
    from ffmpeg_util import FFPROBE  # v2.2: اكتشاف ذكي (PATH → winget → node_modules)
except ImportError:  # حماية عند النسخ المنفردة
    FFPROBE = "ffprobe"
from lang_utils import resolve_lang, lang_preset  # v2.3: لغة الدرس ومعدله
CONFIG_PATH = os.path.join(ROOT, "config", "video.properties.json")

WORD_RE = re.compile(r"[\u0600-\u06FF\w'’\-]+", re.UNICODE)


def log(msg):
    print(f"sync ▸ {msg}")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def tokenize(text):
    """تفكيك إلى كلمات مع أطوالها الحرفية (لتوزيع الأزمنة)."""
    words = WORD_RE.findall(text)
    return words


def audio_duration(path):
    """مدة ملف صوتي عبر ffprobe — يعيد None عند الفشل."""
    try:
        proc = subprocess.run(
            [FFPROBE, "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path],
            capture_output=True, text=True, timeout=30)
        if proc.returncode == 0:
            return float(proc.stdout.strip())
    except (OSError, ValueError):
        pass
    return None


def distribute(words, speech_seconds, padding):
    """يوزع مدة المقطع على الكلمات تناسبياً مع الطول الحرفي.

    الزمن المتاح = المدة - تنفس البداية والنهاية (padding كاملاً).
    فجوات صغيرة بين الكلمات (لا فجوة بعد الأخيرة) تستهلك 10% من المتاح.
    يعيد [{w, start, end}] بأزمنة مطلقة داخل المقطع — آخر كلمة تنتهي
    دائماً قبل نهاية المقطع بـ padding/2 على الأقل.
    """
    if not words:
        return []
    n = len(words)
    usable = max(speech_seconds - padding, 0.35 * n)
    weights = [max(len(w), 2) for w in words]
    total_w = sum(weights)
    gap = (0.10 * usable / (n - 1)) if n > 1 else 0.0
    speech_total = max(usable - gap * (n - 1), 0.2 * n)

    out, t = [], padding / 2
    for w, wt in zip(words, weights):
        dur = speech_total * wt / total_w
        out.append({"w": w, "start": round(t, 3), "end": round(t + dur, 3)})
        t += dur + gap
    return out


def estimate_duration(n_words, wpm, padding):
    """معادلة الاستوديو الرسمية (AGENTS.md §6)."""
    return round((n_words / wpm) * 60 + padding, 2)


def main():
    ap = argparse.ArgumentParser(description="مزامنة كلمة-بكلمة EDUAI v2")
    ap.add_argument("lesson_dir")
    ap.add_argument("--only", default=None, help="مشاهد محددة S01,S06")
    ap.add_argument("--estimate", action="store_true",
                    help="تقدير بالمعادلة دون ملفات صوت (للتسجيل البشري)")
    ap.add_argument("--force", action="store_true",
                    help="تجاهل حماية نتائج sync_asr.py وأعد التوزيع التناسبي")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) else os.path.join(ROOT, args.lesson_dir)
    sb_path = os.path.join(lesson_dir, "storyboard.json")
    vj_path = os.path.join(lesson_dir, "voice", "voice.json")
    if not os.path.exists(sb_path):
        log("خطأ: storyboard.json غير موجود")
        sys.exit(1)

    config = load_json(CONFIG_PATH)
    # v2.3: معدل الكلمات بلغة الدرس (ar:130 / fr,en:150) — هبوط آمن للقيمة العامة
    storyboard = load_json(sb_path)
    lang_key = resolve_lang(storyboard, config)
    preset = lang_preset(lang_key, config)
    wpm = preset["wpm"] or config["audio"]["voiceover"]["wpm"]
    padding = config["audio"]["voiceover"]["silencePadding"]

    manifest = load_json(vj_path) if os.path.exists(vj_path) else {
        "$schema": "schemas/voice.schema.json",
        "lessonSlug": storyboard["slug"],
        "language": storyboard.get("voiceoverLanguage", "ar"),
        "provider": "unknown",
        "voiceId": "unknown",
        "scenes": [],
    }

    log(f"اللغة: {lang_key} ({preset['wpm']} كلمة/دقيقة)")

    # فهرسة المشاهد الموجودة في البيان
    by_id = {e["sceneId"]: e for e in manifest.get("scenes", [])}
    only = set(args.only.split(",")) if args.only else None

    real_audio = 0
    estimated = 0
    protected = 0
    ASR_METHODS = {"asr", "asr-aligned", "silence-aligned"}
    for s in storyboard.get("scenes", []):
        sid = s["id"]
        if only and sid not in only:
            continue
        # v2.3: نص المشهد بمفتاح لغة الدرس — لا مفتاح عربي صلب
        text = (s.get("voiceover") or {}).get(lang_key, "")
        words = tokenize(text)

        entry = by_id.get(sid)
        if entry is None:
            entry = {"sceneId": sid, "type": s.get("type", ""), "text": text,
                     "textFile": f"voice/{sid}.txt", "audioFile": None}
            manifest.setdefault("scenes", []).append(entry)
            by_id[sid] = entry

        # v2.2: احمِ مشاهد sync_asr.py من الكتابة فوقها بالتوزيع التقريبي
        if (not args.force and entry.get("syncMethod") in ASR_METHODS
                and entry.get("words")):
            protected += 1
            continue

        # 1) محاولة المدة الفعلية من ملف الصوت
        duration = None
        if not args.estimate:
            for ext in (".mp3", ".wav", ".m4a"):
                cand = os.path.join(lesson_dir, "voice", sid + ext)
                if os.path.exists(cand):
                    duration = audio_duration(cand)
                    if duration:
                        entry["audioFile"] = f"voice/{sid}{ext}"
                        break

        method = "audio"
        if duration is None:
            # 2) التقدير بالمعادلة — ومطابقته مع مدة المشهد في الستوري بورد
            duration = estimate_duration(len(words), wpm, padding)
            sb_duration = s.get("duration")
            if sb_duration:
                # الكلام يملأ المشهد ناقص التنفس الختامي
                duration = min(duration, sb_duration)
            method = "estimate"
            estimated += 1
        else:
            real_audio += 1

        entry["durationSeconds"] = round(duration, 2)
        entry["syncMethod"] = method
        entry["words"] = distribute(words, duration, padding)
        entry["wordsCount"] = len(words)

    manifest["syncSummary"] = {
        "realAudioScenes": real_audio,
        "estimatedScenes": estimated,
        "granularity": "word",
    }
    if protected:
        manifest["syncSummary"]["protectedAsrScenes"] = protected

    with open(vj_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    log(f"تم: {real_audio} مشهد بتوقيت فعلي، {estimated} بتقدير"
        + (f"، {protected} محمي ASR (من sync_asr.py)" if protected else "")
        + f" — البيان: {os.path.relpath(vj_path, ROOT)}")
    log("المستهلكون: KineticText (Remotion) + subtitles.py (Mastering)")


if __name__ == "__main__":
    main()
