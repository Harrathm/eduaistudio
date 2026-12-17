# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio — المواد والإضاءة الموحدة لـ Blender 4.x
=============================================================
كل مشاهد 3D تستورد من هنا حصراً. الألوان مطابقة لـ config/eduai.theme.json
v3.2 — Charte graphique EDUAI Learning 2026 (navy + orange + crème):
لا لون واحد خارج اللوحة — الترميز العلمي كله داخل gamme برتقالي + محايدات.
(القيم sRGB — كافية بصرياً للرندر التعليمي بـ EEVEE).

v3.4 — «حرفية الأشكال» (مظهر رندرات الخلايا الطبية المرجعية):
  · make_membrane: أغشية بلورية شبه شفافة بوهج حواف (عقدة فريزنل)
  · make_organelle: عضيات مصقولة ممتلئة (subsurface + sheen + coat)
  · enable_depth_of_field / setup_camera(dof_fstop=…): عمق ميدان سينمائي
  · add_depth_layers: خلايا شقيقة مموّهة في خلفية/مقدمة المشهد

v3.8 — «مكافحة الـAI slop»: التأثيرات الضوئية الجاهزة (bloom، غبار البوكيه
  العائم، الهالة الحجمية) معطّلة افتراضياً — قيمتها الافتراضية صفر. العمق
  يأتي من المواد (subsurface/sheen) والإضاءة الثلاثية وعمق الميدان، لا من
  التوهجات. يمكن تفعيلها صراحة عند حاجة علمية (ظاهرة ضوئية حقيقية) فقط.
  ليزر فريزنل في make_membrane خُفّض إلى حدّ أدنى يقرأ الحافة ولا يتوهج.

كل ذلك داخل لوحة العلامة حصراً (كحلي/برتقالي/كريم).

التشغيل القياسي (بلا واجهة):
    blender --background --python <scene>.py -- --output <path.mp4> --frames 0-1200
"""
import argparse
import math
import os
import random
import sys

import bpy

# ---------------------------------------------------------------- الثيم
# الهوية الرسمية v3.2 — Charte graphique 2026 (navy + gamme orange + crème)
# مطابقة لـ config/eduai.theme.json v3.2.0 (القيم sRGB)
# v3.2.0: تطهير كامل من ألوان الثيم الأول — كل الترميز العلمي داخل اللوحة
THEME = {
    "bg_deep":    (0.051, 0.106, 0.165),  # #0D1B2A كحلي 100٪ — خلفية كل المشاهد
    "surface":    (0.102, 0.180, 0.290),  # #1A2E4A كحلي 85٪ — اللوحات والبطاقات
    "raised":     (0.173, 0.290, 0.431),  # #2C4A6E كحلي 65٪ — الأسطح المرفوعة
    "primary":    (1.000, 0.420, 0.169),  # #FF6B2B برتقالي 100٪ — لون العلامة
    "primaryDeep": (1.000, 0.549, 0.259),  # #FF8C42 برتقالي 80٪ — عمق دافئ (لا برتقالي محروق خارج الشارة، v3.2)
    "secondary":  (1.000, 0.549, 0.259),  # #FF8C42 برتقالي 80٪ — الأسطح النشطة
    "silver":     (0.769, 0.710, 0.647),  # #C4B5A5 رمادي فاتح دافئ (v3.0)
    "tertiary":   (1.000, 0.812, 0.553),  # #FFCF8D برتقالي 30٪ — تعبئة دافئة ناعمة
    "warning":    (1.000, 0.702, 0.278),  # #FFB347 برتقالي 60٪ — تنبيه ناعم (v3.2)
    "danger":     (1.000, 0.549, 0.259),  # #FF8C42 برتقالي 80٪ — إنذار معتدل (v3.2)
    "text":       (1.000, 1.000, 1.000),  # #FFFFFF أبيض — تباين 17.4:1 على الكحلي
    "biology":    (1.000, 0.420, 0.169),  # #FF6B2B برتقالي 100٪ — علم الأحياء (v3.2)
    "hormone":    (1.000, 0.812, 0.553),  # #FFCF8D برتقالي 30٪ — الهرمونات (v3.2)
    "genetics":   (1.000, 0.549, 0.259),  # #FF8C42 برتقالي 80٪ — الوراثة (v3.2)
    "anatomy":    (0.769, 0.710, 0.647),  # #C4B5A5 رمادي فاتح — التشريح (v3.2)
    # v3.2 — حزمة المناعة داخل الشارة: خلايا الذات رمادية دافئة، الممرض
    # برتقالي 100٪ (الإشارة) — مفاتيح دلالية مستقلة عن state.danger
    "immunity":   (0.769, 0.710, 0.647),  # #C4B5A5 رمادي فاتح — خلايا الذات
    "pathogen":   (1.000, 0.420, 0.169),  # #FF6B2B برتقالي 100٪ — الممرض (الإشارة)
    # v3.2 — حزمة المنهاج داخل الشارة: عصبي أبيض بنيوي، عضلي برتقالي 10٪
    "neuro":      (1.000, 1.000, 1.000),  # #FFFFFF أبيض — المحور العصبي
    "muscle":     (1.000, 0.941, 0.902),  # #FFF0E6 برتقالي 10٪ — المسار العضلي
    # v3.7 — حزمة الجيولوجيا داخل الشارة: magma/نطاق الجيولوجيا = برتقالي 60٪
    # (مطابق domain.geology في theme.json وeduai_style.py — نفس قيمة warning عمداً)
    "geology":    (1.000, 0.702, 0.278),  # #FFB347 برتقالي 60٪ — نطاق الجيولوجيا
}


# ---------------------------------------------------------------- مواد
def _new_material(name: str):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    return mat, mat.node_tree.nodes


def make_organic(name: str, color, roughness: float = 0.45, subsurface: float = 0.25):
    """مادة عضوية معتمة (أنسجة، أعضاء) بانعكاس مرن."""
    mat, nodes = _new_material(name)
    bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    if "Subsurface Weight" in bsdf.inputs:  # Blender 4.x
        bsdf.inputs["Subsurface Weight"].default_value = subsurface
    return mat


def make_glass(name: str, color, roughness: float = 0.05, ior: float = 1.42):
    """مادة غشائية شفافة (الأغشية، المحفظات) للقطاعات العرضية."""
    mat, nodes = _new_material(name)
    bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["IOR"].default_value = ior
    if "Transmission Weight" in bsdf.inputs:  # Blender 4.x
        bsdf.inputs["Transmission Weight"].default_value = 0.9
    else:  # Blender 3.x
        bsdf.inputs["Transmission"].default_value = 0.9
    mat.blend_method = "BLEND" if hasattr(mat, "blend_method") else "AUTO"
    return mat


def make_emissive(name: str, color, strength: float = 3.0):
    """مادة مضيئة (التوهجات، العضيات المبرزة، خلايا لايديغ)."""
    mat, nodes = _new_material(name)
    bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    if "Emission Color" in bsdf.inputs:  # Blender 4.x
        bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = strength
    else:
        bsdf.inputs["Emission"].default_value = tuple(v * strength for v in (*color, 1.0))
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    return mat


def make_metal(name: str, color=THEME["silver"], roughness: float = 0.18,
               metallic: float = 1.0):
    """مادة معدنية (v3.0 — هوية العلامة): رمادي فاتح دافئ، حروف الشعار 3D،
    الإطارات التقنية. اتجاه العدسة أنظف مع roughness ≤ 0.25."""
    mat, nodes = _new_material(name)
    bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    return mat


# ---------------------------------------------------------------- مشهد
def set_world_background(color=THEME["bg_deep"], strength: float = 0.9):
    """خلفية العالم كحلية موحدة مع الفيديو — لا رمادي افتراضي أبداً."""
    world = bpy.context.scene.world or bpy.data.worlds.new("EDUAI World")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (*color, 1.0)
    bg.inputs["Strength"].default_value = strength


def setup_camera(location, target, focal_length: float = 60, dof_fstop: float = None):
    """كاميرا مثبتة بنظام تتبع نحو الهدف.

    v3.4: dof_fstop اختياري (مثل 2.6) يفعّل عمق الميدان السينمائي
    والبؤرة على الهدف — أساس «حرفية» المظهر المرجعي.
    """
    cam_data = bpy.data.cameras.new("EDUAI_Camera")
    cam_data.lens = focal_length
    cam = bpy.data.objects.new("EDUAI_Camera", cam_data)
    bpy.context.scene.collection.objects.link(cam)
    cam.location = location

    empty = bpy.data.objects.new("EDUAI_Target", None)
    bpy.context.scene.collection.objects.link(empty)
    empty.location = target

    constraint = cam.constraints.new(type="TRACK_TO")
    constraint.target = empty
    bpy.context.scene.camera = cam
    if dof_fstop:
        enable_depth_of_field(cam, fstop=dof_fstop, focus_object=empty)
    return cam, empty


def setup_three_point_lighting(key_color=THEME["primary"],
                               fill_color=THEME["tertiary"],
                               rim_color=THEME["secondary"],
                               energy=(900, 350, 600)):
    """إضاءة ثلاثية النقاط بألوان العلامة — مفتاح برتقالي + تعبئة دافئة + خلفية."""
    specs = [
        ("Key", key_color, energy[0], (4.5, -4.0, 5.0)),
        ("Fill", fill_color, energy[1], (-5.5, -3.0, 3.0)),
        ("Rim", rim_color, energy[2], (-2.0, 5.5, 4.0)),
    ]
    for name, color, watt, loc in specs:
        light_data = bpy.data.lights.new(f"EDUAI_{name}", type="AREA")
        light_data.energy = watt
        light_data.color = color
        light_data.size = 4.0
        light = bpy.data.objects.new(f"EDUAI_{name}", light_data)
        bpy.context.scene.collection.objects.link(light)
        light.location = loc


# ------------------------------------------------- v3.7 ملفات أداء الرندر
# ثلاث لوحات جودة جاهزة (draft/standard/final) تُقرأ من render_profiles.json —
# المعاينة السريعة أصبحت قراراً واحداً بدل تعديل العينات يدوياً في كل مشهد.
_PROFILES_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "render_profiles.json")


def load_profile(profile: str = "standard") -> dict:
    """يقرأ لوحة الجودة المطلوبة من render_profiles.json.

    draft   = معاينة سريعة (ربع دقة، عينات قليلة) — للتحقق البنيوي قبل البناء.
    standard = الإنتاج الافتراضي (نفس إعدادات v3.6).
    final    = الإتقان النهائي (عينات كاملة) — قبل /master؛ v3.8: بلا bloom إضافي
    """
    import json
    with open(_PROFILES_PATH, encoding="utf-8") as fh:
        profiles = json.load(fh)
    if profile not in profiles:
        raise ValueError(f"[eduai] لوحة جودة غير معروفة: {profile} "
                         f"(المتاح: {', '.join(profiles)})")
    return profiles[profile]


def render_settings(resolution=(1920, 1080), samples: int = 128, engine=None,
                    profile: str = None):
    """إعدادات الرندر الموحدة مع تفاوت توافق الإصدارات.

    engine: None = متغير البيئة EDUAI_ENGINE وإلا "eevee".
    "cycles" = رندر على المعالج — يعمل في RDP/VM بلا بطاقة رسومية.
    profile: v3.7 — اسم لوحة الجودة (draft/standard/final) من
    render_profiles.json؛ إذا مُرّر فهو يطغى على samples الافتراضية
    ويمكنه تصغير الدقة (resolution_scale) للمعاينات السريعة.
    """
    res = list(resolution)
    if profile:
        prof = load_profile(profile)
        samples = prof.get("samples", samples)
        if prof.get("resolution_scale"):
            res = [int(resolution[0] * prof["resolution_scale"] / 100),
                   int(resolution[1] * prof["resolution_scale"] / 100)]
        if prof.get("engine"):
            engine = prof["engine"]
    if engine is None:
        engine = os.environ.get("EDUAI_ENGINE", "eevee")
    scene = bpy.context.scene
    if engine == "cycles":
        scene.render.engine = "CYCLES"
        scene.cycles.device = "CPU"
        scene.cycles.samples = 96
        scene.cycles.use_denoising = True
    else:
        try:
            scene.render.engine = "BLENDER_EEVEE_NEXT"  # Blender 4.2+
        except TypeError:
            scene.render.engine = "BLENDER_EEVEE"       # Blender 3.x - 4.1
        if hasattr(scene.eevee, "taa_render_samples"):
            scene.eevee.taa_render_samples = samples
    # v3.4 — جودة «حرفية» إضافية (بلا كسر توافق عبر الإصدارات)
    for attr, val in (("use_soft_shadows", True),
                      ("shadow_cube_size", "1024"),
                      ("use_raytracing", True)):
        if hasattr(scene.eevee, attr):
            setattr(scene.eevee, attr, val)
    if hasattr(scene.render, "use_high_quality_normals"):
        scene.render.use_high_quality_normals = True
    scene.render.resolution_x, scene.render.resolution_y = res
    scene.render.film_transparent = False
    try:
        scene.render.image_settings.file_format = "FFMPEG"  # Blender <= 4.x
        scene.render.ffmpeg.format = "MPEG4"
        scene.render.ffmpeg.codec = "H264"
        scene.render.ffmpeg.constant_rate_factor = "HIGH"
    except (TypeError, AttributeError):
        # Blender 5.0+: "FFMPEG" removed from the image_settings enum.
        # Keep the ffmpeg properties when available; stills force PNG in
        # render_still, and full animations on 5.0+ need a follow-up port.
        ff = getattr(scene.render, "ffmpeg", None)
        if ff is not None:
            for attr, val in (("format", "MPEG4"), ("codec", "H264"),
                              ("constant_rate_factor", "HIGH")):
                if hasattr(ff, attr):
                    try:
                        setattr(ff, attr, val)
                    except TypeError:
                        pass
    return scene


def render_still(filepath, engine=None, samples: int = 48, resolution_scale: int = 100,
                 profile: str = None):
    """معاينة PNG موحّدة — تعمل حتى بلا GPU عبر --engine cycles.

    engine=None يقرأ متغير البيئة EDUAI_ENGINE وإلا "eevee".
    profile: v3.7 — لوحة جودة من render_profiles.json؛ "draft" تختصر زمن
    المعاينة إلى جزء يسير (ربع دقة + 16 عينة) دون لمس كود المشهد.
    الانهيار الأصلي (EXCEPTION_ACCESS_VIOLATION بعد «No OpenGL vendor detected»)
    سببه غياب سياق OpenGL في RDP/VM — انهيار أصلي لا يلتقطه Python،
    والحل الوحيد المضمون هو Cycles على المعالج.
    """
    if profile:
        prof = load_profile(profile)
        samples = prof.get("still_samples", samples)
        resolution_scale = prof.get("resolution_scale", resolution_scale)
        if prof.get("engine"):
            engine = prof["engine"]
    if engine is None:
        engine = os.environ.get("EDUAI_ENGINE", "eevee")
    scene = bpy.context.scene
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = str(filepath)
    scene.render.resolution_percentage = max(10, min(int(resolution_scale), 200))
    if engine == "cycles":
        scene.render.engine = "CYCLES"
        scene.cycles.device = "CPU"
        scene.cycles.samples = int(samples)
        scene.cycles.use_denoising = True
    else:
        try:
            scene.render.engine = "BLENDER_EEVEE_NEXT"  # Blender 4.2+
        except TypeError:
            scene.render.engine = "BLENDER_EEVEE"       # Blender 3.x - 4.1
        if hasattr(scene.eevee, "taa_render_samples"):
            scene.eevee.taa_render_samples = 64
        print("[eduai] تنبيه: eevee يحتاج سياق GPU — إن انهار الرندر أعد المحاولة بـ --engine cycles")
    bpy.ops.render.render(write_still=True)
    print(f"[eduai] preview ({engine}): {filepath}")


def parse_cli_args():
    """يقرأ الوسائط بعد الفاصل -- (طريقة بلندر الرسمية للسكريبتات)."""
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description="EDUAI Blender Scene")
    parser.add_argument("--output", default="//render.mp4")
    parser.add_argument("--frames", default="0-1200", help="مثال: 0-1200")
    args = parser.parse_args(argv)
    start, end = (int(x) for x in args.frames.split("-"))
    return args.output, start, end


def render_animation(output_path: str, frame_start: int, frame_end: int):
    scene = bpy.context.scene
    scene.frame_start = frame_start
    scene.frame_end = frame_end
    scene.render.filepath = output_path
    bpy.ops.render.render(animation=True)
    print(f"[EDUAI] تم الرندر: {output_path} ({frame_start}-{frame_end})")


def clear_scene():
    """مسح المشهد الافتراضي (المكعب والضوء) قبل البناء."""
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)


# ================================================================ v3.4 — المظهر الاحترافي
# ترقية «حرفية الأشكال»: نقل المظهر من مخططات مسطحة إلى مستوى رندرات
# الخلايا الطبية المرجعية — كله داخل لوحة العلامة (كحلي/برتقالي/كريم).


def _set_input(bsdf, names, value):
    """يعيّن مدخلاً بالاسم عبر إصدارات Blender (4.x ثم 3.x) — أو يتجاهله."""
    for n in names:
        if n in bsdf.inputs:
            bsdf.inputs[n].default_value = value
            return True
    return False


def finish_organic(obj, levels: int = 2):
    """تنعيم عضوي كامل: shade smooth + Subsurf — الصورة المرجعية للأشكال العضوية."""
    for poly in getattr(obj.data, "polygons", []):
        poly.use_smooth = True
    if obj.modifiers.get("eduai_smooth") is None:
        mod = obj.modifiers.new("eduai_smooth", "SUBSURF")
        mod.levels = levels
    return obj


def make_membrane(name, shell=THEME["text"], edge=THEME["tertiary"],
                  roughness: float = 0.07, ior: float = 1.40,
                  transmission: float = 0.9, edge_glow: float = 0.30):
    """غشاء بلوري شبه شفاف — v3.4 «حرفية الأشكال».

    المظهر المرجعي (رندرات المجهر الطبية): شفاف في المواجهة، أكثف عند
    الحواف — عقدة فريزنل تقود كثافة الحافة من زاوية الرؤية.
    v3.8 anti-slop: سقف الفريزنل خُفّض (0.05→0.40) — ليزر حافة يُقرأ ولا
    يتوهج؛ مع bloom معطّل افتراضياً يبدو الغشاء زجاجاً علمياً لا فقاعة
    نيون. shell: لون جسم الغشاء (كريم افتراضياً)؛ edge: لون الحافة.
    """
    mat, nodes = _new_material(name)
    bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (*shell, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["IOR"].default_value = ior
    _set_input(bsdf, ("Transmission Weight", "Transmission"), transmission)
    _set_input(bsdf, ("Emission Color", "Emission"), (*edge, 1.0))
    if "Emission Strength" in bsdf.inputs:
        # فريزنل → MapRange(0.05→0.40): الحواف تكثف قليلاً والمواجهة زجاج
        tree = mat.node_tree
        fres = nodes.new("ShaderNodeFresnel")
        fres.inputs["IOR"].default_value = ior
        mr = nodes.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value = 0.0
        mr.inputs["From Max"].default_value = 1.0
        mr.inputs["To Min"].default_value = 0.05
        mr.inputs["To Max"].default_value = 0.40
        tree.links.new(fres.outputs[0], mr.inputs["Value"])
        tree.links.new(mr.outputs[0], bsdf.inputs["Emission Strength"])
        bsdf.inputs["Emission Strength"].default_value = edge_glow  # سقف إن فُكّ الربط
    else:  # Blender 3.x: قوة الحافة تُخبز في لون الانبعاث
        bsdf.inputs["Emission"].default_value = tuple(
            v * edge_glow * 0.6 for v in (*edge, 1.0))
    mat.blend_method = "BLEND" if hasattr(mat, "blend_method") else "AUTO"
    return mat


def make_organelle(name, color, roughness: float = 0.32, subsurface: float = 0.42,
                   sheen: float = 0.28, coat: float = 0.12,
                   glow: float = 0.0, glow_color=THEME["tertiary"]):
    """عضية مصقولة ممتلئة — v3.4.

    جسم لامع بملمس بشرة (subsurface) + لمعان حريري (sheen) + طلاء رقيق
    (coat) — مثل المتقدرات والشبيكات المنتفخة اللامعة في المراجع.
    glow: توهج داخلي خافت اختياري (0 = معتم تماماً).
    """
    mat, nodes = _new_material(name)
    bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    _set_input(bsdf, ("Subsurface Weight", "Subsurface"), subsurface)
    _set_input(bsdf, ("Sheen Weight", "Sheen"), sheen)
    _set_input(bsdf, ("Coat Weight", "Clearcoat"), coat)
    if glow > 0:
        _set_input(bsdf, ("Emission Color", "Emission"), (*glow_color, 1.0))
        if "Emission Strength" in bsdf.inputs:
            bsdf.inputs["Emission Strength"].default_value = glow
        else:
            bsdf.inputs["Emission"].default_value = tuple(
                v * glow for v in (*glow_color, 1.0))
    return mat


def enable_depth_of_field(cam, fstop: float = 2.6,
                          focus_object=None, focus_distance: float = None):
    """عمق ميدان سينمائي — v3.4: العنصر الأول في «حرفية» المراجع.

    f/2.2–2.8 مع عدسة 55-70 مم يعطي مموّه الخلفية الناعم الذي يميّز
    رندرات الخلايا الاحترافية. يعيد True إن نجح التفعيل.
    """
    dof = getattr(cam.data, "dof", None)
    if dof is None:
        return False
    dof.use_dof = True
    dof.aperture_fstop = fstop
    if focus_object is not None:
        dof.focus_object = focus_object
    elif focus_distance:
        dof.focus_distance = focus_distance
    return True


def set_world_haze(color=THEME["bg_deep"], density: float = 0.0):
    """هالة حجمية خافتة — v3.8 anti-slop: معطّلة افتراضياً (density=0).

    تُفعّل صراحة عند حاجة علمية فقط (ظاهرة جوية حقيقية). عند density ≤ 0
    تُزال أي عقدة حجمية سابقة ويُعاد المشهد نظيفاً.
    """
    world = bpy.context.scene.world
    if world is None or not world.use_nodes:
        set_world_background()
        world = bpy.context.scene.world
    tree = world.node_tree
    vol = tree.nodes.get("eduai_volume")
    if density <= 0:
        if vol is not None:
            tree.nodes.remove(vol)
        out = tree.nodes.get("World Output")
        if out is not None:
            for l in list(out.inputs["Volume"].links):
                tree.links.remove(l)
        return None
    if vol is None:
        vol = tree.nodes.new("ShaderNodeVolumePrincipled")
        vol.name = "eduai_volume"
    vol.inputs["Color"].default_value = (*color, 1.0)
    vol.inputs["Density"].default_value = density
    out = tree.nodes.get("World Output")
    if out is not None:
        tree.links.new(vol.outputs[0], out.inputs["Volume"])
    return vol


def add_bokeh_particles(center=(0, 0, 0), count: int = 0, inner: float = 3.4,
                        outer: float = 9.0, size=(0.02, 0.10),
                        seed: int = 20261209, strength: float = 2.4,
                        palette=(THEME["tertiary"], THEME["warning"], THEME["text"])):
    """غبار بوكيه عائم — v3.8 anti-slop: معطّل افتراضياً (count=0).

    الغبار الضوئي العائم من أوضح علامات مظهر «رندر الـAI» — لا يُستدعى
    إلا عند دواعٍ علمية صريحة (تعليق حيوي حقيقي تحت المجهر مثلاً) وبطلب
    صريح من المشهد. count ≤ 0 يعيد قائمة فارغة فوراً.
    """
    if count <= 0:
        return []
    rng = random.Random(seed)
    mats = [make_emissive(f"eduai_bokeh_{i}", c, strength=strength)
            for i, c in enumerate(palette)]
    made = []
    for i in range(count):
        u, v = rng.random(), rng.random()
        theta = 2 * math.pi * u
        phi = math.acos(2 * v - 1)
        r = rng.uniform(inner, outer)
        loc = (center[0] + r * math.sin(phi) * math.cos(theta),
               center[1] + r * math.sin(phi) * math.sin(theta),
               center[2] + r * math.cos(phi) * 0.75)  # فلطحة خفيفة حول مستوى الموضوع
        bpy.ops.mesh.primitive_ico_sphere_add(
            radius=rng.uniform(*size), subdivisions=1, location=loc)
        mote = bpy.context.active_object
        mote.name = f"Bokeh_{i:03d}"
        mote.data.materials.append(mats[i % len(mats)])
        made.append(mote)
    return made


def add_depth_layers(build_fn, placements, name_prefix: str = "Profondeur"):
    """طبقات عمق مموّهة — v3.4: نسخ «خلايا شقيقة» من نفس البنّاء في
    خلفية/مقدمة المشهد؛ عمق الميدان يموّهها فتقرأ عمقاً حقيقياً كما في
    المراجع (خلايا مجاورة خارج البؤرة حول الموضوع الرئيس).

    build_fn(scale=…) يعيد قاموس مكتبة {objects, center} — نفس عقد
    بنّائو engines/blender/library. placements: [{loc, scale, rot_z}].
    """
    groups = []
    for k, spec in enumerate(placements):
        built = build_fn(scale=spec.get("scale", 1.0))
        off = spec.get("loc", (0, 0, 0))
        rot_z = spec.get("rot_z", 0.0)
        for obj in (built.get("objects") or {}).values():
            if obj is None:
                continue
            obj.name = f"{name_prefix}_{k:02d}_{obj.name}"
            obj.location = (obj.location[0] + off[0],
                            obj.location[1] + off[1],
                            obj.location[2] + off[2])
            if rot_z:
                obj.rotation_euler = (obj.rotation_euler[0],
                                      obj.rotation_euler[1],
                                      obj.rotation_euler[2] + rot_z)
        groups.append(built)
    return groups


def setup_film_look(bloom: float = 0.0):
    """طبقة ما بعد الرندر — v3.8 anti-slop: bloom معطّل افتراضياً.

    الـbloom (Fog Glow) كان يعطي كل مشهد «لمعان الـAI» المميز — الآن لا
    يُطبّق شيء ما لم يُطلب صراحة بقيمة موجبة (dواٍ علمي نادر). عند
    bloom ≤ 0 يُختصر المسار على رابط مباشر رندر→مخرج.
    """
    scene = bpy.context.scene
    scene.use_nodes = True
    tree = scene.node_tree
    rl = tree.nodes.get("RenderLayers") or tree.nodes.new("CompositorNodeRLayers")
    comp = tree.nodes.get("Composite") or tree.nodes.new("CompositorNodeComposite")

    if bloom <= 0:
        # مسار نظيف بلا توهج: أي عقدة glare سابقة تُزال
        old = tree.nodes.get("eduai_glare")
        if old is not None:
            tree.nodes.remove(old)
        tree.links.new(rl.outputs[0], comp.inputs["Image"])
        return tree

    glare = tree.nodes.get("eduai_glare") or tree.nodes.new("CompositorNodeGlare")
    glare.name = "eduai_glare"
    glare.glare_type = "FOG_GLOW"
    glare.quality = "MEDIUM"
    glare.mix = bloom

    tree.links.new(rl.outputs[0], glare.inputs["Image"])
    tree.links.new(glare.outputs[0], comp.inputs["Image"])
    return tree
