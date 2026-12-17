# -*- coding: utf-8 -*-
"""قالب عنوان الدرس — عنوان يُكتب كتابة + خط تمييز ينكسح + سطر مستوى."""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402
from manim import *  # noqa: E402,F403


class TitleSceneTemplate(EduaiScene):
    """
    نمط: S02 بطاقة الأهداف / فواصل الفصول المكتوبة.
    مدة تشغيلية مرجعية: ~10 ثوانٍ — عدّل self.wait حسب مدتك المقررة.
    """

    def construct(self):
        # 1) العنوان الرئيس — يُكتب كتابة
        title = self.title("الوظيفة التناسلية عند الرجل", color=THEME["text"])
        self.play(Write(title), run_time=1.6)

        # 2) خط التمييز تحت العنوان — ينكسح من اليمين
        line = Line(LEFT * 3.4, RIGHT * 3.4, color=THEME["primary"], stroke_width=4)
        line.next_to(title, DOWN, buff=0.28)
        self.play(Create(line), run_time=0.7)

        # 3) المصطلح الفرنسي الرسمي
        term = Text("La fonction reproductrice chez l'homme",
                    font=FONT_BODY, color=THEME["muted"], font_size=26)
        term.next_to(line, DOWN, buff=0.3)
        self.play(FadeIn(term, shift=UP * 0.25), run_time=0.6)

        # 4) شارة المستوى أسفل — تنبض دخولاً
        badge = RoundedRectangle(corner_radius=0.4, width=5.4, height=0.72,
                                 stroke_color=THEME["secondary"],
                                 stroke_width=1.6,
                                 fill_color=THEME["surface"], fill_opacity=0.9)
        badge_text = Text("4ème Sciences Expérimentales — SVT",
                          font=FONT_BODY, color=THEME["secondary"], font_size=24)
        badge_text.move_to(badge)
        badge_group = VGroup(badge, badge_text).to_edge(DOWN, buff=1.0)
        self.play(FadeIn(badge_group, scale=0.85), run_time=0.7)

        self.wait(1.2)

        # 5) إخراج نظيف
        self.play(FadeOut(title), FadeOut(line), FadeOut(term),
                  FadeOut(badge_group), run_time=0.6)
