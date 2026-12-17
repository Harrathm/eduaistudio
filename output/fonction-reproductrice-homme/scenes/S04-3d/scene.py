# -*- coding: utf-8 -*-
"""
S04 — البنية المجسمة للخصية (Blender 4.x headless)
نُولد آلياً بواسطة Unit 4 — عبّئه من مكتبة Unit 1 (engines/blender/library).
الوصف: مقطع مجسم للخصية يُبنى من بنّاء build_testis في organs.py (أصل U7 svt-humain-testicule المُحقق): غلاف زجاجي شفراف (الغلالة البيضاء)، أنابيب منوية خضراء ملتفة داخل الفصيصات، خلايا لايديغ كهرمانية متوهج
"""
import os
import sys

BL_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))), "engines", "blender")
sys.path.insert(0, BL_DIR)

import bpy  # noqa: E402
from eduai_materials import (  # noqa: E402
    THEME, setup_camera, setup_three_point_lighting, set_world_background,
)

# TODO(blender-artist):
# 1) ابنِ الهندسة من مكتبة v2 — راجع engines/blender/library/LIBRARY.md
#    مثال: from library.organs import build_testis
#          asset = build_testis(with_cross_section=True, scale=1.2)
# 2) لا نصوص داخل 3D — التسميات طبقة Remotion
# 3) random.seed ثابت — نفس الرندر كل مرة

set_world_background()
setup_camera(location=(0, -5.5, 1.4), target=(0, 0, 0), focal_length=55)
setup_three_point_lighting()
