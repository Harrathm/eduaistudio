# -*- coding: utf-8 -*-
"""
S06 — آلية تبادل الغازات (Manim CE)
نُولد آلياً بواسطة Unit 4 — عبّئه وفق eduai_style وحدود المشهد.
الوصف: رسوم متحركة Manim لعمليةexchange في الشعيرات: دم أحمر غني بالأكسجين يتدفق نحو الشعيرة، ودم أزرق ثاني أكسيد الكربون يتدفق للاتجاه العكسي، أسهم وتسميات التوضيح.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))), "engines", "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, eduai_colors  # noqa: E402


class S06ProcessScene(EduaiScene):
    """مشهد علمي: آلية تبادل الغازات — نطاق biology"""

    def construct(self):
        # TODO(manim-animator): نفّذ قالب process_scene.py: LaggedStart للخلايا، الأسهم، التسميات؛ Circumscribe علىmoment exchange.
        # القواعد: EduaiScene للثيم — لا ألوان خام — RTL للنصوص العربية
        # نص الشاشة المرجعي: تبادل الأكسجين وثاني أكسيد الكربون
        title = self.eduai_title("آلية تبادل الغازات")
        self.play(self.eduai_write(title))
        self.wait(1)
