# -*- coding: utf-8 -*-
"""
S07 — طور الإدراك والانتقاء الاستنساخي (Manim CE)
نُولد آلياً بواسطة Unit 4 — عبّئه وفق eduai_style وحدود المشهد.
الوصف: داخل العقدة اللمفاوية في Manim: بالعم كبير يبتلع جزيئات مستضد صغيرة (حركة بلعمة متحركة) ثم يعرض على غشائه طرفة صغيرة مقترنة بجزيء HLA (زوجان متلاصقان بلونين)؛ لمفوسيت T بمستقبل TCR يقترب فيتطابق المرك
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))), "engines", "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402


class S07ProcessScene(EduaiScene):
    """مشهد علمي: طور الإدراك والانتقاء الاستنساخي — نطاق biology"""

    def construct(self):
        # TODO(manim-animator): نفّذ قالب process_scene.py: LaggedStart للبلعمة ثم العرض؛ اقتران TCR مع HLA/طرفة بحركة انزلاق ووميض نجاح؛ شبكة الاستنساخات تبقى والمطابق يتحول بTransform إلى نسخة مك
        # القواعد: EduaiScene للثيم — لا ألوان خام — RTL للنصوص العربية
        # نص الشاشة المرجعي: تعرف مزدوج: طرفة غريبة + HLA · المستضد ينتقي استنساخه
        title = self.title("طور الإدراك والانتقاء الاستنساخي")
        self.play(Write(title))
        self.wait(1)
