# -*- coding: utf-8 -*-
"""
S10 — الطور الفعال الخلطي (Manim CE)
نُولد آلياً بواسطة Unit 4 — عبّئه وفق eduai_style وحدود المشهد.
الوصف: تسلسل ثلاثي في Manim: أجسام مضادة Y ترتبط بمستضد سلسلي فتكوّن شبكة مركب مناعي يتجمد ويُحجب بعلامة حجب؛ ثم جزيئات كمبليمنت تلتصق بغشاء بكتيريا وتجمع فتحفر ثقوباً (دوائر صغيرة تظهر على الغشاء ويخرج منها
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))), "engines", "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402


class S10ProcessScene(EduaiScene):
    """مشهد علمي: الطور الفعال الخلطي — نطاق biology"""

    def construct(self):
        # TODO(manim-animator): نفّذ قالب process_scene.py: ثلاث مراحل متتابعة بLaggedStart؛ ثقوب الكمبليمنت دوائر FadeIn على الغشاء؛ الابتلاع Transform للمركب داخل البلاعم؛ لافتات نصية عربية بلا ر
        # القواعد: EduaiScene للثيم — لا ألوان خام — RTL للنصوص العربية
        # نص الشاشة المرجعي: تحييد ثم انحلال بالكمبليمنت ثم تعديل وابتلاع
        title = self.title("الطور الفعال الخلطي")
        self.play(Write(title))
        self.wait(1)
