#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v3 — Unit 6: مولد المصغرات (Thumbnails)
============================================================
يولد مصغرة لكل منصة من قالب SVG موحّد بهوية charte 2026
(كحلي 100٪ + عنوان Playfair ExtraBold + شارة فصل برتقالية + مسار دائرة)
ثم يحولها PNG إن توفر محول (cairosvg أو rsvg-convert أو inkscape أو
Playwright) — وإلا تبقى SVG جاهزة للتحويل اليدوي.

المصغرة تعرض (صفحة 10 من الشارة):
  · الشعار الأبيض أعلى (يمين في العربية / يسار في الفرنسية)
  · شارة الفصل «SVT • 4ème Sc. Exp» برتقالية 100٪ بنص كحلي
  · عنوان الدرس ≤ 5 كلمات بخط Playfair ExtraBold أبيض (Cairo للعربية)
  · خط الجذب برتقالي 60٪
  · شريحة المدة كحلي 85٪ بحدّ كحلي 65٪ أسفل اليمين
  · مسار دائرة برتقالي خافت يقود العين نحو العنوان (≤ 15٪ من السطح)

الاستعمال:
    python engines/social-export/thumbnails.py output/<slug>
    python engines/social-export/thumbnails.py output/<slug> --platform youtube,reels

النواتج: output/<slug>/social/thumbnails/<slug>_<platform>.png (أو .svg)
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FORMATS_PATH = os.path.join(ROOT, "config", "social.formats.json")
THEME_PATH = os.path.join(ROOT, "config", "eduai.theme.json")
BRAND_DIR = os.path.join(ROOT, "assets", "brand")
SCRIPTS_DIR = os.path.join(ROOT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)
from lang_utils import resolve_lang  # noqa: E402  (v2.3: لغة الدرس)


def log(msg):
    print(f"thumbs ▸ {msg}")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def wrap_text(text, max_chars=22):
    """يلف العنوان إلى سطور ≤ max_chars عند مسافة قريبة (عربي أو لاتيني)."""
    words = text.split()
    lines, current = [], ""
    for w in words:
        if len(current) + len(w) + 1 > max_chars and current:
            lines.append(current)
            current = w
        else:
            current = f"{current} {w}".strip()
    if current:
        lines.append(current)
    return lines[:3]


def fmt_duration(seconds):
    m, s = divmod(int(round(seconds)), 60)
    return f"{m}:{s:02d}"


def png_size(path):
    """أبعاد PNG من ترويسة IHDR (stdlib فقط) — لنسبة أبعاد الشعار الرسمي."""
    import struct
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    w, h = struct.unpack(">II", head[16:24])
    return w, h


def build_svg(title, hook, w, h, theme, lang="ar", duration=None,
              logo_rel=None, logo_size=None):
    """قالب SVG بهوية charte 2026: كحلي + Playfair + شارة برتقالية + دائرة."""
    colors = theme["colors"]
    # v3.8 anti-slop (thème 2026: gradients.allowed = []) — fond Navy uni, aucun dégradé ni halo
    o100 = colors["brand"]["primary"]        # برتقالي 100٪
    o60 = colors["orange"]["o60"]            # برتقالي 60٪ — سطر الجذب
    navy = colors["bg"]["deep"]              # كحلي 100٪
    navy85 = colors["bg"]["surface"]
    navy65 = colors["bg"]["raised"]
    gclair = colors["neutral"]["gclair"]

    rtl = (lang == "ar")
    lines = wrap_text(title)
    # حجم الخط على أساس العرض دائماً — في الوضع العمودي (9:16) كان يُحسب من الارتفاع
    # ففاض العنوان والشارة عن العرض وانقطعا عند الحافتين (إصلاح 2026-12-13)
    title_font = int(w * 0.055)
    hook_font = int(title_font * 0.5)
    badge_font = int(title_font * 0.42)
    LOGO_W_TH = 190                          # عرض الشعار في المصغرة (px)

    # مرساة أفقية حسب اتجاه الدرس — الشعار في جهة بداية القراءة،
    # والشارة في الجهة المقابلة (إصلاح v3.0.1: كانت تنطبق فوق الشعار)
    if rtl:
        edge = w - 72                     # العنوان يبدأ من اليمين
        logo_x = w - 96 - LOGO_W_TH       # الشعار أعلى اليمين (بداية القراءة)
        badge_x = 96                      # الشارة أعلى اليسار (المقابلة)
        ca, cb, cd, ce = 46, 210, 340, 320    # زخرفة الدائرة على يسار
    else:
        edge = 72                         # العنوان يبدأ من اليسار
        logo_x = 96                       # الشعار أعلى اليسار
        badge_x = w - 96 - 360            # الشارة أعلى اليمين
        ca, cb, cd, ce = w - 46, w - 210, w - 340, w - 320  # الدائرة يمين

    title_spans = "".join(
        f'<tspan x="{edge}" dy="{0 if i == 0 else title_font * 1.22}">{esc(l)}</tspan>'
        for i, l in enumerate(lines))
    y0 = (h // 2) - (len(lines) - 1) * title_font * 0.62
    last_y = y0 + (len(lines) - 1) * title_font * 1.22

    # مسار دائرة خافت يقود العين نحو العنوان (زوايا 90° فقط — charte 2026)
    # على الجهة المقابلة للشعار كي لا يمر فوقه أبداً (إصلاح v3.0.1)
    circuit = f"""
  <!-- motif circuit — de nœud en nœud vers le titre (≤ 15٪ de surface) -->
  <path d="M{ca},{int(h * 0.30)} L{cb},{int(h * 0.30)} L{cb},{int(h * 0.20)} L{cd},{int(h * 0.20)}"
        stroke="{o100}" stroke-width="{max(2, w // 640)}" opacity="0.55" fill="none"/>
  <circle cx="{cb}" cy="{int(h * 0.20)}" r="{max(4, w // 320)}" fill="{o100}" opacity="0.9"/>
  <path d="M{ca},{int(h * 0.44)} L{ce},{int(h * 0.44)} L{ce},{int(h * 0.28)}"
        stroke="{gclair}" stroke-width="{max(1, w // 960)}" opacity="0.30" fill="none"/>
  <circle cx="{ce}" cy="{int(h * 0.28)}" r="{max(3, w // 480)}" fill="{gclair}" opacity="0.45"/>"""

    logo_img = ""
    if logo_rel and logo_size:
        lw, lh = logo_size
        logo_h = int(LOGO_W_TH * lh / lw)      # النسبة الحقيقية للشعار الرسمي
        logo_img = (f'\n  <image href="{logo_rel}" xlink:href="{logo_rel}" '
                    f'x="{logo_x}" y="46" width="{LOGO_W_TH}" height="{logo_h}" '
                    f'opacity="0.96"/>')

    dur_chip = ""
    if duration:
        dur_chip = (f'\n  <rect x="{w - 150}" y="{h - 74}" width="100" height="40" rx="6" '
                    f'fill="{navy85}" stroke="{navy65}" stroke-width="1.5"/>'
                    f'\n  <text x="{w - 100}" y="{h - 47}" text-anchor="middle" '
                    f'font-family="Inter, \'Segoe UI\', sans-serif" font-weight="700" '
                    f'font-size="22" fill="#FFFFFF">{fmt_duration(duration)}</text>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"
     xmlns:xlink="http://www.w3.org/1999/xlink">
  <!-- Fond Navy 100٪ uni (charte 2026 v3.8 anti-slop : aucun dégradé visible) -->
  <rect width="{w}" height="{h}" fill="{navy}"/>
{circuit}
{logo_img}

  <!-- شارة الفصل: برتقالي 100٪ بنص كحلي (charte 2026) -->
  <g direction="rtl">
    <rect x="{badge_x}" y="52" width="360" height="{badge_font * 2.1}" rx="{theme['radius']['s']}"
          fill="{o100}"/>
    <text x="{badge_x + 180}" y="{52 + badge_font * 1.45}" text-anchor="middle"
          font-family="Inter, Cairo, 'Segoe UI', sans-serif" font-weight="800"
          font-size="{badge_font}" fill="{colors['text']['onBrand']}"
          letter-spacing="1.5">SVT • 4ÈME SC. EXP</text>
  </g>

  <!-- العنوان: Playfair ExtraBold للاتيني، Cairo للعربي — أبيض -->
  <text x="{edge}" y="{y0}" text-anchor="start" direction="{'rtl' if rtl else 'ltr'}"
        font-family="Playfair Display, Cairo, 'Segoe UI', sans-serif" font-weight="800"
        font-size="{title_font}" fill="{colors['text']['primary']}">{title_spans}</text>

  <!-- فاصل برتقالي قصير تحت العنوان (hairline charte) -->
  <rect x="{edge if not rtl else edge - int(w * 0.18)}" y="{last_y + title_font * 0.30}"
        width="{int(w * 0.18)}" height="{max(4, h // 270)}" rx="2" fill="{o100}"/>

  <!-- نقطة الجذب: برتقالي 60٪ على الكحلي (تباين 9.8:1) -->
  <text x="{edge}" y="{last_y + title_font * 0.30 + 34 + hook_font}"
        text-anchor="start" direction="{'rtl' if rtl else 'ltr'}"
        font-family="Inter, Tajawal, sans-serif" font-weight="500"
        font-size="{hook_font}" fill="{o60}">{esc(hook)}</text>
{dur_chip}
</svg>
"""


def svg_to_png(svg_path, png_path, width, height):
    """يحول SVG إلى PNG — الترتيب حسب جودة تشكيل العربية:
    1) rsvg-convert (librsvg/Pango — الأفضل)
    2) Chromium عبر Playwright (تشكيل صحيح إن وُجدت خطوط عربية بالنظام)
    3) cairosvg (تحذير: لا يشكّل العربية — حروف مقطوعة؛ مخرج اضطراري فقط)
    """
    if shutil.which("rsvg-convert"):
        proc = subprocess.run(["rsvg-convert", "-o", png_path, svg_path],
                              capture_output=True, text=True)
        if proc.returncode == 0:
            return True
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": width, "height": height})
            page.goto(f"file://{os.path.abspath(svg_path)}")
            page.wait_for_timeout(250)
            page.screenshot(path=png_path)
            browser.close()
        return True
    except Exception:
        pass
    try:
        import cairosvg
        cairosvg.svg2png(url=svg_path, write_to=png_path)
        log("  تحذير: cairosvg لا يشكّل العربية — إن بدت الحروف مقطوعة "
            "فثبّت librsvg (rsvg-convert) أو شغّل داخل متصفح")
        return True
    except ImportError:
        return False


def main():
    ap = argparse.ArgumentParser(description="مولد المصغرات EDUAI v3 (charte 2026)")
    ap.add_argument("lesson_dir")
    ap.add_argument("--platform", default="all")
    ap.add_argument("--hook", default=None,
                    help="سطر الجذب أسفل العنوان (الافتراضي: نص المشهد الافتتاحي)")
    args = ap.parse_args()

    lesson_dir = args.lesson_dir if os.path.isabs(args.lesson_dir) else os.path.join(ROOT, args.lesson_dir)
    storyboard = load_json(os.path.join(lesson_dir, "storyboard.json"))
    formats = load_json(FORMATS_PATH)
    theme = load_json(THEME_PATH)
    slug = storyboard["slug"]

    intro = next((s for s in storyboard["scenes"] if s.get("type") == "intro"), None)
    # لغة الدرس تحدد الاتجاه والخط (v3.0 — charte 2026)
    lang_key = resolve_lang(storyboard)
    hook = args.hook or (intro or {}).get("onScreenText", {}).get(lang_key, "")
    duration = storyboard.get("totalDuration")

    platforms = list(formats["platforms"].keys()) if args.platform == "all" \
        else [p.strip() for p in args.platform.split(",")]

    out_dir = os.path.join(lesson_dir, "social", "thumbnails")
    os.makedirs(out_dir, exist_ok=True)
    logo_file = os.path.join(BRAND_DIR, "logo-white.png")
    log(f"العنوان: {storyboard['title']} | الجذب: {hook[:50]} | اللغة: {lang_key}")

    made = []
    for p in platforms:
        cfg = formats["platforms"].get(p)
        if not cfg:
            continue
        th = cfg["thumbnail"]
        w, h = th["width"], th["height"]
        logo_rel = None
        logo_size = None
        if os.path.exists(logo_file):
            try:
                logo_rel = os.path.relpath(logo_file, out_dir).replace("\\", "/")
                logo_size = png_size(logo_file)
            except Exception:
                logo_rel = None
        svg = build_svg(storyboard["title"], hook, w, h, theme,
                        lang=lang_key, duration=duration, logo_rel=logo_rel,
                        logo_size=logo_size)
        svg_path = os.path.join(out_dir, f"{slug}_{p}.svg")
        with open(svg_path, "w", encoding="utf-8") as f:
            f.write(svg)
        png_path = os.path.join(out_dir, f"{slug}_{p}.png")
        if svg_to_png(svg_path, png_path, w, h):
            made.append(png_path)
            log(f"  {p}: {w}x{h} PNG ✓")
        else:
            made.append(svg_path)
            log(f"  {p}: {w}x{h} SVG (لا محول PNG — ثبّت cairosvg أو rsvg-convert)")

    log(f"المصغرات: {len(made)} — {os.path.relpath(out_dir, ROOT)}")


if __name__ == "__main__":
    main()
