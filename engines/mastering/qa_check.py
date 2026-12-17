#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2.2 — Unit 5د: فحص الجودة النهائي (Post-Master QA)
=========================================================================
بوابة الجودة قبل الرفع — يفحص النواتج الفعلية للدرس لا النوايا:

  1) الفيديو النهائي: وجوده، مدته مقابل totalDuration، pix_fmt=yuv420p،
     وسوم ألوان BT.709، وجود مسار صوتي (وبـ --frames: عدد الإطارات = المدة×معدل)
  2) الصوت المتقن: مدة audio-master.wav مقابل المدة الكلية
  3) الجهارة: قياس LUFS المدمج عبر ebur128 ومقارنته بالهدف -16 ±2
  4) الترجمة (SRT): مدة قراءة دنيا 0.35 ث، سقف 6.5 ث، لا تراكب
  5) توقيتات الكلمات (voice.json): كلمات مدسوسة <0.045 ث أو مجمدة >2.2 ث
  6) قطع الختام: آخر كلمة + 1.0 ث ≤ المدة الكلية (لا تُبتر الجملة الأخيرة)
  7) الخط الزمني: رتابة أزمنة المشاهد وعدم تجاوزها المدة الكلية
  8) لقطة ملامسة (--sheet): لوحة مصغرات 4×3 من الفيديو لمراجعة بصرية سريعة

الاستعمال من جذر المشروع:
    python engines/mastering/qa_check.py output/<slug>
    python engines/mastering/qa_check.py output/<slug> --frames      (عدّ الإطارات)
    python engines/mastering/qa_check.py output/<slug> --sheet       (لوحة مصغرات)
    python engines/mastering/qa_check.py output/<slug> --mp4 chemin  (ملف محدد)

رمز الخروج: 0 = QA PASS — 1 = QA FAIL (اعرض المشاكل بأزمنتها).

(فلسفة الفحص مستوحاة من qa_check.mjs في wezz-2d-story — مكيفة لتنقب
في ملفات EDUAI نفسها: storyboard.json / voice.json / master/ — بلا متصفح.)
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
    from ffmpeg_util import FFMPEG, FFPROBE
except ImportError:
    FFMPEG, FFPROBE = "ffmpeg", "ffprobe"
from lang_utils import resolve_lang  # v2.3: لاحقة الترجمة بلغة الدرس


def log(msg):
    print(f"qa ▸ {msg}")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def probe(path, entries, stream=None):
    """استعلام ffprobe عام — يعيد نصاً أو None."""
    cmd = [FFPROBE, "-v", "error"]
    if stream:
        cmd += ["-select_streams", stream]
    cmd += ["-show_entries", entries,
            "-of", "default=noprint_wrappers=1:nokey=1", path]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if proc.returncode == 0:
            return proc.stdout.strip() or None
    except (OSError, ValueError):
        pass
    return None


def find_best_mp4(lesson_dir, slug):
    """أفضل نسخة نهائية متاحة للفحص."""
    candidates = [
        os.path.join(lesson_dir, "master", f"{slug}_standard_youtube-1080p.mp4"),
        os.path.join(lesson_dir, "master", f"{slug}_youtube-1080p.mp4"),
    ]
    master_dir = os.path.join(lesson_dir, "master")
    if os.path.isdir(master_dir):
        for f in sorted(os.listdir(master_dir)):
            if f.endswith(".mp4") and "preview" not in f:
                candidates.append(os.path.join(master_dir, f))
    candidates.append(os.path.join(lesson_dir, "render", "merged.mp4"))
    candidates.append(os.path.join(lesson_dir, "render", f"{slug}_1080p.mp4"))
    for c in candidates:
        if os.path.exists(c) and os.path.getsize(c) > 4096:
            return c
    return None


def parse_srt(path):
    """محلل SRT مصغر → [{start, end, text}]."""
    cues, block = [], []
    with open(path, encoding="utf-8") as f:
        content = f.read()
    ts_re = re.compile(
        r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)")
    for line in content.splitlines():
        line = line.strip()
        if not line:
            if block:
                cues.append(block)
                block = []
            continue
        m = ts_re.search(line)
        if m:
            g = [int(x) for x in m.groups()]
            block = {"start": g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000,
                     "end": g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000,
                     "text": ""}
        elif block and line.isdigit() and not block["text"]:
            continue  # رقم السطر
        elif block:
            block["text"] = (block["text"] + " " + line).strip()
    if block:
        cues.append(block)
    return cues


def measure_lufs(path):
    """قياس LUFS المدمج عبر ebur128 (سريع، بلا تعديل)."""
    try:
        proc = subprocess.run(
            [FFMPEG, "-nostats", "-i", path, "-filter_complex",
             "ebur128=peak=true", "-f", "null", "-"],
            capture_output=True, text=True, timeout=300)
        m = re.findall(r"I:\s*(-?\d+\.?\d*)\s*LUFS", proc.stderr)
        return float(m[-1]) if m else None
    except (OSError, ValueError):
        return None


def make_sheet(mp4, out_jpg):
    """لوحة مصغرات 4×3 (إطار كل 4 ثوان) — نظرة بصرية سريعة للفيديو كله."""
    os.makedirs(os.path.dirname(os.path.abspath(out_jpg)), exist_ok=True)
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", mp4,
                    "-vf", "fps=1/4,scale=440:-1,"
                           "tile=4x3:padding=6:color=#0D1B2A",
                    "-frames:v", "1", out_jpg], check=False)
    return os.path.exists(out_jpg)


def main():
    ap = argparse.ArgumentParser(description="فحص الجودة النهائي EDUAI v2.2")
    ap.add_argument("lesson_dir")
    ap.add_argument("--mp4", default=None, help="ملف فيديو محدد للفحص")
    ap.add_argument("--frames", action="store_true",
                    help="عدّ إطارات الفيديو فعلياً (أدق وأبطأ)")
    ap.add_argument("--sheet", action="store_true",
                    help="ولّد master/qa_sheet.jpg لوحة مصغرات")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) \
        else os.path.join(ROOT, args.lesson_dir)
    sb_path = os.path.join(lesson_dir, "storyboard.json")
    if not os.path.exists(sb_path):
        log("خطأ: storyboard.json غير موجود")
        sys.exit(1)
    sb = load_json(sb_path)
    slug = sb["slug"]
    total = sb.get("totalDuration", 0)
    lang_key = resolve_lang(sb)  # v2.3: لغة الدرس — تحدد لاحقة ملف الترجمة

    issues = []   # (رسالة، زمن)
    warns = []

    def fail(msg, t=None):
        issues.append(f"{msg}" + (f" @ {t}s" if t is not None else ""))

    def warn(msg):
        warns.append(msg)

    # ---------------------------------------------------- 1) الفيديو النهائي
    mp4 = args.mp4 or find_best_mp4(lesson_dir, slug)
    if not mp4:
        fail("لا نسخة فيديو نهائية (master/*.mp4 أو render/merged.mp4) — "
             "شغّل /render ثم /master")
    else:
        log(f"الفحص على: {os.path.relpath(mp4, lesson_dir)}")
        dur_s = probe(mp4, "format=duration")
        mp4_dur = float(dur_s) if dur_s else None
        if mp4_dur is None:
            fail("تعذر قراءة مدة الفيديو")
        else:
            if abs(mp4_dur - total) > 0.25:
                fail(f"مدة الفيديو {mp4_dur:.2f}s ≠ المدة الكلية {total}s "
                     f"(فرق {mp4_dur - total:+.2f}s)")
            else:
                log(f"  المدة: {mp4_dur:.2f}s ✓ (المتوقع {total}s)")
        pix = probe(mp4, "stream=pix_fmt", stream="v:0")
        if pix != "yuv420p":
            fail(f"pix_fmt = {pix} (المطلوب yuv420p لتوافق المنصات)")
        else:
            log("  pix_fmt: yuv420p ✓")
        color = probe(mp4, "stream=color_space", stream="v:0")
        if color and color.lower() not in ("bt709", "smpte170m"):
            warn(f"colorspace = {color} — المنصات تتوقع bt709 "
                 "(صدر عبر master.py v2.2 أو أحدث)")
        elif color:
            log(f"  colorspace: {color} ✓")
        has_audio = probe(mp4, "stream=codec_type", stream="a:0")
        if not has_audio:
            fail("لا مسار صوتي في الفيديو النهائي")
        else:
            log("  مسار صوتي: موجود ✓")
        if args.frames and mp4_dur:
            fr_s = probe(mp4, "stream=r_frame_rate", stream="v:0")
            if fr_s and "/" in fr_s:
                num, den = fr_s.split("/")
                fps = float(num) / float(den) if float(den) else 30.0
                cnt_s = subprocess.run(
                    [FFPROBE, "-v", "error", "-count_frames",
                     "-select_streams", "v:0", "-show_entries",
                     "stream=nb_read_frames", "-of",
                     "csv=p=0", mp4], capture_output=True, text=True)
                try:
                    frames = int(cnt_s.stdout.strip())
                    expected = round(total * fps)
                    if frames != expected:
                        fail(f"عدد الإطارات {frames} ≠ المتوقع {expected} "
                             f"({total}s × {fps:.2f}fps)")
                    else:
                        log(f"  الإطارات: {frames} ✓ ({fps:.2f}fps)")
                except ValueError:
                    warn("تعذر عدّ الإطارات")

    # ------------------------------------------------------ 2) الصوت المتقن
    audio_master = os.path.join(lesson_dir, "master", "audio-master.wav")
    if os.path.exists(audio_master):
        a_s = probe(audio_master, "format=duration")
        if a_s:
            a_dur = float(a_s)
            if abs(a_dur - total) > 0.2:
                fail(f"مدة audio-master.wav {a_dur:.2f}s ≠ {total}s")
            else:
                log(f"  audio-master: {a_dur:.2f}s ✓")
        lufs = measure_lufs(audio_master)
        if lufs is not None:
            if lufs < -18.5 or lufs > -13.5:
                warn(f"الجهارة {lufs:.1f} LUFS خارج النطاق المريح "
                     f"[-18.5, -13.5] (الهدف -16)")
            else:
                log(f"  الجهارة: {lufs:.1f} LUFS ✓ (الهدف -16)")
    else:
        warn("لا يوجد master/audio-master.wav — شغّل /master للفحص الصوتي")

    # ----------------------------------------------------------- 3) الترجمة
    srt_path = os.path.join(lesson_dir, "master", f"{slug}_{lang_key}.srt")
    if os.path.exists(srt_path):
        cues = parse_srt(srt_path)
        if not cues:
            fail("ملف SRT موجود لكن بلا أسطر صالحة")
        for i, c in enumerate(cues, 1):
            d = c["end"] - c["start"]
            if d < 0.35:
                fail(f"سطر ترجمة #{i} قصير جداً ({d:.2f}s < 0.35s): "
                     f"«{c['text'][:30]}»", round(c["start"], 1))
            if d > 6.5:
                fail(f"سطر ترجمة #{i} متجمد طويلاً ({d:.2f}s > 6.5s): "
                     f"«{c['text'][:30]}»", round(c["start"], 1))
            if i > 1 and c["start"] < cues[i - 2]["end"] - 0.02:
                fail(f"سطر ترجمة #{i} يتراكب مع السابق", round(c["start"], 1))
        log(f"  الترجمة: {len(cues)} سطراً"
            + (" ✓" if not issues else ""))
    else:
        warn(f"لا يوجد master/{slug}_{lang_key}.srt — شغّل subtitles.py")

    # --------------------------------------- 4) توقيتات الكلمات وقطع الختام
    vj_path = os.path.join(lesson_dir, "voice", "voice.json")
    last_word_end = 0.0
    if os.path.exists(vj_path):
        vj = load_json(vj_path)
        scene_starts = {s["id"]: s.get("start", 0.0) for s in sb.get("scenes", [])}
        n_bad_words = 0
        for entry in vj.get("scenes", []):
            offset = entry.get("sceneStart", scene_starts.get(entry.get("sceneId"), 0.0))
            for w in entry.get("words", []):
                wd = w.get("end", 0) - w.get("start", 0)
                if wd < 0.045:
                    n_bad_words += 1
                elif wd > 2.2:
                    n_bad_words += 1
                last_word_end = max(last_word_end, offset + w.get("end", 0))
        if n_bad_words:
            fail(f"{n_bad_words} كلمة بتوقيت مدسوس/مجمد — أعد المزامنة "
                 "(sync_asr.py يصلح ذلك تلقائياً)")
        else:
            words_total = sum(len(e.get("words", []))
                              for e in vj.get("scenes", []))
            if words_total:
                log(f"  توقيتات الكلمات: {words_total} كلمة سليمة ✓")
        if last_word_end and total:
            if last_word_end + 1.0 > total:
                fail(f"الكلام ينتهي عند {last_word_end:.1f}s والمدة {total}s — "
                     f"الجملة الأخيرة مهددة بالقطع (الموصى ≥ "
                     f"{last_word_end + 1.0:.1f}s)")
            else:
                log(f"  الختام: آخر كلمة {last_word_end:.1f}s ≤ "
                    f"{total - 1.0:.1f}s ✓")

    # ------------------------------------------------------ 5) الخط الزمني
    prev_end = 0.0
    for s in sb.get("scenes", []):
        st, du = s.get("start", 0.0), s.get("duration", 0)
        if st + 1e-6 < prev_end - 0.05:
            fail(f"المشهد {s['id']} يبدأ ({st}s) قبل نهاية سابقه ({prev_end}s)")
        if st + du > total + 0.05:
            fail(f"المشهد {s['id']} يتجاوز المدة الكلية "
                 f"({st + du}s > {total}s)")
        prev_end = max(prev_end, st + du)
    log(f"  الخط الزمني: {len(sb.get('scenes', []))} مشهداً"
        + (" ✓" if not issues else ""))

    # -------------------------------------------------------- 6) لوحة مصغرات
    if args.sheet and mp4:
        sheet_path = os.path.join(lesson_dir, "master", "qa_sheet.jpg")
        if make_sheet(mp4, sheet_path):
            log(f"لوحة المصغرات: {os.path.relpath(sheet_path, lesson_dir)}")

    # -------------------------------------------------------------- الحكم
    print()
    for w in warns:
        log(f"تنبيه: {w}")
    if issues:
        print(f"QA FAIL — {len(issues)} مشكلة:")
        for i in issues[:20]:
            print(f"  - {i}")
        if len(issues) > 20:
            print(f"  ... و{len(issues) - 20} أخرى")
        sys.exit(1)
    print(f"QA PASS — {slug}: الفيديو والصوت والترجمة والتوقيتات سليمة")
    sys.exit(0)


if __name__ == "__main__":
    main()
