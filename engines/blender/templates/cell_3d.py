# -*- coding: utf-8 -*-
"""
قالب الخلية ثلاثية الأبعاد — Cellule en 3D (v3.4)
===================================================
خلية حيوانية عامرة بالعضيات بمظهر رندرات المجهر الطبية المرجعية —
كله داخل لوحة العلامة (كحلي #0D1B2A / برتقالي #FF6B2B / كريم #FFF8F0):
  - غشاء بلوري شبه شفاف بوهج حواف (فريزنل) — فقاعة زجاجية حية
  - نواة متوهجة برتقالية داخل محفظة زجاجية + كثافة كروماتينية
  - متقدرات مصقولة منتفخة (كبسولات) بتوهج داخلي خافت
  - شبكة هيولية دافئة حول النواة
  - عمق ميدان سينمائي (f/2.6) بؤرته النواة
  - خلايا شقيقة مموّهة في عمق الخلفية + غبار بوكيه عائم
  - هالة حجمية خافتة + طبقة film look (bloom)
أعد استخدامه لأي درس خلوي بتعديل العضيات فقط.

التشغيل:
    blender --background --python cell_3d.py -- --output cell.mp4 --frames 0-900
"""
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from eduai_materials import (  # noqa: E402
    THEME, add_depth_layers, clear_scene,
    finish_organic, make_emissive, make_membrane, make_organelle,
    parse_cli_args, render_animation, render_settings,
    set_world_background, setup_camera,
    setup_three_point_lighting,
)

random.seed(7)

# موضع النواة — بؤرة الكاميرا وعمق الميدان
NOYAU = (-0.5, 0.35, 0.15)


def build_ghost_cell(scale=1.0):
    """خلية شقيقة مبسطة لطبقات العمق: غشاء بلوري + نواة خافتة.

    نفس عقد بنّائو مكتبة 3D — قاموس {objects, center} — لتعمل
    مع add_depth_layers.
    """
    membrane = make_membrane("Mat_Fantome_Membrane", edge_glow=0.35)
    bpy.ops.mesh.primitive_uv_sphere_add(
        radius=2.4 * scale, location=(0, 0, 0), segments=40)
    shell = bpy.context.active_object
    shell.name = "Fantome_Membrane"
    shell.data.materials.append(membrane)
    finish_organic(shell)

    noyau_mat = make_emissive("Mat_Fantome_Noyau", THEME["primary"], strength=1.6)
    bpy.ops.mesh.primitive_uv_sphere_add(
        radius=0.8 * scale, location=(0.15 * scale, 0.1 * scale, 0.0),
        segments=24)
    noyau = bpy.context.active_object
    noyau.name = "Fantome_Noyau"
    noyau.data.materials.append(noyau_mat)
    finish_organic(noyau)

    return {"objects": {"membrane": shell, "noyau": noyau}, "center": (0, 0, 0)}


def build_cell():
    """الخلية وعضياتها — التكوين المرجعي v3.4."""
    # 1) الغشاء الهيولي — قشرة بلورية شبه شفافة بوهج حواف (كريم → برتقالي 30)
    membrane = make_membrane("Mat_Membrane", shell=THEME["text"],
                             edge=THEME["tertiary"], edge_glow=0.55)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=2.4, location=(0, 0, 0), segments=48)
    mem = bpy.context.active_object
    mem.name = "Membrane_plasmique"
    mem.data.materials.append(membrane)
    finish_organic(mem)

    # 2) النواة — محفظة زجاجية + قلب متوهج برتقالي + كثافة كروماتينية
    enveloppe = make_membrane("Mat_Enveloppe", shell=THEME["text"],
                              edge=THEME["warning"], edge_glow=0.30)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.95, location=NOYAU, segments=36)
    env = bpy.context.active_object
    env.name = "Enveloppe_nucleaire"
    env.data.materials.append(enveloppe)
    finish_organic(env)

    noyau_mat = make_emissive("Mat_Noyau", THEME["primary"], strength=2.6)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.72, location=NOYAU, segments=32)
    noyau = bpy.context.active_object
    noyau.name = "Noyau"
    noyau.data.materials.append(noyau_mat)
    finish_organic(noyau)

    chromatin_mat = make_emissive("Mat_Chromatine", THEME["tertiary"], strength=1.8)
    for i in range(6):
        bpy.ops.mesh.primitive_ico_sphere_add(
            radius=random.uniform(0.08, 0.16),
            subdivisions=2,
            location=(
                NOYAU[0] + random.uniform(-0.42, 0.42),
                NOYAU[1] + random.uniform(-0.42, 0.42),
                NOYAU[2] + random.uniform(-0.42, 0.42),
            ),
        )
        blob = bpy.context.active_object
        blob.name = f"Chromatine_{i:02d}"
        blob.data.materials.append(chromatin_mat)

    # 3) المتقدرات — كبسولات مصقولة منتفخة بتوهج داخلي خافت
    mito_mat = make_organelle("Mat_Mitochondrie", THEME["warning"],
                              roughness=0.30, subsurface=0.45,
                              glow=0.45, glow_color=THEME["primary"])
    for i in range(8):
        bpy.ops.mesh.primitive_capsule_add(
            radius=0.14, depth=0.5,
            location=(
                random.uniform(-1.6, 1.6),
                random.uniform(-1.4, 1.4),
                random.uniform(-1.5, 1.5),
            ),
            rotation=(
                random.uniform(0, 3.14),
                random.uniform(0, 3.14),
                random.uniform(0, 3.14),
            ),
        )
        mito = bpy.context.active_object
        mito.name = f"Mitochondrie_{i:02d}"
        mito.data.materials.append(mito_mat)
        finish_organic(mito, levels=1)

    # 4) الشبكة الهيولية — حلقات دافئة مصقولة حول النواة
    er_mat = make_organelle("Mat_ER", THEME["anatomy"], roughness=0.28,
                            glow=0.30, glow_color=THEME["tertiary"])
    for i in range(6):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=1.1 + i * 0.11,
            minor_radius=0.045,
            location=NOYAU,
            rotation=(random.uniform(0, 1.2), random.uniform(0, 1.2), 0),
            major_segments=48,
        )
        er = bpy.context.active_object
        er.name = f"Reticulum_{i:02d}"
        er.data.materials.append(er_mat)
        finish_organic(er, levels=1)

    return mem


def animate_focus(frames_total: int):
    """دوران هادئ للمجموعة + تقريب على النواة في الثلث الأخير."""
    scene = bpy.context.scene
    cam = scene.camera

    for obj in scene.objects:
        if obj.name.startswith(("Noyau", "Chromatine", "Mitochondrie",
                                 "Reticulum", "Enveloppe")):
            obj.keyframe_insert(data_path="rotation_euler", frame=frames_total // 3)
            rot = tuple(obj.rotation_euler)
            obj.rotation_euler = (rot[0], rot[1], rot[2] + 0.45)
            obj.keyframe_insert(data_path="rotation_euler", frame=frames_total)

    cam.location = (4.2, -7.6, 4.8)
    cam.keyframe_insert(data_path="location", frame=int(frames_total * 0.66))
    cam.location = (2.9, -4.6, 2.4)  # تقريب نحو النواة
    cam.keyframe_insert(data_path="location", frame=frames_total)


def main():
    output, frame_start, frame_end = parse_cli_args()
    frames_total = frame_end - frame_start

    clear_scene()
    set_world_background()
    # v3.8 anti-slop: لا هالة حجمية ولا غبار بوكيه ولا bloom —
    # العمق يأتي من طبقات الخلايا الشقيقة + عمق الميدان وحدهما
    setup_camera(location=(4.2, -7.6, 4.8), target=NOYAU,
                 focal_length=62, dof_fstop=2.6)   # عمق ميدان سينمائي
    setup_three_point_lighting()
    render_settings()

    build_cell()

    # طبقات العمق: خلايا شقيقة مموّهة خلف الموضوع — تقرأ عمقاً حقيقياً
    add_depth_layers(build_ghost_cell, [
        {"loc": (-5.6, 1.8, -1.2), "scale": 0.75, "rot_z": 0.6},
        {"loc": (5.2, 2.6, -2.4), "scale": 0.60, "rot_z": 2.1},
        {"loc": (-2.2, 7.5, -3.2), "scale": 0.50, "rot_z": 1.2},
    ])

    animate_focus(frames_total)
    render_animation(output, frame_start, frame_end)


if __name__ == "__main__":
    main()
