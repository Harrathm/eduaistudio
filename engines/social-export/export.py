#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2 — Unit 6: التصدير الاجتماعي (Social Media Export)
=========================================================================
يخرج الفيديو المتقن (ناتج الوحدة 5) بصيغ أربع منصات + المصغرات:

  youtube  : نسخة 1080p كما هي (16:9)
  facebook : 1280x720 (يوصى بنسخة الترجمة المحروقة)
  reels    : 1080x1920 مع إعادة تأطير blur-pad + مقطع مختصر ≤90 ث
  tiktok   : 1080x1920 + مقطع مختصر ~75 ث

الاختيار الذكي للمقطع المختصر (highlight): يقرأ أنواع المشاهد من
storyboard.json ويجمع أعلى المشاهد أولوية حتى المدة الهدف، مع intro/outro
دائماً، ويعيد بناء الخط الزمني (concat) تلقائياً.

الاستعمال:
    python engines/social-export/export.py output/<slug> --platform all
    python engines/social-export/export.py output/<slug> --platform reels,tiktok
    python engines/social-export/export.py output/<slug> --dry-run

النواتج في output/<slug>/social/:
    <slug>_youtube.mp4  <slug>_facebook.mp4  <slug>_reels.mp4  <slug>_tiktok.mp4
    thumbnails/<slug>_<platform>.png (بواسطة thumbnails.py)
    social-export.json (بيان وفق schemas/social-export.schema.json)
"""
import argparse
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FORMATS_PATH = os.path.join(ROOT, "config", "social.formats.json")
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
try:
    from ffmpeg_util import FFMPEG  # v2.2: اكتشاف ذكي (PATH → winget → node_modules)
except ImportError:
    FFMPEG = "ffmpeg"

# v2.2: وسوم BT.709 + yuv420p لكل النسخ الاجتماعية — تمنع انزياح الألوان
COLOR_TAGS = ["-pix_fmt", "yuv420p", "-color_range", "tv",
              "-color_primaries", "bt709", "-color_trc", "bt709",
              "-colorspace", "bt709", "-profile:v", "high"]


def log(msg):
    print(f"export ▸ {msg}")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def run(cmd, dry):
    printable = " ".join(str(c) for c in cmd)
    if len(printable) > 150:
        printable = printable[:147] + "..."
    if dry:
        log(f"  (dry) {printable}")
        return True
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        log(f"  فشل: {printable}")
        log(f"  stderr: {(proc.stderr or '')[-300:]}")
        return False
    return True


def find_source(lesson_dir, slug):
    """أفضل مصدر متاح: النسخة المتقنة ثم المدموجة."""
    candidates = [
        os.path.join(lesson_dir, "master", f"{slug}_standard_youtube-1080p.mp4"),
        os.path.join(lesson_dir, "master", f"{slug}_youtube-1080p.mp4"),
        os.path.join(lesson_dir, "master", f"{slug}_burned-ar_facebook-burned.mp4"),
        os.path.join(lesson_dir, "render", f"{slug}_1080p.mp4"),
        os.path.join(lesson_dir, "render", "merged.mp4"),
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    return None


def select_highlight_scenes(storyboard, cfg):
    """اختيار مشاهد المقطع المختصر: intro/outro دائماً + أعلى أولوية حتى الهدف."""
    scenes = storyboard["scenes"]
    hl = cfg.get("highlight", {})
    target = hl.get("targetSeconds", 60)
    always = set(hl.get("alwaysInclude", ["intro", "outro"]))
    priority = hl.get("sceneTypesPriority", [])

    chosen = []
    total = 0.0
    # 1) الإلزامية أولاً
    for s in scenes:
        if s.get("type") in always:
            chosen.append(s)
            total += s["duration"]

    # 2) ثم بحسب الأولوية حتى بلوغ الهدف (نتخطى ما تجاوز السقف)
    max_dur = cfg.get("maxDurationSeconds", 90)
    for ptype in priority:
        for s in scenes:
            if total >= target:
                break
            if s in chosen or s.get("type") != ptype:
                continue
            if total + s["duration"] > max_dur:
                continue
            chosen.append(s)
            total += s["duration"]

    # 3) الاحترام: قد يتجاوز الإلزامي وحده السقف — قصّ من الأطول غير الإلزامي
    non_always = [s for s in chosen if s.get("type") not in always]
    while total > max_dur and non_always:
        longest = max(non_always, key=lambda s: s["duration"])
        chosen.remove(longest)
        non_always.remove(longest)
        total -= longest["duration"]

    chosen.sort(key=lambda s: storyboard["scenes"].index(s))
    return chosen, round(total, 1)


def build_highlight(lesson_dir, storyboard, scenes, out_path, dry):
    """يبني المقطع المختصر من مقاطع المشاهد المصدرة (render/scenes/Sxx.mp4)."""
    list_path = os.path.join(lesson_dir, "social", "highlight-list.txt")
    missing = []
    lines = []
    for s in scenes:
        part = os.path.join(lesson_dir, "render", "scenes", f"{s['id']}.mp4")
        if os.path.exists(part):
            lines.append(f"file '{os.path.abspath(part)}'")
        else:
            missing.append(s["id"])
    if missing:
        log(f"  مقاطع مشاهد ناقصة في render/scenes/: {', '.join(missing)} — "
            "شغّل /render (تصدير المشاهد منفصلة) أولاً")
        if not lines:
            return False
    os.makedirs(os.path.dirname(list_path), exist_ok=True)
    with open(list_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return run([FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", list_path,
                "-c", "copy", out_path], dry)


def reframe_blur_pad(src, w, h, dry):
    """فلتر blur-pad: خلفية مشوشة من الفيديو نفسه + المحتوى كاملاً في المنتصف."""
    bg = (f"[0:v]scale={w}:{h}:force_original_aspect_ratio=increase,"
          f"crop={w}:{h},boxblur=32:2[bgb]")
    return bg


def export_platform(lesson_dir, slug, platform, cfg, source, storyboard, defaults, dry):
    out_dir = os.path.join(lesson_dir, "social")
    os.makedirs(out_dir, exist_ok=True)
    w = cfg["resolution"]["width"]
    h = cfg["resolution"]["height"]

    # 1) هل نحتاج مقطعاً مختصراً؟
    total = storyboard["totalDuration"]
    need_cut = total > cfg.get("maxDurationSeconds", 10 ** 9)
    highlight_src = source
    if need_cut:
        hl_path = os.path.join(out_dir, f"{slug}_{platform}_highlight.mp4")
        scenes, dur = select_highlight_scenes(storyboard, cfg)
        log(f"  مقطع مختصر: {len(scenes)} مشهداً = {dur} ث "
            f"({', '.join(s['id'] for s in scenes)})")
        if not build_highlight(lesson_dir, storyboard, scenes, hl_path, dry):
            return None
        highlight_src = hl_path

    out_path = os.path.join(out_dir, f"{slug}_{platform}.mp4")
    aspect_vertical = h > w

    if not aspect_vertical and not need_cut:
        # youtube/facebook: المصدر 16:9 يمر كما هو (إعادة ترميز لتوحيد الصيغة فقط)
        cmd = [FFMPEG, "-y", "-i", highlight_src,
               "-c:v", defaults["videoCodec"], "-crf", str(defaults["crf"])] + COLOR_TAGS + [
               "-c:a", defaults["audioCodec"], "-b:a", defaults["audioBitrate"],
               "-movflags", "+faststart", out_path]
        return out_path if run(cmd, dry) else None

    # 2) إعادة تأطير عمودية 9:16
    mode = cfg.get("reframe", "blur-pad")
    if mode == "blur-pad":
        fc = (f"{reframe_blur_pad(highlight_src, w, h, dry)};"
              f"[0:v]scale={w}:-2[fg];"
              f"[bgb][fg]overlay=(W-w)/2:(H-h)/2[v]")
        cmd = [FFMPEG, "-y", "-i", highlight_src, "-filter_complex", fc,
               "-map", "[v]", "-map", "0:a?",
               "-c:v", defaults["videoCodec"], "-crf", str(defaults["crf"]),
               "-preset", "medium"] + COLOR_TAGS + [
               "-c:a", defaults["audioCodec"],
               "-b:a", defaults["audioBitrate"],
               "-movflags", "+faststart", out_path]
    else:  # center-crop
        ar = f"{w}/{h}"
        vf = f"crop=ih*{ar}:ih,scale={w}:{h}"
        cmd = [FFMPEG, "-y", "-i", highlight_src, "-vf", vf,
               "-c:v", defaults["videoCodec"], "-crf", str(defaults["crf"])] + COLOR_TAGS + [
               "-c:a", defaults["audioCodec"], "-b:a", defaults["audioBitrate"],
               "-movflags", "+faststart", out_path]
    return out_path if run(cmd, dry) else None


def main():
    ap = argparse.ArgumentParser(description="التصدير الاجتماعي EDUAI v2")
    ap.add_argument("lesson_dir")
    ap.add_argument("--platform", default="all",
                    help="all أو قائمة: youtube,facebook,reels,tiktok")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) else os.path.join(ROOT, args.lesson_dir)
    storyboard = load_json(os.path.join(lesson_dir, "storyboard.json"))
    formats = load_json(FORMATS_PATH)
    slug = storyboard["slug"]

    source = find_source(lesson_dir, slug)
    if not source:
        log("لا مصدر فيديو (master/ أو render/) — أكمل الوحدة 5 أو /render أولاً")
        sys.exit(1)
    log(f"المصدر: {os.path.relpath(source, ROOT)} | المدة: {storyboard['totalDuration']} ث")

    platforms = list(formats["platforms"].keys()) if args.platform == "all" \
        else [p.strip() for p in args.platform.split(",")]
    outputs = {}
    for p in platforms:
        if p not in formats["platforms"]:
            log(f"منصة غير معروفة: {p}")
            continue
        cfg = formats["platforms"][p]
        log(f"[{p}] {cfg['label']} — {cfg['resolution']['width']}x{cfg['resolution']['height']}")
        out = export_platform(lesson_dir, slug, p, cfg, source, storyboard,
                              formats["defaults"], args.dry_run)
        if out:
            outputs[p] = os.path.relpath(out, lesson_dir)

    # البيان
    manifest = {
        "$schema": "schemas/social-export.schema.json",
        "lessonSlug": slug,
        "source": os.path.relpath(source, lesson_dir),
        "exports": outputs,
        "thumbnails": "شغّل engines/social-export/thumbnails.py لتوليد المصغرات",
        "status": "exported" if outputs else "failed",
    }
    if not args.dry_run:
        path = os.path.join(lesson_dir, "social", "social-export.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(manifest, f, ensure_ascii=False, indent=2)
        log(f"البيان: {os.path.relpath(path, ROOT)}")
        if outputs:
            log("المصغرات: python engines/social-export/thumbnails.py "
                f"{os.path.relpath(lesson_dir, ROOT)}")
    sys.exit(0 if (outputs or args.dry_run) else 1)


if __name__ == "__main__":
    main()
