# -*- coding: utf-8 -*-
"""
S09 — عوامل تأثير ضغط الدم (Manim CE)
نُولد آلياً بواسطة Unit 4 — عبّئه وفق eduai_style وحدود المشهد.
الوصف: رسوم متحركة ManIM: grafique يظهر العلاقة بين العمر والضغط، أيقونات للض النفسي، الملح، الرياضة، أسهم للعلاقة (زيادة/تقليل)، وخلاصة أن النمط الحياتي هو المفتاح.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))), "engines", "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, eduai_colors  # noqa: E402


class S09ProcessScene(EduaiScene):
    """مشهد علمي: عوامل تأثير ضغط الدم — نطاق hormone"""

    def construct(self):
        # TODO(manim-animator): نفّذ قالب diagram_scene.py: العقد تنبض، الأسهم بقيم الزيادة والنقصان، Confirmation ختامية على ثنائية salt/exercise.
        # القواعد: EduaiScene للثيم — لا ألوان خام — RTL للنصوص العربية
        # نص الشاشة المرجعي: عوامل: Age, Stress, Salt, Sport
        title = self.eduai_title("عوامل تأثير ضغط الدم")
        self.play(self.eduai_write(title))
        self.wait(1)
