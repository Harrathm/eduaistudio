# -*- coding: utf-8 -*-
"""
قالب المحور الهرموني — نموذج مرجعي: تنظيم الوظيفة الخصوية برجع سلبي.
المحور: الوطاء (Hypothalamus) ← النخامية (Hypophyse) ← الخصية (Testicule)
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402
from manim import *  # noqa: E402,F403


class HormonalAxisTemplate(EduaiScene):
    """
    نموذج: المحور الوطاء-النخامية-الخصية + الرجع السلبي للتستوستيرون.
    المدة التشغيلية المرجعية: ~32 ثانية (وزّع run_time حسب مدتك المقررة).
    الدقة العلمية: GnRH من الوطاء / FSH على خلايا سيرتولي / LH على خلايا لايديغ /
    التستوستيرون يمارس رجعاً سلبياً على الوطاء والنخامية معاً.
    """

    def construct(self):
        title = self.title("التنظيم الهرموني للوظيفة الخصوية", color=THEME["hormone"])
        self.play(Write(title), run_time=1.2)

        # ---------- عقد المحور (عمودية) ----------
        hypothalamus = self.glass_card(
            self.term_label("الوطاء", "Hypothalamus", color=THEME["text"]),
            color=THEME["hormone"], width=4.1,
        )
        hypophysis = self.glass_card(
            self.term_label("النخامية", "Hypophyse", color=THEME["text"]),
            color=THEME["hormone"], width=4.1,
        )
        testis = self.glass_card(
            self.term_label("الخصية", "Testicule", color=THEME["text"]),
            color=THEME["anatomy"], width=4.1,
        )

        axis = VGroup(hypothalamus, hypophysis, testis)\
            .arrange(DOWN, buff=1.15)\
            .to_edge(RIGHT, buff=1.35)\
            .shift(DOWN * 0.35)

        # ---------- الأسهم النازلة (يمين المحور) + تسمياتها ----------
        gnRH_arrow = self.flow_arrow(
            hypothalamus.get_bottom() + RIGHT * 1.55,
            hypophysis.get_top() + RIGHT * 1.55,
            color=THEME["tertiary"],
        )
        gnRH_label = self.term_label("هرمون GnRH", "GnRH", color=THEME["tertiary"])\
            .scale(0.62).next_to(gnRH_arrow, RIGHT, buff=0.28)

        fsh_lh_arrow = self.flow_arrow(
            hypophysis.get_bottom() + RIGHT * 1.55,
            testis.get_top() + RIGHT * 1.55,
            color=THEME["tertiary"],
        )
        fsh_lh_label = self.term_label("FSH و LH", "FSH / LH", color=THEME["tertiary"])\
            .scale(0.62).next_to(fsh_lh_arrow, RIGHT, buff=0.28)

        # ---------- المستهدفان داخل الخصية ----------
        sertoli = self.glass_card(
            self.term_label("خلايا سيرتولي", "Cellules de Sertoli", color=THEME["biology"]),
            color=THEME["biology"], width=3.5,
        ).scale(0.82).move_to(testis.get_left() + LEFT * 2.6 + UP * 0.55)

        leydig = self.glass_card(
            self.term_label("خلايا لايديغ", "Cellules de Leydig", color=THEME["warning"]),
            color=THEME["warning"], width=3.5,
        ).scale(0.82).move_to(testis.get_left() + LEFT * 2.6 + DOWN * 0.75)

        sertoli_arrow = self.flow_arrow(
            testis.get_left() + UP * 0.2, sertoli.get_right(),
            color=THEME["biology"], stroke_width=4,
        )
        leydig_arrow = self.flow_arrow(
            testis.get_left() + DOWN * 0.25, leydig.get_right(),
            color=THEME["warning"], stroke_width=4,
        )

        # ---------- التستوستيرون + الرجع السلبي ----------
        testo_label = self.term_label("التستوستيرون", "Testostérone", color=THEME["danger"])\
            .scale(0.78).next_to(leydig, DOWN, buff=0.5)

        feedback = CurvedArrow(
            testis.get_corner(UP + LEFT) + LEFT * 0.4,
            hypothalamus.get_corner(UP + LEFT) + LEFT * 0.4,
            color=THEME["danger"], stroke_width=4, angle=TAU / 5,
        ).shift(LEFT * 2.2)
        feedback_note = Text("رجع سلبي (Rétroaction négative)", font=FONT_BODY,
                             color=THEME["danger"], font_size=24)
        feedback_note.next_to(feedback, LEFT, buff=0.3)

        # ---------- التحريك ----------
        self.play(FadeIn(hypothalamus, scale=0.85), run_time=0.8)
        self.play(FadeIn(hypophysis, scale=0.85), run_time=0.8)
        self.play(FadeIn(testis, scale=0.85), run_time=0.8)

        self.play(Create(gnRH_arrow), FadeIn(gnRH_label), run_time=0.9)
        self.play(Create(fsh_lh_arrow), FadeIn(fsh_lh_label), run_time=0.9)

        self.play(FadeIn(sertoli, scale=0.8), Create(sertoli_arrow), run_time=0.8)
        self.play(FadeIn(leydig, scale=0.8), Create(leydig_arrow), run_time=0.8)

        self.play(FadeIn(testo_label, shift=UP * 0.2), run_time=0.7)

        # الذروة: الرجع السلبي يظهر بتوكيد
        self.play(Create(feedback), run_time=1.2)
        self.play(FadeIn(feedback_note), run_time=0.6)
        self.play(self.emphasize(hypothalamus, times=0.9))

        # خلاصة المشهد
        summary = Text("ارتفاع التستوستيرون يثبط إفراز GnRH و FSH و LH",
                       font=FONT_BODY, color=THEME["text"], font_size=27)
        summary.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(summary, shift=UP * 0.2), run_time=0.8)

        self.wait(1.6)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.7)
