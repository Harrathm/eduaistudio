#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2.2 — Unit 3ب: مزامنة ASR حقيقية (True Word Sync)
=========================================================================
ترقية لمزامنة sync.py: بدل التوزيع التناسبي الافتراضي (±0.2 ث ويتأخر مع
وقفات edge-tts والتسجيل البشري)، يستمع للصوت فعلياً ويستخرج توقيتات
الكلمة-بالكلمة ثم «يحاذيها» بالنص المكتوب في الستوري بورد — فيبقى النص
المطابق للتوقيت هو نصك أنت لا نص Whisper (المعرّض للخطأ في العربية).

سلسلة المحاولات (أفضل متاح أولاً):
  1) faster-whisper  (VAD + word_timestamps + هبوط تلقائي GPU→CPU)
  2) openai-whisper  (إن ثُبّتت بدلاً منها)
  3) ffmpeg silencedetect  (بلا أي نموذج: يوزع كلمات النص على فترات الكلام
     الفعلية فيتوقف التعليق عند وقفات الملف الحقيقية)
  4) التوزيع التناسبي القديم  (يعاد استخدام دوال sync.py كملجأ أخير)

مستوحى من تقنية wezz-2d-story (sync_whisper.py) ومكيف لبنية EDUAI:
لكل مشهد ملف صوت مستقل، والتوقيتات داخل المشهد (نفس صيغة voice.json).

الاستعمال من جذر المشروع:
    python engines/voice/sync_asr.py output/<slug>
    python engines/voice/sync_asr.py output/<slug> --model small --lang ar
    python engines/voice/sync_asr.py output/<slug> --only S06,S07
    python engines/voice/sync_asr.py output/<slug> --update-storyboard
        (مع تسجيل بشري كامل voiceover.wav: يحدّث أزمنة المشاهد في
         storyboard.json لتطابق التسجيل الفعلي)

التثبيت الاختياري للجودة القصوى:
    python -m pip install faster-whisper
    (الأولى فقط تُحمّل النموذج ~460MB لـ small — ثم يعمل كله أوفلاين)

الناتج: يحدّث voice/voice.json:
    durationSeconds = المدة الفعلية للملف (ffprobe)
    syncMethod = asr | asr-aligned | silence-aligned | estimate
    words[] = [{w, start, end}] داخل المشهد — جاهزة للكاريوكي والترجمة
"""
import argparse
import difflib
import json
import os
import re
import subprocess
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (SCRIPTS_DIR, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)

try:
    from ffmpeg_util import FFMPEG, FFPROBE  # v2.2: اكتشاف ذكي
except ImportError:
    FFMPEG, FFPROBE = "ffmpeg", "ffprobe"

# إعادة استخدام منطق sync.py القديم (التوزيع التقديري + المعادلة الرسمية)
from sync import tokenize, distribute, estimate_duration, load_json  # noqa: E402
from lang_utils import resolve_lang  # v2.3: لغة الدرس من الستوري بورد

CONFIG_PATH = os.path.join(ROOT, "config", "video.properties.json")

AR_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")
AR_DIAC = re.compile(r"[\u064B-\u065F\u0670\u0640]")
AR_PUNCT = re.compile(r"[^\u0600-\u06FF0-9a-z]+")
LATIN_PUNCT = re.compile(r"[^0-9a-zà-ÿ\u0600-\u06FF]+")


def log(msg):
    print(f"asr ▸ {msg}")


def norm_word(w, lang="ar"):
    """توحيد الكلمة للمقارنة: يوازن همزات/تاء مربوطة/أرقام هندية أو لهجات لاتينية."""
    w = w.translate(AR_DIGITS)
    if lang == "ar":
        w = AR_DIAC.sub("", w)
        w = re.sub(r"[أإآٱ]", "ا", w).replace("ة", "ه").replace("ى", "ي")
        return AR_PUNCT.sub("", w.lower()).strip()
    w = unicodedata.normalize("NFD", w)
    w = "".join(c for c in w if not unicodedata.combining(c))
    return LATIN_PUNCT.sub("", w.lower()).strip()


def word_weight(w, lang):
    """وزن الكلمة لتوزيع المدد: أطول حرفياً = مدة أطول."""
    return max(2, len(norm_word(w, lang))) + 1.5


def probe_duration(path):
    try:
        proc = subprocess.run(
            [FFPROBE, "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path],
            capture_output=True, text=True, timeout=60)
        if proc.returncode == 0:
            return float(proc.stdout.strip())
    except (OSError, ValueError):
        pass
    return None


# ---------------------------------------------------------- إصلاح التوقيتات

def repair_word_timings(words, dur, lang="ar"):
    """يصلح أمراض Whisper الشائعة: كلمات صفرية/مدسوسة، كلمات ممدودة سرقت
    مدد جيرانها، وتداخل الأزمنة — مع الحفاظ على الرتابة والحد الأدنى.

    (مستوحى من repair_word_timings في wezz-2d-story — المكيف هنا يعمل على
    قائمة مسطحة [{w, start, end}] داخل مشهد واحد.)
    """
    if not words:
        return words
    ws = [dict(w) for w in words]
    n = len(ws)
    for i, w in enumerate(ws):
        s = max(0.0, min(dur, float(w.get("start", 0.0))))
        e = max(s, min(dur, float(w.get("end", s))))
        if i > 0 and s < ws[i - 1]["start"]:
            s = ws[i - 1]["start"]
            e = max(s, e)
        w["start"], w["end"] = s, e

    def is_squashed(w):
        return (w["end"] - w["start"]) < 0.075

    def is_stretched(w):
        c = max(2, len(str(w.get("w", ""))))
        return (w["end"] - w["start"]) > max(1.45, 0.16 * c + 0.55)

    bad = [is_squashed(w) for w in ws]
    # عناقيد كثيفة: 3+ كلمات كل واحدة أقل من 0.14 ث
    i = 0
    while i < n:
        j = i
        while j < n and (ws[j]["end"] - ws[j]["start"]) < 0.14:
            j += 1
        if j - i >= 3:
            for k in range(i, j):
                bad[k] = True
        i = max(i + 1, j)

    # الكلمات الممدودة المجاورة لسيئة سرقت مددها → توزَّع هي أيضاً
    changed = True
    while changed:
        changed = False
        for k in range(n):
            if not bad[k] and is_stretched(ws[k]):
                if (k > 0 and bad[k - 1]) or (k + 1 < n and bad[k + 1]):
                    bad[k] = True
                    changed = True
            elif not bad[k] and 0 < k < n - 1 and bad[k - 1] and bad[k + 1]:
                if (ws[k]["end"] - ws[k]["start"]) < 0.25:
                    bad[k] = True
                    changed = True

    # إعادة توزيع كل شريحة سيئة متصلة على نافذتها تناسبياً مع أطوال الكلمات
    i = 0
    while i < n:
        if not bad[i]:
            i += 1
            continue
        j = i
        while j < n and bad[j]:
            j += 1
        t0 = ws[i - 1]["end"] if i > 0 else ws[i]["start"]
        t1 = ws[j]["start"] if j < n else max(ws[j - 1]["end"],
                                              min(dur, t0 + 0.32 * (j - i)))
        t1 = max(t1, ws[j - 1]["end"])
        min_span = 0.14 * (j - i)
        if t1 - t0 < min_span:
            t1 = min(dur, t0 + min_span)
            if t1 - t0 < min_span and i > 0:
                t0 = max(0.0, t1 - min_span)
        weights = [word_weight(ws[k].get("w", ""), lang) for k in range(i, j)]
        tot_w = sum(weights) or 1.0
        cur = t0
        for idx_k, k in enumerate(range(i, j)):
            d = (t1 - t0) * weights[idx_k] / tot_w
            ws[k]["start"], ws[k]["end"] = cur, cur + d
            cur += d
        i = j

    # سقف للكلمة المفردة الممدودة بسبب صمت ملتصق (>1.8 ث)
    for k, w in enumerate(ws):
        d = w["end"] - w["start"]
        if d > 1.8:
            c = max(2, len(str(w.get("w", ""))))
            cap = min(1.35, max(0.50, 0.13 * c + 0.45))
            prev_gap = (w["start"] - ws[k - 1]["end"]) if k > 0 else 9.9
            has_punct = bool(re.search(r"[.!?؟؛،,:]$", str(w.get("w", ""))))
            if has_punct or prev_gap < 0.25:
                w["end"] = w["start"] + cap
            else:
                w["start"] = w["end"] - cap

    # تمريرة أخيرة: رتابة + حد أدنى
    for k, w in enumerate(ws):
        if k > 0 and w["start"] < ws[k - 1]["end"]:
            w["start"] = ws[k - 1]["end"]
        w["start"] = min(w["start"], max(0.0, dur - 0.08))
        if w["end"] < w["start"] + 0.08:
            nxt_s = ws[k + 1]["start"] if k + 1 < n else dur
            w["end"] = min(dur, max(w["start"] + 0.08,
                                    min(nxt_s, w["start"] + 0.12)))
        w["start"] = round(w["start"], 3)
        w["end"] = round(max(w["end"], w["start"] + 0.05), 3)
    return ws


# ------------------------------------------------------------ محركات الاستماع

def run_whisper(path, lang, model_name):
    """faster-whisper ثم openai-whisper — يعيد (اسم المحرك, قائمة مقاطع)."""
    try:
        from faster_whisper import WhisperModel
        # vad_filter يقطع الصمت، وcondition_on_previous_text=False يمنع انهيار
        # توقيتات الكلمات الأولى (درس wezz) — ولا نضع النص في initial_prompt أبداً.
        for dev, use_vad in (("auto", True), ("cpu", True), ("cpu", False)):
            try:
                model = WhisperModel(model_name, device=dev, compute_type="int8")
                kw = {"language": lang, "word_timestamps": True,
                      "condition_on_previous_text": False}
                if use_vad:
                    kw["vad_filter"] = True
                    kw["vad_parameters"] = {"min_silence_duration_ms": 400,
                                            "speech_pad_ms": 250}
                segs_gen, _ = model.transcribe(path, **kw)
                segs = [{
                    "start": round(s.start, 3), "end": round(s.end, 3),
                    "words": [{"w": (wd.word or "").strip(),
                               "start": round(wd.start, 3),
                               "end": round(wd.end, 3)}
                              for wd in (s.words or []) if (wd.word or "").strip()],
                } for s in segs_gen]
                if segs:
                    return f"faster-whisper({dev})", segs
            except Exception as e:  # هبوط GPU→CPU ثم بلا VAD
                print(f"    (تجربة {dev}, vad={int(use_vad)} فشلت: {e})",
                      file=sys.stderr)
    except ImportError:
        pass
    try:
        import whisper
        res = whisper.load_model(model_name).transcribe(
            path, language=lang, word_timestamps=True,
            condition_on_previous_text=False)
        segs = [{
            "start": round(s["start"], 3), "end": round(s["end"], 3),
            "words": [{"w": (wd.get("word") or "").strip(),
                       "start": round(wd["start"], 3),
                       "end": round(wd["end"], 3)}
                      for wd in s.get("words", []) if wd.get("word")],
        } for s in res.get("segments", [])]
        return "openai-whisper", segs
    except ImportError:
        return None, None
    except Exception as e:
        print(f"    (openai-whisper فشل: {e})", file=sys.stderr)
        return None, None


def detect_speech(path, dur):
    """احتياط بلا نموذج: ffmpeg silencedetect → فترات الكلام الفعلية."""
    try:
        proc = subprocess.run(
            [FFMPEG, "-i", path, "-af", "silencedetect=n=-35dB:d=0.25",
             "-f", "null", "-"],
            capture_output=True, text=True, timeout=180)
        st = [float(x) for x in
              re.findall(r"silence_start:\s*([0-9.]+)", proc.stderr)]
        en = [float(x) for x in
              re.findall(r"silence_end:\s*([0-9.]+)", proc.stderr)]
        segs, cur = [], 0.0
        for a, b in zip(st, en):
            if a - cur > 0.25:
                segs.append((round(cur, 3), round(a, 3)))
            cur = b
        if dur - cur > 0.25:
            segs.append((round(cur, 3), round(dur, 3)))
        return segs
    except (OSError, ValueError):
        return []


# ------------------------------------------------------- التوزيع والمحاذاة

def spread_over_speech(script_words, segments, dur, lang="ar"):
    """يوزع كلمات النص على فترات الكلام الفعلية: الكلام يسكن فترات الصوت،
    والوقفات الصامتة تبقى فجوات طبيعية بين الكلمات (مسار silencedetect)."""
    if not script_words or not segments:
        return []
    speech_total = sum(b - a for a, b in segments)
    if speech_total <= 0.05:
        return []
    weights = [word_weight(w, lang) for w in script_words]
    tot_w = sum(weights)
    out, seg_i, seg_cur = [], 0, segments[0][0]
    for w, wt in zip(script_words, weights):
        d = speech_total * wt / tot_w
        a, b = segments[seg_i]
        # تخطَّ ما تبقى من فترة الصمت الحالية
        while seg_cur + d > b + 1e-4 and seg_i + 1 < len(segments):
            spill = seg_cur + d - b
            seg_i += 1
            a, b = segments[seg_i]
            seg_cur = a
            d = spill
        start = max(seg_cur, a)
        end = min(start + d, b)
        if end <= start:
            end = start + min(d, max(0.05, b - start))
        out.append({"w": w, "start": round(start, 3), "end": round(end, 3)})
        seg_cur = end
    # آخر كلمة تنتهي عند نهاية آخر فترة كلام فعلاً
    if out:
        out[-1]["end"] = round(max(out[-1]["end"], segments[-1][1]), 3)
    # ضمانات الحد الأدنى والرتابة (نفس تمريرة إصلاح Whisper)
    return repair_word_timings(out, dur, lang)


def align_to_script(asr_words, script_words, dur, lang="ar"):
    """محاذاة توقيتات ASR مع نص الستوري بورد (difflib): النص المعروض نصك،
    والتوقيت من الاستماع. مقاطع replace/تُوزَّع بالوزن، والفجوات تُسدد."""
    if not script_words or not asr_words:
        return []
    sn = [norm_word(w, lang) for w in script_words]
    wn = [norm_word(w["w"], lang) for w in asr_words]
    sm = difflib.SequenceMatcher(None, sn, wn, autojunk=False)
    aligned = [None] * len(script_words)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                aligned[i1 + k] = (asr_words[j1 + k]["start"],
                                   asr_words[j1 + k]["end"])
        elif tag == "replace" and j2 > j1:
            t0, t1 = asr_words[j1]["start"], asr_words[j2 - 1]["end"]
            ws_slice = [word_weight(script_words[i1 + k], lang)
                        for k in range(i2 - i1)]
            tot = sum(ws_slice) or 1.0
            cur = t0
            for k in range(i2 - i1):
                d = (t1 - t0) * ws_slice[k] / tot
                aligned[i1 + k] = (cur, cur + d)
                cur += d
    # سد الفجوات (كلمات delete عند Whisper) بالاستعارة من الجيران
    idx = 0
    while idx < len(aligned):
        if aligned[idx] is not None:
            idx += 1
            continue
        j = idx
        while j < len(aligned) and aligned[j] is None:
            j += 1
        t0 = aligned[idx - 1][1] if idx > 0 else asr_words[0]["start"]
        t1 = aligned[j][0] if j < len(aligned) else min(dur, asr_words[-1]["end"])
        cnt = j - idx
        if t1 - t0 < 0.18 * cnt:
            need = 0.18 * cnt - (t1 - t0)
            if idx > 0:
                ps, pe = aligned[idx - 1]
                if pe - ps > 0.30:
                    borrow = min(need, (pe - ps - 0.20) * 0.5)
                    aligned[idx - 1] = (ps, pe - borrow)
                    t0 -= borrow
                    need -= borrow
            if need > 0 and j < len(aligned):
                ns, ne = aligned[j]
                if ne - ns > 0.30:
                    borrow = min(need, (ne - ns - 0.20) * 0.5)
                    aligned[j] = (ns + borrow, ne)
                    t1 += borrow
        if t1 <= t0:
            t1 = min(dur, t0 + 0.25 * cnt)
        ws_slice = [word_weight(script_words[idx + k], lang) for k in range(cnt)]
        tot = sum(ws_slice) or 1.0
        cur = t0
        for k in range(cnt):
            d = (t1 - t0) * ws_slice[k] / tot
            aligned[idx + k] = (cur, cur + d)
            cur += d
        idx = j
    out_words = repair_word_timings(
        [{"w": script_words[i], "start": aligned[i][0], "end": aligned[i][1]}
         for i in range(len(script_words))], dur)
    return out_words


def find_scene_audio(voice_dir, sid):
    for ext in (".mp3", ".wav", ".m4a", ".ogg"):
        cand = os.path.join(voice_dir, sid + ext)
        if os.path.exists(cand) and os.path.getsize(cand) > 512:
            return cand, f"voice/{sid}{ext}"
    return None, None


# --------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description="مزامنة ASR كلمة-بكلمة EDUAI v2.2")
    ap.add_argument("lesson_dir")
    ap.add_argument("--model", default="small",
                    help="حجم نموذج Whisper: tiny/base/small/medium (الافتراضي small)")
    ap.add_argument("--lang", default=None,
                    help="لغة الكلام (ar/fr/en) — الافتراضي لغة الدرس من الستوري بورد (v2.3)")
    ap.add_argument("--only", default=None, help="مشاهد محددة S01,S06")
    ap.add_argument("--update-storyboard", action="store_true",
                    help="مع voiceover.wav الكامل: حدّث أزمنة المشاهد في storyboard.json")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) \
        else os.path.join(ROOT, args.lesson_dir)
    sb_path = os.path.join(lesson_dir, "storyboard.json")
    vj_path = os.path.join(lesson_dir, "voice", "voice.json")
    if not os.path.exists(sb_path):
        log("خطأ: storyboard.json غير موجود — شغّل /storyboard أولاً")
        sys.exit(1)

    config = load_json(CONFIG_PATH)
    storyboard = load_json(sb_path)
    # v2.3: لغة الدرس من الستوري بورد — والوسم الصريح يعوّضها
    lang_key = args.lang or resolve_lang(storyboard, config)
    if lang_key not in ("ar", "fr", "en"):
        lang_key = "ar"
    wpm = config["audio"]["voiceover"]["wpm"]
    padding = config["audio"]["voiceover"]["silencePadding"]

    manifest = load_json(vj_path) if os.path.exists(vj_path) else {
        "$schema": "schemas/voice.schema.json",
        "lessonSlug": storyboard["slug"],
        "language": storyboard.get("voiceoverLanguage", "ar"),
        "provider": "unknown",
        "voiceId": "unknown",
        "scenes": [],
    }
    by_id = {e["sceneId"]: e for e in manifest.get("scenes", [])}
    only = set(args.only.split(",")) if args.only else None
    voice_dir = os.path.join(lesson_dir, "voice")

    full_rec = os.path.join(lesson_dir, "voiceover.wav")
    have_full = os.path.exists(full_rec)

    stats = {"asr": 0, "silence": 0, "estimate": 0, "skipped": 0}
    engine_used = None

    # ---------------- مسار التسجيل الكامل voiceover.wav ----------------
    if have_full and not any(find_scene_audio(voice_dir, s["id"])[0]
                             for s in storyboard.get("scenes", [])
                             if not only or s["id"] in only):
        log(f"تسجيل كامل voiceover.wav — استماع واحد ثم تقسيم على المشاهد")
        dur = probe_duration(full_rec) or 0.0
        scene_list = [s for s in storyboard.get("scenes", [])
                      if not only or s["id"] in only]
        all_words_text = []
        scene_word_counts = []
        for s in scene_list:
            text = (s.get("voiceover") or {}).get(lang_key, "")
            ws = tokenize(text)
            scene_word_counts.append(len(ws))
            all_words_text.extend(ws)
        engine_used, segs = run_whisper(full_rec, lang_key, args.model)
        raw = [w for sg in (segs or []) for w in sg.get("words", [])]
        if engine_used and raw:
            all_timed = align_to_script(raw, all_words_text, dur, lang_key)
            method = "asr-aligned"
        elif engine_used:
            all_timed = repair_word_timings(raw, dur, lang_key)
            method = "asr"
        else:
            speech = detect_speech(full_rec, dur)
            all_timed = spread_over_speech(all_words_text, speech, dur, lang_key) \
                if speech else []
            method = "silence-aligned" if all_timed else ""
        if not all_timed:
            log("لم يتوفر أي مسار توقيت للملف الكامل — استعمل المشاهد المنفصلة")
            sys.exit(1)
        stats[{'asr-aligned': 'asr', 'asr': 'asr',
               'silence-aligned': 'silence'}.get(method, 'asr')] = len(scene_list)

        # توزيع الكلمات المتتالية على المشاهد + اشتقاق الأزمنة الفعلية
        cursor, starts, durations = 0, {}, {}
        for s, cnt in zip(scene_list, scene_word_counts):
            sid = s["id"]
            chunk = all_timed[cursor:cursor + cnt]
            cursor += cnt
            entry = by_id.get(sid)
            if entry is None:
                entry = {"sceneId": sid, "type": s.get("type", ""),
                         "text": (s.get("voiceover") or {}).get(lang_key, ""),
                         "textFile": f"voice/{sid}.txt", "audioFile": None}
                manifest.setdefault("scenes", []).append(entry)
                by_id[sid] = entry
            if chunk:
                first, last = chunk[0]["start"], chunk[-1]["end"]
                starts[sid] = first
                durations[sid] = round(last - first + padding, 2)
                entry["words"] = [{"w": x["w"],
                                   "start": round(x["start"] - first, 3),
                                   "end": round(x["end"] - first, 3)}
                                  for x in chunk]
                entry["durationSeconds"] = durations[sid]
                entry["syncMethod"] = method
                entry["audioFile"] = "voiceover.wav"
                entry["sceneStart"] = round(first, 3)
            entry["wordsCount"] = cnt

        if args.update_storyboard and starts:
            t_cursor = 0.0
            for s in scene_list:
                sid = s["id"]
                if sid in durations:
                    s["start"] = round(t_cursor, 2)
                    s["duration"] = durations[sid]
                    t_cursor += durations[sid]
            storyboard["totalDuration"] = round(t_cursor, 2)
            with open(sb_path, "w", encoding="utf-8") as f:
                json.dump(storyboard, f, ensure_ascii=False, indent=2)
            log(f"storyboard.json حُدّث بالأزمنة الفعلية "
                f"(المدة الكلية {t_cursor:.1f} ث)")
        else:
            log("نبّه: أزمنة المشاهد الفعلية في voice.json (sceneStart) — "
                "أضف --update-storyboard لتطبيقها على الستوري بورد")

        with open(vj_path, "w", encoding="utf-8") as f:
            json.dump(manifest, f, ensure_ascii=False, indent=2)
        log(f"تم: {len(starts)} مشهداً بمحاذاة {method} عبر {engine_used or 'silencedetect'}")
        return

    # ---------------- المسار الافتراضي: ملف لكل مشهد ----------------
    for s in storyboard.get("scenes", []):
        sid = s["id"]
        if only and sid not in only:
            continue
        text = (s.get("voiceover") or {}).get(lang_key, "")
        script_words = tokenize(text)

        entry = by_id.get(sid)
        if entry is None:
            entry = {"sceneId": sid, "type": s.get("type", ""), "text": text,
                     "textFile": f"voice/{sid}.txt", "audioFile": None}
            manifest.setdefault("scenes", []).append(entry)
            by_id[sid] = entry

        audio_path, audio_rel = find_scene_audio(voice_dir, sid)
        if not audio_path:
            # لا صوت لهذا المشهد → يبقى للتوزيع التقديري (sync.py)
            if entry.get("words") and entry.get("syncMethod") in (
                    "asr", "asr-aligned", "silence-aligned"):
                stats["skipped"] += 1
                continue
            duration = estimate_duration(len(script_words), wpm, padding)
            sb_duration = s.get("duration")
            if sb_duration:
                duration = min(duration, sb_duration)
            entry["durationSeconds"] = round(duration, 2)
            entry["syncMethod"] = "estimate"
            entry["words"] = distribute(script_words, duration, padding)
            entry["wordsCount"] = len(script_words)
            stats["estimate"] += 1
            continue

        dur = probe_duration(audio_path)
        if not dur:
            log(f"  {sid}: تعذر قراءة مدة {audio_rel}")
            continue
        entry["audioFile"] = audio_rel

        engine_used, segs = run_whisper(audio_path, lang_key, args.model)
        raw = [w for sg in (segs or []) for w in sg.get("words", [])]
        if engine_used and raw and script_words:
            words = align_to_script(raw, script_words, dur, lang_key)
            method = "asr-aligned"
        elif engine_used and raw:
            words = repair_word_timings(raw, dur, lang_key)
            method = "asr"
        else:
            speech = detect_speech(audio_path, dur)
            words = spread_over_speech(script_words, speech, dur, lang_key) if speech else []
            method = "silence-aligned" if words else None

        if not words:
            # ملجأ أخير: التوزيع التناسبي الكلاسيكي
            words = distribute(script_words, dur, padding)
            method = "estimate"

        entry["durationSeconds"] = round(dur, 2)
        entry["syncMethod"] = method
        entry["words"] = words
        entry["wordsCount"] = len(words)
        stats[{'asr-aligned': 'asr', 'asr': 'asr',
               'silence-aligned': 'silence',
               'estimate': 'estimate'}.get(method, 'asr')] += 1
        log(f"  {sid}: {method} ({len(words)} كلمة، {dur:.1f} ث"
            + (f" عبر {engine_used}" if engine_used else " عبر silencedetect") + ")")

    manifest["syncSummary"] = {
        "realAudioScenes": stats["asr"] + stats["silence"],
        "asrScenes": stats["asr"],
        "silenceScenes": stats["silence"],
        "estimatedScenes": stats["estimate"],
        "granularity": "word",
        "engine": engine_used or "ffmpeg-silencedetect",
    }
    if stats["skipped"]:
        manifest["syncSummary"]["keptFromPreviousRun"] = stats["skipped"]

    with open(vj_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    log(f"تم: {stats['asr']} ASR محاذى، {stats['silence']} silencedetect، "
        f"{stats['estimate']} تقديري — البيان: {os.path.relpath(vj_path, ROOT)}")

    # توصية مدة الختام: آخر كلمة + تنفس قبل نهاية الفيديو
    last_end, scene_starts = 0.0, {s["id"]: s.get("start", 0.0)
                                   for s in storyboard.get("scenes", [])}
    for e in manifest.get("scenes", []):
        ws = e.get("words") or []
        if ws:
            last_end = max(last_end, scene_starts.get(e["sceneId"], 0.0)
                           + ws[-1]["end"])
    total = storyboard.get("totalDuration", 0.0)
    if last_end and total:
        rec = round(last_end + 1.2, 2)
        if total < rec:
            log(f"تنبيه: الكلام ينتهي عند {last_end:.1f} ث والفيديو {total:.1f} ث — "
                f"الموصى به ≥ {rec} ث كي لا تُقطع الجملة الأخيرة")
        else:
            log(f"الختام سليم: آخر كلمة {last_end:.1f} ث ≤ المدة {total:.1f} ث")


if __name__ == "__main__":
    main()
