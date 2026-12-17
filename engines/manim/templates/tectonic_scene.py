# -*- coding: utf-8 -*-
"""
قالب تكتونية الصفائح — نموذج مرجعي: التوسع المحيطي والشذوذ المغناطيسي.
استعمله لكل ظاهرة جيولوجية ممتدة: صفائح، ظهرات، اندساس، أمواج زلزالية.
العناصر من اليمين إلى اليسار (RTL) — نفس عقد قوالب process/diagram.
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402
from manim import *  # noqa: E402,F403


class TectonicSceneTemplate(EduaiScene):
    """
    نموذج: التوسع المحيطي (Expansion océanique) عند الظهرة —
    صهارة تصعد فتتباعد القشرة، والصخور تتبرّد مسجّلة قطبية
    المغناطيسية الأرضية لحظتها، فتظهر «شذوذات» متماثلة حول المحور.
    المدة التشغيلية المرجعية: ~35 ثانية.

    الترتيب العلمي حرفي — لا يجوز تغييره لأسباب جمالية:
    محور الظهرة (تصاعد الصهارة) ← تباعد القشرة صوب الجانبين ←
    شرائط مغناطيسية متماثلة (عادية/معكوسة) ← عمر القشرة يزداد بعيداً عن المحور.
    """

    def construct(self):
        title = self.title("التوسع المحيطي (Expansion océanique)",
                           color=THEME["geology"])
        self.play(Write(title), run_time=1.2)

        # ---------- المشهد: مقطع الظهرة ----------
        axis_x = 0.0
        crest = Triangle(color=THEME["primary"]).scale(0.55)
        crest.next_to(title, DOWN, buff=0.9)
        crest.set_fill(THEME["primary"], opacity=0.25)
        crest.move_to(crest.get_center() + DOWN * 0.15)

        magma_label = self.term_label("صهارة", "Magma",
                                      color=THEME["primary"])
        magma_label.next_to(crest, DOWN, buff=0.15).scale(0.72)
        self.play(FadeIn(crest, scale=0.6), FadeIn(magma_label), run_time=1.1)

        # ---------- لوحا القشرة: يتباعدان عن المحور ----------
        plate_w = 3.2
        plate_r = Rectangle(width=plate_w, height=0.62, color=THEME["raised"])
        plate_r.set_fill(THEME["raised"], opacity=0.6).stretch(1.0, 1.0)
        plate_l = plate_r.copy()
        plate_r.next_to(crest, RIGHT, buff=0.35).shift(UP * 0.55)
        plate_l.next_to(crest, LEFT, buff=0.35).shift(UP * 0.55)

        self.play(
            FadeIn(plate_r, shift=LEFT * 0.4),
            FadeIn(plate_l, shift=RIGHT * 0.4),
            run_time=1.2,
        )

        # ---------- الشرائط المغناطيسية المتماثلة ----------
        strip_w, strip_h = 0.52, 0.62
        polarities = [1, -1, 1, 1, -1, 1]   # عادية/معكوسة (مبسطة تعليمياً)
        strips_r = VGroup()
        strips_l = VGroup()
        for i, pol in enumerate(polarities):
            color = THEME["tertiary"] if pol > 0 else THEME["geology"]
            s_r = Rectangle(width=strip_w, height=strip_h)
            s_r.set_stroke(color, width=2.2).set_fill(color, opacity=0.42)
            s_r.move_to(plate_r.get_left() + RIGHT * (strip_w / 2 + 0.05
                                                      + i * strip_w))
            s_l = s_r.copy().reflect(about_line=Line(
                crest.get_center(), crest.get_center() + UP))
            strips_r.add(s_r)
            strips_l.add(s_l)

        self.play(LaggedStart(
            *[FadeIn(s, shift=UP * 0.25) for s in
              [x for pair in zip(strips_l, strips_r) for x in pair]],
            lag_ratio=0.12,
        ), run_time=2.2)

        # ---------- سهما التباعد ----------
        arrow_r = self.flow_arrow(crest.get_right(), plate_r.get_right(),
                                  color=THEME["primary"])
        arrow_l = self.flow_arrow(crest.get_left(), plate_l.get_left(),
                                  color=THEME["primary"])
        drift_label = self.term_label("تباعد الصفائح", "Divergence",
                                      color=THEME["primary"])
        drift_label.next_to(arrow_r, UP, buff=0.2).scale(0.68)

        self.play(GrowArrow(arrow_r), GrowArrow(arrow_l),
                  FadeIn(drift_label, shift=UP * 0.2), run_time=1.4)

        # ---------- التفسير: عمر القشرة يزداد بعيداً عن المحور ----------
        age_caption = self.term_label(
            "العمر يزداد بعيداً عن المحور",
            "Age de la croûte",
            color=THEME["geology"],
        )
        age_caption.next_to(strips_r, DOWN, buff=0.35).scale(0.7)
        brace = Brace(strips_r, DOWN, color=THEME["tertiary"], buff=0.12)
        brace.next_to(age_caption, DOWN, buff=0.1)

        self.play(FadeIn(age_caption), Create(brace), run_time=1.2)

        # ---------- حركة ختامية: نبض الظهرة وتباعد حي ----------
        self.play(
            crest.animate.scale(1.06),
            plate_r.animate.shift(RIGHT * 0.35),
            plate_l.animate.shift(LEFT * 0.35),
            run_time=1.6,
            rate_func=EASE_OUT_EXPO,
        )
        self.wait(0.8)

        # الخلاصة على شارة
        takeaway = self.term_label(
            "الظهرة تسجّل قطبية المغناطيسية",
            "Anomalies magnétiques",
            color=THEME["tertiary"],
        )
        takeaway.to_edge(DOWN, buff=0.4)
        self.play(FadeIn(takeaway, shift=UP * 0.3), run_time=1.0)
        self.wait(1.2)
