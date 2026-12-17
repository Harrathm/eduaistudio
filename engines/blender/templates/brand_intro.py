# -*- coding: utf-8 -*-
"""
قالب مقدمة العلامة — Intro de marque EDUAI (v3.0 — charte 2026)
=================================================================
كشف شعار EDUAI الرسمي (PNG من القناة — variante blanche charte 2026):
مسار دائري برتقالي يُرسم، عقد برتقالية تشتعل واحدة تلو الأخرى (0-0.8 ث)،
ثم يتكوّن الشعار الرسمي logo-white.png ويستقر بثبات — على خلفية
كحلية 100٪. (v3.0.1: القبعة المكعّبة ثلاثية الأبعاد حُذفت — الشعار
الرسمي يحمل قبعته الخاصة، والقبعة المصنوعة من مكعبات بدت رخيصة
بجانب ملف احترافي. v3.8 anti-slop: لا خلفية متوهجة ولا نبض — عقد
النهاية تثبت بعد اشتعالها)

المدة 3 ثوانٍ (90 إطاراً @ 30fps) — مطلب charte 2026: «الجينيريك الكامل
يبقى تحت 3 ثوانٍ: المحتوى يبدأ مبكراً دائماً».

الجدول الزمني (charte 2026 — صفحة motion design):
    0.0-0.8 ث (0-24)     العقد تشتعل واحدة تلو الأخرى
    0.8-1.6 ث (24-48)    المسار يُرسم من عقدة إلى عقدة
    1.6-2.4 ث (48-72)    الشعار الرسمي يتكوّن (PNG — بلا أي رسم برمجي)
    2.4-3.0 ث (72-90)    اللوغو يستقر، عقدة ختامية ثابتة (لا نبض — v3.8)

التشغيل القياسي (بلا واجهة، بدون GPU):
    blender --background --python brand_intro.py -- --output intro.mp4 --frames 0-90 --engine cycles
    blender --background --python brand_intro.py -- --still preview.png --engine cycles

ملاحظات توافق:
- Cycles CPU عبر --engine cycles أو EDUAI_ENGINE=cycles (RDP/VM بلا OpenGL).
- لا نلمس مقابض BEZIER إطلاقاً (عطب معروف في السكريبتات القديمة) —
  الإطارات المفتاحية تستعمل auto handles الافتراضية فقط.
"""
import os
import struct
import sys

import bpy
from math import cos, radians, sin

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from eduai_materials import (  # noqa: E402
    THEME, clear_scene, make_emissive, make_metal,
    render_animation, render_settings, render_still,
    set_world_background, setup_camera, setup_three_point_lighting,
)

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))
LOGO = os.path.join(ROOT, "assets", "brand", "logo-white.png")

FRAMES_TOTAL = 90            # 3 s @ 30 fps — charte 2026 (générique < 3 s)


def _png_size(path):
    """قراءة أبعاد PNG من ترويسة IHDR — بلا اعتماد PIL داخل بيئة بلندر."""
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ValueError("ملف PNG غير صالح: " + path)
    w, h = struct.unpack(">II", head[16:24])
    return w, h


LOGO_W = 4.4                                  # عرض مستوى الشعار (وحدات بلندر)
try:
    _lw, _lh = _png_size(LOGO)
    LOGO_H = LOGO_W * _lh / _lw               # النسبة الحقيقية للشعار الرسمي
except Exception:
    LOGO_H = LOGO_W * 716 / 921               # نسبة logo-white.png (v3.0.1)
RING_R = 3.6


# ------------------------------------------------------------------ عناصر
def _key(obj, attr, frame, value):
    """إطار مفتاحي آمن: قيمة + إدراج مفتاح فقط — بلا مقابض يدوية."""
    setattr(obj, attr, value)
    obj.keyframe_insert(data_path=attr, frame=frame)


def build_orbit():
    """المسار المداري + عقده الثلاث البرتقالية — رمز دائرة الشعار.
    charte 2026: العقد تشتعل واحدة تلو الأخرى بين 0 و0.8 ثانية."""
    bpy.ops.mesh.primitive_torus_add(
        major_radius=RING_R, minor_radius=0.045,
        major_segments=96, minor_segments=12, location=(0, 0, 1.0))
    ring = bpy.context.active_object
    ring.name = "Anneau_circuit"
    ring.rotation_euler = (radians(75), 0, radians(12))
    ring.data.materials.append(make_metal("Mat_Anneau", THEME["primary"],
                                          roughness=0.25))
    # الرسم: من 0.15 إلى 1 بين 0 و0.8 ث (0-24 إطاراً)
    _key(ring, "scale", 5, (0.15, 0.15, 0.15))
    _key(ring, "scale", 27, (1.0, 1.0, 1.0))
    # الدوران المستمر (خطي) حتى نهاية الجينيريك
    _key(ring, "rotation_euler", 1, ring.rotation_euler)
    end = ring.rotation_euler.copy()
    end.z += radians(80)
    _key(ring, "rotation_euler", FRAMES_TOTAL, end)

    sat_mat = make_emissive("Mat_Satellite", THEME["secondary"], strength=2.5)
    bpy.context.view_layer.update()   # مصفوفة العالم للحلقة قبل التبنّي
    ring_inv = ring.matrix_world.inverted()
    for i, deg in enumerate((0, 130, 250)):
        a = radians(deg)
        bpy.ops.mesh.primitive_uv_sphere_add(
            radius=0.13, location=(RING_R * cos(a), RING_R * sin(a), 1.0),
            segments=24)
        sat = bpy.context.active_object
        sat.name = f"Satellite_{i}"
        sat.data.materials.append(sat_mat)
        sat.parent = ring                      # يتبع دوران الحلقة
        sat.matrix_parent_inverse = ring_inv   # مع الحفاظ على الموقع العالمي
        # charte 2026: العقدة i تشتعل عند 3 + i*8 إطارات (0.1 / 0.37 / 0.63 ث)
        t_on = 3 + i * 8
        _key(sat, "scale", max(1, t_on - 2), (0.001, 0.001, 0.001))
        _key(sat, "scale", t_on + 10, (1.0, 1.0, 1.0))
    return ring


def build_logo_plane():
    """الشعار الرسمي على مستوى شفاف — يُبنى في المرحلة 1.6-2.4 ث."""
    if not os.path.exists(LOGO):
        print(f"[eduai] الشعار غير موجود: {LOGO}")
        print("[eduai] شغّل أولاً: python scripts/eduai_brand_assets.py key <logo.png> --slot white")
        sys.exit(1)

    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 1.0))
    plane = bpy.context.active_object
    plane.name = "Logo_EDUAI"
    plane.scale = (LOGO_W, LOGO_H, 1)
    plane.cast_shadow = False

    mat = bpy.data.materials.new("Mat_Logo")
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    tex = nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(LOGO)
    tex.interpolation = "Smart"
    links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
    links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    if "Emission Strength" in bsdf.inputs:      # Blender 4.x
        bsdf.inputs["Emission Strength"].default_value = 0.30
    bsdf.inputs["Roughness"].default_value = 0.6
    if hasattr(mat, "blend_method"):            # EEVEE فقط
        mat.blend_method = "BLEND"
    tex.image.alpha_mode = "STRAIGHT"
    plane.data.materials.append(mat)

    # v3.8 anti-slop: إضاءة ذاتية خفيفة فقط لقراءة الشعار بحدة على الكحلي —
    # لا توهج ولا خلفية متوهجة خلفه
    _key(plane, "scale", 46, (0.001, 0.001, 0.001))
    _key(plane, "scale", 72, (LOGO_W * 1.05, LOGO_H * 1.05, 1.0))
    _key(plane, "scale", 84, (LOGO_W, LOGO_H, 1.0))
    return plane


# ------------------------------------------------------------------ مشهد
def build_intro():
    clear_scene()
    set_world_background(strength=0.8)
    setup_camera((0, 0, 9.6), (0, 0, 1.3), focal_length=42)
    cam = bpy.data.objects["EDUAI_Camera"]
    _key(cam, "location", 1, (0, 0, 9.8))
    _key(cam, "location", FRAMES_TOTAL, (0, 0, 9.1))
    setup_three_point_lighting()
    build_orbit()
    build_logo_plane()
    print("[eduai] مشهد المقدمة جاهز (3 ث — charte 2026 · v3.8 anti-slop): عقد + مسار + شعار رسمي PNG، بلا توهج خلفي")


def main():
    still = None
    if "--still" in sys.argv:
        idx = sys.argv.index("--still")
        still = sys.argv[idx + 1]
        del sys.argv[idx:idx + 2]

    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    output = "//eduai_intro.mp4"
    frames = f"0-{FRAMES_TOTAL}"
    engine = None
    for i, a in enumerate(argv):
        if a == "--output" and i + 1 < len(argv):
            output = argv[i + 1]
        elif a == "--frames" and i + 1 < len(argv):
            frames = argv[i + 1]
        elif a == "--engine" and i + 1 < len(argv):
            engine = argv[i + 1]

    build_intro()
    render_settings(engine=engine)
    if still:
        bpy.context.scene.frame_set(60)
        render_still(still, engine=engine, samples=32, resolution_scale=50)
    else:
        start, end = (int(x) for x in frames.split("-"))
        render_animation(output, start, end)


if __name__ == "__main__":
    main()
