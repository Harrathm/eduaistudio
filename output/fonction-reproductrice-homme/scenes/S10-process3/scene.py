# -*- coding: utf-8 -*-
"""
S10 — المحور الهرموني والرجع السلبي (Manim CE)
نُولد آلياً بواسطة Unit 4 — عبّئه وفق eduai_style وحدود المشهد.
الوصف: محور عمودي ثلاثي العقد RTL: الوطاء أعلى، النخامية وسط، الخصية أدنى؛ أسهم نازلة GnRH ثم FSH/LH بلون hormone؛ بطاقتان فرعيتان من الخصية لخلايا سيرتولي ولايديغ، كل بطاقة تربط هرموناً بمستهدفه. ثم سهم رجع
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))), "engines", "manim"))

from manim import *  # noqa: F403
from eduai_style import EduaiScene, eduai_colors  # noqa: E402


class S10ProcessScene(EduaiScene):
    """مشهد علمي: المحور الهرموني والرجع السلبي — نطاق hormone"""

    def construct(self):
        # TODO(manim-animator): نفّذ diagram_scene.py: العقد الثلاث تنبض دخولاً تباعاً، الأسهم تُرسم، البطاقتان الفرعيتان، ثم CurvedArrow حمراء danger تُرسم صعوداً ببطء مع Circumscribe على العقدتين
        # القواعد: EduaiScene للثيم — لا ألوان خام — RTL للنصوص العربية
        # نص الشاشة المرجعي: المحور: وطاء ← نخامية ← خصية
        title = self.eduai_title("المحور الهرموني والرجع السلبي")
        self.play(self.eduai_write(title))
        self.wait(1)
