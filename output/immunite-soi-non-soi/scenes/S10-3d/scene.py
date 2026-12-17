# -*- coding: utf-8 -*-
"""
S10 — العلامات النسيجية HLA (Blender 5.3 headless, bpy خالص)
============================================================
المشهد المجسم الوحيد للدرس `immunite-soi-non-soi` (وحدة U4 + مكتبة U1).

المحتوى العلمي (من storyboard.json → S10، lesson.json F06 + F10):
- خلية جسمية مجسمة: غشاء + نواة + عضيات — البنّاء الجاهز `build_somatic_cell`
  من `engines/blender/library/cells.py` (U1) يُستهلك كما هو، بلا تعديل قوالب مشتركة.
- أشعة بروتينات سكرية صغيرة ملونة على الغشاء = مستضدات التوافق HLA
  (Human Leucocyte Antigen). كل خلية حاوية لنواة تحمل HLA classe I؛
  و HLA classe II على خلايا المناعة (macrophages/monocytes/lymphocytes — F10)،
  لذا تُعرض على هذه الخلية الجسمية أشعة HLA classe I فقط؛ توزيع HLA classe II
  يُوصَف بالتسميات في طبقة Remotion (DiagramLabel) لا داخل 3D.
- نبض خفيف لأشعة HLA (scale pulse) — لا حركة سريعة.
- اكتشاف Jean Dausset 1956 (F06) وتطابق العلامات = التوافق النسيجي
  (histocompatibilité) — نص/تسميات طبقة Remotion، لا نصوص داخل 3D.

الكاميرا: لقطة افتتاحية wide ثم تقريب بطيء (dolly-in) + دوران turntable
هادئ ~30° خلال المشهد. لا حركات سريعة. لا motion blur.

الرندر: افتراضي EEVEE (BLENDER_EEVEE، 1920×1080، 128 عينة) — مع تعامل
متوافق مع Blender 5.3. في البيئات بلا GPU/Vulkan ينهار EEVEE (وهو موثّق في
engines/blender/README.md)؛ عندها يُكرَم متغيّر البيئة `EDUAI_ENGINE=cycles`
(هذا الجهاز مضبوط عليه) للرندر على المعالج Cycles CPU بنفس العينات 128.
المواد والإضاءة والخلفية والكاميرا حصراً من `eduai_materials.py`.
`random.seed` ثابت. `frame_end = 945` (31.5 ث × 30)؛ `--frames a-b`؛ `--output`.

التشغيل:
    blender --background --python scene.py -- --output preview.mp4 --frames 0-945
"""
import math
import os
import random
import sys

# --- جذر محرك Blender + مكتبة U1 (لا تعديل على القوالب المشتركة) ---------------
_SCENE_DIR = os.path.dirname(os.path.abspath(__file__))
BL_DIR = os.path.normpath(os.path.join(_SCENE_DIR, os.pardir, os.pardir,
                                       os.pardir, os.pardir, "engines", "blender"))
sys.path.insert(0, BL_DIR)
sys.path.insert(0, os.path.join(BL_DIR, "library"))

import bpy  # noqa: E402

from eduai_materials import (  # noqa: E402
    THEME, clear_scene, make_emissive, parse_cli_args, render_animation,
    render_settings, set_world_background, setup_camera, setup_three_point_lighting,
)
from library.cells import build_somatic_cell  # noqa: E402

# ---------------------------------------------------------------- ثوابت
SEED = 20260102                 # بذرة ثابتة — رندر قابل للتكرار
FPS = 30
FRAME_END = 945                 # 31.5 ث × 30
RESOLUTION = (1920, 1080)
SAMPLES = 128
SCALE = 1.0                     # مقياس الخلية (المرجع ~2 وحدة عالمية)
ORGANELLE_COUNT = 9             # متقدرات + غولجي (build_somatic_cell الافتراضي)

HLA_SPIKE_COUNT = 48            # عدد أشعة HLA الموزعة على الغشاء
HLA_COLOR = THEME["warning"]    # لون أشعة HLA (كهرماني — من الثيم لا ألوان صلبة)
HLA_EMISSION = 1.6              # توهج خفيف للأشعة (make_emissive من eduai_materials)
PULSE_PERIOD = 60               # إطارات لكل نبضة (~2 ثانية)
PULSE_AMPLITUDE = 0.16          # نبض خفيف ±16%

# مقياس الغشاء في build_somatic_cell (لتوزيع الأشعة على السطح الحقيقي)
MEMBRANE_SCALE = (1.0, 0.82, 0.90)

# الكاميرا
CAM_START = (4.4, -6.4, 3.4)    # لقطة افتتاحية wide
CAM_END = (2.6, -3.9, 2.1)      # تقريب بطيء (dolly-in)
CAM_FOCAL = 55
TURNTABLE_DEG = 30.0            # دوران turntable هادئ إجمالاً


# ------------------------------------------------- توافق Blender 5.3 (Capsule)
def _install_capsule_shim():
    """Blender 5.3 أزال `bpy.ops.mesh.primitive_capsule_add` الذي يستدعيه
    `build_somatic_cell`. نضيف بديلاً وقت التشغيل (لا تعديل للملف المشترك):
    كبسولة = أسطوانة + نصفي كرة موصولة ككائن واحد. البديل لا يُستخدم إن وُجد
    المشغّل الأصلي (Blender 4.3–4.x)."""
    real_mesh = bpy.ops.mesh
    if 'primitive_capsule_add' in dir(real_mesh):
        return

    from mathutils import Vector  # noqa: WPS433

    def capsule_add(radius=1.0, depth=1.0, location=(0, 0, 0),
                    rotation=(0, 0, 0), **_kw):
        r = float(radius)
        h = max(float(depth), 0.0) / 2.0
        for o in bpy.context.scene.objects:
            o.select_set(False)
        real_mesh.primitive_cylinder_add(radius=r, depth=max(float(depth), 0.0),
                                         location=(0, 0, 0), vertices=16)
        cyl = bpy.context.active_object
        real_mesh.primitive_uv_sphere_add(radius=r, location=(0, 0, h))
        top = bpy.context.active_object
        real_mesh.primitive_uv_sphere_add(radius=r, location=(0, 0, -h))
        bot = bpy.context.active_object
        for o in (cyl, top, bot):
            o.select_set(True)
        bpy.context.view_layer.objects.active = cyl
        bpy.ops.object.join()
        obj = bpy.context.active_object
        obj.location = Vector(location)
        obj.rotation_euler = rotation
        return {'FINISHED'}

    class _MeshProxy:
        def __init__(self, real):
            object.__setattr__(self, '_real', real)

        def __getattr__(self, name):
            if name == 'primitive_capsule_add':
                return capsule_add
            return getattr(self._real, name)

        def __setattr__(self, name, value):
            setattr(self._real, name, value)

    bpy.ops.mesh = _MeshProxy(real_mesh)


# ------------------------------------------------------- أشعة HLA على الغشاء
def _fibonacci_sphere(n):
    """توزيع نقاط بالتساوي على كرة (Fibonacci) — أشعة متباعدة طبيعياً."""
    pts = []
    golden = math.pi * (3.0 - math.sqrt(5.0))
    for i in range(n):
        z = 1.0 - (2.0 * i + 1.0) / n
        radius = math.sqrt(max(0.0, 1.0 - z * z))
        theta = golden * i
        pts.append((math.cos(theta) * radius, math.sin(theta) * radius, z))
    return pts


def build_hla_spikes(cell, count=HLA_SPIKE_COUNT):
    """أشعة HLA: بروتين سكري صغير ملون على الغشاء (أساس بروتين + رأس سكري).

    HLA classe I على كل خلية حاوية لنواة (F10). الشعرة = أسطوانة رفيعة +
    كرة صغيرة عند الطرف، تنبت شعاعياً خارج الغشاء الإهليلجي. نبض خفيف على
    المقياس عبر keyframes. لا نصوص. المادة من `make_emissive` (eduai_materials)
    بلون THEME. الاسم: HLA_I_XX. تُعاد قائمة الكائنات.
    """
    from mathutils import Vector  # noqa: WPS433

    scene = bpy.context.scene
    mat = make_emissive("eduai_hla_I", HLA_COLOR, strength=HLA_EMISSION)

    base_radius = SCALE
    a, b, c = (MEMBRANE_SCALE[0] * base_radius,
               MEMBRANE_SCALE[1] * base_radius,
               MEMBRANE_SCALE[2] * base_radius)
    stem_len = 0.16 * SCALE
    stem_r = 0.018 * SCALE
    cap_r = 0.038 * SCALE
    # أشعة class I على الخلية الجسمية — لا خلية مناعية، لذا لا أشعة class II هنا.

    caps, stems = [], []
    for i, (ux, uy, uz) in enumerate(_fibonacci_sphere(count)):
        # نقطة على سطح الإهليلج: (a·ux, b·uy, c·uz)؛ العادية ~ (ux/a, uy/b, uz/c)
        surf = Vector((a * ux, b * uy, c * uz))
        normal = Vector((ux / a, uy / b, uz / c)).normalized()

        # أساس الشعرة (بروتين): أسطوانة رفيعة تنبت خارج الغشاء
        bpy.ops.mesh.primitive_cylinder_add(
            radius=stem_r, depth=stem_len, vertices=8,
            location=tuple(surf + normal * (stem_len * 0.5)),
        )
        stem = bpy.context.active_object
        stem.name = f"HLA_I_stem_{i:02d}"
        stem.rotation_euler = normal.to_track_quat('Z', 'Y').to_euler()
        stem.data.materials.append(mat)
        for poly in stem.data.polygons:
            poly.use_smooth = True

        # رأس الشعرة (جزء سكري): كرة صغيرة عند الطرف الخارجي
        bpy.ops.mesh.primitive_uv_sphere_add(
            radius=cap_r, segments=12, ring_count=8,
            location=tuple(surf + normal * stem_len),
        )
        cap = bpy.context.active_object
        cap.name = f"HLA_I_{i:02d}"
        cap.data.materials.append(mat)
        for poly in cap.data.polygons:
            poly.use_smooth = True

        caps.append(cap)
        stems.append(stem)

    # نبض خفيف لأشعة HLA (scale pulse) — موحّد على الشعيرة والطرف السكري معاً
    scene.frame_start = 0
    scene.frame_end = FRAME_END
    for i, (cap, stem) in enumerate(zip(caps, stems)):
        phase = i * (2.0 * math.pi / count)
        _keyframe_pulse(cap, phase)
        _keyframe_pulse(stem, phase, amount=PULSE_AMPLITUDE * 0.5)

    return caps + stems


def _keyframe_pulse(obj, phase, amount=PULSE_AMPLITUDE, step=15):
    """keyframes للمقياس بشكل جيبي خفيف عبر كامل المدة (نبض HLA، موحّد)."""
    base = tuple(obj.scale)
    period = PULSE_PERIOD / float(FPS)  # ثوانٍ لكل نبضة

    def factor(frame):
        return 1.0 + amount * math.sin(2.0 * math.pi * (frame / FPS) / period + phase)

    for frame in range(0, FRAME_END, step):
        s = factor(frame)
        obj.scale = (base[0] * s, base[1] * s, base[2] * s)
        obj.keyframe_insert(data_path="scale", frame=frame)
    s = factor(FRAME_END)
    obj.scale = (base[0] * s, base[1] * s, base[2] * s)
    obj.keyframe_insert(data_path="scale", frame=FRAME_END)


# ----------------------------------------------------------------- الكاميرا
def _orbit(radius, azimuth_deg, z):
    """موقع كاميرا حول المحور Z عند سمت azimuth_deg وارتفاع z ونصف قطر radius."""
    az = math.radians(azimuth_deg)
    # السمت البدائية ~ -90° (الكاميرا أمام الخلية على المحور -Y)
    return (radius * math.cos(az), radius * math.sin(az), z)


def animate_camera(cam, frames_total):
    """turntable هادئ ~30° + dolly-in بطيء + لقطة افتتاحية wide."""
    # الكاميرا تتعقب الهدف (EDUAI_Target عند الأصل) عبر TRACK_TO من setup_camera.
    # نبدأ من السمت ~ -90° (أمام الخلية) ثم ندور +30° إجمالاً مع تقريب النصف قطر.
    r0 = math.sqrt(CAM_START[0] ** 2 + CAM_START[1] ** 2)
    r1 = math.sqrt(CAM_END[0] ** 2 + CAM_END[1] ** 2)
    z0, z1 = CAM_START[2], CAM_END[2]
    az0 = math.degrees(math.atan2(CAM_START[1], CAM_START[0]))

    cam.location = _orbit(r0, az0, z0)
    cam.keyframe_insert(data_path="location", frame=0)
    cam.location = _orbit(r1, az0 + TURNTABLE_DEG, z1)
    cam.keyframe_insert(data_path="location", frame=frames_total)


# ------------------------------------------------------- إعدادات الرندر 5.3
def _apply_output_format(scene):
    """FFMPEG/MPEG4/H264 بطريقة متوافقة مع Blender 4.x و 5.x."""
    img = scene.render.image_settings
    # Blender 5.x يتطلب media_type=VIDEO قبل FFMPEG
    if 'media_type' in img.bl_rna.properties.keys():
        img.media_type = 'VIDEO'
    img.file_format = 'FFMPEG'
    scene.render.ffmpeg.format = 'MPEG4'
    scene.render.ffmpeg.codec = 'H264'
    scene.render.ffmpeg.constant_rate_factor = 'HIGH'


def apply_render_settings(scene, engine=None):
    """يستخدم `render_settings` المشتركة، مع توافق Blender 5.3 + 128 عينة.

    engine=None → يُكرَم EDUAI_ENGINE في render_settings (الافتراضي eevee؛
    `EDUAI_ENGINE=cycles` للرندر على المعالج حيث ينهار EEVEE بلا GPU)."""
    samples = int(os.environ.get("EDUAI_SAMPLES", str(SAMPLES)))
    try:
        render_settings(resolution=RESOLUTION, samples=samples, engine=engine)
    except TypeError:
        # Blender 5.3 لا يقبل image_settings.file_format='FFMPEG' قبل media_type=VIDEO
        scene.render.resolution_x, scene.render.resolution_y = RESOLUTION
        scene.render.film_transparent = False
        _apply_output_format(scene)
    else:
        # ضمان إعدادات المخرج للفيديو حتى لو نجحت الدالة المشتركة
        scene.render.resolution_x, scene.render.resolution_y = RESOLUTION
        scene.render.film_transparent = False
        _apply_output_format(scene)

    # التطبيع: 128 عينة، لا motion blur، 30fps
    if scene.render.engine == 'CYCLES':
        scene.cycles.samples = samples
        scene.cycles.use_denoising = True
    elif hasattr(scene.eevee, 'taa_render_samples'):
        scene.eevee.taa_render_samples = samples
    scene.render.use_motion_blur = False
    scene.render.fps = FPS
    scene.render.fps_base = 1.0


# --------------------------------------------------------------------- main
def main():
    output, frame_start, frame_end = parse_cli_args()
    random.seed(SEED)

    _install_capsule_shim()

    clear_scene()
    set_world_background()                       # خلفية كحلية موحدة (THEME bg_deep)
    cam, _target = setup_camera(location=CAM_START, target=(0, 0, 0), focal_length=CAM_FOCAL)
    setup_three_point_lighting()                 # إضاءة ثلاثية النقاط (مفتاح+تعبئة+خلفية)

    scene = bpy.context.scene
    apply_render_settings(scene, engine=os.environ.get("EDUAI_ENGINE") or None)

    # ضمان مدة المشهد: frame_end = 945 (31.5 ث × 30) قبل إدراج keyframes
    scene.frame_start = 0
    scene.frame_end = FRAME_END

    # --- البنّاء الجاهز من مكتبة U1 (لا هندسة من الصفر، لا تعديل قوالب) -------
    cell = build_somatic_cell(scale=SCALE, organelle_count=ORGANELLE_COUNT)
    membrane = cell["objects"].get("membrane")
    # إزالة subsurf الزائد على الغشاء (كرة أصلاً ناعمة، 48×32) لتخفيف الرندر —
    # تعديل نسخة المشهد لا الملف المشترك؛ الشكل العلمي لا يتغير.
    if membrane is not None:
        for _mod in list(membrane.modifiers):
            membrane.modifiers.remove(_mod)

    # --- أشعة HLA classe I على الغشاء (مستضدات التوافق الذاتية) --------------
    build_hla_spikes(membrane, count=HLA_SPIKE_COUNT)

    # --- الكاميرا: wide → dolly-in + turntable 30° ---------------------------
    animate_camera(cam, FRAME_END)

    # --- المخرج --------------------------------------------------------------
    os.makedirs(os.path.dirname(os.path.abspath(output)) or ".", exist_ok=True)
    # render_animation المشتركة تضبط frame_start/frame_end وترندر
    render_animation(output, frame_start, frame_end)


if __name__ == "__main__":
    main()
