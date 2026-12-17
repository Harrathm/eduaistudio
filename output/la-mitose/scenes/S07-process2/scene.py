# -*- coding: utf-8 -*-
"""
S07 — Anaphase et télophase (Manim CE) — leçon « la-mitose », langue : fr (LTR)
=============================================================================
Cellule unique (point de vue 2D) dont les chromatides sœurs se séparent vers les
DEUX pôles opposés (anaphase), puis se déscondensent, forment deux noyaux et la
membrane se resserre jusqu'à deux cellules filles (télophase).

Rigueur scientifique (jamais modifiée pour l'esthétique) :
  - chaque pôle reçoit un jeu complet et identique de chromatides ;
  - les fibres du fuseau raccourcissent réellement (leur extrémité suit le
    centromère, elles ne « flottent » pas) ;
  - la déscondensation précède la formation des enveloppes nucléaires ;
  - la cellule mère est diploïde (2n = 46), chaque cellule fille l'est aussi.

Durée cible : 44.5 s à 30 ips = 1335 images (piste fr : 108 mots / 150 wpm).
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
CELL_R = 2.00
CELL_Y = 0.20
DAUGHTER_R = 1.05
DAUGHTER_DX = 0.95
POLE_X = 1.62
CHROM_Y = [0.98, 0.20, -0.58]
CHROM_H = 0.60
CHROM_W = 0.32
CAPTION_Y = -2.10
RAIL_Y = -3.05

GREEN = THEME["biology"]     # نطاق المشهد: علم الأحياء
CYAN = THEME["genetics"]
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


def squiggle(color, seed=0.0, length=0.48, amp=0.05, stroke=4.2):
    """خيط كروماتين غير متكثف."""
    n = 40
    pts = []
    for i in range(n):
        t = -length / 2 + length * i / (n - 1)
        y = amp * np.sin(8.5 * t + seed) * (0.6 + 0.4 * np.cos(4.5 * t + seed * 0.6))
        pts.append(np.array([t, y, 0.0]))
    m = VMobject()
    m.set_points_smoothly(pts)
    m.set_stroke(color, stroke, opacity=0.95)
    return m


def split_chromosome(color=CYAN, y=0.0):
    """صبغي متضاعف: شقيقتان (خطان متقاطعان) + سنترومير.

    يعيد (شقيقتان منفصلتان، السنترومير) — اللبنة التي تسمح بمحاكاة الانفصال
    الحقيقي للشقيقتين نحو قطبين متقابلين في الطور الانفصالي.
    """
    rod_l = Line([-CHROM_W / 2, -CHROM_H / 2, 0], [CHROM_W / 2, CHROM_H / 2, 0]).set_stroke(color, 7)
    rod_r = Line([CHROM_W / 2, -CHROM_H / 2, 0], [-CHROM_W / 2, CHROM_H / 2, 0]).set_stroke(color, 7)
    cent = Dot([0, 0, 0], radius=0.055, color=WARN)
    return rod_l, rod_r, cent


def rail_item(label, active):
    dot = Dot(radius=0.062, color=GREEN if active else MUTED)
    lab = fr(label, 18, TXT if active else MUTED)
    if not active:
        dot.set_opacity(0.35)
        lab.set_opacity(0.55)
    return VGroup(dot, lab).arrange(RIGHT, buff=0.10)


# ---------------------------------------------------------------- المشهد
class S07ProcessScene(EduaiScene):
    """S07 : Anaphase (séparation vers les pôles) puis télophase (2 cellules filles)."""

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
        title = self.title("Anaphase et télophase", font_size=40)
        subtitle = fr("séparation, puis deux noyaux", 22, MUTED)
        subtitle.next_to(title, DOWN, buff=0.10)

        self.beat(Write(title), run_time=1.3)
        self.beat(FadeIn(subtitle, shift=DOWN * 0.12), run_time=0.7)
        self.pause(0.4)

        # ------------------------------------------------------------ 2) شريط الأطوار (LTR)
        rail = VGroup(
            rail_item("Prophase", False),
            rail_item("Métaphase", False),
            rail_item("Anaphase", True),
            rail_item("Télophase", True),
        ).arrange(RIGHT, buff=0.62).move_to([0, RAIL_Y, 0])
        self.beat(FadeIn(rail, shift=UP * 0.08), run_time=0.9)

        # ------------------------------------------------------------ 3) الخلية في نهاية الميتافاز
        membrane = Circle(
            radius=CELL_R, stroke_color=GREEN, stroke_width=3.6,
            fill_color=SURF, fill_opacity=0.92,
        ).move_to([0, CELL_Y, 0])
        plate = DashedLine(
            [0, CELL_Y - CELL_R + 0.06, 0], [0, CELL_Y + CELL_R - 0.06, 0],
            dash_length=0.09, dashed_ratio=0.55,
        ).set_stroke(WARN, 2.2)
        pole_l = Dot([-POLE_X, CELL_Y, 0], radius=0.085, color=WARN)
        pole_r = Dot([POLE_X, CELL_Y, 0], radius=0.085, color=WARN)

        rods_l, rods_r, cents = VGroup(), VGroup(), VGroup()
        fibers = VGroup()
        for y in CHROM_Y:
            rl, rr, c = split_chromosome(y=y)
            rl.move_to([-CHROM_W / 4, y, 0])
            rr.move_to([CHROM_W / 4, y, 0])
            c.move_to([0, y, 0])
            rods_l.add(rl)
            rods_r.add(rr)
            cents.add(c)
            fibers.add(
                Line(pole_l.get_center(), rl.get_center(), buff=0.10).set_stroke(CYAN, 1.6, opacity=0.65),
                Line(pole_r.get_center(), rr.get_center(), buff=0.10).set_stroke(CYAN, 1.6, opacity=0.65),
            )

        self.beat(FadeIn(membrane, scale=0.97), run_time=0.8)
        self.beat(Create(plate), run_time=0.6)
        self.beat(
            FadeIn(pole_l, scale=0.6), FadeIn(pole_r, scale=0.6),
            LaggedStart(*[GrowFromCenter(c) for c in cents], lag_ratio=0.1),
            run_time=0.7,
        )
        self.beat(
            LaggedStart(*[FadeIn(r, shift=UP * 0.06) for r in list(rods_l) + list(rods_r)], lag_ratio=0.08),
            run_time=0.9,
        )
        self.beat(LaggedStart(*[Create(f) for f in fibers], lag_ratio=0.06), run_time=1.0)

        # لافتة الخلية الأم
        mother_tag = fr("Cellule mère · diploïde 2n = 46", 21, MUTED).move_to([0, 2.42, 0])
        self.beat(FadeIn(mother_tag, shift=DOWN * 0.08), run_time=0.9)
        self.pause(0.5)

        # ------------------------------------------------------------ 4) الطور الانفصالي
        self.caption_in("Les chromatides sœurs se séparent du centromère")
        self.beat(LaggedStart(*[
            Flash(c.get_center(), color=WARN, flash_radius=0.26,
                  line_length=0.09, num_lines=8) for c in cents
        ], lag_ratio=0.14), run_time=1.0)
        self.pause(0.6)

        # الشقيقتان تهاجران نحو القطبين المتقابلين، وكل خيط مغزل يقصر معهما
        sep_l, sep_r = [], []
        targets_l, targets_r = [], []
        for i, y in enumerate(CHROM_Y):
            tl = np.array([-1.18, y + 0.02 * (i - 1), 0])
            tr = np.array([1.18, y + 0.02 * (i - 1), 0])
            targets_l.append(tl)
            targets_r.append(tr)
            sep_l.append(rods_l[i].animate.move_to(tl).rotate(-0.28))
            sep_r.append(rods_r[i].animate.move_to(tr).rotate(0.28))

        cent_dots_l = VGroup(*[Dot([-0.10, y, 0], radius=0.045, color=WARN).set_opacity(0)
                               for y in CHROM_Y])
        cent_dots_r = VGroup(*[Dot([0.10, y, 0], radius=0.045, color=WARN).set_opacity(0)
                               for y in CHROM_Y])
        self.add(cent_dots_l, cent_dots_r)

        cent_moves = []
        for i in range(len(CHROM_Y)):
            cent_moves.append(cent_dots_l[i].animate.set_opacity(1).move_to(targets_l[i]))
            cent_moves.append(cent_dots_r[i].animate.set_opacity(1).move_to(targets_r[i]))

        fiber_moves = []
        for i, y in enumerate(CHROM_Y):
            fiber_moves.append(
                Transform(fibers[2 * i], Line(pole_l.get_center(), targets_l[i], buff=0.10)
                          .set_stroke(CYAN, 1.6, opacity=0.65)),
            )
            fiber_moves.append(
                Transform(fibers[2 * i + 1], Line(pole_r.get_center(), targets_r[i], buff=0.10)
                          .set_stroke(CYAN, 1.6, opacity=0.65)),
            )

        self.beat(
            FadeOut(cents, scale=0.6),
            *cent_moves,
            *sep_l, *sep_r, *fiber_moves,
            run_time=3.8,
        )

        # أسهم الاتجاه نحو القطبين (اتجاه الحركة العلمي: القطبان المتقابلان)
        arr_l = Arrow([-0.42, 1.62, 0], [-1.18, 1.62, 0], buff=0.02, stroke_width=4,
                      tip_length=0.15, color=ACCENT)
        arr_r = Arrow([0.42, 1.62, 0], [1.18, 1.62, 0], buff=0.02, stroke_width=4,
                      tip_length=0.15, color=ACCENT)
        self.beat(LaggedStart(Create(arr_l), Create(arr_r), lag_ratio=0.3), run_time=1.0)
        self.caption_in("Chaque pôle reçoit un jeu complet et identique de chromatides")

        jeu_l = fr("1 jeu complet", 17, GREEN).move_to([-1.18, -1.02, 0])
        jeu_r = fr("1 jeu complet", 17, GREEN).move_to([1.18, -1.02, 0])
        self.beat(FadeIn(jeu_l, shift=UP * 0.08), FadeIn(jeu_r, shift=UP * 0.08), run_time=0.9)
        self.pause(1.1)

        # ------------------------------------------------------------ 5) الطور النهائي
        self.beat(FadeOut(mother_tag, shift=UP * 0.2), run_time=0.6)

        # إزالة التكثف: كل شقيقة تتحول إلى خيط كروماتين
        decond = []
        for i, y in enumerate(CHROM_Y):
            for rod, tx in ((rods_l[i], -1.18), (rods_r[i], 1.18)):
                sq = squiggle(CYAN, seed=i * 2.1 + (0 if tx < 0 else 1.3))
                sq.move_to(rod.get_center())
                decond.append(ReplacementTransform(rod, sq))
        self.beat(LaggedStart(*decond, lag_ratio=0.07), run_time=2.8)
        self.caption_in("Télophase : les chromatides se déscondensent en chromatine")

        self.beat(
            FadeOut(fibers, scale=0.98),
            FadeOut(arr_l), FadeOut(arr_r),
            run_time=0.8,
        )
        self.pause(0.6)

        # ------------------------------------------------------------ 6) نواتان جديدتان
        nuc_l = Circle(radius=0.76, stroke_color=PRIMARY, stroke_width=2.4,
                       fill_color=RAISED, fill_opacity=0.45).move_to([-1.18, CELL_Y, 0])
        nuc_r = Circle(radius=0.76, stroke_color=PRIMARY, stroke_width=2.4,
                       fill_color=RAISED, fill_opacity=0.45).move_to([1.18, CELL_Y, 0])
        self.beat(
            LaggedStart(GrowFromCenter(nuc_l), GrowFromCenter(nuc_r), lag_ratio=0.25),
            FadeOut(jeu_l), FadeOut(jeu_r),
            run_time=1.8,
        )
        self.caption_in("Deux nouveaux noyaux se forment autour de chaque jeu")
        self.pause(0.8)

        # ------------------------------------------------------------ 7) انقسام السيتوبلازم
        cl_l = fr("Cellule fille · 2n = 46", 18, GREEN)
        cl_r = fr("Cellule fille · 2n = 46", 18, GREEN)

        pin_top = Arrow([0, CELL_Y + CELL_R + 0.16, 0], [0, CELL_Y + 1.30, 0],
                        buff=0.02, stroke_width=5, tip_length=0.16, color=ACCENT)
        pin_bot = Arrow([0, CELL_Y - CELL_R - 0.16, 0], [0, CELL_Y - 1.30, 0],
                        buff=0.02, stroke_width=5, tip_length=0.16, color=ACCENT)
        self.beat(LaggedStart(GrowArrow(pin_top), GrowArrow(pin_bot), lag_ratio=0.25), run_time=1.2)
        self.caption_in("La membrane se resserre pour partager la cellule en deux")
        self.pause(0.5)

        peanut = Union(
            Circle(radius=DAUGHTER_R, fill_color=SURF, fill_opacity=0.92,
                   stroke_color=GREEN, stroke_width=3.4).move_to([-DAUGHTER_DX, CELL_Y, 0]),
            Circle(radius=DAUGHTER_R, fill_color=SURF, fill_opacity=0.92,
                   stroke_color=GREEN, stroke_width=3.4).move_to([DAUGHTER_DX, CELL_Y, 0]),
        )
        peanut.set_fill(SURF, 0.92).set_stroke(GREEN, 3.4)
        self.beat(Transform(membrane, peanut), FadeOut(pin_top), FadeOut(pin_bot), run_time=2.2)
        self.pause(0.4)

        # ------------------------------------------------------------ 8) خليتان ابنتان
        d_l = Circle(radius=DAUGHTER_R, stroke_color=GREEN, stroke_width=3.4,
                     fill_color=SURF, fill_opacity=0.92).move_to([-DAUGHTER_DX, CELL_Y, 0])
        d_r = Circle(radius=DAUGHTER_R, stroke_color=GREEN, stroke_width=3.4,
                     fill_color=SURF, fill_opacity=0.92).move_to([DAUGHTER_DX, CELL_Y, 0])
        self.beat(
            FadeOut(membrane, scale=1.03),
            FadeIn(d_l, scale=0.96), FadeIn(d_r, scale=0.96),
            run_time=1.4,
        )
        self.caption_in("Deux cellules filles génétiquement identiques à la cellule mère")

        cl_l.move_to([-DAUGHTER_DX, -1.06, 0])
        cl_r.move_to([DAUGHTER_DX, -1.06, 0])
        self.beat(FadeIn(cl_l, shift=UP * 0.08), FadeIn(cl_r, shift=UP * 0.08), run_time=1.1)
        self.pause(1.0)

        # ------------------------------------------------------------ 9) التركيز النهائي
        self.beat(LaggedStart(
            self.emphasize(d_l, times=1.6), self.emphasize(d_r, times=1.6), lag_ratio=0.35,
        ), run_time=1.9)
        self.pause(1.0)
        self.caption_in("Chaque cellule attend le signal d'un nouveau cycle")
        self.pause(2.2)

        # ------------------------------------------------------------ 10) تسليم
        pad = TARGET - self._t - 0.8
        if pad > 0:
            self.pause(pad)
        print(f"[S07] authored={self._t:.2f}s  pad={max(pad, 0):.2f}s  total={self._t + 0.8:.2f}s")
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.8)
