# -*- coding: utf-8 -*-
"""
S05 — Coupe de la moelle épinière et fuseau neuromusculaire
============================================================
المشهد ثلاثي الأبعاد الوحيد في درس «réflexe myotatique» (لغة الدرس: fr).
31.5 ثانية — 945 إطاراً — 30 إطاراً/ثانية — 1920×1080.

البنّاء: مكتبة U1 `engines/blender/library/neuro.py` →
        `build_spinal_reflex_arc(scale=SCALE)` (الأصل U7: svt-nerveux-arc-reflexe،
        الحالة review / review.status = pending).

المشهد:
  - coupe transversale de la moelle épinière : substance grise en papillon
    (cornes dorsales + cornes ventrales) dans la substance blanche ;
  - fuseau neuromusculaire (fuseau + fibre musculaire) ;
  - voie sensitive Ia : fuseau → ganglion rachidien dorsal → synapse centrale ;
  - voie motrice : corne ventrale → fibre musculaire.
  - النصوص/التسميات لا تُوضع في 3D (قاعدة المحرك) — طبقة Remotion فوق المقطع.

الحركة:
  - turntable هادئ 27° مع dolly-in 18% على مدى المشهد كله (لا حركات سريعة) ؛
  - نبضتان مضيئتان تدلّان على *اتجاه* الرسالة: حسية نحو المركز ثم محركة نحو العضلة ؛
  - توهج المشبك المركزي يتصاعد عند لحظة التبديل.

التشغيل:
    blender --background --python scene.py -- --output <out.mp4> --frames 1-945
    blender --background --python scene.py -- --preview --output preview.mp4
    blender --background --python scene.py -- --stills 1,300,600 --res 50 --engine cycles
"""
import argparse
import math
import os
import sys

# ------------------------------------------------------------------ مسارات
def _studio_root(start):
    """يصعد في الشجرة حتى يجد engines/blender/library (لا يفترض عمقاً ثابتاً)."""
    path = os.path.abspath(start)
    while True:
        if os.path.isdir(os.path.join(path, "engines", "blender", "library")):
            return path
        parent = os.path.dirname(path)
        if parent == path:
            raise SystemExit("[eduai] لم أجد جذر الاستوديو (engines/blender/library)")
        path = parent


ROOT = _studio_root(os.path.dirname(os.path.abspath(__file__)))
BL_DIR = os.path.join(ROOT, "engines", "blender")
sys.path.insert(0, BL_DIR)

import bpy  # noqa: E402
from eduai_materials import (  # noqa: E402
    THEME, clear_scene, make_emissive, make_organic, render_settings,
    set_world_background, setup_camera, setup_three_point_lighting,
)
from library.neuro import build_spinal_reflex_arc  # noqa: E402
import library.neuro as _neuro  # noqa: E402


# ------------------------------------------------------ توافق: capsule primitive
# Blender 4.2 LTS لا يملك bpy.ops.mesh.primitive_capsule_add (أُضيف في إصدار أحدث)،
# بينما البنّاء U1 يستعمله للمغزل والليف العضلي. لا نعدّل المكتبة: نُلبس وحدة
# `bpy` المستوردة داخل neuro وحدةً بديلة تُوفّر البدائي وتُعيد كل شيء آخر كما هو.
def _capsule_add(radius=0.06, depth=0.4, location=(0, 0, 0), rotation=(0, 0, 0),
                 **kwargs):
    """بدائي «capsule» مكافئ: كرة UV يُفصل نصفاها بمقدار depth (الطول الكلي = depth + 2r)."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20,
                                         radius=radius, location=location,
                                         rotation=rotation)
    obj = bpy.context.active_object
    for vert in obj.data.vertices:
        if vert.co.z > 1e-6:
            vert.co.z += depth / 2.0
        elif vert.co.z < -1e-6:
            vert.co.z -= depth / 2.0
    return {"FINISHED"}


class _MeshOpsProxy:
    def __getattr__(self, name):
        if name == "primitive_capsule_add":
            return _capsule_add
        return getattr(bpy.ops.mesh, name)


class _OpsProxy:
    def __getattr__(self, name):
        if name == "mesh":
            return _MeshOpsProxy()
        return getattr(bpy.ops, name)


class _BpyProxy:
    def __getattr__(self, name):
        if name == "ops":
            return _OpsProxy()
        return getattr(bpy, name)


def ensure_capsule_operator():
    """يتحقق من وجود البدائي في هذه النسخة؛ يُركّب البديل عند الحاجة فقط."""
    try:
        bpy.ops.mesh.primitive_capsule_add.get_rna_type()
        return "native"
    except (RuntimeError, AttributeError, TypeError, KeyError):
        _neuro.bpy = _BpyProxy()
        print("[eduai] توافق: primitive_capsule_add غير متوفر — رُكّب بديل مكافئ")
        return "shim"


# ------------------------------------------------------------------ ثوابت
FPS = 30
TOTAL_FRAMES = 945          # 31.5 ث × 30
SCALE = 1.25                # تكبير النموذج لملء الكادر
RESOLUTION = (1920, 1080)

# مسارات البنّاء بالوحدات الأصلية (scale=1) — نضربها في SCALE للمزامنة
SPINDLE = (-1.65, -0.90, 0.10)
GANGLION = (-1.05, 0.35, 0.00)
SYNAPSE = (-0.18, 0.22, 0.00)
SOMA_MOTEUR = (0.20, -0.20, 0.00)
MUSCLE = (1.60, -0.85, 0.10)

# جدول المشهد (بالإطارات) — 31.5 ث
T_ESTABLISH = (1, 150)       # 5 ث: بانورامي هادئ، بلا نبض
T_SENSITIVE = (150, 405)     # 8.5 ث: النبضة الحسية Ia نحو المركز
T_CENTRE = (405, 480)        # 2.5 ث: المشبك المركزي (استقبال + تحويل)
T_MOTOR = (480, 780)         # 10 ث: الأمر المحرك نحو العضلة
T_SETTLE = (780, TOTAL_FRAMES)  # 5.5 ث: استقرار وتقريب بطيء


# ------------------------------------------------------------------ أدوات
def _s(v):
    """يضرب نقطة في مقياس النموذج."""
    return tuple(c * SCALE for c in v)


def _bi(mat, socket_name, value, frame):
    """يضع مفتاحاً على مدخل عقدة (Emission Strength مثلاً)."""
    node = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if node is None:
        return
    sock = node.inputs.get(socket_name)
    if sock is None:
        return
    sock.default_value = value
    sock.keyframe_insert(data_path="default_value", frame=frame)


def _smooth_curves(obj):
    """منحنى بيزييه مع مقابض تلقائية — حركة سينمائية بلا ارتجاف."""
    ad = obj.animation_data
    if not ad or not ad.action:
        return
    for fc in ad.action.fcurves:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"
            kp.handle_left_type = "AUTO_CLAMPED"
            kp.handle_right_type = "AUTO_CLAMPED"


def _pulse(name, material, waypoints, frame_start, frame_end, radius):
    """كرية مضيئة تسير على خط الألياف — تدلّ على اتجاه الرسالة العصبية.

    waypoints: [(frac, location_world), ...] بحيث frac ∈ [0,1] من زمن الرحلة.
    تظهر قبل الانطلاق وتختفي بعد الوصول (scale 0 ↔ 1).
    """
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=radius,
                                         location=waypoints[0][1])
    pulse = bpy.context.active_object
    pulse.name = name
    pulse.data.materials.append(material)
    for poly in pulse.data.polygons:
        poly.use_smooth = True

    span = max(1, frame_end - frame_start)
    for frac, loc in waypoints:
        pulse.location = loc
        pulse.keyframe_insert(data_path="location", frame=frame_start + round(frac * span))

    pulse.scale = (0.0, 0.0, 0.0)
    pulse.keyframe_insert(data_path="scale", frame=max(1, frame_start - 6))
    pulse.scale = (1.0, 1.0, 1.0)
    pulse.keyframe_insert(data_path="scale", frame=frame_start)
    pulse.keyframe_insert(data_path="scale", frame=frame_end)
    pulse.scale = (0.0, 0.0, 0.0)
    pulse.keyframe_insert(data_path="scale", frame=frame_end + 6)
    _smooth_curves(pulse)
    return pulse


def _mat(name):
    """مادة البنّاء باسمها (مجموعة من lib U1 — نُحرّك توهجها فقط، لا نستبدلها)."""
    return bpy.data.materials.get(name)


# ------------------------------------ تصحيح اتجاه الألياف (خلل في مكتبة U1)
# `neuro._euler_from_dir` تُرجع زوايا تنهار عند الاتجاهات الأفقية تقريباً، فتُوجَّه
# أسطوانات المحوار والوتر عمودياً على مسارها (قِطَع منفصلة بدل قوس متصل).
# لا نعدّل المكتبة: نُعيد ضبط دوران هذه الأجسام فقط من طرفَيها المعروفين.
AXON_ENDPOINTS = {
    "Reflex_AxoneSensible1": (SPINDLE, GANGLION),
    "Reflex_AxoneSensible2": (GANGLION, SYNAPSE),
    "Reflex_DendriteMoteur": (SOMA_MOTEUR,
                              (SYNAPSE[0] + 0.06, SYNAPSE[1] - 0.05, 0.0)),
    "Reflex_AxoneMoteur": (SOMA_MOTEUR, MUSCLE),
    "Reflex_TendonMusculaire": (SPINDLE, MUSCLE),
}


def _euler_z_to(direction):
    """زوايا XYZ التي تجعل المحور المحلي Z للأسطوانة يشير إلى direction."""
    dx, dy, dz = direction
    norm = math.sqrt(dx * dx + dy * dy + dz * dz) or 1.0
    dx, dy, dz = dx / norm, dy / norm, dz / norm
    rx = math.asin(max(-1.0, min(1.0, -dy)))
    ry = math.atan2(dx, dz)
    return (rx, ry, 0.0)


def fix_arc_orientations():
    fixed = []
    for name, (start, end) in AXON_ENDPOINTS.items():
        obj = bpy.data.objects.get(name)
        if obj is None:
            continue
        obj.rotation_mode = "XYZ"
        obj.rotation_euler = _euler_z_to(tuple(b - a for a, b in zip(start, end)))
        fixed.append(name)
    print(f"[eduai] direction corrigée: {len(fixed)} fibres ({', '.join(fixed)})")


# ------------------------------------------------------------------ الإضاءة
def tune_tissue_materials():
    """ضبط بسيط لخامات الأنسجة (نفس ألوان الثيم): المادة البيضاء أعمق قليلاً
    و أقل لمعاناً حتى تبرز الفراشة الرمادية في قلبها كما في مقطع الكتاب."""
    white = bpy.data.materials.get("eduai_reflex_blanc")
    if white and white.use_nodes:
        bsdf = next((n for n in white.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if bsdf:
            base = THEME["neuro"]
            bsdf.inputs["Base Color"].default_value = tuple(c * 0.72 for c in base) + (1.0,)
            bsdf.inputs["Roughness"].default_value = 0.55


def load_lights():
    """ثلاثية النقاط من القالب + ضوء خلفي سفلي خفيف يفصل النخاع عن الخلفية."""
    setup_three_point_lighting(energy=(950, 260, 850))
    data = bpy.data.lights.new("EDUAI_Sous", type="AREA")
    data.energy = 220
    data.color = THEME["secondary"]
    data.size = 5.0
    light = bpy.data.objects.new("EDUAI_Sous", data)
    bpy.context.scene.collection.objects.link(light)
    light.location = (-1.5, -2.0, -3.2)
    return light


# ------------------------------------------------------------------ الكاميرا
def animate_camera(cam, target):
    """كاميرا سينمائية بطيئة: رفع تدريجي (crane up) من زاوية ثلاثية الأبعاد
    إلى نظرة «مقطع عرضي» فوق القرنين، مع turntable 25° و dolly-in 32%.

    البداية تُظهر القوس كاملاً (voie sensitive → centre → voie motrice)،
    والنهاية تُظهر substance grise في substance blanche كما في مقطع الكتاب.
    """
    # (ثانية، سمت، ارتفاع°, مسافة) — انتقال ناعم على خمس محطات
    stages = [(0.0, -105.0, 40.0, 10.3),
              (8.0, -98.0, 46.0, 9.5),
              (16.0, -91.0, 52.0, 8.7),
              (24.0, -85.0, 58.0, 8.0),
              (31.5, -80.0, 62.0, 7.1)]
    for seconds, az_deg, elev_deg, dist in stages:
        frame = max(1, round(seconds * FPS) + 1)
        az, elev = math.radians(az_deg), math.radians(elev_deg)
        r = dist * math.cos(elev)
        z = dist * math.sin(elev)
        cam.location = (r * math.cos(az), r * math.sin(az), z)
        cam.keyframe_insert(data_path="location", frame=frame)

    # انزلاق الهدف نحو مركز النخاع تدريجياً (القرنان في قلب الكادر آخر المشهد)
    target.location = _s((0.0, -0.12, 0.02))
    target.keyframe_insert(data_path="location", frame=1)
    target.location = _s((0.02, -0.06, 0.05))
    target.keyframe_insert(data_path="location", frame=round(16 * FPS))
    target.location = _s((0.0, 0.0, 0.08))
    target.keyframe_insert(data_path="location", frame=TOTAL_FRAMES)

    _smooth_curves(cam)
    _smooth_curves(target)


# ------------------------------------------------------------------ الحركة
def animate_scene():
    """توهّج المواد حسب لحظات السرد + نبضتا الاتجاه (حسية ثم محركة)."""
    sensible = _mat("eduai_reflex_sensible")
    moteur = _mat("eduai_reflex_moteur")
    synapse = _mat("eduai_reflex_synapse")
    fuseau = _mat("eduai_reflex_fuseau")

    if sensible:
        _bi(sensible, "Emission Strength", 0.7, 1)
        _bi(sensible, "Emission Strength", 2.2, T_SENSITIVE[0])
        _bi(sensible, "Emission Strength", 2.2, T_SENSITIVE[1])
        _bi(sensible, "Emission Strength", 1.0, T_CENTRE[1])

    if moteur:
        _bi(moteur, "Emission Strength", 0.7, T_CENTRE[0])
        _bi(moteur, "Emission Strength", 2.2, T_CENTRE[1])
        _bi(moteur, "Emission Strength", 2.2, T_MOTOR[1])
        _bi(moteur, "Emission Strength", 1.2, T_SETTLE[1])

    if synapse:
        _bi(synapse, "Emission Strength", 1.6, 1)
        _bi(synapse, "Emission Strength", 5.5, T_CENTRE[0] + 12)
        _bi(synapse, "Emission Strength", 2.6, T_CENTRE[1] + 30)
        _bi(synapse, "Emission Strength", 1.9, TOTAL_FRAMES)

    if fuseau:
        _bi(fuseau, "Emission Strength", 1.0, 1)
        _bi(fuseau, "Emission Strength", 2.6, T_SENSITIVE[0] + 30)
        _bi(fuseau, "Emission Strength", 1.3, T_SENSITIVE[1])

    # نبضة حسية: fuseau → ganglion → synapse centrale
    sens_mat = make_emissive("S05_FluxSensible", THEME["genetics"], strength=4.0)
    _pulse("S05_Flux_sensible", sens_mat,
           [(0.0, _s(SPINDLE)), (0.52, _s(GANGLION)), (1.0, _s(SYNAPSE))],
           T_SENSITIVE[0], T_SENSITIVE[1], radius=0.085 * SCALE)

    # نبضة محركة: corne ventrale → fibre musculaire
    mot_mat = make_emissive("S05_FluxMoteur", THEME["warning"], strength=4.0)
    _pulse("S05_Flux_moteur", mot_mat,
           [(0.0, _s(SOMA_MOTEUR)), (1.0, _s(MUSCLE))],
           T_MOTOR[0], T_MOTOR[1], radius=0.085 * SCALE)


# ------------------------------------------------------------------ الإعداد
def configure_render(engine, samples, res_percent):
    render_settings(resolution=RESOLUTION, samples=samples, engine=engine)
    scene = bpy.context.scene
    scene.render.resolution_percentage = res_percent
    scene.render.fps = FPS
    scene.render.use_motion_blur = False
    # ألوان الثيم مضبوطة في sRGB — AgX تُبهت البنفسجي والمرجاني؛ Standard
    # تحفظ هوية EDUAI كما في config/eduai.theme.json
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0.0
    if engine == "cycles":
        # المعاينة/الرندر على المعالج: تتبّعات أقل + أخذ عينات تكيفي
        scene.cycles.device = "CPU"
        scene.cycles.samples = samples
        scene.cycles.use_adaptive_sampling = True
        scene.cycles.adaptive_threshold = 0.05
        scene.cycles.max_bounces = 4
        scene.cycles.diffuse_bounces = 2
        scene.cycles.glossy_bounces = 2
        scene.cycles.transmission_bounces = 4
        scene.cycles.transparent_max_bounces = 4
        scene.cycles.use_denoising = False   # OIDN بطيء جداً على 4 أنوية
    elif hasattr(scene, "eevee"):
        # Blender 4.2+: EEVEE Next — الحقول القديمة (bloom) أُزيلت؛ نتحقق أولاً
        if hasattr(scene.eevee, "use_gtao"):
            scene.eevee.use_gtao = True
        if hasattr(scene.eevee, "use_bloom"):
            scene.eevee.use_bloom = True
    return scene


def build_still(frame, filepath, res_percent):
    scene = bpy.context.scene
    scene.frame_set(frame)
    scene.render.image_settings.file_format = "PNG"
    scene.render.resolution_percentage = res_percent
    scene.render.filepath = filepath
    bpy.ops.render.render(write_still=True)
    print(f"[eduai] still f{frame} → {filepath}")


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser(description="S05 — coupe de la moelle épinière")
    ap.add_argument("--output", default="//render.mp4")
    ap.add_argument("--frames", default=None, help="مجال شامل: 1-945")
    ap.add_argument("--preview", action="store_true",
                    help="معاينة قصيرة بنصف الدقة (90 إطاراً) — لا تمسّ الرندر النهائي")
    ap.add_argument("--engine", choices=("eevee", "cycles"),
                    default=os.environ.get("EDUAI_ENGINE", "eevee"))
    ap.add_argument("--res", type=int, default=None, help="نسبة الدقة بالمئة")
    ap.add_argument("--samples", type=int, default=None)
    ap.add_argument("--stills", default="", help="إطارات PNG مفصولة بفواصل: 1,300,600")
    ap.add_argument("--only-stills", action="store_true",
                    help="يرندر لقطات PNG فقط (تفتيش بصري سريع بلا فيديو)")
    ap.add_argument("--debug-cam", default="",
                    help="زاوية كاميرا ثابتة للتفتيش: az_deg,z,r (تلغي حركة الكاميرا)")
    args = ap.parse_args(argv)

    if args.preview:
        args.frames = args.frames or f"1-90"
        args.res = 50 if args.res is None else args.res
        args.samples = args.samples or (24 if args.engine == "cycles" else 32)
    else:
        args.frames = args.frames or f"1-{TOTAL_FRAMES}"
        args.res = 100 if args.res is None else args.res
        args.samples = args.samples or (64 if args.engine == "cycles" else 128)
    return args


# ------------------------------------------------------------------ main
def main():
    args = parse_args()
    frame_start, frame_end = (int(x) for x in args.frames.split("-"))
    if frame_end < frame_start:
        raise SystemExit("[eduai] مجال الإطارات غير صالح")

    clear_scene()
    set_world_background(strength=0.6)
    load_lights()
    configure_render(args.engine, args.samples, args.res)

    ensure_capsule_operator()
    asset = build_spinal_reflex_arc(scale=SCALE)
    fix_arc_orientations()
    print(f"[eduai] bâtisseur: build_spinal_reflex_arc(scale={SCALE}) — "
          f"{len(asset['objects'])} objets")

    cam, target = setup_camera(location=(0.0, -6.7, 5.55),
                               target=_s((0.0, -0.10, 0.02)),
                               focal_length=50)
    if args.debug_cam:
        az_deg, z_cam, r_cam = (float(v) for v in args.debug_cam.split(","))
        az = math.radians(az_deg)
        cam.location = (r_cam * math.cos(az), r_cam * math.sin(az), z_cam)
        print(f"[eduai] debug-cam az={az_deg}° z={z_cam} r={r_cam}")
    else:
        animate_camera(cam, target)
    animate_scene()

    scene = bpy.context.scene
    scene.frame_start = frame_start
    scene.frame_end = frame_end

    # PNG للتفتيش البصري (لا يدخل الفيديو)
    if args.stills:
        out_dir = os.path.dirname(os.path.abspath(
            args.output if args.output.endswith((".mp4", ".png")) else args.output))
        os.makedirs(out_dir, exist_ok=True)
        for token in args.stills.split(","):
            token = token.strip()
            if token:
                build_still(int(token), os.path.join(out_dir, f"still_{int(token):04d}.png"),
                            args.res)

    out_path = os.path.abspath(args.output)
    if args.only_stills:
        print("[EDUAI] stills terminés (pas de vidéo)")
        return
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.filepath = out_path
    print(f"[eduai] rendu {args.engine} {args.samples} spp — "
          f"frames {frame_start}-{frame_end} ({frame_end - frame_start + 1} f) "
          f"— {args.res}% → {out_path}")
    bpy.ops.render.render(animation=True)
    print(f"[EDUAI] terminé: {out_path}")


if __name__ == "__main__":
    main()
