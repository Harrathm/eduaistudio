# -*- coding: utf-8 -*-
"""
S06 — Prophase et métaphase (Manim CE) — leçon « la-mitose », langue : fr (LTR)
=============================================================================
Quatre panneaux chronologiques de GAUCHE à DROITE (sens de lecture LTR) :
  1. Condensation de la chromatine en chromosomes à deux chromatides sœurs
  2. Fragmentation de l'enveloppe nucléaire + formation du fuseau mitotique
  3. Alignement des chromosomes sur la plaque équatoriale
  4. Attachement des fibres du fuseau à chaque centromère (point de contrôle)

Rigueur scientifique : l'ordre des étapes et le sens du mouvement ne sont jamais
modifiés pour des raisons esthétiques. Aucune couleur en dur : tout vient de THEME.

Durée cible : 44.5 s à 30 ips = 1335 images (piste fr : 107 mots / 150 wpm).
Le compteur `self._t` totalise les run_time + wait ; l'attente finale est calculée
pour que le rendu fasse exactement TARGET secondes.
"""
import pathlib
import sys

# المسار: output/<slug>/scenes/Sxx/scene.py → الاستوديو (parents[4]) / engines / manim
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))

from manim import *  # noqa: E402,F403
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402

config.frame_rate = 30

TARGET = 44.5

# ---------------------------------------------------------------- ثوابت التخطيط
R = 1.15                 # نصف قطر الخلية في كل لوحة
CY = 0.30                # مركز اللوحات عمودياً
CXS = [-4.98, -1.56, 1.56, 4.98]   # مراكز اللوحات الأربع، من اليسار إلى اليمين
CAPTION_Y = -2.15
SUMMARY_Y = -2.95

CYAN = THEME["genetics"]     # نطاق المشهد: الوراثة
ACCENT = THEME["secondary"]
WARN = THEME["warning"]
MUTED = THEME["muted"]
TXT = THEME["text"]
SURF = THEME["surface"]
RAISED = THEME["raised"]
PRIMARY = THEME["primary"]


# ---------------------------------------------------------------- أدوات الرسم
def fr(text, size=24, color=None, bold=False, heading=False):
    """نص فرنسي بخطوط الهوية (Cairo للعناوين، Tajawal للمتون)."""
    return Text(
        text,
        font=FONT_HEADING if heading else FONT_BODY,
        weight=BOLD if bold else NORMAL,
        color=color or TXT,
        font_size=size,
    )


def squiggle(color, seed=0.0, length=0.55, amp=0.055, stroke=4.5):
    """خيط كروماتين متعرج (تمثيل تخطيطي للكروماتين غير المتكثف)."""
    n = 44
    pts = []
    for i in range(n):
        t = -length / 2 + length * i / (n - 1)
        y = amp * np.sin(8.0 * t + seed) * (0.6 + 0.4 * np.cos(4.0 * t + seed * 0.7))
        pts.append(np.array([t, y, 0.0]))
    m = VMobject()
    m.set_points_smoothly(pts)
    m.set_stroke(color, stroke, opacity=0.95)
    return m


def chromosome(color, h=0.46, w=0.26, sw=6.5, cent=None):
    """صبغي بشكل X: شقيقتان متصلتان عند السنترومير (نقطة ملوّنة)."""
    a = Line([-w / 2, -h / 2, 0], [w / 2, h / 2, 0]).set_stroke(color, sw)
    b = Line([w / 2, -h / 2, 0], [-w / 2, h / 2, 0]).set_stroke(color, sw)
    c = Dot([0, 0, 0], radius=0.045, color=cent or WARN)
    return VGroup(a, b, c)


def membrane(cx, color=CYAN):
    return Circle(
        radius=R, stroke_color=color, stroke_width=3.4,
        fill_color=SURF, fill_opacity=0.92,
    ).move_to([cx, CY, 0])


def nucleus(cx, radius=0.74):
    return Circle(
        radius=radius, stroke_color=PRIMARY, stroke_width=2.2,
        fill_color=RAISED, fill_opacity=0.8,
    ).move_to([cx, CY, 0])


def chromatin_set(cx, color, seed=0.0):
    offs = [(-0.20, 0.20), (0.15, 0.01), (-0.02, -0.24)]
    g = VGroup()
    for i, (dx, dy) in enumerate(offs):
        s = squiggle(color, seed=seed + i * 2.3, length=0.62, amp=0.075)
        s.move_to([cx + dx, CY + dy, 0])
        g.add(s)
    return g


SCATTER = [(-0.20, 0.20), (0.16, 0.00), (-0.02, -0.24)]
ALIGNED = [(0.0, 0.58), (0.0, 0.00), (0.0, -0.58)]
ALIGN_ANGLES = [0.0, 0.10, -0.08]
ALIGN_SIZE = dict(h=0.36, w=0.22, sw=6.0)   # مقاس أصغر حتى تبقى الصبغيات منفصلة على الصفيحة


def chromosomes_at(cx, positions, color=CYAN, h=0.46, w=0.26, sw=6.5, angles=None):
    g = VGroup()
    for i, (dx, dy) in enumerate(positions):
        c = chromosome(color, h=h, w=w, sw=sw)
        c.rotate(angles[i] if angles else 0)
        c.move_to([cx + dx, CY + dy, 0])
        g.add(c)
    return g


def envelope_fragments(cx, radius=0.74, pieces=8, color=None):
    g = VGroup()
    for i in range(pieces):
        a0 = i * TAU / pieces + 0.06
        arc = Arc(
            radius=radius, start_angle=a0, angle=TAU / pieces * 0.80,
            arc_center=[cx, CY, 0],
        ).set_stroke(color or PRIMARY, 2.4)
        g.add(arc)
    return g


def plate_line(cx, color=None):
    return DashedLine(
        [cx, CY - R + 0.06, 0], [cx, CY + R - 0.06, 0],
        dash_length=0.085, dashed_ratio=0.55,
    ).set_stroke(color or WARN, 2.4).set_z_index(0.3)


def pole_dot(cx, side):
    return Dot([cx + side * (R - 0.18), CY, 0], radius=0.075, color=WARN).set_z_index(0.7)


def phase_tag(text, xc, width, color):
    line = Line([xc - width / 2, 0, 0], [xc + width / 2, 0, 0]).set_stroke(color, 1.6, opacity=0.75)
    label = fr(text, 17, color, bold=True).next_to(line, UP, buff=0.07)
    return VGroup(line, label)


# ---------------------------------------------------------------- المشهد
class S06ProcessScene(EduaiScene):
    """S06 : Prophase (condensation, enveloppe, fuseau) puis Métaphase (alignement)."""

    def setup(self):
        super().setup()
        self._t = 0.0
        self._caption = None

    # -- أدوات زمنية: تضمن مطابقة المدة المستهدفة
    def beat(self, *anims, run_time=1.0, **kwargs):
        self.play(*anims, run_time=run_time, **kwargs)
        self._t += run_time

    def pause(self, t):
        self.wait(t)
        self._t += t

    def caption_in(self, text, color=None, size=26):
        new = fr(text, size, color or TXT).move_to([0, CAPTION_Y, 0])
        if self._caption is None:
            self.beat(FadeIn(new, shift=UP * 0.12), run_time=0.70)
        else:
            self.play(FadeOut(self._caption, shift=UP * 0.08), run_time=0.28)
            self.play(FadeIn(new, shift=UP * 0.12), run_time=0.52)
            self._t += 0.80
        self._caption = new
        return new

    def construct(self):
        # ------------------------------------------------------------ 1) العنوان
        title = self.title("Prophase et métaphase", font_size=40)
        subtitle = fr("condensation, puis alignement", 22, MUTED)
        subtitle.next_to(title, DOWN, buff=0.10)

        self.beat(Write(title), run_time=1.3)
        self.beat(FadeIn(subtitle, shift=DOWN * 0.12), run_time=0.7)
        self.pause(0.4)

        # ------------------------------------------------------------ 2) اللوحات الأربع
        panels = VGroup()
        nucleuses = []
        chromatins = []
        for idx, cx in enumerate(CXS):
            p = VGroup(membrane(cx))
            if idx < 2:                       # طور التمهيد: نواة + كروماتين
                ncl = nucleus(cx)
                ch = chromatin_set(cx, CYAN, seed=idx * 3.1)
                p.add(ncl, ch)
                nucleuses.append(ncl)
                chromatins.append(ch)
            else:                             # الميتافاز: صبغيات متكثفة مبعثرة
                chs = chromosomes_at(cx, SCATTER, **ALIGN_SIZE)
                chs.set_z_index(0.5)
                p.add(chs)
            panels.add(p)

        self.beat(
            LaggedStart(*[FadeIn(p, scale=0.90) for p in panels], lag_ratio=0.28),
            run_time=2.4,
        )

        # أسهم التسلسل: من اليسار إلى اليمين (LTR)
        arrows = VGroup()
        for a, b in zip(CXS[:-1], CXS[1:]):
            arrows.add(
                Arrow(
                    [a + R + 0.06, CY, 0], [b - R - 0.06, CY, 0],
                    buff=0.02, stroke_width=4, tip_length=0.16,
                    max_tip_length_to_length_ratio=0.4, color=PRIMARY,
                )
            )
        self.beat(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.3), run_time=1.2)

        # تسميات اللوحات
        label_texts = ["1. Condensation", "2. Enveloppe nucléaire",
                       "3. Plaque équatoriale", "4. Fibres du fuseau"]
        labels = VGroup()
        for cx, txt in zip(CXS, label_texts):
            labels.add(fr(txt, 19, MUTED).move_to([cx, -1.14, 0]))
        self.beat(LaggedStart(*[FadeIn(l, shift=UP * 0.10) for l in labels], lag_ratio=0.2),
                  run_time=1.2)

        # شريطا الطور فوق اللوحات: PROPHASE (1–2) / MÉTAPHASE (3–4)
        tag_p = phase_tag("PROPHASE", (CXS[0] + CXS[1]) / 2, 5.6, CYAN)
        tag_m = phase_tag("MÉTAPHASE", (CXS[2] + CXS[3]) / 2, 5.6, ACCENT)
        tag_p.move_to([(CXS[0] + CXS[1]) / 2, 1.92, 0])
        tag_m.move_to([(CXS[2] + CXS[3]) / 2, 1.92, 0])
        self.beat(LaggedStart(FadeIn(tag_p, shift=DOWN * 0.08),
                              FadeIn(tag_m, shift=DOWN * 0.08), lag_ratio=0.3), run_time=1.0)
        self.pause(0.5)

        # مؤشر اللوحة النشطة (يُشير إلى موضع التسلسل الحالي)
        focus = SurroundingRectangle(panels[0][0], color=ACCENT, buff=0.10, stroke_width=2.0)
        self.beat(FadeIn(focus), run_time=0.6)
        self.beat(Flash(panels[0][1].get_center(), color=ACCENT,
                        flash_radius=0.55, line_length=0.10, num_lines=10), run_time=0.8)

        # ------------------------------------------------------------ 3) اللوحة 1 — التكثف
        chroms1 = chromosomes_at(CXS[0], SCATTER)
        chroms2 = chromosomes_at(CXS[1], SCATTER)
        self.beat(
            FadeOut(chromatins[0], scale=0.5),
            FadeOut(chromatins[1], scale=0.5),
            LaggedStart(*[GrowFromCenter(c) for c in chroms1], lag_ratio=0.18),
            LaggedStart(*[GrowFromCenter(c) for c in chroms2], lag_ratio=0.18),
            run_time=2.4,
        )
        self.caption_in("La chromatine se condense en chromosomes visibles")
        self.pause(0.7)

        # ------------------------------------------------------------ 4) اللوحة 2 — الغلاف + المغزل
        self.beat(Transform(focus, SurroundingRectangle(panels[1][0], color=ACCENT,
                                                        buff=0.10, stroke_width=2.0)),
                  run_time=0.7)

        frag = envelope_fragments(CXS[1])
        self.beat(FadeIn(frag, scale=1.06), run_time=0.7)
        self.beat(
            *[f.animate.shift(
                (f.get_center() - np.array([CXS[1], CY, 0])) / np.linalg.norm(
                    f.get_center() - np.array([CXS[1], CY, 0])) * 0.40
            ).set_opacity(0.0) for f in frag],
            FadeOut(nucleuses[1], scale=0.85),
            run_time=1.2,
        )

        pl2, pr2 = pole_dot(CXS[1], -1), pole_dot(CXS[1], +1)
        fib2 = VGroup()
        for pole, sgn in ((pl2, 1), (pr2, -1)):
            for dy in (0.42, 0.0, -0.42):
                fib2.add(
                    Line(pole.get_center(), [CXS[1] + sgn * 0.40, CY + dy, 0], buff=0.09)
                    .set_stroke(MUTED, 1.7, opacity=0.7).set_z_index(0.4)
                )
        self.beat(
            FadeIn(pl2, scale=0.6), FadeIn(pr2, scale=0.6),
            LaggedStart(*[Create(f) for f in fib2], lag_ratio=0.12),
            run_time=2.0,
        )
        self.caption_in("L'enveloppe nucléaire se fragmente ; le fuseau se forme")
        self.pause(0.7)

        # ------------------------------------------------------------ 5) اللوحة 3 — الاصطفاف
        self.beat(Transform(focus, SurroundingRectangle(panels[2][0], color=ACCENT,
                                                        buff=0.10, stroke_width=2.0)),
                  run_time=0.7)

        chroms3 = panels[2][1]
        pol3l, pol3r = pole_dot(CXS[2], -1), pole_dot(CXS[2], +1)
        self.beat(FadeIn(pol3l, scale=0.6), FadeIn(pol3r, scale=0.6), run_time=0.5)
        self.beat(
            LaggedStart(*[
                c.animate.move_to([CXS[2], CY + dy, 0]).rotate(ang)
                for c, (_, dy), ang in zip(chroms3, ALIGNED, ALIGN_ANGLES)
            ], lag_ratio=0.18),
            run_time=2.4,
        )
        plate3 = plate_line(CXS[2])
        self.beat(Create(plate3), run_time=1.0)
        self.beat(self.emphasize(panels[2], times=1.8))
        self.caption_in("Les chromosomes s'alignent sur la plaque équatoriale")
        self.pause(0.7)

        # ------------------------------------------------------------ 6) اللوحة 4 — الارتباط
        self.beat(Transform(focus, SurroundingRectangle(panels[3][0], color=ACCENT,
                                                        buff=0.10, stroke_width=2.0)),
                  run_time=0.7)

        chroms4 = panels[3][1]
        pol4l, pol4r = pole_dot(CXS[3], -1), pole_dot(CXS[3], +1)
        self.beat(FadeIn(pol4l, scale=0.6), FadeIn(pol4r, scale=0.6), run_time=0.5)
        self.beat(
            LaggedStart(*[
                c.animate.move_to([CXS[3], CY + dy, 0]).rotate(ang)
                for c, (_, dy), ang in zip(chroms4, ALIGNED, ALIGN_ANGLES)
            ], lag_ratio=0.18),
            run_time=2.0,
        )
        plate4 = plate_line(CXS[3])
        fib4 = VGroup()
        for pole in (pol4l, pol4r):
            for c in chroms4:
                fib4.add(
                    Line(pole.get_center(), c.get_center(), buff=0.10)
                    .set_stroke(CYAN, 1.8, opacity=0.85).set_z_index(0.4)
                )
        self.beat(
            Create(plate4),
            LaggedStart(*[Create(f) for f in fib4], lag_ratio=0.10),
            run_time=2.2,
        )
        self.beat(LaggedStart(*[
            Flash(c.get_center(), color=WARN, flash_radius=0.24,
                  line_length=0.09, num_lines=8) for c in chroms4
        ], lag_ratio=0.14), run_time=1.0)
        self.caption_in("Les fibres du fuseau s'attachent à chaque centromère")
        self.pause(0.8)

        # ------------------------------------------------------------ 7) نقطة المراقبة
        check_dot = Dot([-3.95, CAPTION_Y + 0.02, 0], radius=0.075, color=WARN)
        check_txt = fr("Point de contrôle : tous les centromères sont attachés", 24, WARN)
        check_txt.move_to([0.10, CAPTION_Y, 0])
        if self._caption is not None:
            self.play(FadeOut(self._caption, shift=UP * 0.08), run_time=0.28)
            self._t += 0.28
        self.beat(FadeIn(check_dot, scale=1.4), FadeIn(check_txt, shift=UP * 0.10), run_time=1.2)
        self._caption = check_txt
        self.pause(1.4)

        # ------------------------------------------------------------ 8) خلاصة
        summary = fr("2n = 46 chromosomes par cellule · 2 chromatides sœurs par chromosome",
                     22, ACCENT).move_to([0, SUMMARY_Y, 0])
        self.beat(FadeIn(summary, shift=UP * 0.10), run_time=1.0)
        self.pause(1.0)
        self.beat(FadeOut(focus), run_time=0.6)

        # ------------------------------------------------------------ 9) احتفاظ وتسليم
        pad = TARGET - self._t - 0.8
        if pad > 0:
            self.pause(pad)
        print(f"[S06] authored={self._t:.2f}s  pad={max(pad, 0):.2f}s  total={self._t + 0.8:.2f}s")
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.8)
