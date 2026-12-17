# -*- coding: utf-8 -*-
"""
S07 — تطور كمية ADN في الانقسام (Manim CE)
نُولد آلياً بواسطة Unit 4 — عبّئه وفق eduai_style وحدود المشهد.
الوصف: منحنى ADN يتدرج النزول: الكمية الكاملة عند المنصف من الرتبة الأولى، النصف عند المنصف الثاني (1/2)، الربع عند النطائف. نقاط مضيئة على كل مرحلة، وخط مرجعي عند مستوى النص، مع سمنات توضح النصف في كل انقسا
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))), "engines", "manim"))

from manim import *  # noqa: F403
from manim import *  # noqa: E402


class S07ProcessScene(EduaiScene):
    """مشهد علمي: تطور كمية ADN في الانقسام — نطاق genetics"""

    def construct(self):
        # TODO(manim-animator): نفّذ منحنى يُرسم تدريجياً (stroke-dashoffset) مع نقاط وميض؛ خط عتبة عند 1/2؛ domain genetics، نص رياضي من Manim.
        # القواعد: EduaiScene للثيم — لا ألوان خام — RTL للنصوص العربية
        # نص الشاشة المرجعي: كمية ADN: نصف في كل انقسام (1/2)
        title = self.eduai_title("تطور كمية ADN في الانقسام")
        self.play(self.eduai_write(title))
        self.wait(1)
