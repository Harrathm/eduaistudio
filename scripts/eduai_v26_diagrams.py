#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""EDUAI Motion Studio v2.6 — générateur des 10 diagrammes SVG (U8).

Produit les diagrammes Remotion 1920×1080 RTL (arabe + sous-titre français)
dans library/svt/... — même identité visuelle que la v2.5 (systeme-immunitaire.svg).

Usage:
    python scripts/eduai_v26_diagrams.py            # génère les 10
    python scripts/eduai_v26_diagrams.py --only cycle-sexuel-feminin
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

W, H = 1920, 1080
# الهوية الرسمية v3.2 (charte graphique 2026: كحلي + برتقالي + كريم) —
# مطابقة لـ config/eduai.theme.json v3.2.0.
# معرّفات الأسهم f-cyan/f-violet تاريخية: f-cyan أصبح برتقالياً وf-violet وردياً —
# أسماء المعرّفات محفوظة لتوافق الاستدعاءات.
# v3.2.0: تطهير ألوان الثيم الأول — الترميز العلمي كله داخل لوحة الشارة:
#   الأخضر → برتقالي 80، الكهرماني → برتقالي 60، الوردي → برتقالي 30،
#   المرجاني → برتقالي 100 (الإشارة)، السلموني → كريم، الأزرق الثلجي →
#   رمادي فاتح، العصبي → أبيض، العضلي → برتقالي 10.
BG, TEXT, MUTED = "#0D1B2A", "#FFFFFF", "#C4B5A5"
PRIMARY, SECONDARY, TERTIARY = "#FF6B2B", "#FF8C42", "#FFCF8D"
WARNING, DANGER = "#FFB347", "#FF6B2B"
IMMUNITY, PATHOGEN = "#C4B5A5", "#FF6B2B"
NEURO, MUSCLE, ANATOMY = "#FFFFFF", "#FFF0E6", "#FFF8F0"
SURFACE, RAISED = "#1A2E4A", "#2C4A6E"
FONT = "Tajawal, 'Noto Sans Arabic', 'Segoe UI', sans-serif"


# ------------------------------------------------------------------ helpers

def svg_open(title: str, subtitle: str) -> str:
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}">
  <defs>
    <marker id="f-cyan" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{PRIMARY}"/></marker>
    <marker id="f-green" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{SECONDARY}"/></marker>
    <marker id="f-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{WARNING}"/></marker>
    <marker id="f-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{DANGER}"/></marker>
    <marker id="f-violet" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{TERTIARY}"/></marker>
    <marker id="f-white" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{TEXT}"/></marker>
  </defs>
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <text x="{W-60}" y="104" text-anchor="end" font-size="52" font-weight="700" fill="{TEXT}">{title}</text>
  <text x="{W-60}" y="148" text-anchor="end" font-size="25" fill="{MUTED}">{subtitle}</text>
'''


def txt(x, y, s, size=24, fill=TEXT, anchor="end", weight=400, opacity=1.0):
    return (f'  <text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" opacity="{opacity}">{s}</text>\n')


def box(x, y, w, h, fill=SURFACE, stroke="none", rx=14, sw=2, opacity=1.0):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke != "none" else ""
    return f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{st} opacity="{opacity}"/>\n'


def arrow(x1, y1, x2, y2, color=PRIMARY, marker="f-cyan", width=5, dashed=False):
    d = ' stroke-dasharray="10 8"' if dashed else ""
    mk = marker.replace("f-", "")
    m = {"cyan": PRIMARY, "green": SECONDARY, "amber": WARNING, "red": DANGER,
         "violet": TERTIARY, "white": TEXT}.get(mk, PRIMARY)
    return (f'  <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{m}" '
            f'stroke-width="{width}" marker-end="url(#{marker})" opacity="0.85"{d}/>\n')


def path_smooth(pts, color, width=4, fill="none", opacity=1.0, dash=""):
    """Courbe lissée (Catmull-Rom → bézier) à partir d'une liste de points."""
    if len(pts) < 3:
        return ""
    d = [f"M {pts[0][0]:.1f},{pts[0][1]:.1f}"]
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C {c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}")
    dd = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'  <path d="{" ".join(d)}" fill="{fill}" stroke="{color}" '
            f'stroke-width="{width}" stroke-linecap="round" opacity="{opacity}"{dd}/>\n')


def circle(x, y, r, fill, stroke="none", sw=2, opacity=1.0):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke != "none" else ""
    return f'  <circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"{st} opacity="{opacity}"/>\n'


def line(x1, y1, x2, y2, color=MUTED, width=2, opacity=0.5, dash=""):
    dd = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'  <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
            f'stroke-width="{width}" opacity="{opacity}"{dd}/>\n')


def footer(note: str) -> str:
    return (txt(W - 60, H - 48, note, 22, MUTED)
            + f'  <line x1="60" y1="{H-78}" x2="{W-60}" y2="{H-78}" stroke="{MUTED}" stroke-width="1" opacity="0.25"/>\n')


def wrap_ar(s: str, n: int) -> list[str]:
    """تقسيم نص عربي إلى أسطر لا تتجاوز n حرفاً (على المسافات)."""
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


def save(path: Path, body: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body + "</svg>\n", encoding="utf-8")
    print(f"  ✓ {path.relative_to(ROOT)} ({path.stat().st_size//1024} Ko)")


# ------------------------------------------------- 1) cycle sexuel féminin

def di_cycle(path: Path):
    s = svg_open("الدورة الجنسية عند المرأة — 28 يوماً",
                 "Le cycle sexuel féminin — double cycle ovarien et utérin")
    L, R = 140, W - 80                    # axes du graphe
    top, bot = 220, 700
    days = 28
    x = lambda d: R - (R - L) * (d - 1) / (days - 1)   # RTL: J1 à droite
    y = lambda v: bot - (bot - top) * v

    # grille verticale hebdomadaire + jours
    for d in range(1, 29, 2):
        s += line(x(d), top, x(d), bot, MUTED, 1, 0.15)
        if d % 3 == 1 and d > 1:
            s += txt(x(d), bot + 32, f"اليوم {d}", 19, MUTED, "middle")
    s += line(L, bot, R, bot, MUTED, 2, 0.6)

    # courbes hormonales
    def lh(d):
        base = 0.16
        if d < 12: return base
        if d < 13.5: return base + (d - 12) * 0.3
        if d < 14.5: return 1.0 - abs(d - 14) * 0.55
        if d < 16: return base + (16 - d) * 0.08
        return base
    def fsh(d):
        base = 0.22
        if d < 12: return base + 0.02 * math.sin(d)
        if d < 14.5: return 0.55 - abs(d - 13.5) * 0.22
        return base * (1.25 if d < 22 else 1.05)
    def oestro(d):
        if d < 13: return 0.06 + 0.5 * max(0, (d - 6) / 7) ** 1.8
        if d < 15: return 0.58
        return 0.5 - 0.32 * min(1, (d - 15) / 4)
    def progest(d):
        if d < 14.5: return 0.05
        if d < 16: return 0.05 + (d - 14.5) * 0.16
        if d < 24: return 0.5 + 0.42 * (d - 16) / 8
        return 0.92 - (d - 24) * 0.24

    curves = [(lh, WARNING, "LH — الهرمون اللوتيني", 4.5),
              (fsh, PRIMARY, "FSH — الهرمون المنبّه للجريبات", 3.5),
              (oestro, SECONDARY, "الإستروجينات", 3.5),
              (progest, TERTIARY, "البروجسترون", 4.5)]
    for fn, col, lab, wd in curves:
        pts = [(x(d), y(fn(d))) for d in [1 + 0.5 * i for i in range(55)]]
        s += path_smooth(pts, col, wd)

    # pic LH au jour 14 — annotation dans la zone vide (jours 1-9) + flèche directrice
    s += line(x(14), top, x(14), bot, WARNING, 2, 0.5, "8 8")
    s += txt(1560, 356, "ذروة LH ← الإباضة", 26, WARNING, "end", 700)
    s += txt(1560, 392, "(اليوم 14)", 22, WARNING, "end", 600)
    s += arrow(1572, 372, x(14) + 26, 258, WARNING, "f-amber", 4, True)

    # légende — صفّ أفقي أعلى المخطط
    leg = [(WARNING, "LH — الهرمون اللوتيني"), (PRIMARY, "FSH — الهرمون المنبّه"),
           (SECONDARY, "الإستروجينات"), (TERTIARY, "البروجسترون")]
    for i, (col, lab) in enumerate(leg):
        cx = W - 120 - i * 430
        s += line(cx, 198, cx - 34, 198, col, 6, 1)
        s += txt(cx - 46, 206, lab, 22, TEXT, "end")

    # bande endomètre
    ey = 764
    s += txt(W - 60, 748, "بطانة الرحم (Endomètre)", 23, TEXT, "end", 700)
    phases = [(1, 5, "الطمث", DANGER), (5, 14, "التكاثُر (تثخّن)", SECONDARY),
              (14, 28, "الإفراز (تهيّؤ للتعشيش)", TERTIARY)]
    for d1, d2, lab, col in phases:
        xa, xb = x(d1), x(d2)
        s += box(min(xa, xb), ey, abs(xb - xa), 54, SURFACE, col, 10, 2, 0.95)
        s += txt((xa + xb) / 2, ey + 34, lab, 21, col, "middle", 600)

    # bande follicules
    fy = 880
    s += txt(W - 60, fy - 14, "المبيض: تطوّر الجريب ثم الجسم الأصفر", 23, TEXT, "end", 700)
    stops = [(3, "جريب ابتدائي", 8), (9, "جريب ثانوي", 13), (13.5, "جريب ناضج", 18),
             (14.2, "إباضة", 0), (20, "جسم أصفر", 17), (27, "ضمور", 10)]
    for d, lab, r in stops:
        cx = x(d)
        if r:
            s += circle(cx, fy + 40, r, ANATOMY, TEXT, 1.5, 0.92)
            s += circle(cx, fy + 40, max(2, r * 0.35), WARNING)
        else:
            s += circle(cx, fy + 40, 10, BG, WARNING, 3)
            s += arrow(cx, fy + 40, cx - 34, fy + 40, WARNING, "f-amber", 4)
        s += txt(cx, fy + 92, lab, 19, MUTED, "middle")
    s += footer("التطابق الزمني بين المنحنيات وبطانة الرحم والجريب يفسّره المحور الوطائي-النخامي — الكتاب المدرسي ص 34-46")
    save(path, s)


# ------------------------------------------------- 2) méthodes contraceptives

def di_contraception(path: Path):
    s = svg_open("وسائل منع الحمل — الآلية ومقارنة الفعالية",
                 "Méthodes contraceptives — mécanismes et efficacité")
    cards = [
        ("الواقي الذكري", "Préservatif", "حاجز ميكانيكي يمنع لقاء النطاف بالبييضة", "فعالية عالية + حماية من الأمراض المنقولة جنسياً", PRIMARY, "barrier"),
        ("الواقي الأنثوي", "Préservatif féminin", "حاجز داخلي يُثبَّت قبل الجماع", "خيار بلا هرمونات", PRIMARY, "barrier"),
        ("الحبة المركّبة", "Pilule combinée (œstro+progest)", "توقف الإباضة عبر تثبيط ذروة LH", "إيقاف التنظيم الطبيعي للدورة", WARNING, "hormone"),
        ("الحبة الصغرى", "Micro-pilule (progestatif seul)", "تُكثّف المخاط العنقي وتُضعف حركة النطاف", "مناسبة أثناء الإرضاع", WARNING, "hormone"),
        ("اللولب النحاسي", "DIU / stérilet", "وسط سامّ للنطاف يمنع الإلقاح", "مفعول طويل (5-10 سنوات)", SECONDARY, "device"),
        ("الزرعة تحت الجلد", "Implant contraceptif", "إفراز مستمر للبروجستيرون يمنع الإباضة", "3 سنوات دون متابعة يومية", SECONDARY, "device"),
    ]
    cw, ch, gx, gy = 840, 204, 40, 34
    for i, (ar, fr, mech, note, col, kind) in enumerate(cards):
        row, colx = divmod(i, 2)
        x0 = W - 60 - (colx + 1) * cw - colx * gx
        y0 = 204 + row * (ch + gy)
        s += box(x0, y0, cw, ch, SURFACE, col, 18, 2, 0.97)
        # icône
        ic = x0 + cw - 60
        if kind == "barrier":
            s += f'  <path d="M {ic-26},{y0+46} L {ic+26},{y0+46} L {ic+14},{y0+118} Q {ic},{y0+134} {ic-14},{y0+118} Z" fill="none" stroke="{col}" stroke-width="5"/>\n'
        elif kind == "hormone":
            s += circle(ic, y0 + 84, 28, "none", col, 5)
            s += txt(ic, y0 + 92, "Rx", 25, col, "middle", 700)
        else:
            s += f'  <path d="M {ic-30},{y0+72} h 60 v 24 h -60 z" fill="none" stroke="{col}" stroke-width="5"/>\n'
            s += line(ic, y0 + 54, ic, y0 + 112, col, 5, 1)
        s += txt(x0 + cw - 120, y0 + 46, ar, 29, TEXT, "end", 700)
        s += txt(x0 + cw - 120, y0 + 76, fr, 19, MUTED, "end")
        s += txt(x0 + cw - 110, y0 + 118, mech, 22, col, "end")
        s += txt(x0 + cw - 110, y0 + 154, note, 19, MUTED, "end")
    s += txt(W - 60, 940, "⚠ كل الوسائل لا تحمي من الأمراض المنقولة جنسياً إلا الواقي — الكتاب المدرسي ص 67-72", 23, WARNING, "end", 600)
    s += footer("الحبة تُغيّب الإباضة عبر رجوعاً سالباً هرمونياً — نفس منطق تنظيم الدورة")
    save(path, s)


# ------------------------------------------------- 3) PMA / FIVETE

def di_pma(path: Path):
    s = svg_open("الإخصاب طبيّ المساعد — مراحل FIVETE",
                 "Procréation médicalement assistée — Fécondation In Vitro et Transfert d'Embryon")
    steps = [
        ("1", "تحريض الإباضة", "Stimulation ovarienne", "علاج هرموني (FSH/LH) لتعدد الجريبات الناضجة", WARNING),
        ("2", "سحب البييضات", "Ponction ovocytaire", "استخراج ovocytes II عبر الإيكوغرافيا المهبلية", ANATOMY),
        ("3", "الإلقاح المخبري", "Fécondation in vitro", "لقاء النطاف بالبييضة في وسط مغذٍّ — أو حقن نطفة واحدة (ICSI)", PRIMARY),
        ("4", "زرع الجنين", "Culture embryonnaire", "حضانة 2-5 أيام حتى طور الكيسة الأريمية", SECONDARY),
        ("5", "نقل الجنين", "Transfert utérin", "إرجاع جنين إلى الرحم حيث يتعشّش — ثم فحص HCG", TERTIARY),
    ]
    sw_, sh_, gap = 316, 430, 26
    y0 = 230
    for i, (num, ar, fr, desc, col) in enumerate(steps):
        x0 = W - 60 - (i + 1) * sw_ - i * gap   # RTL: étape 1 à droite
        s += box(x0, y0, sw_, sh_, SURFACE, col, 20, 2, 0.97)
        s += circle(x0 + sw_ - 58, y0 + 58, 30, col)
        s += txt(x0 + sw_ - 58, y0 + 68, num, 34, BG, "middle", 800)
        s += txt(x0 + sw_ - 104, y0 + 52, ar, 25, TEXT, "end", 700)
        s += txt(x0 + sw_ - 104, y0 + 80, fr, 17, MUTED, "end")
        # picto simple
        py = y0 + 168
        if i == 0:
            for k, r in enumerate((12, 18, 25)):
                s += circle(x0 + sw_ / 2 + k * 8, py + 4, r, "none", col, 4)
        elif i == 1:
            s += circle(x0 + sw_ / 2, py, 24, "none", col, 4)
            s += arrow(x0 + sw_ / 2 - 60, py - 40, x0 + sw_ / 2 - 8, py - 8, col, "f-amber", 4)
        elif i == 2:
            s += circle(x0 + sw_ / 2 + 16, py, 24, "none", SECONDARY, 4)
            s += f'  <path d="M {x0+sw_/2-56},{py+8} q 20 -18 40 -6" fill="none" stroke="{col}" stroke-width="4"/>\n'
            s += circle(x0 + sw_ / 2 - 58, py + 8, 8, col)
        elif i == 3:
            for k in range(5):
                cx = x0 + sw_ / 2 - 44 + k * 22
                cy = py + (8 if k % 2 else -8)
                s += circle(cx, cy, 13, "none", col, 3)
        else:
            s += f'  <path d="M {x0+sw_/2-50},{py+40} q 50 -70 100 0 q -50 40 -100 0 z" fill="none" stroke="{col}" stroke-width="4"/>\n'
            s += circle(x0 + sw_ / 2 - 14, py + 6, 9, col)
        for li, part in enumerate(wrap_ar(desc, 34)):
            s += txt(x0 + sw_ - 20, y0 + 258 + li * 32, part, 19, MUTED, "end")
        if i < 4:
            s += arrow(x0 - 4, y0 + sh_ / 2, x0 - gap + 4, y0 + sh_ / 2, col, "f-white", 4)
    s += txt(W - 60, 790, "متى نلجأ إلى الإخصاب الطبي؟", 28, TEXT, "end", 700)
    causes = ["انسداد البوقين أو ضعف عدد النطاف وحركتها (عقم مفسَّر)",
              "إخصاب يفشل مراراً رغم فحوص طبيعية (عقم غير مفسَّر)",
              "حالات العقم الهرموني التي لا تستجيب للعلاج الدوائي"]
    for i, c in enumerate(causes):
        s += txt(W - 96, 838 + i * 42, "•  " + c, 22, MUTED, "end")
    s += footer("FIVETE: بلاسلار — الكتاب المدرسي ص 73-80 · نسبة النجاح تبقى جزئية والفحوص الأخلاقية واجبة")
    save(path, s)


# ------------------------------------------------- 4) brassage génétique

def di_brassage(path: Path):
    s = svg_open("الخزم الوراثي — التصالب البيني والمقعد التزاوجي",
                 "Brassage génétique — crossing-over et échiquier de croisement")
    # ---- panneau droit : crossing-over
    s += txt(W - 60, 220, "أ) الخزم داخل الصبغي (Crossing-over)", 28, TEXT, "end", 700)
    cx0 = W - 320
    # chromosome paternel (ambre) et maternel (cyan) — deux X verticaux
    for k, (col, lab) in enumerate(((WARNING, "أبوي"), (PRIMARY, "أمّي"))):
        cx = cx0 - k * 150
        s += f'  <path d="M {cx},260 L {cx-34},360 L {cx},420 L {cx-34},540 L {cx},540" fill="none" stroke="{col}" stroke-width="13" stroke-linecap="round"/>\n'
        s += f'  <path d="M {cx},260 L {cx+34},360 L {cx},420 L {cx+34},540" fill="none" stroke="{col}" stroke-width="13" stroke-linecap="round"/>\n'
        s += circle(cx, 415, 9, TEXT)
        s += txt(cx, 578, lab, 22, col, "middle", 600)
    # région d'échange — segments colorés croisés
    xa, xb = cx0, cx0 - 150
    s += f'  <path d="M {xa-6},460 L {xb+6},460" stroke="{PRIMARY}" stroke-width="13" stroke-linecap="round"/>\n'
    s += f'  <path d="M {xb-28},460 L {xa+28},460" stroke="{WARNING}" stroke-width="13" stroke-linecap="round"/>\n'
    s += arrow(1560, 505, 1480, 505, TEXT, "f-white", 3, True)
    # recombinés
    for k, (c1, c2, lab) in enumerate(((WARNING, PRIMARY, "كروماتيد معاد تركيبه 1"),
                                        (PRIMARY, WARNING, "كروماتيد معاد تركيبه 2"))):
        cx = cx0 - 360 - k * 150
        s += f'  <path d="M {cx},260 L {cx-34},360 L {cx},420 L {cx-34},540" fill="none" stroke="{c1}" stroke-width="13" stroke-linecap="round"/>\n'
        s += f'  <path d="M {cx},260 L {cx+34},360 L {cx},420 L {cx+34},540" fill="none" stroke="{c2}" stroke-width="13" stroke-linecap="round"/>\n'
        s += circle(cx, 415, 9, TEXT)
        s += txt(cx, 578 if k == 0 else 614, lab, 19, MUTED, "middle")
    s += txt(W - 60, 636, "تصالب في المرحلة الأولى: تبادل قطع بين الكروماتيدات المتماثلة", 21, TEXT, "end", 600)
    s += txt(W - 60, 688, "← توليفات مورثية جديدة لم توجد عند الأبوين", 21, SECONDARY, "end", 600)

    # ---- panneau gauche : échiquier 4×4 (dihybridisme drosophile)
    s += txt(1060, 220, "ب) المقعد التزاوجي — تهجين ذبابة الخل", 28, TEXT, "end", 700)
    # [vg+ e+] × [vg e] → F1 ثم F1 × F1
    q = 96
    ox, oy = 320, 262          # coin haut-gauche de l'échiquier
    gam_f = ["vg+ e+", "vg+ e", "vg e+", "vg e"]
    cols = [PRIMARY, TERTIARY, SECONDARY, WARNING]
    for j, g in enumerate(gam_f):
        s += txt(ox + j * q + q / 2, oy - 16, g, 18, MUTED, "middle", 600)
        s += txt(ox - 14, oy + j * q + q / 2 + 6, g, 18, MUTED, "end", 600)
        for k in range(4):
            fill = SURFACE if (j + k) % 2 == 0 else RAISED
            s += box(ox + j * q, oy + k * q, q - 6, q - 6, fill, cols[j], 10, 1.5, 0.95)
            # phénotype simplifié
            s += txt(ox + j * q + (q - 6) / 2, oy + k * q + (q - 6) / 2 + 8, "•", 34, cols[k], "middle")
    s += txt(ox, oy + 4 * q + 52, "الطرز الظاهرية 9 : 3 : 3 : 1 (جينان مستقلان)", 21, TEXT, "start", 600)
    s += txt(ox, oy + 4 * q + 92, "Phénotypes attendus 9:3:3:1 — deux gènes indépendants", 19, MUTED, "start")
    s += footer("إذا اقترب المجموع من 16 — جينات مستقلة؛ وإلا فترابط (Linkage) وبطاقة عاملية بالسنتيمورغان")
    save(path, s)


# ------------------------------------------------- 5) arbre généalogique

def di_pedigree(path: Path):
    s = svg_open("الشجرة العائلية — انتقال صفة جسمية متنحية",
                 "Arbre généalogique — transmission autosomique récessive")
    SQ, CI = 46, 26
    def male(x, y, affected=False, carrier=False):
        st = DANGER if affected else (WARNING if carrier else TEXT)
        fill = DANGER if affected else "none"
        return box(x - SQ / 2, y - SQ / 2, SQ, SQ, fill, st, 3, 3)
    def female(x, y, affected=False, carrier=False):
        st = DANGER if affected else (WARNING if carrier else TEXT)
        fill = DANGER if affected else "none"
        return circle(x, y, CI, fill, st, 3)
    def union(x1, y1, x2, y2, y):
        return (line(x1, y1, x1, y, MUTED, 2, 0.7) + line(x2, y2, x2, y, MUTED, 2, 0.7)
                + line(x1, y, x2, y, MUTED, 2, 0.7))
    def desc(xm, ytop, ychild):
        return line(xm, ytop, xm, ychild, MUTED, 2, 0.7)

    # Génération I (haut): père sain porteur × mère malade (consanguins marqués)
    gx = 960
    s += txt(W - 70, 208, "الجيل الأول", 22, MUTED, "end", 600)
    s += male(gx - 150, 240, carrier=True)
    s += female(gx + 150, 240, affected=True)
    s += union(gx - 150, 240, gx + 150, 240, 300)
    s += desc(gx, 300, 360)
    # ligne horizontale des enfants
    s += line(gx - 220, 360, gx + 220, 360, MUTED, 2, 0.7)
    for i, dx in enumerate((-220, -75, 75, 220)):
        s += line(gx + dx, 360, gx + dx, 400, MUTED, 2, 0.7)
    # Génération II : 4 enfants + cousin (époux non apparenté)
    s += txt(W - 70, 388, "الجيل الثاني", 22, MUTED, "end", 600)
    gen2 = [(-220, "m", False, True), (-75, "f", False, False), (75, "m", False, True), (220, "f", False, True)]
    for dx, kind, aff, car in gen2:
        x = gx + dx
        s += (male(x, 430, aff, car) if kind == "m" else female(x, 430, aff, car))
    # mariage: البنت الرابعة (حاملة) × رجل سليم غير قريب
    bride_x, groom_x = gx + 220, gx + 400
    s += male(groom_x, 430, False, False)
    s += union(bride_x, 430, groom_x, 430, 500)
    s += txt((bride_x + groom_x) / 2, 480, "Aa × Aa", 20, WARNING, "middle", 700)
    # Génération III : 3 enfants من هذا الزواج
    s += txt(W - 70, 590, "الجيل الثالث", 22, MUTED, "end", 600)
    mid3 = (bride_x + groom_x) / 2
    gen3 = [(-100, "f", False, True), (0, "m", True, False), (100, "m", False, False)]
    s += line(mid3, 500, mid3, 560, MUTED, 2, 0.7)
    s += line(mid3 - 100, 560, mid3 + 100, 560, MUTED, 2, 0.7)
    for dx, kind, aff, car in gen3:
        x = mid3 + dx
        s += line(x, 560, x, 620, MUTED, 2, 0.7)
        s += (male(x, 650, aff, car) if kind == "m" else female(x, 650, aff, car))

    # génotypes annotations
    s += txt(gx - 150, 310, "Aa", 20, WARNING, "middle", 700)
    s += txt(gx + 150, 310, "aa", 20, DANGER, "middle", 700)
    s += txt(mid3, 712, "aa — مصاب (فرصة 25% عند زواج حاملين)", 21, DANGER, "middle", 600)

    # légende
    s += txt(W - 70, 800, "مفتاح القراءة", 24, TEXT, "end", 700)
    ly = 850
    s += box(W - 130 - SQ, ly - SQ / 2, SQ, SQ, "none", TEXT, 3, 3)
    s += txt(W - 150, ly + 8, "ذكر سليم", 21, TEXT, "end")
    s += circle(W - 330, ly, CI, "none", TEXT, 3)
    s += txt(W - 350, ly + 8, "أنثى سليمة", 21, TEXT, "end")
    s += box(W - 560 - SQ, ly - SQ / 2, SQ, SQ, DANGER, DANGER, 3, 3)
    s += txt(W - 580, ly + 8, "مصاب (مظهر الطرز)", 21, DANGER, "end")
    s += box(W - 850 - SQ, ly - SQ / 2, SQ, SQ, "none", WARNING, 3, 3)
    s += txt(W - 870, ly + 8, "حامل سليم (هجين Aa)", 21, WARNING, "end")
    s += txt(W - 70, 940, "الصفة تظهر عند المتشابهين فقط (aa) وتقدّم من الأبوين الحاملين — لا تتأثر بالجنس", 22, SECONDARY, "end", 600)
    s += footer("نموذج الأمراض المتنحية الجسمية: كثير الخلايا (Albinisme)، البيلة الفينيل كيتونية — الكتاب ص 126-135")
    save(path, s)


# ------------------------------------------------- 6) arbre phylogénétique

def di_phylo(path: Path):
    s = svg_open("الشجرة التطورية — القرب التطوري والتنوّع النوعي",
                 "Arbre phylogénétique — parentés, homologies et spéciation")
    # RTL: سلف مشترك يمين → الأنواع الحالية يسار
    rootx, rooty = W - 240, 560
    s += circle(rootx, rooty, 46, "none", TEXT, 4)
    s += txt(rootx, rooty + 8, "سلف", 22, TEXT, "middle", 700)
    s += txt(rootx, rooty + 34, "مشترك", 22, TEXT, "middle", 700)
    leaves = [(180, "الأسماك", PRIMARY), (330, "البرمائيات", PRIMARY),
              (490, "الزواحف", SECONDARY), (640, "الطيور", WARNING),
              (790, "الثدييات", DANGER)]
    # nœuds: (x, y, label)
    nodes = [(660, 560, "فكّ حقيقي"), (900, 420, "أربع أطراف"), (900, 700, "سلى جنيني"),
             (1100, 360, "بيض جنيني? — صفة مكتسبة"), (1100, 760, "شعر + إرضاع")]
    for lx, lab, col in leaves:
        s += line(rootx - 60, rooty, lx + 150, rooty - 0 if lab == "الأسماك" else rooty, MUTED, 2, 0.2)
    # branches dessinées à la main (lissées)
    s += path_smooth([(rootx - 60, rooty), (1250, rooty)], MUTED, 4, opacity=0.6)
    s += path_smooth([(1250, rooty), (1180, 300), (1000, 300), (860, 340), (790, 460), (640, 460), (490, 460), (330, 460), (180, 460)], SECONDARY, 4, opacity=0.85)
    s += txt(640, 430, "الزواحف", 22, SECONDARY, "middle", 600)
    s += path_smooth([(1180, 300), (1000, 260), (640, 300)], PRIMARY, 4, opacity=0.6)
    s += txt(330, 430, "البرمائيات", 22, PRIMARY, "middle", 600)
    s += path_smooth([(rootx - 60, rooty), (1300, 560), (1300, 780), (1100, 780)], TERTIARY, 4, opacity=0.6)
    s += txt(180, 430, "الأسماك", 22, PRIMARY, "middle", 600)
    s += line(1300, 780, 180, 780, MUTED, 2, 0.2)
    # simple et lisible : lignes droites stylisées
    s = svg_open("الشجرة التطورية — القرب التطوري والتنوّع النوعي",
                 "Arbre phylogénétique — parentés, homologies et spéciation")
    # tronc + 5 branches droites étagées
    tips = [(240, 260, "الأسماك", PRIMARY), (240, 400, "البرمائيات", PRIMARY),
            (240, 560, "الزواحف", SECONDARY), (240, 700, "الطيور", WARNING),
            (240, 840, "الثدييات", DANGER)]
    node_x = [1520, 1180, 980, 800]
    # nœuds d'innovation (de droite à gauche)
    innov = [(1520, "ظهر جانبية", 560), (1180, "أطراف رباعية (تماثل)", 480),
             (980, "بيض بسلّة جنينية (السلى)", 630), (800, "ريش + بيض قشري", 700)]
    # branches
    ys = [260, 400, 560, 700, 840]
    s += path_smooth([(node_x[3] - 40, 480), (node_x[2], 480)], TEXT, 5, opacity=0.85)
    # poisson part après colonne vertébrale
    s += line(1660, 480, 1520, 480, TEXT, 5, 0.85)
    s += line(1520, 480, 1520, 260, TEXT, 4, 0.85)
    s += line(1520, 260, 340, 260, PRIMARY, 4, 0.9)
    s += circle(1520, 480, 9, TEXT)
    # amphibien
    s += line(1520, 480, 1180, 480, TEXT, 4, 0.85)
    s += line(1180, 480, 1180, 400, TEXT, 4, 0.85)
    s += line(1180, 400, 340, 400, PRIMARY, 4, 0.9)
    s += circle(1180, 480, 9, TEXT)
    # reptile
    s += line(1180, 480, 980, 480, TEXT, 4, 0.85)
    s += line(980, 480, 980, 560, TEXT, 4, 0.85)
    s += line(980, 560, 340, 560, SECONDARY, 4, 0.9)
    s += circle(980, 480, 9, TEXT)
    # oiseau
    s += line(980, 480, 800, 480, TEXT, 4, 0.85)
    s += line(800, 480, 800, 700, TEXT, 4, 0.85)
    s += line(800, 700, 340, 700, WARNING, 4, 0.9)
    s += circle(800, 480, 9, TEXT)
    # mammifère
    s += line(800, 480, 700, 480, TEXT, 4, 0.85)
    s += line(700, 480, 700, 840, TEXT, 4, 0.85)
    s += line(700, 840, 340, 840, DANGER, 4, 0.9)
    s += circle(700, 480, 9, TEXT)
    # racine
    s += line(1660, 480, 1720, 480, TEXT, 5, 0.95)
    s += txt(1740, 428, "سلف مشترك", 23, TEXT, "start", 700)
    s += txt(1740, 460, "Ancêtre commun", 18, MUTED, "start")
    # labels espèces
    for (lx, ly, lab, col) in tips:
        s += circle(lx - 60, ly, 7, col)
        s += txt(lx - 84, ly + 8, lab, 26, col, "end", 700)
    # innovations sur les nœuds — بين الخطوط العمودية أسفل الجذع
    for nx, lab in [(1350, "عمود فقري"), (1080, "أطراف رباعية"), (890, "بيض بسلّة")]:
        s += txt(nx, 545, lab, 19, TEXT, "middle", 600)
    s += txt(920, 755, "ريش (الطيور)", 19, WARNING, "middle", 600)
    s += txt(430, 798, "شعر وإرضاع", 19, DANGER, "middle", 600)
    s += line(560, 240, 560, 880, MUTED, 1, 0.25, "6 8")
    s += txt(560, 900, "الزمن ← التقدّم", 20, MUTED, "middle")
    # note homologie
    s += box(W - 820, 920, 760, 84, SURFACE, PRIMARY, 14, 2, 0.95)
    s += txt(W - 90, 954, "التماثل: نفس البنية بأصل مشترك — ساعد أمامي: زعنفة/جَناح/طرف", 21, TEXT, "end")
    s += txt(W - 90, 984, "La comparaison d'organes homologues argumente l'évolution", 18, MUTED, "end")
    s += footer("كل عقدة = حدث تطوري جديد → تنوّع نوعي بالانتقاء الطبيعي — الكتاب ص 141-160")
    save(path, s)


# ------------------------------------------------- 7) potentiel d'action

def di_pa(path: Path):
    s = svg_open("كمون العمل — المراحل الأربع لرسالة عصبية",
                 "Potentiel d'action — dépolarisation, repolarisation, hyperpolarisation")
    L, R = 200, W - 220
    oy = 560                      # 0 mV
    px_mV = 2.2                   # pixels par mV
    py_ms = (R - L) / 8.0         # 8 ms
    y = lambda mv: oy - mv * px_mV
    x = lambda ms: L + ms * py_ms

    # grille
    for mv in (-80, -60, -40, -20, 0, 20, 40):
        s += line(L, y(mv), R, y(mv), MUTED, 1, 0.18)
        s += txt(L - 18, y(mv) + 7, f"{mv:+d} mV" if mv else "0 mV", 19, MUTED, "end")
    for ms in range(0, 9, 2):
        s += line(x(ms), 220, x(ms), 800, MUTED, 1, 0.15)
        s += txt(x(ms), 824, f"{ms} ms", 19, MUTED, "middle")
    s += line(L, y(-90), L, y(40), MUTED, 2, 0.55)
    s += line(L, y(0), R, y(0), MUTED, 2, 0.55)

    # seuil et repos
    s += line(L, y(-50), R, y(-50), WARNING, 2, 0.55, "10 8")
    s += txt(R - 20, y(-50) - 14, "العتبة −50 mV", 22, WARNING, "end", 700)
    s += line(L, y(-70), R, y(-70), SECONDARY, 2, 0.55, "10 8")
    s += txt(R - 20, y(-70) - 14, "كمون الراحة −70 mV", 22, SECONDARY, "end", 700)

    # courbe PA : repos → dépola (+30) → repola → hyper (−80) → retour
    pts = [(0, -70), (1.2, -70), (1.45, -50), (1.8, 20), (2.0, 30), (2.5, 5),
           (3.1, -50), (3.8, -78), (4.6, -80), (5.6, -73), (7.6, -70), (8.0, -70)]
    pts = [(x(ms), y(mv)) for ms, mv in pts]
    s += path_smooth(pts, PRIMARY, 6)

    # zones colorées — صفّان متناوبان لتفادي التزاحم
    zones = [(1.2, 2.0, "1 · نزع الاستقطاب", DANGER, "فتح قنوات Na⁺ — دخول Na⁺", 245),
             (2.0, 3.3, "2 · إعادة الاستقطاب", TERTIARY, "خروج K⁺ عبر قنواته", 315),
             (3.3, 5.2, "3 · فرط استقطاب", SECONDARY, "خروج زائد لـ K⁺", 245),
             (5.2, 8.0, "4 · العودة للراحة", MUTED, "مضخة Na⁺/K⁺ تستعيد التدرّج", 315)]
    for d1, d2, lab, col, desc, ly in zones:
        s += line(x(d1), 210, x(d1), 790, col, 1.5, 0.35)
        s += txt(x((d1 + d2) / 2), ly, lab, 24, col, "middle", 700)
        s += txt(x((d1 + d2) / 2), ly + 30, desc, 18, MUTED, "middle")

    # pic +30
    s += circle(x(2.0), y(30), 9, DANGER)
    s += txt(x(2.0) + 16, y(30) - 18, "‎+30 mV", 23, DANGER, "start", 700)

    # encadré loi tout ou rien
    s += box(W - 860, 860, 770, 92, SURFACE, PRIMARY, 14, 2, 0.95)
    s += txt(W - 120, 896, "قانون الكل أو لا شيء: دون العتبة لا رسالة؛ بلوغها يعطي كموناً كاملاً", 19, TEXT, "end")
    s += txt(W - 120, 928, "شدة المنبّه تُرمَّز بتردّد الكمونات لا بسعتها", 20, WARNING, "end")
    s += footer("قيم مطابقة لتسجيلات الكتاب المدرسي ص 168-172 — وحدات mV و ms")
    save(path, s)


# ------------------------------------------------- 8) baroréflexe (PA)

def di_baro(path: Path):
    s = svg_open("تنظيم الضغط الدموي — المنعكس الضاغط في حلقة مغلقة",
                 "Régulation de la pression artérielle — baroréflexe en boucle fermée")
    # centre
    s += circle(1150, 520, 120, SURFACE, NEURO, 5)
    s += txt(1150, 505, "المركز التنظيمي", 26, TEXT, "middle", 700)
    s += txt(1150, 540, "البصلة الدماغية", 22, NEURO, "middle")
    s += txt(1150, 568, "Bulbe rachidien", 17, MUTED, "middle")

    # récepteurs (haut)
    s += box(1460, 250, 380, 110, SURFACE, PRIMARY, 16, 3, 0.97)
    s += txt(1650, 296, "المستقبلات الضاغطة", 26, TEXT, "middle", 700)
    s += txt(1650, 330, "الجيوب السباتية + قوس الأبهر", 20, PRIMARY, "middle")

    # cœur (bas droit)
    s += box(1500, 700, 340, 150, SURFACE, MUSCLE, 16, 3, 0.97)
    s += txt(1670, 748, "القلب", 27, TEXT, "middle", 700)
    s += txt(1670, 780, "تواتر + قوة التقلّص", 20, MUSCLE, "middle")

    # vaisseaux (bas gauche)
    s += box(760, 700, 360, 150, SURFACE, SECONDARY, 16, 3, 0.97)
    s += txt(940, 748, "الأوعية الدموية", 27, TEXT, "middle", 700)
    s += txt(940, 780, "تضيّق / توسّع (تقبّض وعائي)", 20, SECONDARY, "middle")

    # paramètre régulé (gauche)
    s += box(240, 440, 360, 160, SURFACE, WARNING, 16, 3, 0.97)
    s += txt(420, 496, "الضغط الدموي", 28, TEXT, "middle", 700)
    s += txt(420, 532, "Pression artérielle", 19, MUTED, "middle")
    s += txt(420, 570, "‏≈ 120/80 mmHg", 22, WARNING, "middle", 600)

    # flèches récepteurs → centre
    s += arrow(1520, 360, 1240, 470, PRIMARY, "f-cyan", 5)
    s += txt(1340, 344, "عصب حسي (رسالة عصبية)", 19, PRIMARY, "middle")
    # centre → cœur
    s += arrow(1250, 600, 1560, 700, MUSCLE, "f-red", 5)
    s += txt(1420, 585, "عصب محرك", 19, MUSCLE, "middle")
    # centre → vaisseaux
    s += arrow(1050, 600, 950, 700, SECONDARY, "f-green", 5)
    s += txt(900, 660, "تعصيب ودّي", 19, SECONDARY, "middle")
    # cœur + vaisseaux → PA (لا تتقاطع: القلب ← الحافة اليمنى، الأوعية ← الحافة السفلية)
    s += arrow(1500, 745, 612, 560, WARNING, "f-amber", 5)
    s += arrow(940, 700, 420, 612, WARNING, "f-amber", 5)
    s += txt(950, 588, "النتيجة: قيمة الضغط", 20, WARNING, "middle")
    # PA → récepteurs (rétroaction) — مسار مكسور فوق الصناديق
    s += line(600, 520, 700, 520, TEXT, 5, 0.85)
    s += line(700, 520, 700, 215, TEXT, 5, 0.85)
    s += line(700, 215, 1600, 215, TEXT, 5, 0.85)
    s += arrow(1600, 215, 1600, 242, TEXT, "f-white", 5)
    s += txt(1150, 198, "رجوع سالب (rétroaction négative): أي انحراف عن القيمة المرجعية يُصحَّح", 22, TEXT, "middle", 600)

    # scénarios
    s += box(240, 700, 430, 150, SURFACE, DANGER, 14, 2, 0.95)
    s += txt(455, 742, "ارتفاع الضغط ↑", 24, DANGER, "middle", 700)
    s += txt(455, 774, "توسيع الأوعية + إبطاء القلب", 20, TEXT, "middle")
    s += txt(455, 802, "→ ينخفض الضغط إلى القيمة المرجعية", 19, MUTED, "middle")
    s += box(240, 240, 430, 150, SURFACE, SECONDARY, 14, 2, 0.95)
    s += txt(455, 282, "انخفاض الضغط ↓", 24, SECONDARY, "middle", 700)
    s += txt(455, 314, "تضييق الأوعية + تسريع القلب", 20, TEXT, "middle")
    s += txt(455, 342, "→ يرتفع الضغط إلى القيمة المرجعية", 19, MUTED, "middle")
    s += footer("منطق التنظيم: قيمة مرجعية + مستقبلات + مركز + رجوع سالب — الكتاب ص 227-248")
    save(path, s)


# ------------------------------------------------- 9) réponse à deux voies

def di_reponse(path: Path):
    s = svg_open("الاستجابة المناعية النوعية — المساران الخلطي والخلووي",
                 "Réponse immunitaire spécifique — voies humorale et cellulaire")
    # APC (haut)
    s += box(760, 210, 400, 150, SURFACE, PATHOGEN, 18, 3, 0.97)
    s += txt(960, 262, "خلية عارضة للمستضد", 27, TEXT, "middle", 700)
    s += txt(960, 296, "بلعم كبير يعرض الببتيد الغريب", 21, ANATOMY, "middle")
    s += txt(960, 330, "CMH-II + ببتيد ميكروبي", 19, PATHOGEN, "middle")

    # LT4 pivot
    s += circle(960, 540, 105, SURFACE, IMMUNITY, 5)
    s += txt(960, 528, "LT4", 32, TEXT, "middle", 800)
    s += txt(960, 566, "اللمفاوية المساعدة", 21, IMMUNITY, "middle")
    s += txt(960, 592, "تنشط وتتعدد", 18, MUTED, "middle")
    s += arrow(960, 362, 960, 430, IMMUNITY, "f-cyan", 5)
    s += txt(960, 404, "تعرّف مع CMH-II", 20, IMMUNITY, "middle")

    # voie humorale (droite)
    s += txt(1620, 428, "المسار الخلطي (Humorale)", 26, PRIMARY, "middle", 700)
    s += circle(1400, 540, 72, SURFACE, SECONDARY, 4)
    s += txt(1400, 534, "LB", 28, TEXT, "middle", 800)
    s += txt(1400, 566, "لمفاوية B", 18, SECONDARY, "middle")
    s += arrow(1075, 540, 1320, 540, PRIMARY, "f-cyan", 5)
    s += txt(1198, 520, "إنترلوكينات IL-2", 20, WARNING, "middle")
    s += box(1560, 470, 300, 140, SURFACE, PRIMARY, 16, 3, 0.97)
    s += txt(1710, 522, "بلازموسيت", 26, TEXT, "middle", 700)
    s += txt(1710, 556, "مصنع أجسام مضادة", 20, PRIMARY, "middle")
    s += arrow(1478, 540, 1550, 540, PRIMARY, "f-cyan", 5)
    s += box(1380, 720, 480, 150, SURFACE, PRIMARY, 16, 3, 0.97)
    s += txt(1620, 770, "أجسام مضادة (IgG)", 26, TEXT, "middle", 700)
    s += txt(1620, 806, "تُحيّد المستضدات وتشكّل معقدات مناعية", 20, PRIMARY, "middle")
    s += arrow(1710, 614, 1660, 714, PRIMARY, "f-cyan", 5)
    s += txt(1580, 672, "إفراز", 19, MUTED, "middle")

    # voie cellulaire (gauche)
    s += txt(340, 428, "المسار الخلووي (Cellulaire)", 26, TERTIARY, "middle", 700)
    s += circle(540, 540, 72, SURFACE, TERTIARY, 4)
    s += txt(540, 534, "LT8", 28, TEXT, "middle", 800)
    s += txt(540, 566, "لمفاوية قاتلة", 18, TERTIARY, "middle")
    s += arrow(845, 540, 622, 540, TERTIARY, "f-violet", 5)
    s += txt(732, 520, "إنترلوكينات IL-2", 20, WARNING, "middle")
    s += box(120, 470, 300, 140, SURFACE, TERTIARY, 16, 3, 0.97)
    s += txt(270, 522, "LTc مفعّلة", 26, TEXT, "middle", 700)
    s += txt(270, 556, "تميّز عبر CMH-I", 19, TERTIARY, "middle")
    s += arrow(466, 540, 428, 540, TERTIARY, "f-violet", 5)
    s += box(180, 720, 440, 150, SURFACE, TERTIARY, 16, 3, 0.97)
    s += txt(400, 768, "تحلل الخلية المصابة", 26, TEXT, "middle", 700)
    s += txt(400, 804, "ثقوب البرفورين ← تحلل الخلية (lyse)", 20, TERTIARY, "middle")
    s += arrow(310, 614, 370, 714, TERTIARY, "f-violet", 5)
    s += txt(256, 672, "هجوم موجّه", 19, MUTED, "middle")

    # cellule infectée (cible, bas centre)
    s += box(700, 850, 520, 120, SURFACE, DANGER, 16, 3, 0.95)
    s += txt(960, 896, "الخلية المصابة بالفيروس", 25, TEXT, "middle", 700)
    s += txt(960, 930, "Cellule infectée — CMH-I يعرض ببتيداً فيروسياً", 19, DANGER, "middle")
    s += arrow(625, 812, 696, 862, TERTIARY, "f-violet", 4)
    s += arrow(1430, 870, 1224, 884, PRIMARY, "f-cyan", 4)
    s += txt(1330, 846, "تثبيط الانتشار", 18, PRIMARY, "middle")

    s += footer("LT4 = خلية محورية: بدونها لا مسارَين — وهو بالضبط ما يدمّره VIH (انظر مخطط الدورة) — الكتاب ص 306-326")
    save(path, s)


# ------------------------------------------------- 10) cycle du VIH

def di_vih(path: Path):
    s = svg_open("دورة VIH داخل الخلية الهدف",
                 "Cycle du VIH — fixation CD4, transcriptase inverse, provirus, bourgeonnement")
    # cellule LT4 au centre (r=280 لتوسيع مساحة المحطات السفلية)
    s += circle(960, 540, 280, SURFACE, IMMUNITY, 5)
    s += circle(960, 540, 225, "none", IMMUNITY, 2, 0.5)
    s += circle(1040, 505, 82, "none", PRIMARY, 3)
    s += txt(1040, 513, "النواة", 22, PRIMARY, "middle", 700)
    s += txt(960, 650, "اللمفاوية T4 (CD4)", 30, TEXT, "middle", 800)
    s += txt(960, 686, "الخلية الهدف — Cellule cible", 19, MUTED, "middle")
    # récepteurs CD4 sur la membrane
    for ang in (150, 120, 60, 30):
        rad = math.radians(ang)
        rx, ry = 960 + 280 * math.cos(rad), 540 - 280 * math.sin(rad)
        s += line(rx - 17 * math.cos(rad), ry + 17 * math.sin(rad), rx + 24 * math.cos(rad), ry - 24 * math.sin(rad), IMMUNITY, 5)
    s += txt(770, 296, "مستقبل CD4", 21, IMMUNITY, "end", 600)

    steps = [
        (1700, 260, "1 · التثبّت", "gp120 يرتبط بـ CD4", PATHOGEN),
        (1580, 620, "2 · الاندماج والدخول", "الغلاف يندمج بالغشاء — تحرير ARN", PATHOGEN),
        (1300, 820, "3 · النسخ العكسي", "الإنزيم transcriptase inverse: ARN ← ADN", WARNING),
        (830, 880, "4 · التكامل (البروفيروس)", "ADN الفيروسي يدخل النواة ويتكامل", DANGER),
        (420, 820, "5 · النسخ والترجمة", "ADN الخلية تنسخ ARNm فيروسياً ← بروتينات", TERTIARY),
        (330, 620, "6 · التجميع", "تجميع القفيصة والبروتينات عند الغشاء", PRIMARY),
        (150, 300, "7 · التبرعم", "فيروسات جديدة تتبرعم — LT4 تتحلل", PATHOGEN),
    ]
    for x0, y0, lab, desc, col in steps:
        s += circle(x0, y0, 34, col)
        s += txt(x0, y0 + 10, lab.split(" · ")[0], 30, BG, "middle", 800)
        s += txt(x0, y0 - 56, lab.split(" · ")[1], 24, col, "middle", 700)
        s += txt(x0, y0 + 74, desc, 18, MUTED, "middle")

    # flèches du cycle
    seq = [(1700, 260), (1580, 620), (1300, 820), (830, 880), (420, 820), (330, 620), (150, 300)]
    for (ax, ay), (bx, by) in zip(seq, seq[1:]):
        dx, dy = bx - ax, by - ay
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        s += arrow(ax - 46 * ux, ay - 40 * uy, bx + 52 * ux, by - 46 * uy + 0, TEXT, "f-white", 4, True)
    s += txt(560, 200, "8 · الانتشار: فيروسات جديدة تصيب LT4 أخرى (SIDA)", 22, DANGER, "middle", 700)
    s += box(W - 640, 916, 580, 80, SURFACE, DANGER, 14, 2, 0.95)
    s += txt(W - 90, 948, "الحامل السليم: قد تمرّ سنوات قبل ظهور SIDA", 20, TEXT, "end")
    s += txt(W - 90, 978, "الوقاية: واقٍ · سرنجات معقّمة · فحص الدم قبل النقل", 19, SECONDARY, "end")
    s += footer("الفيروس رجعي (rétrovirus): ARN → ADN عكس الاتجاه المألوف — الوثيقة 5 من الكتاب ص 333")
    save(path, s)


# ------------------------------------------------------------------- main

DIAGRAMS = {
    "cycle-sexuel-feminin": (di_cycle, "humain/appareil-reproducteur-feminin/cycle-sexuel-feminin"),
    "contraception-methodes": (di_contraception, "humain/procreation/contraception-methodes"),
    "procreation-medicale": (di_pma, "humain/procreation/procreation-medicale"),
    "brassage-genetique": (di_brassage, "genetique/brassage-genetique"),
    "arbre-genealogique": (di_pedigree, "genetique/arbre-genealogique"),
    "arbre-phylogenetique": (di_phylo, "evolution/arbre-phylogenetique"),
    "potentiel-action": (di_pa, "humain/systeme-nerveux/potentiel-action"),
    "regulation-pression-arterielle": (di_baro, "humain/systeme-cardiovasculaire/regulation-pression-arterielle"),
    "reponse-immunitaire-deux-voies": (di_reponse, "humain/systeme-immunitaire/reponse-immunitaire-deux-voies"),
    "cycle-vih": (di_vih, "humain/systeme-immunitaire/cycle-vih"),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="générer un seul diagramme (clé)")
    args = ap.parse_args()
    print("[eduai v2.6] génération des diagrammes SVG :")
    for key, (fn, rel) in DIAGRAMS.items():
        if args.only and key != args.only:
            continue
        fn(ROOT / "library" / "svt" / rel / f"{key}.svg")


if __name__ == "__main__":
    main()
