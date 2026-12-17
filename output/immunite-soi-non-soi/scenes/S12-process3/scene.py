# -*- coding: utf-8 -*-
"""
S12 — الذات المعدلة تُعتبر لاذات (Manim Community Edition — EduaiScene)

المصدر: storyboard.json → S12؛ lesson.json → keyTerms (soi modifié / HLA /
tolérance / non soi) وmisconceptions. لا حقائق جديدة.

التسلسل العلمي (RTL):
بروتين → تفتيت إلى طرفات (peptides) → تحميل طرفة غريبة/متحورة على HLA →
طردة HLA-peptide على الغشاء → تعرّف الجهاز المناعي كلاذات → استجابة نوعية ورفض؛
المقابل: طرفة ذات → تسامح. التصور الخاطئ: «كل ما هو من جسمك متحمل أبداً».

الثيم: EduaiScene + THEME فقط (لا ألوان hex في الكود)؛ خطوط Cairo/Tajawal.
المدة المستهدفة: 30.0 ثانية (900 إطار @30fps).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "engines" / "manim"))

from manim import *  # noqa: E402,F403
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402

FINAL_WAIT = 2.1  # مُعاير بالقياس الفعلي: 32.93ث - 5.0 + 2.1 ≈ 30.0ث

ONSCREEN_RULE = "HLA-peptide غريب = لاذات"
WRONG = "خطأ شائع: كل ما هو من جسمك متحمل أبداً"
CORRECT = "الخلية المعدلة تُعرض كلاذات فتُرفض"
TOLERANCE = "طرفة ذات + HLA → تسامح"
REJECTION = "طرفة غريبة + HLA → استجابة نوعية ورفض"


class S12ProcessScene(EduaiScene):
    """الذات المعدلة تُعتبر لاذات — نطاق genetics."""

    def _phase(self, text: str, color=None):
        t = Text(text, font=FONT_BODY, color=color or THEME["muted"], font_size=25)
        t.to_edge(DOWN, buff=0.35)
        return t

    def construct(self):
        # ---------------------------------------------------------- العنوان
        title = self.title("الذات المعدلة تُعتبر لاذات", color=THEME["genetics"])
        subtitle = Text(
            ONSCREEN_RULE, font=FONT_BODY, color=THEME["secondary"], font_size=27
        ).next_to(title, DOWN, buff=0.16)
        self.play(Write(title), FadeIn(subtitle, shift=DOWN * 0.1), run_time=1.2)
        self.wait(0.3)

        # ---------------------------------------------- غشاء الخلية المعدلة
        membrane = RoundedRectangle(
            corner_radius=0.4, width=9.6, height=3.4,
            stroke_color=THEME["warning"], stroke_width=2.4,
            fill_color=THEME["raised"], fill_opacity=0.55,
        ).move_to(DOWN * 0.35)
        cell_label = self.term_label("خلية معدلة", "soi modifié", color=THEME["warning"])
        cell_label.next_to(membrane, UP, buff=0.25)
        self.play(FadeIn(membrane), FadeIn(cell_label), run_time=0.8)
        self.wait(0.8)

        # --------------------------------------------- سلسلة بروتين (أصل الذات)
        beads = VGroup(*[
            Circle(radius=0.14, stroke_width=1.5, stroke_color=THEME["genetics"],
                   fill_color=THEME["genetics"], fill_opacity=0.85)
            for _ in range(7)
        ]).arrange(RIGHT, buff=0.16)
        beads.move_to(membrane.get_center() + RIGHT * 2.5 + UP * 0.45)
        self.play(LaggedStart(*[FadeIn(b, scale=0.4) for b in beads], lag_ratio=0.12),
                  run_time=1.2)
        self.wait(1.0)

        # ---------------------------------------- المرحلة 1: التفتيت لطرفات
        phase = self._phase("تُفتت البروتينات إلى طرفات (peptides)")
        self.play(FadeIn(phase), run_time=0.4)
        peptides = VGroup(*[
            Circle(radius=0.12, stroke_width=1, stroke_color=THEME["primary"],
                   fill_color=THEME["primary"], fill_opacity=0.9)
            for _ in range(5)
        ]).arrange(RIGHT, buff=0.22)
        peptides.move_to(membrane.get_center() + RIGHT * 1.0 + DOWN * 0.55)
        self.play(
            LaggedStart(*[FadeOut(b) for b in beads], lag_ratio=0.08),
            LaggedStart(*[FadeIn(p, scale=0.3) for p in peptides], lag_ratio=0.12),
            run_time=1.4,
        )
        self.wait(1.2)

        # -------- المرحلة 2: تحميل طرفة غريبة/متحورة على جزيء HLA (قناة)
        self.play(FadeOut(phase), run_time=0.3)
        phase = self._phase("طرفة غريبة تُحمَّل على HLA")
        self.play(FadeIn(phase), run_time=0.4)
        hla = RoundedRectangle(
            corner_radius=0.22, width=1.5, height=0.72,
            stroke_color=THEME["secondary"], stroke_width=3,
            fill_color=THEME["surface"], fill_opacity=0.95,
        ).move_to(membrane.get_center() + LEFT * 2.6 + UP * 0.45)
        peptide_g = peptides[2].copy().set_color(THEME["danger"])
        self.play(FadeIn(hla), run_time=0.6)
        self.play(
            TransformFromCopy(peptides[2], peptide_g),
            peptide_g.animate.move_to(hla.get_center()),
            run_time=1.5,
        )
        self.play(FadeOut(peptides), run_time=0.4)
        self.wait(1.2)

        # -------- المرحلة 3: طردة HLA-peptide تظهر على سطح الخلية (الغشاء)
        self.play(FadeOut(phase), run_time=0.3)
        phase = self._phase("طردة HLA-peptide على سطح الخلية")
        self.play(FadeIn(phase), run_time=0.4)
        complex_grp = VGroup(hla, peptide_g).copy()
        self.play(
            complex_grp.animate.move_to(
                membrane.get_center() + RIGHT * 0.2 + DOWN * 1.45
            ),
            FadeOut(VGroup(hla, peptide_g)),
            run_time=1.6,
        )
        self.play(self.emphasize(complex_grp, times=0.8), run_time=0.8)
        self.wait(1.2)

        # ---------------------------------- تصحيح التصور الخاطئ (warning→success)
        wrong = Text(WRONG, font=FONT_BODY, color=THEME["warning"], font_size=25)
        right = Text(CORRECT, font=FONT_BODY, color=THEME["secondary"], font_size=25)
        banner = VGroup(wrong, right).arrange(DOWN, buff=0.2).to_edge(UP, buff=1.35)
        self.play(FadeIn(wrong, shift=DOWN * 0.1), run_time=1.0)
        self.wait(0.6)
        self.play(FadeOut(wrong), FadeIn(right, shift=UP * 0.1), run_time=1.2)
        self.wait(1.0)

        # ------------------------- الفرع A: طرفة ذات → تسامح (خلية سليمة)
        self.play(FadeOut(phase), run_time=0.3)
        phase = self._phase("خلية سليمة: الطرفة ذات → تسامح")
        self.play(FadeIn(phase), run_time=0.4)
        tolerance = self.term_label("تسامح", "tolérance", color=THEME["secondary"])
        tolerance.next_to(membrane, LEFT, buff=0.8)
        self.play(FadeIn(tolerance, shift=RIGHT * 0.2), run_time=1.1)
        self.wait(1.2)

        # --------------------- الفرع B: طرفة غريبة → استجابة نوعية ورفض
        rejection = self.term_label("استجابة نوعية ورفض", "non soi", color=THEME["danger"])
        rejection.next_to(membrane, RIGHT, buff=0.8)
        self.play(FadeIn(rejection, shift=LEFT * 0.2), run_time=1.2)
        self.play(self.emphasize(rejection, times=0.8), run_time=0.8)
        self.wait(1.0)

        # ---------------------------------------------------------- الخلاصة
        final = Text(ONSCREEN_RULE, font=FONT_HEADING, color=THEME["genetics"], font_size=38)
        final.move_to(ORIGIN)
        self.play(
            FadeOut(VGroup(title, subtitle, membrane, cell_label, phase, tolerance,
                           rejection, complex_grp, banner)),
            FadeIn(final),
            run_time=1.0,
        )
        self.wait(FINAL_WAIT)
