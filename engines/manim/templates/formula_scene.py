# -*- coding: utf-8 -*-
"""
قالب المعادلات والرموز — يحتاج LaTeX مثبتاً (بقية القوالب لا تحتاجه).
نموذج مرجعي: عرض صيغ مع كشف تدريجي وإبراز.
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402
from manim import *  # noqa: E402,F403


class FormulaSceneTemplate(EduaiScene):
    """
    نموذج: معادلة مع خطوات كشف متتابعة + إبراز العنصر الحاسم.
    المدة التشغيلية المرجعية: ~15 ثانية.
    """

    def construct(self):
        title = self.title("معادلة الدرس", color=THEME["primary"])
        self.play(Write(title), run_time=1.0)

        # المعادلة الرئيسة — استبدل بمحتوى درسك
        formula = MathTex(
            r"2n", r"\;\xrightarrow{\text{Méiose}}\;", r"n",
            font_size=72,
        )
        formula.next_to(title, DOWN, buff=1.3)
        formula.set_color_by_tex("2n", THEME["genetics"])
        formula.set_color_by_tex("n", THEME["secondary"])

        self.play(Write(formula[0]), run_time=0.8)
        self.play(Write(formula[1]), run_time=0.8)
        self.play(Write(formula[2]), run_time=0.6)

        # إبراز الناتج الحاسم
        box = SurroundingRectangle(formula[2], color=THEME["warning"],
                                   corner_radius=0.12, buff=0.22)
        self.play(Create(box), run_time=0.7)

        # شرح عربي تحت المعادلة
        note = Text("عدد الصبغيات يخفض إلى النصف عند تكوين الأمشاج",
                    font=FONT_BODY, color=THEME["muted"], font_size=28)
        note.next_to(formula, DOWN, buff=0.9)
        self.play(FadeIn(note, shift=UP * 0.2), run_time=0.8)

        # تطبيق رقمي سريع
        application = MathTex(r"46", r"\;\rightarrow\;", r"23",
                              font_size=54)
        application.next_to(note, DOWN, buff=0.6)
        application[0].set_color(THEME["genetics"])
        application[2].set_color(THEME["secondary"])
        self.play(FadeIn(application, scale=0.85), run_time=0.8)

        self.wait(1.4)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.7)
