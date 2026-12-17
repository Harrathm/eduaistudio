# -*- coding: utf-8 -*-
"""
S06 — تكوّن النطائف: من 2n إلى n (Manim CE, 40.5 ثانية @30fps)
==============================================================
المحرك: Manim CE 0.22.1 — الوحدة 4 (Scientific Animation Engine).
النمط: engines/manim/templates/process_scene.py (تسلسل خلوي RTL).

الدقة العلمية المفروضة (لا تُغيَّر لأي سبب جمالي):
    مشيجة نطفية (2n) --[تكاثر/انقسام خيطي]--> منصفة منوية I (2n)
    --[نمو]--> منصفة منوية II (n) --[نضج/ميوز]--> نطيفة (n)
    --[تمايز/تكوّن النطيفة]--> نطفة (Spermatozoïde, n)
الترتيب الزمني من اليمين إلى اليسار، والمدة الكلية للرحلة ≈ 74 يوماً (F08).
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "engines" / "manim"))

from manim import *  # noqa: F401,F403,E402
from eduai_style import EduaiScene, THEME, FONT_BODY, FONT_HEADING  # noqa: E402

config.frame_rate = 30

DURATION = 40.5   # مدة المشهد المقررة من الستوري بورد
FADE_OUT = 0.9


class S06ProcessScene(EduaiScene):
    """تكوّن النطائف: تسلسل 2n → n داخل جدار الأنبوب المنوي."""

    # ------------------------------------------------------------ أدوات محلية
    def cell(self, name: str, ploidy: str, color: str):
        """خلية دائرية صغيرة: الاسم في الوسط والصيغة الصبغية أسفله."""
        circle = Circle(radius=0.66, stroke_color=color, stroke_width=3.2,
                        fill_color=THEME["raised"], fill_opacity=0.92)
        label = Text(name, font=FONT_BODY, weight=BOLD,
                     color=THEME["text"], font_size=19)
        label.move_to(circle.get_center() + UP * 0.17)
        badge = Text(ploidy, font=FONT_BODY, color=color, font_size=18)
        badge.move_to(circle.get_center() + DOWN * 0.21)
        return VGroup(circle, label, badge)

    def stage(self, ar: str, fr: str, color: str):
        """تسمية المرحلة تحت السهم: عربي عريض + فرنسي صغير."""
        a = Text(ar, font=FONT_BODY, weight=BOLD, color=color, font_size=19)
        b = Text(fr, font=FONT_BODY, color=THEME["muted"], font_size=13)
        return VGroup(a, b).arrange(DOWN, buff=0.07)

    def phase_chip(self, num: int, ar: str, fr: str, color: str):
        """رقاقة مرحلة مرقّمة (1..4) على شريط المراحل السفلي."""
        badge = VGroup(
            Circle(radius=0.17, stroke_color=color, stroke_width=1.6,
                   fill_color=color, fill_opacity=0.18),
            Text(str(num), font=FONT_BODY, color=color, font_size=15),
        )
        txt = VGroup(
            Text(ar, font=FONT_BODY, weight=BOLD, color=THEME["text"], font_size=21),
            Text(fr, font=FONT_BODY, color=THEME["muted"], font_size=13),
        ).arrange(DOWN, buff=0.05)
        content = VGroup(badge, txt).arrange(LEFT, buff=0.22)
        return self.glass_card(content, color=color, width=3.0, padding=0.2)

    def ploidy_chip(self):
        """بطاقة 2n ← n: لحظة نزول الصيغة الصبغية عند الميوز I."""
        left = Text("2n", font=FONT_BODY, weight=BOLD,
                    color=THEME["genetics"], font_size=22)
        right = Text("n", font=FONT_BODY, weight=BOLD,
                     color=THEME["warning"], font_size=22)
        arrow = Arrow(ORIGIN, LEFT * 0.55, buff=0, stroke_width=3.2,
                      color=THEME["warning"],
                      max_tip_length_to_length_ratio=0.45)
        content = VGroup(left, arrow, right).arrange(LEFT, buff=0.18)
        return self.glass_card(content, color=THEME["warning"],
                               padding=0.16, width=2.0)

    # ------------------------------------------------------------ المشهد
    def construct(self):
        # ================= 1) العنوان =================
        title = self.title("تكوّن النطائف: من 2n إلى n",
                           color=THEME["genetics"], font_size=40)
        subtitle = Text("Spermatogenèse — من الأمشاج النطفية إلى النطيفة",
                        font=FONT_BODY, color=THEME["muted"], font_size=21)
        subtitle.next_to(title, DOWN, buff=0.12)
        self.play(Write(title), run_time=1.3)
        self.play(FadeIn(subtitle, shift=UP * 0.1), run_time=0.6)

        # ================= 2) جدار الأنبوب المنوي =================
        band = RoundedRectangle(corner_radius=0.28, width=13.4, height=2.75,
                                stroke_color=THEME["muted"], stroke_width=1.3,
                                fill_color=THEME["surface"], fill_opacity=0.55)
        band.move_to([0, 1.2, 0])
        band_label = Text("جدار الأنبوب المنوي (Tube séminifère)",
                          font=FONT_BODY, color=THEME["muted"], font_size=18)
        band_label.move_to([band.get_right()[0] - 2.15,
                            band.get_top()[1] - 0.26, 0])
        self.play(Create(band), run_time=0.8)
        self.play(FadeIn(band_label), run_time=0.5)

        # ================= 3) سلسلة الخلايا (RTL) =================
        specs = [
            ("مشيجة", "2n", THEME["genetics"]),
            ("منصفة I", "2n", THEME["genetics"]),
            ("منصفة II", "n", THEME["warning"]),
            ("نطيفة", "n", THEME["biology"]),
            ("نطفة", "n", THEME["secondary"]),
        ]
        cells = VGroup(*[self.cell(n, p, c) for n, p, c in specs])
        cells.arrange(LEFT, buff=1.5)          # أول عنصر في أقصى اليمين
        cells.move_to([0, 1.35, 0])
        self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in cells],
                              lag_ratio=0.3), run_time=2.8)

        # ================= 4) الأسهم بين المراحل =================
        arrows = VGroup()
        for a, b in zip(cells[:-1], cells[1:]):
            arrows.add(self.flow_arrow(a.get_left() + LEFT * 0.05,
                                       b.get_right() + RIGHT * 0.05,
                                       color=THEME["primary"]))
        self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.28),
                  run_time=2.4)

        # ================= 5) تسميات المراحل =================
        stage_labels = VGroup(
            self.stage("التكاثر", "Mitose", THEME["primary"]),
            self.stage("النضج I", "Méiose I", THEME["genetics"]),
            self.stage("النضج II", "Méiose II", THEME["genetics"]),
            self.stage("التمايز", "Spermiogenèse", THEME["secondary"]),
        )
        for label, arrow in zip(stage_labels, arrows):
            label.next_to(arrow, DOWN, buff=0.26)
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in stage_labels],
                              lag_ratio=0.25), run_time=2.4)

        # ================= 6) النمو: تضخم المنصفة I =================
        growth_label = Text("النمو (Croissance)", font=FONT_BODY, weight=BOLD,
                            color=THEME["warning"], font_size=18)
        growth_label.move_to([cells[1].get_center()[0], 2.32, 0])
        grown = cells[1].copy().scale(1.16)
        grown.move_to(cells[1].get_center())
        self.play(
            Transform(cells[1], grown),
            FadeIn(growth_label, shift=DOWN * 0.1),
            run_time=1.4,
        )

        # ================= 7) لحظة نزول الصيغة إلى n =================
        self.play(self.emphasize(cells[2], times=1.3))
        chip = self.ploidy_chip()
        chip.move_to([arrows[1].get_center()[0], 2.32, 0])
        self.play(FadeIn(chip, scale=0.85), run_time=0.9)

        # ================= 8) علامة 74 يوماً (F08) =================
        y_span = -0.48
        span = VGroup(
            Line([cells.get_left()[0], y_span, 0],
                 [cells.get_right()[0], y_span, 0],
                 color=THEME["muted"], stroke_width=1.6),
            Line([cells.get_left()[0], y_span, 0],
                 [cells.get_left()[0], y_span + 0.18, 0],
                 color=THEME["muted"], stroke_width=1.6),
            Line([cells.get_right()[0], y_span, 0],
                 [cells.get_right()[0], y_span + 0.18, 0],
                 color=THEME["muted"], stroke_width=1.6),
        )
        duration_label = VGroup(
            Text("≈ 74 يوماً", font=FONT_BODY, weight=BOLD,
                 color=THEME["secondary"], font_size=28),
            Text("مدة تكوّن النطيفة كاملة", font=FONT_BODY,
                 color=THEME["muted"], font_size=15),
        ).arrange(DOWN, buff=0.06).next_to(span, DOWN, buff=0.16)
        self.play(Create(span), run_time=1.1)
        self.play(FadeIn(duration_label, shift=UP * 0.1), run_time=0.8)

        # ================= 9) شريط المراحل الأربع =================
        phases = VGroup(
            self.phase_chip(1, "التكاثر", "Multiplication", THEME["primary"]),
            self.phase_chip(2, "النمو", "Croissance", THEME["warning"]),
            self.phase_chip(3, "النضج", "Maturation", THEME["genetics"]),
            self.phase_chip(4, "التمايز", "Différenciation", THEME["secondary"]),
        )
        phases.arrange(LEFT, buff=0.3)         # RTL
        phases.move_to([0, -2.6, 0])
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in phases],
                              lag_ratio=0.22), run_time=2.4)

        # ================= 10) إبراز كل مرحلة بالتتابع =================
        for chip_i, arrow in zip(phases, arrows):
            self.play(
                chip_i[0].animate.set_stroke(width=2.6),
                Indicate(arrow, color=THEME["secondary"], scale_factor=1.25),
                run_time=1.2,
            )
            self.wait(0.4)

        # ================= 11) شروح المراحل (سطر واحد لكل مرحلة) =================
        texts = [
            "التكاثر: انقسامات خيطية تُضاعف الخلايا الأم",
            "النمو: نمو الخلية وتركيب ADN قبل الانقسام",
            "النضج: انقسامان اختزاليان يخفضان الصيغة إلى n",
            "التمايز: تحوّل النطيفة إلى نطفة (Spermatozoïde)",
        ]
        caption = Text(texts[0], font=FONT_BODY, color=THEME["text"], font_size=24)
        caption.move_to([0, -1.72, 0])
        self.play(FadeIn(caption, shift=UP * 0.12), run_time=0.5)
        self.wait(1.3)
        for i in range(1, 4):
            new_caption = Text(texts[i], font=FONT_BODY,
                               color=THEME["text"], font_size=24)
            new_caption.move_to([0, -1.72, 0])
            self.play(ReplacementTransform(caption, new_caption),
                      run_time=0.5)
            caption = new_caption
            self.wait(1.3)
        self.play(FadeOut(caption), run_time=0.4)

        # ================= 12) خاتمة المشهد =================
        sertoli = Text("تحت إشراف خلايا سيرتولي (Cellules de Sertoli)",
                       font=FONT_BODY, color=THEME["muted"], font_size=18)
        sertoli.move_to([-4.5, -3.52, 0])
        recap_content = Text("النتيجة: نطائف أحادية الصيغة (n)",
                             font=FONT_BODY, weight=BOLD,
                             color=THEME["secondary"], font_size=21)
        recap = self.glass_card(recap_content, color=THEME["secondary"],
                                padding=0.18)
        recap.move_to([3.1, -3.52, 0])
        self.play(FadeIn(sertoli), run_time=0.6)
        self.play(FadeIn(recap, scale=0.9), run_time=0.9)

        # ================= 13) المدة الفعلية =================
        tail = DURATION - FADE_OUT - self.renderer.time
        if tail > 0.02:
            self.wait(tail)
        print(f"[S06] content ends at {self.renderer.time:.2f}s "
              f"(tail {max(tail, 0):.2f}s)")
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=FADE_OUT)
        print(f"[S06] total scene time = {self.renderer.time:.2f}s")
