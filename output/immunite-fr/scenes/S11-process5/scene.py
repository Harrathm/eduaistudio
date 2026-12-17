# -*- coding: utf-8 -*-
"""
S11 — الطور الفعال الخلوي: التحلل (Manim CE)
نُولد آلياً بواسطة Unit 4 — عبّئه وفق eduai_style وحدود المشهد.
الوصف: التحلل الخلوي في Manim: خلية هدف مصابة تعرض طرفة غريبة مقترنة بجزيء HLA من الصنف الأول على غشائها؛ لمفوسيت اسيوطي يقرأها بمستقبله فيلتصق مع وميض تعرف؛ ثم يفرز كرات بِرفورين تنتشر على الغشاء وتُبلمَر ف
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))), "engines", "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, THEME, FONT_HEADING, FONT_BODY  # noqa: E402


class S11ProcessScene(EduaiScene):
    """مشهد علمي: الطور الفعال الخلوي: التحلل — نطاق biology"""

    def construct(self):
        # TODO(manim-animator): نفّذ قالب process_scene.py: اقتران تعرف ثم إفراز بLaggedStart؛ بلمرة البِرفورين Transform من نقاط إلى حلقات قنوات؛ انتفاخ وتفتت بScale ثم FadeOut؛ أسهم Arrow لدخول ا
        # القواعد: EduaiScene للثيم — لا ألوان خام — RTL للنصوص العربية
        # نص الشاشة المرجعي: البِرفورين يفتح قنوات فتتحلل الخلية الهدف
        title = self.title("الطور الفعال الخلوي: التحلل")
        self.play(Write(title))
        self.wait(1)
