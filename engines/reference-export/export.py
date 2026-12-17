#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v3.9 -- Unit 10: Academic Reference Export (PDF)
====================================================================
Turns output/<slug>/reference.json into a branded A4 PDF (charte 2026:
navy #0D1B2A + orange #FF6B2B + cream) ready to be published with the
video on the EDUAI Learning Facebook page.

Layout (1-2 pages, A4 portrait):
  * navy header band: official white logo + lesson title + level badge
  * academic summary (navy text)
  * essential terms: orange term + navy definition
  * sourced figures: navy panels with raised border, value in orange,
    statement in white, source line below
  * curriculum anchor + numbered references with https links
  * navy footer: EDUAI Learning - Facebook + page number
  * Arabic = RTL right-aligned, fr/en = LTR -- flat surfaces only,
    zero gradients / glows / shadows (anti-slop rule v3.8)

Usage:
    python engines/reference-export/export.py output/<slug>
    python engines/reference-export/export.py output/<slug> --lang fr

Output:
    output/<slug>/social/reference/<slug>_reference_<lang>.pdf

Dependencies (see requirements.txt): reportlab + arabic-reshaper +
python-bidi. Section titles come from labels.json (kept separate so the
engine stays pure-ASCII and diff-friendly).
"""
from __future__ import annotations

import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ------------------------------------------------------------------ theme
# Colors come from config/eduai.theme.json (single source of truth),
# fallback values match the charte 2026 palette.
THEME_PATH = os.path.join(ROOT, "config", "eduai.theme.json")
try:
    with open(THEME_PATH, encoding="utf-8") as fh:
        _t = json.load(fh)
    NAVY = _t["colors"]["bg"]["deep"].upper()
    PANEL = _t["colors"]["bg"]["surface"].upper()
    PANEL_BORDER = _t["colors"]["bg"]["raised"].upper()
    ORANGE = _t["colors"]["brand"]["primary"].upper()
    INK_MUTED = _t.get("colors", {}).get("text", {}).get("muted", "#C4B5A5").upper()
except (OSError, KeyError):
    NAVY, PANEL, PANEL_BORDER = "#0D1B2A", "#1A2E4A", "#2C4A6E"
    ORANGE, INK_MUTED = "#FF6B2B", "#C4B5A5"
WHITE = "#FFFFFF"

PAGE_W, PAGE_H = 595.27, 841.89  # A4 in points
MARGIN = 46.0
LABELS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "labels.json")


def log(msg):
    print("reference > " + msg)


# ------------------------------------------------------------------ text

try:
    import re as _re
    import unicodedata
    import arabic_reshaper
    from bidi.algorithm import get_display

    # Symbols absent from the Arabic brand fonts get safe stand-ins.
    SYM_FALLBACK = {"\u2192": "-", "\u21d2": "-", "\u27f5": "-"}

    def shape_ar(line: str) -> str:
        """Shape one Arabic line: reshape then bidi with RTL base direction."""
        return get_display(arabic_reshaper.reshape(line), base_dir="R")

    _AR_COVERAGE = None

    def _arabic_font_coverage():
        """Codepoints covered by every registered Arabic font (Tajawal pair)."""
        global _AR_COVERAGE
        if _AR_COVERAGE is None:
            from reportlab.pdfbase.pdfmetrics import getFont
            cov = None
            for name in ("EDUAI-Ar", "EDUAI-Ar-Bold"):
                try:
                    c = set(getFont(name).face.charToGlyph.keys())
                except Exception:
                    continue
                cov = c if cov is None else (cov & c)
            _AR_COVERAGE = cov or set()
        return _AR_COVERAGE

    def _missing_presentation_fallback(shaped):
        """arabic_reshaper emits legacy presentation-form codepoints
        (U+FB50..U+FEFF) that modern fonts (Tajawal, Cairo) only partly
        cover. Any codepoint the font lacks falls back to its base
        letters via the standard Unicode decomposition -- for the letters
        that are actually affected (alef, dal, thal, waw, teh marbuta...)
        the isolated base glyph is visually identical, so the line stays
        correct. This pass is a no-op on fonts with full coverage."""
        cov = _arabic_font_coverage()
        out = []
        for ch in shaped:
            cp = ord(ch)
            if cp in cov:
                out.append(ch)
                continue
            if cp in SYM_FALLBACK:
                out.append(SYM_FALLBACK[cp])
                continue
            if 0xFB50 <= cp <= 0xFEFF:
                d = unicodedata.decomposition(ch)
                # presentation forms decompose as "<isolated> 0627" etc. --
                # drop the <tag>, keep the hex base codepoints.
                parts = [q for q in d.split() if not q.startswith("<")]
                try:
                    for part in parts:
                        out.append(chr(int(part, 16)))
                    continue
                except ValueError:
                    out.append(ch)  # no clean decomposition -> keep
            else:
                out.append(ch)
        return "".join(out)

    def shape_if_arabic(text):
        """Shape strings that contain Arabic letters; LTR strings stay raw.
        Then apply presentation-form fallback for font coverage."""
        if _re.search(r"[\u0600-\u06FF]", text):
            shaped = shape_ar(text)
            return _missing_presentation_fallback(shaped)
        for sym, repl in SYM_FALLBACK.items():
            if sym in text:
                text = text.replace(sym, repl)
        return text

    HAS_RTL = True
except ImportError:
    def shape_ar(line):
        return line

    def shape_if_arabic(text):
        return text

    HAS_RTL = False


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def register_fonts():
    fdir = os.path.join(ROOT, "assets", "fonts")
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    pdfmetrics.registerFont(TTFont("EDUAI-Ar", os.path.join(fdir, "Tajawal", "Tajawal-Regular.ttf")))
    pdfmetrics.registerFont(TTFont("EDUAI-Ar-Bold", os.path.join(fdir, "Tajawal", "Tajawal-Bold.ttf")))
    pdfmetrics.registerFont(TTFont("EDUAI-Playfair", os.path.join(fdir, "PlayfairDisplay", "PlayfairDisplay-700.ttf")))
    pdfmetrics.registerFont(TTFont("EDUAI-Inter", os.path.join(fdir, "Inter", "Inter-400.ttf")))
    pdfmetrics.registerFont(TTFont("EDUAI-Inter-Semi", os.path.join(fdir, "Inter", "Inter-600.ttf")))


def is_rtl(lang):
    return lang == "ar"


def wrap_text(text, font, size, max_w, rtl):
    """Measure-then-bidi-per-line -- the standard recipe for Arabic PDF."""
    from reportlab.pdfbase.pdfmetrics import stringWidth
    words = text.split()
    lines, cur, cur_w = [], [], 0.0
    space_w = stringWidth(" ", font, size)
    for w in words:
        ww = stringWidth(w, font, size)
        add = ww if not cur else cur_w + space_w + ww
        if add > max_w and cur:
            lines.append(" ".join(cur))
            cur, cur_w = [w], ww
        else:
            cur.append(w)
            cur_w = add
    if cur:
        lines.append(" ".join(cur))
    # NOTE: shaping happens once, at draw time (draw_aligned) -- never here,
    # otherwise body text would be double-shaped (garbled presentation forms).
    return lines


# ------------------------------------------------------------------ document

class Doc:
    """A4 pages with a fixed skeleton: header band + body + footer."""

    def __init__(self, c, lang, title_txt, level_txt, labels):
        self.c = c
        self.lang = lang
        self.rtl = is_rtl(lang)
        self.f = ({"title": "EDUAI-Ar-Bold", "body": "EDUAI-Ar"} if lang == "ar"
                  else {"title": "EDUAI-Playfair", "body": "EDUAI-Inter"})
        self.title_txt = title_txt
        self.level_txt = level_txt
        self.labels = labels
        self.y = 0.0
        self.page = 0

    # -- helpers
    def draw_aligned(self, text, font, size, y, color=NAVY, shape=True):
        from reportlab.lib.colors import HexColor
        self.c.setFont(font, size)
        self.c.setFillColor(HexColor(color))
        if shape and self.rtl:
            text = shape_if_arabic(text)
        if self.rtl:
            self.c.drawRightString(PAGE_W - MARGIN, y, text)
        else:
            self.c.drawString(MARGIN, y, text)

    def paragraph(self, text, font, size, max_w, color=NAVY, leading=None):
        leading = leading or size * 1.65
        for ln in wrap_text(text, font, size, max_w, self.rtl):
            if self.y < MARGIN + 58:
                self.new_page()
            self.draw_aligned(ln, font, size, self.y, color)
            self.y -= leading

    def section_title(self, text):
        from reportlab.lib.colors import HexColor
        self.y -= 8
        if self.y < MARGIN + 74:
            self.new_page()
        self.draw_aligned(text, self.f["title"], 13.5, self.y, NAVY)
        # flat orange rule on the reading side -- no gradient, no shadow
        x0 = PAGE_W - MARGIN - 46 if self.rtl else MARGIN
        self.c.setStrokeColor(HexColor(ORANGE))
        self.c.setLineWidth(2.2)
        self.c.line(x0, self.y - 5.5, x0 + 46, self.y - 5.5)
        self.y -= 24

    # -- page skeleton
    def header_band(self, compact=False):
        from reportlab.lib.colors import HexColor
        self.page += 1
        band_h = 132 if not compact else 92
        self.c.setFillColor(HexColor(NAVY))
        self.c.rect(0, PAGE_H - band_h, PAGE_W, band_h, stroke=0, fill=1)
        # official white logo PNG -- sized by HEIGHT so a squarish logo
        # never spills below the navy band
        logo = os.path.join(ROOT, "assets", "brand", "logo-white.png")
        if os.path.exists(logo):
            try:
                from PIL import Image
                with Image.open(logo) as im:
                    ratio = im.height / im.width
                lh = 60 if not compact else 38          # target logo HEIGHT
                lw = lh / ratio
                lx = PAGE_W - MARGIN - lw if self.rtl else MARGIN
                ly = PAGE_H - band_h + (band_h - lh) / 2.0
                self.c.drawImage(logo, lx, ly, width=lw, height=lh,
                                 mask="auto")
            except Exception:
                pass
        # title, next to the logo zone
        ty = PAGE_H - (band_h - 34) if not compact else PAGE_H - 60
        size = 19 if not compact else 15
        title_font = self.f["title"]
        title_w = PAGE_W - 2 * MARGIN - 132
        lines = wrap_text(self.title_txt, title_font, size, title_w, self.rtl)[:2]
        for ln in lines:
            if self.rtl and HAS_RTL:
                ln = shape_if_arabic(ln)
            self.c.setFont(title_font, size)
            self.c.setFillColor(HexColor(WHITE))
            if self.rtl:
                self.c.drawRightString(PAGE_W - MARGIN - 132, ty, ln)
            else:
                self.c.drawString(MARGIN + 132, ty, ln)
            ty -= size * 1.35
        # flat orange level badge with navy text
        badge_w = self.c.stringWidth(self.level_txt, "EDUAI-Inter-Semi", 8.5) + 16
        bx = MARGIN if self.rtl else PAGE_W - MARGIN - badge_w
        self.c.setFillColor(HexColor(ORANGE))
        self.c.rect(bx, PAGE_H - band_h + 14, badge_w, 17, stroke=0, fill=1)
        self.c.setFillColor(HexColor(NAVY))
        self.c.setFont("EDUAI-Inter-Semi", 8.5)
        self.c.drawCentredString(bx + badge_w / 2, PAGE_H - band_h + 19, self.level_txt)
        self.y = PAGE_H - band_h - 36
        self.footer()

    def footer(self):
        from reportlab.lib.colors import HexColor
        self.c.setFillColor(HexColor(NAVY))
        self.c.rect(0, 0, PAGE_W, 34, stroke=0, fill=1)
        self.c.setFont("EDUAI-Inter-Semi", 8.2)
        self.c.setFillColor(HexColor(ORANGE))
        self.c.drawString(MARGIN, 13, "EDUAI Learning - Facebook")
        self.c.setFont("EDUAI-Inter", 8.2)
        self.c.setFillColor(HexColor(WHITE))
        self.c.drawCentredString(PAGE_W / 2, 13, "SVT - Sciences de la vie et de la Terre")
        self.c.drawRightString(PAGE_W - MARGIN, 13, str(self.page))

    def new_page(self):
        self.c.showPage()
        self.header_band(compact=True)


def build_pdf(lesson_dir, lang_override=None):
    from reportlab.lib.colors import HexColor
    from reportlab.pdfgen import canvas as pdfcanvas

    ref = load_json(os.path.join(lesson_dir, "reference.json"))
    lang = lang_override or ref["language"]
    slug = ref["slug"]
    labels = load_json(LABELS_PATH).get(lang, load_json(LABELS_PATH)["en"])
    out_dir = os.path.join(lesson_dir, "social", "reference")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "%s_reference_%s.pdf" % (slug, lang))

    c = pdfcanvas.Canvas(out_path, pagesize=(PAGE_W, PAGE_H))
    c.setTitle("%s - EDUAI reference (%s)" % (slug, lang))
    c.setAuthor("EDUAI Learning")
    register_fonts()

    title_txt = ref["title"].get(lang) or ref["title"]["fr"]
    level_txt = "SVT - 4eme Sc. Exp. - Tunisie"
    doc = Doc(c, lang, title_txt, level_txt, labels)
    doc.header_band()
    body_w = PAGE_W - 2 * MARGIN

    # 1) academic summary
    doc.section_title(labels["summary"])
    summary = ref["summary"].get(lang) or ref["summary"]["fr"]
    doc.paragraph(summary, doc.f["body"], 10.6, body_w, NAVY)
    doc.y -= 6

    # 2) essential terms
    doc.section_title(labels["keyTerms"])
    for term in ref.get("keyTerms", [])[:8]:
        label = term.get(lang) or term.get("fr")
        fr_tag = ""
        if lang == "ar" and term.get("fr") and term.get("fr") != label:
            fr_tag = " (%s)" % term["fr"]
        if doc.y < MARGIN + 66:
            doc.new_page()
        doc.draw_aligned(label + fr_tag, doc.f["title"], 11.2, doc.y, ORANGE)
        doc.y -= 16
        doc.paragraph(term["definition"], doc.f["body"], 9.8, body_w - 14)
        doc.y -= 7

    # 3) sourced figures
    doc.section_title(labels["keyFacts"])
    for fact in ref.get("keyFacts", [])[:10]:
        block_h = 60
        if doc.y - block_h < MARGIN + 58:
            doc.new_page()
        top = doc.y
        c.setFillColor(HexColor(PANEL))
        c.setStrokeColor(HexColor(PANEL_BORDER))
        c.setLineWidth(1)
        c.rect(MARGIN, top - block_h + 12, body_w, block_h, stroke=1, fill=1)
        doc.draw_aligned(fact.get("value") or "-", doc.f["title"], 13.5, top - 13, ORANGE)
        yy = top - 29
        for ln in wrap_text(fact["statement"], doc.f["body"], 9.6,
                            body_w - 36, doc.rtl)[:2]:
            doc.draw_aligned(ln, doc.f["body"], 9.6, yy, WHITE)
            yy -= 13.5
        # source caption owns a clear band BELOW the panel and ABOVE the
        # next panel (next panel top = doc.y + 12) -- no z-order overlap
        doc.draw_aligned("- " + fact["source"], "EDUAI-Inter", 7.6,
                         top - block_h - 4, INK_MUTED)
        doc.y = top - block_h - 22

    # 4) curriculum anchor (often Latin/French -- kept LTR when it is)
    cur = ref.get("curriculum", {})
    if cur.get("anchor"):
        doc.section_title(labels["curriculum"])
        anchor = cur["anchor"]
        if not doc.rtl:
            doc.paragraph(anchor, doc.f["body"], 10.0, body_w, NAVY)
        else:
            for ln in wrap_text(anchor, "EDUAI-Inter", 9.6, body_w - 10,
                                rtl=False):
                if doc.y < MARGIN + 58:
                    doc.new_page()
                doc.draw_aligned(ln, "EDUAI-Inter", 9.6, doc.y, NAVY,
                                 shape=False)
                doc.y -= 15
            doc.y -= 4

    # 5) numbered references
    doc.section_title(labels["references"])
    for i, src in enumerate(ref.get("references", []), 1):
        if doc.y < MARGIN + 70:
            doc.new_page()
        num = "%d." % i
        c.setFont("EDUAI-Inter-Semi", 9.6)
        c.setFillColor(HexColor(ORANGE))
        if doc.rtl:
            c.drawRightString(PAGE_W - MARGIN, doc.y, shape_ar(num))
        else:
            c.drawString(MARGIN, doc.y, num)
        doc.y -= 13.5          # number owns its own line -- no overlap
        title = src["title"]
        if src.get("publisher"):
            title += " - " + src["publisher"]
        for ln in wrap_text(title, "EDUAI-Inter", 9.6, body_w - 22, rtl=False):
            if doc.y < MARGIN + 58:
                doc.new_page()
            c.setFont("EDUAI-Inter", 9.6)
            c.setFillColor(HexColor(NAVY))
            if doc.rtl:        # clear of the numeral column at the edge
                c.drawRightString(PAGE_W - MARGIN - 14, doc.y, ln)
            else:
                c.drawString(MARGIN + 14, doc.y, ln)
            doc.y -= 13.5
        from reportlab.pdfbase.pdfmetrics import stringWidth
        usize = 8.6
        while stringWidth(src["url"], "EDUAI-Inter", usize) > body_w \
                and usize > 6.3:
            usize -= 0.2
        doc.draw_aligned(src["url"], "EDUAI-Inter", usize, doc.y + 1,
                         PANEL_BORDER, shape=False)
        doc.y -= 10

    c.showPage()
    c.save()
    log("PDF ready: %s (%.0f KB)" % (os.path.relpath(out_path, ROOT),
                                     os.path.getsize(out_path) / 1024))
    log("  lang=%s terms=%d facts=%d refs=%d" % (
        lang, min(len(ref.get("keyTerms", [])), 8),
        len(ref.get("keyFacts", [])), len(ref.get("references", []))))
    return out_path


def main():
    ap = argparse.ArgumentParser(
        description="Academic reference PDF generator (U10)")
    ap.add_argument("lesson_dir", help="lesson folder, e.g. output/<slug>")
    ap.add_argument("--lang", choices=("ar", "fr", "en"), default=None,
                    help="override reference language (default: reference.json language)")
    args = ap.parse_args()
    ref_path = os.path.join(args.lesson_dir, "reference.json")
    if not os.path.exists(ref_path):
        log("missing %s -- generate it first via /academic-reference" % ref_path)
        sys.exit(1)
    if not HAS_RTL:
        log("warning: arabic-reshaper/python-bidi not installed -- Arabic will "
            "render without proper shaping. Fix: pip install -r "
            "engines/reference-export/requirements.txt")
    try:
        import reportlab  # noqa: F401
    except ImportError:
        log("reportlab not installed. Fix: pip install -r "
            "engines/reference-export/requirements.txt")
        sys.exit(1)
    build_pdf(args.lesson_dir, args.lang)


if __name__ == "__main__":
    main()
