#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2 — Unit 3: مولد التعليق الصوتي (AI Voice Engine)
=======================================================================
يقرأ voiceover كل مشهد من storyboard.json ويولد ملفاً صوتياً لكل مشهد
عبر المزود المختار (edge-tts افتراضياً — مجاني بلا مفتاح)، ثم يستدعي
sync.py لبناء توقيتات الكلمات.

الاستعمال من جذر المشروع:
    python engines/voice/tts_generate.py output/<slug>            # لغة الدرس تلقائياً (v2.3)
    python engines/voice/tts_generate.py output/<slug> --lang fr-FR   # تجاوز صريح
    python engines/voice/tts_generate.py output/<slug> --lang ar-TN --only S01,S02
    python engines/voice/tts_generate.py output/<slug> --provider human   # إعداد تسجيل بشري
    python engines/voice/tts_generate.py output/<slug> --dry-run          # نصوص فقط بلا توليد

اللغة (v2.3): تُقرأ من storyboard.voiceoverLanguage (ar/fr/en) — الافتراضي عربي.
نص كل مشهد يُقرأ من voiceover.<lang> لا من voiceover.ar حصراً.

الأداء (v3.4): الصوت العربي الافتراضي تونسي (ar-TN-Reem) — فصحى بنطق
وأداء تونسيين. نبرة أخرى فقط بطلب صريح: --lang ar-MSA (مشرقية/خليجية)
أو --voice ar-EG-…؛ والدارجة الخالصة عبر تسجيل بشري أو ElevenLabs.

النواتج في output/<slug>/voice/:
    S01.txt … Sxx.txt   نص كل مشهد (مرجع التسجيل البشري أيضاً)
    S01.mp3 … Sxx.mp3   الصوت المولد (عند provider=edge-tts)
    voice.json          البيان الموحد + التوقيتات (يتممه sync.py)

v3.6 — كاش المشاهد: كل مشهد يحمل textHash (النص + الصوت + السرعة + النبرة).
المشهد الذي بدايتُه ونصه بلا تغيير لا يُعاد توليده (توفير زمن واستدعاءات شبكة)
وفيه توقيتات sync محفوظة — --force يعيد توليد الكل.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VOICES_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voices.json")
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
from lang_utils import resolve_lang, lang_preset  # noqa: E402


def log(msg):
    print(f"voice ▸ {msg}")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def scene_texts(storyboard, lang_key):
    """يستخرج نص التعليق لكل مشهد بترتيبه الزمني — بمفتاح لغة الدرس (v2.3)."""
    out = []
    for s in storyboard.get("scenes", []):
        text = (s.get("voiceover") or {}).get(lang_key) or ""
        out.append({"id": s["id"], "type": s.get("type", ""), "text": text.strip()})
    return out


def generate_edge(scene_id, text, out_path, voice_id, rate, pitch, dry):
    """توليد مقطع صوتي واحد عبر edge-tts (python API أو CLI)."""
    if dry:
        return True, "dry-run"
    try:
        import edge_tts  # noqa: F401 — إن توفرت نستعمل API مباشرة
        import asyncio

        async def _run():
            communicate = edge_tts.Communicate(text, voice_id, rate=rate, pitch=pitch)
            await communicate.save(out_path)

        asyncio.run(_run())
        return True, "api"
    except ImportError:
        pass
    # بديل CLI
    if shutil.which("edge-tts"):
        cmd = ["edge-tts", "--voice", voice_id, "--rate", rate, "--pitch", pitch,
               "--text", text, "--write-media", out_path]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        return proc.returncode == 0, proc.stderr.strip()[:200] or "cli"
    return False, "edge-tts غير مثبت: pip install edge-tts"


def main():
    ap = argparse.ArgumentParser(description="مولد التعليق الصوتي EDUAI v2")
    ap.add_argument("lesson_dir", help="مجلد الدرس مثل output/fonction-reproductrice-homme")
    ap.add_argument("--lang", default=None,
                    choices=["ar-MSA", "ar-TN", "fr-FR", "en-GB"],
                    help="وسم صوت صريح يعوّض لغة الدرس (الافتراضي للعربية: "
                         "أداء تونسي ar-TN — وهذا الخيار لتجازوه بنبرة أخرى)")
    ap.add_argument("--voice", default=None, help="معرف صوت يعوّض الافتراضي للغة")
    ap.add_argument("--provider", default="edge-tts", choices=["edge-tts", "human"],
                    help="edge-tts توليد آلي، human إعداد تسجيل بشري")
    ap.add_argument("--only", default=None, help="قائمة مشاهد مثل S01,S03")
    ap.add_argument("--force", action="store_true",
                    help="أعد توليد كل المشاهد حتى غير المتغيرة (يتجاوز كاش v3.6)")
    ap.add_argument("--dry-run", action="store_true", help="اكتب النصوص فقط دون توليد صوت")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) else os.path.join(ROOT, args.lesson_dir)
    sb_path = os.path.join(lesson_dir, "storyboard.json")
    if not os.path.exists(sb_path):
        log(f"خطأ: لا يوجد storyboard.json في {lesson_dir} — شغّل /storyboard أولاً")
        sys.exit(1)

    storyboard = load_json(sb_path)
    voices = load_json(VOICES_PATH)

    # v2.3: لغة الدرس من الستوري بورد — ووسم الصوت الصريح يعوّضها عند الطلب
    lang_key = resolve_lang(storyboard)
    preset = lang_preset(lang_key)
    voice_tag = args.lang or preset["voiceTag"]
    if voice_tag not in voices["languages"]:
        log(f"خطأ: وسم اللغة {voice_tag} غير معرف في voices.json")
        sys.exit(1)
    lang_cfg = voices["languages"][voice_tag]
    voice_dir = os.path.join(lesson_dir, "voice")
    os.makedirs(voice_dir, exist_ok=True)

    # v3.6: إدخالات البيان السابق — أساس كاش "نفس النص ⇒ تخطٍ"
    prev_entries = {}
    prev_manifest = os.path.join(voice_dir, "voice.json")
    if os.path.exists(prev_manifest):
        try:
            for e in load_json(prev_manifest).get("scenes", []):
                prev_entries[e.get("sceneId")] = e
        except Exception:
            prev_entries = {}

    if args.voice:
        voice_id = args.voice
    else:
        voice_id = lang_cfg["voices"]["edge-tts"][0]["id"]
    rate = lang_cfg.get("rate", "-4%")
    pitch = lang_cfg.get("pitch", "+0Hz")

    only = set(args.only.split(",")) if args.only else None
    scenes = scene_texts(storyboard, lang_key)
    if only:
        scenes = [s for s in scenes if s["id"] in only]

    log(f"الدرس: {storyboard.get('slug')} | اللغة: {voice_tag} | المزود: {args.provider}"
        + (f" | مشاهد: {sorted(only)}" if only else ""))

    manifest = {
        "$schema": "schemas/voice.schema.json",
        "lessonSlug": storyboard["slug"],
        "language": voice_tag,
        "languageKey": lang_key,
        "provider": args.provider,
        "voiceId": voice_id if args.provider == "edge-tts" else "human-recording",
        "wpm": lang_cfg.get("wpm", preset["wpm"]),
        "scenes": [],
    }

    empty = [s["id"] for s in scenes if not s["text"]]
    if empty and args.provider == "edge-tts" and not args.dry_run:
        log(f"تحذير: مشاهد بلا نص {lang_key}: {', '.join(empty)} — "
            f"تأكد أن voiceover.{lang_key} معبأ في storyboard.json (بوابة validate.py)")

    failures = []
    skipped = 0
    for s in scenes:
        txt_path = os.path.join(voice_dir, f"{s['id']}.txt")
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(s["text"] + "\n")
        entry = {"sceneId": s["id"], "type": s["type"], "text": s["text"],
                 "textFile": f"voice/{s['id']}.txt", "audioFile": None}

        if args.provider == "edge-tts" and s["text"]:
            # v3.6: بصمة النص + الصوت + السرعة + النبرة — التغيير في أي منها يعيد التوليد
            text_hash = hashlib.sha256(
                "\x1f".join([voice_id, rate, pitch, s["text"]]).encode("utf-8")
            ).hexdigest()[:12]
            entry["textHash"] = text_hash
            prior = prev_entries.get(s["id"])
            audio_rel = (prior or {}).get("audioFile") or ""
            audio_abs = os.path.join(lesson_dir, audio_rel) if audio_rel else ""
            if (not args.force and not args.dry_run
                    and prior and prior.get("textHash") == text_hash
                    and audio_rel.endswith(".mp3") and os.path.exists(audio_abs)):
                manifest["scenes"].append(dict(prior, text=s["text"], textHash=text_hash))
                skipped += 1
                log(f"  {s['id']}: النص والصوت بلا تغيير — تخطٍ (--force لإعادة التوليد)")
                continue
            audio_path = os.path.join(voice_dir, f"{s['id']}.mp3")
            ok, detail = generate_edge(s["id"], s["text"], audio_path, voice_id,
                                       rate, pitch, args.dry_run)
            if ok:
                entry["audioFile"] = f"voice/{s['id']}.mp3"
                log(f"  {s['id']}: {'نص' if args.dry_run else 'صوت'} جاهز ({detail})")
            else:
                failures.append((s["id"], detail))
                log(f"  {s['id']}: فشل التوليد — {detail}")
        elif args.provider == "human":
            log(f"  {s['id']}: نص التسجيل جاهز — سجّله وضعه بصيغة voice/{s['id']}.wav")
            entry["audioFile"] = f"voice/{s['id']}.wav (متوقع)"

        manifest["scenes"].append(entry)

    # الدمج البشري الكامل: ملف واحد voiceover.wav لكل الدرس
    if args.provider == "human":
        manifest["singleFileFallback"] = "voiceover.wav"

    out_path = os.path.join(voice_dir, "voice.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    log(f"البيان: {out_path}" + (f" — {skipped} مشهداً من الكاش" if skipped else ""))

    if args.provider == "edge-tts" and not args.dry_run and not failures:
        log("الخطوة التالية: python engines/voice/sync.py "
            f"{os.path.relpath(lesson_dir, ROOT)}")
    elif args.provider == "human":
        log("بعد التسجيل: python engines/voice/sync.py "
            f"{os.path.relpath(lesson_dir, ROOT)} --estimate")

    if failures:
        log(f"فشل {len(failures)} مشهداً: " + ", ".join(i for i, _ in failures))
        sys.exit(1)


if __name__ == "__main__":
    main()
