# -*- coding: utf-8 -*-
"""
S08 — التعاون الخلوي والتضخيم والتمايز (Manim CE)
نُولد آلياً بواسطة Unit 4 — عبّئه وفق eduai_style وحدود المشهد.
الوصف: استمرار التسلسل في Manim: البلاعم تفرز جزيء IL1 نحو LT4 بنقطة تتحرك في مسار قوسي، فتستيقظ LT4 وتفرز IL2 يتفرع بأسهم متحركة نحو اللمفوسيت B واللمفوسيت T8 وذاتها (شبكة تعاون ثلاثية)؛ ثم التضاعف: الاستنس
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))), "engines", "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402


class S08ProcessScene(EduaiScene):
    """مشهد علمي: التعاون الخلوي والتضخيم والتمايز — نطاق biology"""

    def construct(self):
        # TODO(manim-animator): نفّذ قالب process_scene.py: مسارات IL1/IL2 بأسهم Arrow منحنية متحركة؛ شجرة التضاعف الاستنساخي بLaggedStart؛ Transform للتحولين: لمفوسيت B إلى بلازموسيت ولمفوسيت T8 إ
        # القواعد: EduaiScene للثيم — لا ألوان خام — RTL للنصوص العربية
        # نص الشاشة المرجعي: IL1 ثم IL2: شرارة التعاون · تضاعف ثم تمايز
        title = self.title("التعاون الخلوي والتضخيم والتمايز")
        self.play(Write(title))
        self.wait(1)
