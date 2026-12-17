# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2 — Unit 1: مكتبة الأعضاء ثلاثية الأبعاد
==============================================================
بنّاؤون بارامتريون (Parametric Builders) لأعضاء الجسم بالمنهج التونسي SVT.
كل دالة تبني العضو من بدائيات Blender وتعيّن مواده من eduai_materials،
ثم تعيد قاموساً موحداً يسهل على blender-artist تحريكه وتسميته.

قواعد المكتبة (ملزمة):
1. لا نصوص داخل 3D — التسميات طبقة Remotion فوق المقطع.
2. random.seed ثابت داخل كل بنّاء — نفس النتيجة في كل رندر.
3. النسب العلمية قبل الفخامة (الشكل كما في الكتاب المدرسي).
4. كل بنّاء يعيد {"objects": {...}, "center": (x,y,z), "bbox": (dx,dy,dz)}
   ليستعمله أي مشهد دون معرفة تفاصيل البناء.

الاستعمال من سكريبت مشهد:
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # engines/blender
    from library.organs import build_testis
"""
import math
import random

import bpy

from eduai_materials import THEME, make_emissive, make_glass, make_organic

_SEED = 20260101


def _register(objs, names):
    """يوحّد شكل الناتج: قاموس اسم → كائن + المركز والصندوق المحيط."""
    objects = {}
    center = [0.0, 0.0, 0.0]
    n = 0
    for name, obj in zip(names, objs):
        objects[name] = obj
        if obj is not None:
            for i, v in enumerate(obj.location):
                center[i] += v
            n += 1
    if n:
        center = tuple(round(c / n, 4) for c in center)
    return {"objects": objects, "center": center, "bbox": (2.0, 2.0, 2.0)}


def _smooth(obj, levels=2):
    """تنعيم Shading + Modifier لتقليل مظهر البدائيات."""
    for poly in obj.data.polygons:
        poly.use_smooth = True
    mod = obj.modifiers.new("eduai_smooth", "SUBSURF")
    mod.levels = levels
    return obj


# ------------------------------------------------------------ الأعضاء

def build_testis(with_cross_section=True, scale=1.0):
    """الخصية (Testicule) — بيضوية داخل غلالة، مع مقطع عرضي يكشف الأنابيب.

    الدرس المرجعي: بنية الجهاز التناسلي الرجالي (4ème Sciences Exp).
    scale: مقياس عام (1.0 = عضو بحجم 2 وحدة).
    """
    random.seed(_SEED)
    tubo_mat = make_organic("eduai_testis_tissue", THEME["biology"], roughness=0.55, subsurface=0.35)
    albu_mat = make_glass("eduai_tunica_albuginea", THEME["text"], ior=1.38)

    # البيضوية الأساسية (الحبل المنوي يضاف لاحقاً في المشهد إن لزم)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1.0 * scale,
                                         location=(0, 0, 0))
    body = bpy.context.active_object
    body.name = "Testis_Body"
    body.scale = (0.85, 0.7, 1.15)
    body.data.materials.append(tubo_mat)
    _smooth(body)

    # الغلالة البيضاء: قشرة زجاجية أكبر قليلاً
    shell = body.copy()
    shell.data = body.data.copy()
    shell.name = "Tunica_Albuginea"
    shell.scale = (0.92, 0.77, 1.24)
    shell.data.materials.append(albu_mat)
    bpy.context.scene.collection.objects.link(shell)

    parts = [body, shell]
    names = ["body", "tunica"]

    if with_cross_section:
        # شريحة جانبية تكشف الداخل
        cut = body.copy()
        cut.data = body.data.copy()
        cut.name = "Testis_CrossSection"
        cut.scale = (0.86, 0.35, 1.16)
        cut.location = (0.02 * scale, 0.9 * scale, 0)
        cut.data.materials.append(
            make_organic("eduai_testis_cut", THEME["surface"], roughness=0.4))
        bpy.context.scene.collection.objects.link(cut)
        parts.append(cut)
        names.append("crossSection")

        # أنابيب منوية: أسطوانات صغيرة متوهجة داخل المقطع
        tubes = []
        for i in range(7):
            angle = i * (2 * math.pi / 7)
            r = 0.42 * scale
            bpy.ops.mesh.primitive_cylinder_add(radius=0.085 * scale, depth=0.22 * scale,
                                                location=(0.03 * scale,
                                                          0.9 * scale,
                                                          r * math.sin(angle)))
            tub = bpy.context.active_object
            tub.rotation_euler = (math.pi / 2, 0, 0)
            tub.data.materials.append(
                make_emissive(f"eduai_tubule_{i}", THEME["genetics"], strength=1.6))
            _smooth(tub, levels=1)
            tubes.append(tub)
        parts.extend(tubes)
        names.extend([f"tubule_{i}" for i in range(7)])

    return _register(parts, names)


def build_kidney(scale=1.0):
    """الكلية (Rein) — قشرة وحوض وهرم، لدروس الإطراح."""
    random.seed(_SEED + 1)
    cortex = make_organic("eduai_kidney_cortex", THEME["biology"], roughness=0.5)
    medulla = make_organic("eduai_kidney_medulla", THEME["anatomy"], roughness=0.6)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1.0 * scale)
    body = bpy.context.active_object
    body.name = "Kidney_Body"
    body.scale = (0.75, 1.25, 0.65)
    body.data.materials.append(cortex)
    _smooth(body)

    # الحوض (Pelvis) زجاجي
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.55 * scale,
                                         location=(0.18 * scale, -0.35 * scale, 0))
    pelvis = bpy.context.active_object
    pelvis.name = "Kidney_Pelvis"
    pelvis.scale = (0.6, 1.0, 0.55)
    pelvis.data.materials.append(make_glass("eduai_kidney_pelvis", THEME["primary"]))
    _smooth(pelvis, levels=1)

    # هرم واحد دلالة على الأهرامات (Pyramides)
    bpy.ops.mesh.primitive_cone_add(radius1=0.22 * scale, depth=0.5 * scale,
                                    location=(-0.55 * scale, 0.3 * scale, 0),
                                    rotation=(0, math.pi / 2, 0))
    pyramid = bpy.context.active_object
    pyramid.name = "Kidney_Pyramid"
    pyramid.data.materials.append(medulla)
    _smooth(pyramid, levels=1)

    return _register([body, pelvis, pyramid], ["body", "pelvis", "pyramid"])


def build_uterus(scale=1.0):
    """الرحم (Utérus) — لدراسة الوظيفة التناسلية عند المرأة (الدرس الموازي)."""
    random.seed(_SEED + 2)
    wall = make_organic("eduai_uterus_wall", THEME["anatomy"], subsurface=0.4)
    cavity = make_glass("eduai_uterus_cavity", THEME["tertiary"])

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=0.8 * scale,
                                         location=(0, 0, 0))
    body = bpy.context.active_object
    body.name = "Uterus_Body"
    body.scale = (0.85, 0.75, 1.05)
    body.data.materials.append(wall)
    _smooth(body)

    inner = body.copy()
    inner.data = body.data.copy()
    inner.name = "Uterus_Cavity"
    inner.scale = (0.6, 0.5, 0.8)
    inner.data.materials.append(cavity)
    bpy.context.scene.collection.objects.link(inner)

    annexes = []
    for side in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.09 * scale, depth=0.8 * scale,
                                            location=(side * 0.85 * scale, 0, 0.25 * scale),
                                            rotation=(0, 0, math.pi / 2))
        horn = bpy.context.active_object
        horn.name = f"Uterus_Horn_{'L' if side < 0 else 'R'}"
        horn.data.materials.append(wall)
        annexes.append(horn)

        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.18 * scale,
                                             location=(side * 1.35 * scale, 0, 0.25 * scale))
        ovary = bpy.context.active_object
        ovary.name = f"Ovary_{'L' if side < 0 else 'R'}"
        ovary.data.materials.append(
            make_emissive(f"eduai_ovary_{'l' if side < 0 else 'r'}", THEME["genetics"], strength=1.2))
        _smooth(ovary, levels=1)
        annexes.append(ovary)

    return _register([body, inner, *annexes],
                     ["body", "cavity", "hornL", "ovaryL", "hornR", "ovaryR"])


def build_heart_chambers(scale=1.0):
    """القلب بأربع حجرات — لدرس الدورة الدموية: بطينان عضليان وأذينان متوهجان."""
    random.seed(_SEED + 3)
    muscle = make_organic("eduai_heart_muscle", THEME["danger"], subsurface=0.45)
    blood = make_emissive("eduai_heart_blood", THEME["primary"], strength=1.8)

    parts, names = [], []
    for side, dx, name in ((-1, -0.35, "ventricleL"), (1, 0.35, "ventricleR")):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=28, radius=0.62 * scale,
                                             location=(dx * scale, 0, 0))
        v = bpy.context.active_object
        v.name = f"Heart_{name}"
        v.scale = (0.9, 0.85, 1.25)
        v.data.materials.append(muscle)
        _smooth(v)
        parts.append(v); names.append(name)

    for side, dx, name in ((-1, -0.42, "atriumL"), (1, 0.42, "atriumR")):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.38 * scale,
                                             location=(dx * scale, 0, 0.95 * scale))
        a = bpy.context.active_object
        a.name = f"Heart_{name}"
        a.data.materials.append(blood)
        _smooth(a, levels=1)
        parts.append(a); names.append(name)

    return _register(parts, names)


def build_brain_lobes(scale=1.0):
    """الدماغ بفصوصه — لدروس الجهاز العصبي. كل فص بلون نطاق مستقل."""
    random.seed(_SEED + 4)
    lobes = [
        ("frontal", (-0.55, 0, 0.15), THEME["primary"],   0.62),
        ("parietal", (0.0, 0, 0.55), THEME["secondary"],  0.52),
        ("temporalL", (-0.15, -0.62, -0.1), THEME["tertiary"], 0.4),
        ("temporalR", (-0.15, 0.62, -0.1), THEME["tertiary"], 0.4),
        ("occipital", (0.62, 0, 0.0), THEME["warning"],   0.5),
        ("cerebellum", (0.85, 0, -0.42), THEME["anatomy"], 0.34),
    ]
    parts, names = [], []
    for name, loc, color, r in lobes:
        mat = make_organic(f"eduai_brain_{name.lower()}", color, subsurface=0.3)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r * scale, location=tuple(c * scale for c in loc))
        lobe = bpy.context.active_object
        lobe.name = f"Brain_{name}"
        lobe.scale = (1.15, 0.9, 0.85)
        lobe.data.materials.append(mat)
        _smooth(lobe)
        parts.append(lobe); names.append(name)
    return _register(parts, names)


def _tube(name, pts, radius, material):
    """أنبوب منحني من نقاط تحكم — أساس البُنى الأنبوبية (بربخ، أسهر، حويصلات)."""
    curve = bpy.data.curves.new(f"eduai_{name}_curve", type="CURVE")
    curve.dimensions = "3D"
    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(len(pts) - 1)
    for bp, co in zip(spline.bezier_points, pts):
        bp.co = co  # نقطة بيزييه إحداثياتها 3D — الرباعي (x,y,z,w) خاص بنقاط NURBS فقط
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    curve.bevel_depth = radius
    curve.use_fill_caps = True
    obj = bpy.data.objects.new(name, curve)
    obj.data.materials.append(material)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def build_epididymis(scale=1.0):
    """البربخ (Épididyme) — قناة ملتوية على ظهر الخصية: رأس أعلى وجسم وذيل أسفل.

    الدرس المرجعي: الوظيفة التناسلية الرجالية (نضج وتخزين النطائف).
    """
    random.seed(_SEED + 5)
    duct_mat = make_organic("eduai_epididymis_duct", THEME["anatomy"],
                            roughness=0.5, subsurface=0.3)

    # قناة حلزونية: تضيق نحو الرأس أعلى العضو، والذيل أسفل يتصل بالأسهر
    turns, steps = 16, 160
    pts = []
    for i in range(steps + 1):
        t = i / steps
        ang = 2 * math.pi * turns * t
        z = (t - 0.5) * 2.2 * scale
        r = (0.46 - 0.24 * t) * scale
        pts.append((r * math.cos(ang), 0.22 * scale * math.sin(ang), z))
    duct = _tube("Epididymis_Duct", pts, 0.075 * scale, duct_mat)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16 * scale,
                                         location=(0.22 * scale, 0, 1.12 * scale))
    head = bpy.context.active_object
    head.name = "Epididymis_Head"
    head.data.materials.append(duct_mat)
    _smooth(head, levels=1)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.18 * scale,
                                         location=(0.46 * scale, 0, -1.12 * scale))
    tail = bpy.context.active_object
    tail.name = "Epididymis_Tail"
    tail.data.materials.append(duct_mat)
    _smooth(tail, levels=1)

    return _register([duct, head, tail], ["duct", "head", "tail"])


def build_spermatic_pathway(scale=1.0):
    """الطرق المنوية (Voies spermatiques) — ذيل البربخ ← الأسهر ← الأمبولة ← الإحليل.

    مسار متعرّج بنقطتَي مرجع مضيئتَين (بداية/نهاية) يركّبانه في أي مشهد.
    """
    random.seed(_SEED + 6)
    duct_mat = make_organic("eduai_vas_duct", THEME["primary"], roughness=0.45)

    raw = [(0.50, 0.00, -1.15), (0.75, 0.15, -0.55), (0.55, 0.35, 0.15),
           (0.85, 0.10, 0.85), (0.45, -0.10, 1.25), (0.00, -0.15, 1.45),
           (-0.55, -0.10, 1.10), (-0.70, 0.00, 0.20), (-0.45, 0.00, -0.75)]
    pts = [(x * scale, y * scale, z * scale) for x, y, z in raw]
    duct = _tube("Vas_Deferens", pts, 0.07 * scale, duct_mat)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.17 * scale,
                                         location=(0.02 * scale, -0.15 * scale, 1.45 * scale))
    ampulla = bpy.context.active_object
    ampulla.name = "Ampulla_Vas"
    ampulla.scale = (1.2, 1.0, 1.0)
    ampulla.data.materials.append(
        make_emissive("eduai_ampulla", THEME["genetics"], strength=1.1))
    _smooth(ampulla, levels=1)

    marks = [("Pathway_Start", (0.50, 0.00, -1.15), THEME["warning"], "eduai_path_start"),
             ("Pathway_End", (-0.45, 0.00, -0.75), THEME["danger"], "eduai_path_end")]
    parts, names = [duct, ampulla], ["duct", "ampulla"]
    for name, loc, color, mat in marks:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.10 * scale,
                                             location=(loc[0] * scale, loc[1] * scale, loc[2] * scale))
        mark = bpy.context.active_object
        mark.name = name
        mark.data.materials.append(make_emissive(mat, color, strength=1.4))
        _smooth(mark, levels=1)
        parts.append(mark); names.append(name.lower())

    return _register(parts, names)


def build_accessory_glands(scale=1.0):
    """الغدد الملحقة (Glandes annexes) — البروستات + الحويصلتان المنويتان + غدد كاوبِر.

    الإحليل الخلفي ممتد زجاجياً داخل البروستات ليظهر موقعها حول المجاري.
    """
    random.seed(_SEED + 7)
    prostate_mat = make_organic("eduai_prostate", THEME["anatomy"],
                                roughness=0.5, subsurface=0.35)
    vesicle_mat = make_organic("eduai_seminal_vesicle", THEME["hormone"],
                               roughness=0.5, subsurface=0.3)
    cowper_mat = make_organic("eduai_cowper", THEME["secondary"], roughness=0.55)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=28, radius=0.55 * scale)
    prostate = bpy.context.active_object
    prostate.name = "Prostate"
    prostate.scale = (1.15, 0.85, 0.9)
    prostate.data.materials.append(prostate_mat)
    _smooth(prostate)

    bpy.ops.mesh.primitive_cylinder_add(radius=0.09 * scale, depth=1.6 * scale,
                                        location=(0, 0, 0.1 * scale))
    urethra = bpy.context.active_object
    urethra.name = "Urethra_Prostatic"
    urethra.data.materials.append(
        make_glass("eduai_urethra_glass", THEME["primary"], ior=1.36))
    _smooth(urethra, levels=1)

    parts, names = [prostate, urethra], ["prostate", "urethra"]

    for side, label in ((-1, "L"), (1, "R")):
        raw = [(side * 0.55, 0.0, 0.45), (side * 1.00, -0.25, 0.75),
               (side * 1.35, -0.10, 0.35), (side * 1.15, 0.05, -0.05)]
        pts = [(x * scale, y * scale, z * scale) for x, y, z in raw]
        ves = _tube(f"Seminal_Vesicle_{label}", pts, 0.14 * scale, vesicle_mat)
        parts.append(ves); names.append(f"vesicle{label}")

    for side, label in ((-1, "L"), (1, "R")):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16 * scale,
                                             location=(side * 0.3 * scale, 0.1 * scale, -0.7 * scale))
        gland = bpy.context.active_object
        gland.name = f"Cowper_{label}"
        gland.data.materials.append(cowper_mat)
        _smooth(gland, levels=1)
        parts.append(gland); names.append(f"cowper{label}")

    return _register(parts, names)
