#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2 — Unit 5: الإتقان الصوتي والمرئي (A/V Mastering)
========================================================================
يبني النسخ النهائية للفيديو وفق ملفات profiles.json:

  1. المسار الصوتي: يركّب مقاطع voice/Sxx (من الوحدة 3) على الخط الزمني
     الدقيق للمشاهد (adelay + amix) — أو يستعمل voiceover.wav الكامل إن وجد.
  2. الموسيقى: سرير موسيقي بحلقة مع Ducking مرتبط بالصوت (sidechaincompress).
  3. المؤثرات: نقاط SFX عند الانتقالات (اختياري عند توفر الملفات).
  4. التطبيع: loudnorm إلى -16 LUFS (معيار YouTube) مع سقف قمة -1 dB.
  5. الترجمة: SRT خارجي أو ASS محروق حسب الـ profile.
  6. التصدير: نسخ متعددة (1080p للنشر، 720p للمعاينة...) بسرعة واحدة.

الاستعمال:
    python engines/mastering/master.py output/<slug> --profile standard
    python engines/mastering/master.py output/<slug> --profile standard --dry-run
    python engines/mastering/master.py output/<slug> --preview   # اختصار profile=standard مع نسخة 720p فقط

النواتج في output/<slug>/master/:
    audio-master.wav       المسار الصوتي النهائي المطبّع
    <slug>_<profile>.json  بيان الإتقان (schema: mastering.schema.json)
    <slug>_<profile>_1080p.mp4 (ونسخ profile.exports الأخرى)
"""
import argparse
import json
import math
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROFILES_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "profiles.json")
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
try:
    from ffmpeg_util import FFMPEG, FFPROBE  # v2.2: اكتشاف ذكي (PATH → winget → node_modules)
except ImportError:
    FFMPEG, FFPROBE = "ffmpeg", "ffprobe"
from lang_utils import resolve_lang  # v2.3: لاحقة الترجمة بلغة الدرس

# وسوم الألوان BT.709 + بكسل yuv420p لكل التصديرات — تمنع بهتان/انزياح
# الألوان على يوتيوب/فيسبوك وتضمن توافق المشغلات القديمة (مستوحى من wezz)
COLOR_TAGS = ["-pix_fmt", "yuv420p", "-color_range", "tv",
              "-color_primaries", "bt709", "-color_trc", "bt709",
              "-colorspace", "bt709", "-profile:v", "high"]


def log(msg):
    print(f"master ▸ {msg}")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def run(cmd, dry):
    """ينفذ أمراً أو يعرضه فقط — يعيد نجاح التنفيذ."""
    printable = " ".join(str(c) for c in cmd)
    if len(printable) > 160:
        printable = printable[:157] + "..."
    if dry:
        log(f"  (dry) {printable}")
        return True
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        log(f"  فشل: {printable}")
        log(f"  stderr: {(proc.stderr or '')[-400:]}")
        return False
    return True


def probe_duration(path):
    try:
        proc = subprocess.run(
            [FFPROBE, "-v", "error", "-show_entries", "format=duration",
             "-of", "default=noprint_wrappers=1:nokey=1", path],
            capture_output=True, text=True, timeout=30)
        return float(proc.stdout.strip())
    except (OSError, ValueError):
        return None


def build_voice_track(lesson_dir, storyboard, manifest, out_wav, dry):
    """يركّب مقاطع الصوت لكل مشهد على أزمنتها المطلقة (adelay + amix)."""
    voice_dir = os.path.join(lesson_dir, "voice")
    inputs, filters, labels = [], [], []
    scene_starts = {s["id"]: s.get("start", 0.0) for s in storyboard["scenes"]}

    full_recording = os.path.join(lesson_dir, "voiceover.wav") \
        if os.path.exists(os.path.join(lesson_dir, "voiceover.wav")) else None
    if full_recording:
        log("  مسار الصوت: تسجيل بشري كامل voiceover.wav")
        return True  # المزج اللاحق يستعمله مباشرة

    idx = 0
    for entry in manifest.get("scenes", []):
        audio = entry.get("audioFile")
        if not audio:
            continue
        path = os.path.join(lesson_dir, audio)
        if not os.path.exists(path):
            continue
        start_ms = int(round(scene_starts.get(entry["sceneId"], 0.0) * 1000))
        inputs += ["-i", path]
        filters.append(f"[{idx}:a]aresample=48000,adelay={start_ms}|{start_ms}[d{idx}]")
        labels.append(f"[d{idx}]")
        idx += 1

    if idx == 0:
        log("  لا مقاطع صوت لكل مشهد ولا voiceover.wav — شغّل الوحدة 3 أولاً")
        return False

    # أقصى عدد مداخل amix في سطر واحد = 32؛ نجزئ إن لزم
    def mix_chain(labels):
        chunks = [labels[i:i + 24] for i in range(0, len(labels), 24)]
        chains, prev = [], None
        for ci, chunk in enumerate(chunks):
            joined = "".join(chunk)
            out = f"[mix{ci}]"
            norm = ":normalize=0"  # نحفظ المستويات — التطبيع لاحقاً بـ loudnorm
            if prev:
                joined += prev
            filters.append(f"{joined}amix=inputs={len(chunk)}:duration=longest{norm}{out}")
            prev = out
            chains.append(out)
        return prev

    final_label = mix_chain(labels)
    filters.append(f"{final_label}atrim=0:{storyboard['totalDuration']},"
                   f"apad=whole_dur={storyboard['totalDuration']}[vout]")
    fc = ";".join(filters)

    cmd = [FFMPEG, "-y", *inputs, "-filter_complex", fc,
           "-map", "[vout]", "-ar", "48000", "-ac", "1", out_wav]
    if run(cmd, dry) and not dry:
        d = probe_duration(out_wav)
        log(f"  المسار الصوتي: {out_wav} ({d and round(d, 1)} ث)")
    return True


def find_brand_scenes(storyboard):
    """v3.3: يعيد (مشهد المقدمة، مشهد الخاتمة) من الستوري بورد إن وُجدا."""
    intro = outro = None
    for s in storyboard.get("scenes", []):
        if s.get("type") == "intro" and intro is None:
            intro = s
        if s.get("type") == "outro":
            outro = s
    return intro, outro


def brand_sting_chain(storyboard, music):
    """v3.3: موسيقى مقدمة العلامة وخاتمتها — أزمنة محاذية للوحتين البصريتين.

    المقدمة: تُشغّل من t=0 وتُقصّ على مدة لوحة الـGénérique (≤ 3 ث) فتنتهي
    مع نهاية اللوحة تماماً — «accroche sonore courte et nette».
    الخاتمة: تُحاذى نهايتها مع نهاية لوحة الختام/الفيديو — تلاشيها المدمج
    هو «fondu propre et arrêt net». كل ملف غائب يُخطى بلا فشل.
    """
    total = storyboard["totalDuration"]
    intro_scene, outro_scene = find_brand_scenes(storyboard)

    intro_cfg = music.get("intro") or {}
    outro_cfg = music.get("outro") or {}
    result = {"intro": None, "outro": None}

    p_intro = os.path.join(ROOT, intro_cfg["path"]) if intro_cfg.get("path") else None
    if p_intro and os.path.exists(p_intro):
        d = probe_duration(p_intro) or 3.0
        scene_d = (intro_scene or {}).get("duration")
        use_d = min(d, scene_d) if scene_d else d
        result["intro"] = {
            "path": p_intro, "gainDb": intro_cfg.get("gainDb", -6),
            "trim": use_d, "fadeOut": min(0.35, use_d / 3),
        }

    p_outro = os.path.join(ROOT, outro_cfg["path"]) if outro_cfg.get("path") else None
    if p_outro and os.path.exists(p_outro):
        d = probe_duration(p_outro) or 10.0
        if outro_scene:
            scene_d = outro_scene.get("duration", 8.0)
            use_d = min(d, scene_d)
            start = outro_scene.get("start", 0.0) + scene_d - use_d
        else:
            use_d = min(d, 8.0)
            start = max(0.0, total - use_d)
        result["outro"] = {
            "path": p_outro, "gainDb": outro_cfg.get("gainDb", -8),
            "trim": use_d, "start": start,
            # ينتهي التلاشي قبل نهاية الفيديو بـ 60ms => «arrêt net» رقمي مضمون
            "fadeOut": max(0.1, min(1.6, use_d / 3)), "fadeGap": 0.06,
        }
    return result


def master_audio(lesson_dir, profile, storyboard, manifest, dry):
    """يبني audio-master.wav: صوت + موسيقى بـ ducking + loudnorm."""
    voice_raw = os.path.join(lesson_dir, "master", "voice-timeline.wav")
    master_wav = os.path.join(lesson_dir, "master", "audio-master.wav")

    if not build_voice_track(lesson_dir, storyboard, manifest, voice_raw, dry):
        return None

    tracks = profile.get("tracks", {})
    music = tracks.get("music", {})
    defaults_lufs = -16

    full_recording = os.path.join(lesson_dir, "voiceover.wav") \
        if os.path.exists(os.path.join(lesson_dir, "voiceover.wav")) else None
    voice_src = full_recording or voice_raw

    # v2.2: سرير المؤثرات (إن وُلّد بـ sfx.py) يُمزج قبل الموسيقى والتطبيع
    sfx_bed = os.path.join(lesson_dir, "master", "sfx-bed.wav")
    if os.path.exists(sfx_bed):
        mixed = os.path.join(lesson_dir, "master", "voice-with-sfx.wav")
        cmd = [FFMPEG, "-y", "-i", voice_src, "-i", sfx_bed,
               "-filter_complex",
               "[0:a][1:a]amix=inputs=2:duration=first:normalize=0[vm]",
               "-map", "[vm]", "-ar", "48000", mixed]
        if run(cmd, dry):
            voice_src = mixed
            log("  سرير المؤثرات مدموج (master/sfx-bed.wav من sfx.py)")

    if not music.get("enabled") or not os.path.exists(
            os.path.join(ROOT, music.get("path", "___"))):
        if music.get("enabled"):
            log(f"  الموسيقى غير موجودة ({music.get('path')}) — تُخطى")
        # صوت فقط + تطبيع
        cmd = [FFMPEG, "-y", "-i", voice_src,
               "-af", f"loudnorm=I={defaults_lufs}:TP=-1.0:LRA=11",
               "-ar", "48000", master_wav]
        run(cmd, dry)
        return master_wav

    # صوت + موسيقى بـ sidechain ducking — v3.3: ناقل موسيقى واحد يجمع
    # السرير الحلقي + موسيقى مقدمة العلامة (t=0) + موسيقى الخاتمة (نهايتها
    # محاذية لنهاية الفيديو)، ثم يخفض الناقل كله خلف الصوت دفعة واحدة.
    mgain = music.get("gainDb", -22)
    duck = music.get("duckingDb", -8)
    music_path = os.path.join(ROOT, music["path"])
    stings = brand_sting_chain(storyboard, music)

    inputs = ["-i", voice_src, "-stream_loop", "-1", "-i", music_path]
    parts = [f"[1:a]volume={mgain}dB,atrim=0:{storyboard['totalDuration']}[bg]"]
    mix_labels = ["[bg]"]
    idx = 2
    if stings["intro"]:
        s = stings["intro"]
        inputs += ["-i", s["path"]]
        fade_st = max(0.0, s["trim"] - s["fadeOut"])
        parts.append(
            f"[{idx}:a]volume={s['gainDb']}dB,atrim=0:{s['trim']:.3f},"
            f"afade=t=out:st={fade_st:.3f}:d={s['fadeOut']:.3f}[intro]")
        mix_labels.append("[intro]")
        idx += 1
        log(f"  موسيقى المقدمة: {os.path.basename(s['path'])} "
            f"(t=0 → {s['trim']:.1f} ث، قصّ محاذٍ للوحة الجينيريك)")
    if stings["outro"]:
        s = stings["outro"]
        inputs += ["-i", s["path"]]
        fade_st = max(0.0, s["trim"] - s["fadeOut"] - s.get("fadeGap", 0.0))
        delay_ms = int(round(s["start"] * 1000))
        parts.append(
            f"[{idx}:a]volume={s['gainDb']}dB,atrim=0:{s['trim']:.3f},"
            f"afade=t=out:st={fade_st:.3f}:d={s['fadeOut']:.3f},"
            f"adelay={delay_ms}|{delay_ms}[outro]")
        mix_labels.append("[outro]")
        log(f"  موسيقى الخاتمة: {os.path.basename(s['path'])} "
            f"(t={s['start']:.1f} ث → نهاية الفيديو، تلاشٍ نظيف)")
    parts.append("".join(mix_labels)
                 + f"amix=inputs={len(mix_labels)}:duration=longest:normalize=0[mbus]")
    # v3.3: «fondu propre et arrêt net» على مستوى ناقل الموسيقى كله — السرير
    # نفسه يتلاشى مع الخاتمة (2 ث تنتهي قبل نهاية الفيديو بـ 100ms صمت رقمي)،
    # فيُغلق الفيديو دائماً بنظافة حتى لو غابت ملفات الخاتمة.
    bus_fade_d = 2.0
    bus_fade_st = max(0.0, storyboard["totalDuration"] - bus_fade_d - 0.10)
    parts.append(f"[mbus]afade=t=out:st={bus_fade_st:.3f}:d={bus_fade_d:.3f}[mbusf]")
    parts.append("[mbusf][0:a]sidechaincompress=threshold=0.03:ratio=8:"
                 "attack=50:release=600[ducked]")
    parts.append("[0:a]volume=1.0[voice]")
    parts.append("[voice][ducked]amix=inputs=2:duration=first:normalize=0,"
                 f"loudnorm=I={defaults_lufs}:TP=-1.0:LRA=11[aout]")
    fc = ";".join(parts)
    cmd = [FFMPEG, "-y", *inputs, "-filter_complex", fc, "-map", "[aout]",
           "-t", str(storyboard["totalDuration"]), "-ar", "48000", master_wav]
    run(cmd, dry)
    return master_wav


def export_videos(lesson_dir, profile, master_wav, storyboard, dry, lang_key="ar"):
    """دمج الفيديو المدموج مع المسار الصوتي المتقن + الترجمة + النسخ."""
    merged = os.path.join(lesson_dir, "render", "merged.mp4")
    if not os.path.exists(merged):
        merged = os.path.join(lesson_dir, "render", f"{storyboard['slug']}_1080p.mp4")
    if not os.path.exists(merged):
        log("  لا يوجد فيديو مدموج (render/merged.mp4) — شغّل /render أولاً")
        return []

    subs = profile.get("subtitles", {})
    # v2.3: ملف الترجمة بلغة الدرس (<slug>_ar.ass أو _fr.ass أو _en.ass)
    ass_path = os.path.join(lesson_dir, "master",
                            f"{storyboard['slug']}_{lang_key}.ass")
    outputs = []
    for exp in profile.get("exports", []):
        name = exp["name"]
        out_path = os.path.join(lesson_dir, "master",
                                f"{storyboard['slug']}_{name}.mp4")
        vf = None
        if subs.get("burn") and subs.get("mode") == "burn-ass" and os.path.exists(ass_path):
            # مسار ASS بأحرف خاصة يحتاج حماية في فلتر subtitles
            esc = ass_path.replace("\\", "/").replace(":", "\\:").replace("'", "\\'")
            vf = f"subtitles='{esc}'"

        scale = exp.get("resolution", "1920x1080")
        w, h = scale.split("x")
        if vf:
            vf += f",scale={w}:{h}"
        elif scale != "1920x1080":
            vf = f"scale={w}:{h}"

        cmd = [FFMPEG, "-y", "-i", merged, "-i", master_wav]
        cmd += ["-map", "0:v", "-map", "1:a"]
        if vf:
            cmd += ["-vf", vf]
        cmd += ["-c:v", "libx264", "-crf", str(exp.get("crf", 18)),
                "-preset", "medium"] + COLOR_TAGS + [
                "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", out_path]
        if run(cmd, dry):
            outputs.append((out_path, exp))
            log(f"  نسخة: {os.path.basename(out_path)}")
    return outputs


def write_manifest(lesson_dir, profile_name, profile, master_wav, outputs, storyboard):
    manifest = {
        "$schema": "schemas/mastering.schema.json",
        "lessonSlug": storyboard["slug"],
        "profile": profile_name,
        "profileDescription": profile.get("description", ""),
        "audioMaster": os.path.relpath(master_wav, lesson_dir) if master_wav else None,
        "loudnessTargetLufs": profile.get("loudnessTargetLufs", -16),
        "outputs": [
            {"file": os.path.relpath(o, lesson_dir),
             "resolution": exp.get("resolution", "1920x1080"),
             "crf": exp.get("crf", 18)}
            for o, exp in outputs
        ],
        "subtitles": profile.get("subtitles", {}),
        "brandMusic": {
            key: cfg["path"]
            for key, cfg in profile.get("tracks", {}).get("music", {}).items()
            if key in ("intro", "outro") and isinstance(cfg, dict) and cfg.get("path")
        } or None,
        "durationSeconds": storyboard["totalDuration"],
        "status": "mastered" if outputs else "partial",
    }
    path = os.path.join(lesson_dir, "master", f"{storyboard['slug']}_{profile_name}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    log(f"بيان الإتقان: {os.path.relpath(path, ROOT)}")


def main():
    ap = argparse.ArgumentParser(description="إتقان الصوت والفيديو EDUAI v2")
    ap.add_argument("lesson_dir")
    ap.add_argument("--profile", default="standard",
                    choices=["standard", "clean", "burned-ar"],
                    help="ملف الإتقان من profiles.json")
    ap.add_argument("--preview", action="store_true",
                    help="نسخة معاينة فقط (720p سريعة)")
    ap.add_argument("--dry-run", action="store_true",
                    help="اعرض أوامر ffmpeg دون تنفيذ")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) else os.path.join(ROOT, args.lesson_dir)
    storyboard = load_json(os.path.join(lesson_dir, "storyboard.json"))
    profiles = load_json(PROFILES_PATH)
    profile = profiles["profiles"][args.profile]
    # v2.3: لغة الدرس — تحدد لاحقة ملفات الترجمة المولّدة والمحروقة
    lang_key = resolve_lang(storyboard)

    if args.preview:
        profile = json.loads(json.dumps(profile))
        profile["exports"] = [{"name": "preview-720p", "crf": 28, "resolution": "1280x720"}]

    vj_path = os.path.join(lesson_dir, "voice", "voice.json")
    manifest = load_json(vj_path) if os.path.exists(vj_path) else {"scenes": []}

    os.makedirs(os.path.join(lesson_dir, "master"), exist_ok=True)
    log(f"الإتقان: {storyboard['slug']} | الملف: {args.profile}"
        + (" | معاينة" if args.preview else ""))

    # 1) الترجمة إن كان الـ profile يحتاجها ولم تولد بعد (v2.3: بلغة الدرس)
    subs_needed = profile.get("subtitles", {}).get("mode") in ("soft-srt", "burn-ass")
    srt_path = os.path.join(lesson_dir, "master",
                            f"{storyboard['slug']}_{lang_key}.srt")
    if subs_needed and not os.path.exists(srt_path) and not args.dry_run:
        log("  توليد الترجمة أولاً (subtitles.py)...")
        subprocess.run([sys.executable,
                        os.path.join(os.path.dirname(os.path.abspath(__file__)), "subtitles.py"),
                        os.path.relpath(lesson_dir, ROOT)], check=False)

    # 2) المسار الصوتي
    master_wav = master_audio(lesson_dir, profile, storyboard, manifest, args.dry_run)

    # 3) نسخ التصدير
    outputs = []
    if master_wav:
        outputs = export_videos(lesson_dir, profile, master_wav, storyboard,
                                args.dry_run, lang_key)

    # 4) البيان
    if not args.dry_run:
        write_manifest(lesson_dir, args.profile, profile, master_wav, outputs, storyboard)
        log("انتهى" if outputs else "جزئي — راجع السجل أعلاه")
    sys.exit(0 if (outputs or args.dry_run) else 1)


if __name__ == "__main__":
    main()
