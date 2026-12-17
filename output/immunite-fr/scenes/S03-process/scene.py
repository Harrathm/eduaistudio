# -*- coding: utf-8 -*-
"""
S03 — تكوين ونضج خلايا المناعة (Manim CE)
نُولد آلياً بواسطة Unit 4 — عبّئه وفق eduai_style وحدود المشهد.
الوصف: شاشة Manim بخلفية كحلية مطابقة للهوية؛ عنوان «الفصل 1: فاعلو المناعة النوعية» يظهر أعلى ثم يخفت. مسار تحريكي من اليمين إلى اليسار: عظم طويل بمقطع يظهر النخاع الأحمر داخله، منه خلايا جذرية دائرية تنقسم
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))), "engines", "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402


class S03ProcessScene(EduaiScene):
    """مشهد علمي: تكوين ونضج خلايا المناعة — نطاق biology"""

    def construct(self):
        # TODO(manim-animator): نفّذ قالب process_scene.py: LaggedStart لسلسلة الانقسامات؛ كل الأسهم عناصر Arrow متحركة دائماً (لا رمز → داخل نص Text)؛ FadeIn للتسميات العربية RTL مع المصطلح الفرنس
        # القواعد: EduaiScene للثيم — لا ألوان خام — RTL للنصوص العربية
        # نص الشاشة المرجعي: من الخلية الجذرية إلى اللمفوسيت المؤهل
        title = self.title("تكوين ونضج خلايا المناعة")
        self.play(Write(title))
        self.wait(1)
