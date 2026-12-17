# -*- coding: utf-8 -*-
"""
قالب الآليات المتسلسلة — نموذج مرجعي: تكوّن النطائف (Spermatogenèse).
استعمله لكل تسلسل خلوي: عناصر من اليمين إلى اليسار بأسهم ورموز صبغية.
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402
from manim import *  # noqa: E402,F403


class ProcessSceneTemplate(EduaiScene):
    """
    نموذج: مراحل تكوّن النطائف داخل الأنبوب المنوي.
    المدة التشغيلية المرجعية: ~30 ثانية (وزّع run_time حسب مدتك المقررة).
    الترتيب العلمي حرفي — لا يجوز تغييره لأسباب جمالية:
    مشيج نطفي (2n) ← منصفة I (2n) ← منصفة II (n) ← نطيفة حديثة التشكل (n) ← نطفة (n)
    """

    def construct(self):
        # عنوان المشهد
        title = self.title("تكوّن النطائف (Spermatogenèse)", color=THEME["genetics"])
        self.play(Write(title), run_time=1.2)

        # العناصر الخلوية — أول عنصر في أقصى اليمين (rtl_row)
        s1 = self.chromosome_dot("مشيجة", "2n")
        s2 = self.chromosome_dot("منصفة I", "2n")
        s3 = self.chromosome_dot("منصفة II", "n")
        s4 = self.chromosome_dot("نطيفة", "n")
        s5 = self.chromosome_dot("نطفة", "n", color=THEME["secondary"])

        row = self.rtl_row(s1, s2, s3, s4, s5, buff=1.05)
        row.next_to(title, DOWN, buff=1.1)
        row.move_to(row.get_center() + DOWN * 0.25)

        # الأسهم بين العناصر (تنشأ بعد ظهور العناصر)
        arrows = VGroup()
        for a, b in [(s1, s2), (s2, s3), (s3, s4), (s4, s5)]:
            arrows.add(
                self.flow_arrow(
                    a.get_left() + LEFT * 0.06,
                    b.get_right() + RIGHT * 0.06,
                    color=THEME["primary"],
                )
            )

        # تسميات المراحل تحت الأسهم
        stage_labels = VGroup(
            self.term_label("انقسام خيطي", "Mitose", color=THEME["primary"]),
            self.term_label("الانقسام الاختزالي", "Méiose", color=THEME["genetics"]),
            self.term_label("الانقسام الاختزالي II", "Méiose II", color=THEME["genetics"]),
            self.term_label("التمايز", "Spermiogenèse", color=THEME["secondary"]),
        )
        for label, arrow in zip(stage_labels, arrows):
            label.next_to(arrow, DOWN, buff=0.35).scale(0.72)

        # ---------- التحريك ----------
        # 1) العناصر الخلوية تباعاً من اليمين
        self.play(LaggedStart(
            *[FadeIn(s, scale=0.7) for s in [s1, s2, s3, s4, s5]],
            lag_ratio=0.28,
        ), run_time=2.2)

        # 2) الأسهم تُرسم رسماً مع تسمياتها
        self.play(LaggedStart(
            *[Create(a) for a in arrows],
            lag_ratio=0.25,
        ), run_time=2.0)
        self.play(LaggedStart(
            *[FadeIn(l, shift=UP * 0.2) for l in stage_labels],
            lag_ratio=0.22,
        ), run_time=1.8)

        # 3) تركيز على الصيغة الصبغية: 2n تصبح n
        ploidy_note = self.term_label(
            "الانقسام الاختزالي يخفض العدد الصبغي إلى النصف",
            "2n  →  n", color=THEME["warning"],
        ).scale(0.9).to_edge(DOWN, buff=0.7)
        self.play(FadeIn(ploidy_note, shift=UP * 0.25), run_time=0.8)
        self.play(self.emphasize(s3, times=1.0))

        # 4) تلميح المدة الإجمالية (حقيقة مدرسية: ~64 يوماً)
        duration_note = Text("≈ 64 يوماً", font=FONT_BODY,
                             color=THEME["secondary"], font_size=26)
        duration_note.next_to(s5, UP, buff=0.55)
        self.play(FadeIn(duration_note, scale=0.8), run_time=0.7)

        self.wait(1.6)

        # إخراج نظيف
        self.play(*[FadeOut(m) for m in [title, row, arrows, stage_labels,
                                          ploidy_note, duration_note]],
                  run_time=0.7)
