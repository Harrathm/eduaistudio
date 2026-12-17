# -*- coding: utf-8 -*-
"""
قالب عضو بمقطع عرضي — نموذج مرجعي: بنية الخصية (Structure du testicule)
=========================================================================
يستعمل لمشهد الـ 3D الوحيد في درس الوظيفة التناسلية عند الرجل — بمظهر
رندرات المجهر الطبية المرجعية (v3.4)، كله داخل لوحة العلامة:
  - محفظة خارجية بلورية شبه شفافة بوهج حواف (الغمد الأبيض / Albuginée)
  - أنابيب منوية مصقولة منتفخة بلون علم الأحياء بتوهج داخلي خافت
  - خلايا لايديغ البينية متوهجة برتقالياً
  - عمق ميدان سينمائي + غبار بوكيه + هالة حجمية + bloom
التسميات النصية لا توضع في 3D — تُضاف لاحقاً كطبقة Remotion فوق المقطع.

التشغيل:
    blender --background --python organ_3d.py -- --output ../../render/scenes/S05.mp4 --frames 0-1200
"""
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from eduai_materials import (  # noqa: E402
    THEME, clear_scene, finish_organic,
    make_emissive, make_membrane, make_organelle,
    parse_cli_args, render_animation, render_settings,
    set_world_background, setup_camera,
    setup_three_point_lighting,
)

random.seed(42)  # قابلية تكرار النتائج بين الرندرات

# ---------------------------------------------------------------- البناء

def build_testis():
    """بنية الخصية: محفظة + أنابيب ملتفة + خلايا بينية."""
    # 1) المحفظة الخارجية — إهليلجي بلوري شبه شفاف بوهج حواف (الغمد الأبيض)
    capsule_mat = make_membrane("Mat_Albuginee", shell=THEME["text"],
                                edge=THEME["tertiary"], edge_glow=0.45)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=2.2, location=(0, 0, 0), segments=48)
    capsule = bpy.context.active_object
    capsule.scale = (1.0, 0.78, 1.15)
    capsule.name = "Albuginee"
    capsule.data.materials.append(capsule_mat)
    finish_organic(capsule)

    # 2) الأنابيب المنوية — حلقات مصقولة منتفخة بتوهج داخلي خافت
    tubule_mat = make_organelle("Mat_Tubules", THEME["biology"],
                                roughness=0.35, subsurface=0.40,
                                glow=0.35, glow_color=THEME["primary"])
    for i in range(14):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=0.75 + random.uniform(-0.08, 0.08),
            minor_radius=0.16,
            location=(
                random.uniform(-0.75, 0.75),
                random.uniform(-0.55, 0.55),
                random.uniform(-0.95, 0.95),
            ),
            rotation=(
                random.uniform(0, 3.14),
                random.uniform(0, 3.14),
                random.uniform(0, 3.14),
            ),
            major_segments=40,
            minor_segments=14,
        )
        torus = bpy.context.active_object
        torus.name = f"Tube_seminifere_{i:02d}"
        torus.data.materials.append(tubule_mat)
        finish_organic(torus, levels=1)

    # 3) خلايا لايديغ البينية — كريات متوهجة برتقالياً بين الأنابيب
    leydig_mat = make_emissive("Mat_Leydig", THEME["warning"], strength=4.5)
    for i in range(22):
        bpy.ops.mesh.primitive_uv_sphere_add(
            radius=random.uniform(0.05, 0.09),
            location=(
                random.uniform(-1.55, 1.55),
                random.uniform(-1.2, 1.2),
                random.uniform(-1.75, 1.75),
            ),
            segments=20,
        )
        cell = bpy.context.active_object
        cell.name = f"Cellule_Leydig_{i:02d}"
        cell.data.materials.append(leydig_mat)

    return capsule


def animate_turntable(frames_total: int):
    """دوران هادئ 30 درجة حول المحور العمودي + تقريب بطيء للكاميرا."""
    scene = bpy.context.scene
    cam = scene.camera

    # دوران المجموعة: مفتاحا بداية ونهاية لكل الأنابيب والخلايا
    for obj in scene.objects:
        if obj.name.startswith(("Tube_", "Cellule_")):
            rot = tuple(obj.rotation_euler)
            obj.rotation_euler = rot
            obj.keyframe_insert(data_path="rotation_euler", frame=frames_total // 3)
            obj.rotation_euler = (rot[0], rot[1], rot[2] + 0.52)  # ≈ 30 درجة
            obj.keyframe_insert(data_path="rotation_euler", frame=frames_total)

    # تقريب الكاميرا (dolly-in) من 9.5 إلى 7.5
    start_loc = tuple(cam.location)
    cam.keyframe_insert(data_path="location", frame=frames_total // 3)
    k = 7.5 / 9.5
    cam.location = (start_loc[0] * k, start_loc[1] * k, start_loc[2] * k)
    cam.keyframe_insert(data_path="location", frame=frames_total)


def main():
    output, frame_start, frame_end = parse_cli_args()
    frames_total = frame_end - frame_start

    clear_scene()
    set_world_background()
    # v3.8 anti-slop: لا هالة حجمية ولا غبار بوكيه ولا bloom —
    # العمق يأتي من المواد والإضاءة الثلاثية وعمق الميدان وحدها
    setup_camera(location=(4.6, -8.4, 3.6), target=(0, 0, 0),
                 focal_length=55, dof_fstop=2.8)   # عمق ميدان سينمائي
    setup_three_point_lighting()
    render_settings()

    build_testis()

    animate_turntable(frames_total)

    render_animation(output, frame_start, frame_end)


if __name__ == "__main__":
    main()
