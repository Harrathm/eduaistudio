# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2 — Unit 1: مكتبة الظواهر البيولوجية ثلاثية الأبعاد
=========================================================================
بنّاؤون للظواهر الديناميكية: تدفق هرموني (جسيمات على مسار محور
الوطاء–النخامية–الخصية)، انقسام الخلية (مراحل 3D مبسطة)، الانتشار
(تدرّج تركيز بجسيمات)، ومنذ v2.5 الانقسام الاختزالي (Méiose)
والتبادلات الغازية الحويصلية. الظاهرة تبني «المسرح»، وحركة العرض
يضيفها blender-artist عبر keyframes — كل بنّاء يعيد أيضاً دوال
تحريك جاهزة.
"""
import math
import random

import bpy

from eduai_materials import THEME, make_emissive, make_glass, make_organic

_SEED = 20260103


def _norm(v):
    l = math.sqrt(sum(c * c for c in v))
    return tuple(c / l for c in v) if l else v


def _euler_from_dir(direction):
    """زوايا أويلر (XYZ) التي توجّه محور +Z للكائن نحو المتجه المعطى."""
    dx, dy, dz = _norm(direction)
    h = math.hypot(dy, dz)
    return (math.atan2(-dy, dz), math.atan2(dx, h), 0.0)


def _register(objs, names, helpers=None):
    out = {"objects": dict(zip(names, objs))}
    if helpers:
        out.update(helpers)
    return out


def _smooth(obj, levels=2):
    for poly in obj.data.polygons:
        poly.use_smooth = True
    mod = obj.modifiers.new("eduai_smooth", "SUBSURF")
    mod.levels = levels
    return obj


# ---------------------------------------------------- الظاهرة 1: المحور الهرموني

def build_hormonal_axis(scale=1.0, particle_count=12):
    """المحور الهرموني hypophyso-hypothalamique — ثلاث عقد (الوطاء،
    النخامية، الخصية) موصولة بمجارٍ دموية، مع جسيمات هرمونية متوهجة
    (GnRH، FSH/LH، Testostérone) ألوانها من نطاق hormone.

    يعيد الناتج دالة animate_particles(frame_rate) لتحريك الجسيمات
    على المنحنيات في سكريبت المشهد (كل إطار: تحديث مواقع بمعامل t).
    """
    random.seed(_SEED)
    node_mat = make_organic("eduai_axis_node", THEME["raised"], subsurface=0.3)

    # العقد الثلاث
    positions = {"hypothalamus": (-1.6 * scale, 0, 0.8 * scale),
                 "hypophysis": (-1.6 * scale, 0, -0.4 * scale),
                 "testis": (1.7 * scale, 0, 0.0)}
    parts, names = [], []
    for name, loc in positions.items():
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.4 * scale, location=loc, segments=40)
        node = bpy.context.active_object
        node.name = f"Axis_{name}"
        node.data.materials.append(
            make_emissive(f"eduai_axis_{name}", THEME["hormone"] if name != "testis"
                          else THEME["biology"], strength=1.5))
        _smooth(node)
        parts.append(node); names.append(name)

    # المجاري: أسطوانات رفيعة بين العقد (portal + systemic)
    # (v2.5 إصلاح: كانت المفاتيح بأسماء كاملة «Axis_…» بينما node_objs
    #  يفهرس بالأسماء القصيرة — KeyError عند أي استعمال للمحور الهرموني)
    link_specs = [
        ("hypothalamus", "hypophysis"),
        ("hypophysis", "testis"),
        ("testis", "hypothalamus"),
    ]
    node_objs = dict(zip(names, parts))
    curves = []
    for i, (a, b) in enumerate(link_specs):
        oa, ob = node_objs[a], node_objs[b]
        va, vb = oa.location, ob.location
        mid = tuple((va[k] + vb[k]) / 2 for k in range(3))
        mid = (mid[0], 0.55 * scale * (1 if i % 2 == 0 else -1), mid[2])  # قوس علوي/سفلي
        curve = bpy.data.curves.new(f"eduai_axis_path_{i}", type="CURVE")
        curve.dimensions = "3D"
        spline = curve.splines.new("BEZIER")
        spline.bezier_points.add(1)
        for bp, co in zip(spline.bezier_points, (va, vb)):
            bp.co = co
        spline.bezier_points[0].handle_right_type = "AUTO"
        spline.bezier_points[1].handle_left_type = "AUTO"
        path_obj = bpy.data.objects.new(f"Axis_Path_{i}", curve)
        bpy.context.scene.collection.objects.link(path_obj)
        bevel = curve

        # أنبوب شفاف حول المسار
        tube = bpy.data.curves.new(f"eduai_axis_tube_{i}", type="CURVE")
        tube.dimensions = "3D"
        ts = tube.splines.new("BEZIER")
        ts.bezier_points.add(1)
        for bp, co in zip(ts.bezier_points, (va, mid, vb)[:2]):
            bp.co = co
        ts.bezier_points[0].handle_right = mid
        ts.bezier_points[1].handle_left = mid
        tube.bevel_depth = 0.06 * scale
        tube_obj = bpy.data.objects.new(f"Axis_Tube_{i}", tube)
        tube_obj.data.materials.append(make_glass(f"eduai_tube_{i}", THEME["primary"]))
        bpy.context.scene.collection.objects.link(tube_obj)
        curves.append(bevel)
        parts.append(path_obj); names.append(f"path_{i}")
        parts.append(tube_obj); names.append(f"tube_{i}")

    # الجسيمات الهرمونية
    particle_colors = [THEME["hormone"], THEME["primary"], THEME["secondary"]]
    particles = []
    for i in range(particle_count):
        curve_idx = i % len(curves)
        t0 = (i / particle_count) % 1.0
        bpy.ops.mesh.primitive_ico_sphere_add(radius=0.07 * scale, subdivisions=2,
                                              location=(0, 0, 0))
        p = bpy.context.active_object
        p.name = f"Hormone_Particle_{i:02d}"
        p.data.materials.append(
            make_emissive(f"eduai_particle_{i}", particle_colors[curve_idx], strength=2.4))
        parts.append(p); names.append(f"particle_{i:02d}")
        particles.append((p, curve_idx, t0))

    def animate_particles(t_seconds: float, speed: float = 0.12, fps: int = 30):
        """حدّث مواقع الجسيمات عند الثانية t — يستدعيها سكريبت المشهد في كل إطار.

        سرعة الدورة speed دورة/ثانية (0.12 ≈ 8 ثوانٍ للدورة الكاملة).
        """
        for p, curve_idx, t0 in particles:
            t = (t0 + speed * t_seconds) % 1.0
            spline = curves[curve_idx].splines[0]
            co = _bezier_point(spline, t)
            p.location = co

    return _register(parts, names, {"animate_particles": animate_particles})


def _bezier_point(spline, t: float):
    """تقييم نقطة على منحنى بيزييه تربيعي مبسّط (نقطة + مقبضان)."""
    p0 = spline.bezier_points[0].co
    h0 = spline.bezier_points[0].handle_right
    h1 = spline.bezier_points[1].handle_left
    p1 = spline.bezier_points[1].co
    # كاستلجو على القطعتين (تقريب كافٍ للجسيمات)
    u = 1 - t
    a = tuple(u * u * c for c in p0)
    b = tuple(2 * u * t * c for c in ((h0[i] + h1[i]) / 2 for i in range(3)))
    c2 = tuple(t * t * c for c in p1)
    return tuple(a[i] + b[i] + c2[i] for i in range(3))


# ---------------------------------------------------- الظاهرة 2: الانقسام الخلوي

def build_mitosis_stage(stage: str, scale=1.0):
    """مرحلة من الانقسام المتساوي (Mitose) بنسخة 3D مبسطة:
    prophase / metaphase / anaphase / telophase.

    الكروموسومات أسطوانات X-الشكل؛ عند anaphase تنفصل المجموعتان نحو القطبين.
    التفريغ الدقيق للمراحل يبقى في Manim — هذا البناء للمشهد المجسم الختامي.
    """
    random.seed(_SEED + 1)
    chromo_mat = make_emissive("eduai_chromo", THEME["genetics"], strength=1.8)
    spindle_mat = make_glass("eduai_spindle", THEME["primary"])
    cell_mat = make_glass("eduai_mitosis_cell", THEME["biology"])

    bpy.ops.mesh.primitive_uv_sphere_add(segments=44, ring_count=30, radius=1.0 * scale)
    cell = bpy.context.active_object
    cell.name = "Mitosis_Cell"
    cell.scale = (1.0, 0.8, 0.85) if stage != "telophase" else (1.35, 0.8, 0.85)
    cell.data.materials.append(cell_mat)
    _smooth(cell)

    parts, names = [cell], ["cell"]

    # المغزل: أسطوانتان قطبيتان (تظهر من metaphase)
    if stage in ("metaphase", "anaphase"):
        for side in (-1, 1):
            bpy.ops.mesh.primitive_cone_add(radius1=0.05 * scale, radius2=0.3 * scale,
                                            depth=1.3 * scale,
                                            location=(side * 0.65 * scale, 0, 0),
                                            rotation=(0, math.pi / 2, 0))
            sp = bpy.context.active_object
            sp.name = f"Mitosis_Spindle_{'L' if side < 0 else 'R'}"
            sp.data.materials.append(spindle_mat)
            parts.append(sp); names.append(f"spindle_{'l' if side < 0 else 'r'}")

    # الكروموسومات: أزواج X
    import math as _m
    n_pairs = 4
    for i in range(n_pairs):
        angle = i * (_m.tau / n_pairs)
        if stage == "prophase":
            loc, spread = (0.25 * scale * _m.cos(angle), 0.25 * scale * _m.sin(angle), 0.2), 1
        elif stage == "metaphase":
            loc, spread = (0.0, 0.62 * scale * _m.sin(angle), 0.62 * scale * _m.cos(angle)), 1
        elif stage == "anaphase":
            loc, spread = (0.55 * scale, 0.5 * scale * _m.sin(angle), 0.5 * scale * _m.cos(angle)), 2
        else:  # telophase
            loc, spread = (0.95 * scale, 0.4 * scale * _m.sin(angle), 0.4 * scale * _m.cos(angle)), 2

        for s in range(spread):
            dx = s * 0.35 * scale if stage in ("anaphase", "telophase") else 0
            base = bpy.ops.mesh.primitive_cylinder_add
            for half in (-1, 1):
                base(radius=0.045 * scale, depth=0.5 * scale,
                     location=(loc[0] + dx, loc[1] + (0.07 * half * scale), loc[2]),
                     rotation=(0.6, half * 0.5, angle))
                arm = bpy.context.active_object
                arm.name = f"Chromo_{i}_{'L' if s == 0 else 'R'}_{half}"
                arm.data.materials.append(chromo_mat)
                parts.append(arm)
                names.append(f"chromo_{i}_{s}_{half}")

    return _register(parts, names)


# --------------------------------------- v2.5 الظاهرة 4: الانقسام الاختزالي

def build_meiosis_stage(stage="prophase-1", scale=1.0):
    """مرحلة من الانقسام الاختزالي (Méiose) — نسخة 3D مبسطة:
    prophase-1 (رباعي صبغي مع تصالب وقطعة معاد تدويرها) / metaphase-1
    (الرباعيات على الصفيحة الاستوائية) / anaphase-1 (انفصال المتماثلات)
    / telophase-1 / metaphase-2 / anaphase-2 (انفصال الشقيقات) /
    telophase-2.

    الكروموسوم الأبوي كهرماني والأمي أخضر — يُبرز العبور الجيني
    والفرق بين انفصال المتماثلات (I) وانفصال الشقيقات (II).
    """
    random.seed(_SEED + 3)
    stages = ("prophase-1", "metaphase-1", "anaphase-1", "telophase-1",
              "metaphase-2", "anaphase-2", "telophase-2")
    if stage not in stages:
        raise ValueError(f"stage يجب أن يكون أحد {stages} — قيمة غير صالحة: {stage!r}")

    paternal_mat = make_emissive("eduai_mei_paternal", THEME["warning"], strength=1.8)
    maternal_mat = make_emissive("eduai_mei_maternal", THEME["secondary"], strength=1.8)
    fiber_mat = make_glass("eduai_mei_fiber", THEME["primary"])
    cell_mat = make_glass("eduai_mei_cell", THEME["biology"])
    centro_mat = make_emissive("eduai_mei_centrosome", THEME["primary"], strength=2.0)
    chiasma_mat = make_emissive("eduai_mei_chiasma", THEME["text"], strength=2.6)

    # الخلية — الاستطالة في النهايات كما في الانقسام المتساوي
    bpy.ops.mesh.primitive_uv_sphere_add(segments=44, ring_count=30, radius=1.0 * scale)
    cell = bpy.context.active_object
    cell.name = "Mei_Cell"
    cell.scale = (1.35, 0.8, 0.85) if stage.startswith("telophase") else (1.0, 0.8, 0.85)
    cell.data.materials.append(cell_mat)
    _smooth(cell)

    parts, names = [cell], ["cell"]

    pole = 0.85 * scale  # موقع المريكزين على محور X

    def _chromosome(mat, loc, angle, tag):
        """كروموسوم X-الشكل: شقيقتان + جزيء مركزي — يعيد أسماءها."""
        made = []
        for half in (-1, 1):
            bpy.ops.mesh.primitive_cylinder_add(
                radius=0.045 * scale, depth=0.5 * scale,
                location=(loc[0], loc[1] + 0.05 * half * scale, loc[2]),
                rotation=(0.6, half * 0.5, angle))
            arm = bpy.context.active_object
            arm.name = f"Mei_{tag}_Chromatid_{'L' if half < 0 else 'R'}"
            arm.data.materials.append(mat)
            made.append((f"{tag}_chromatid_{'l' if half < 0 else 'r'}", arm))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.055 * scale, location=loc)
        centro = bpy.context.active_object
        centro.name = f"Mei_{tag}_Centromere"
        centro.data.materials.append(mat)
        made.append((f"{tag}_centromere", centro))
        return made

    def _fiber(a, b, tag):
        """ليفة مغزلية من النقطة a إلى النقطة b."""
        d = (b[0] - a[0], b[1] - a[1], b[2] - a[2])
        length = math.sqrt(sum(c * c for c in d))
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.012 * scale, depth=length,
                                            location=mid, rotation=_euler_from_dir(d))
        fb = bpy.context.active_object
        fb.name = f"Mei_Fiber_{tag}"
        fb.data.materials.append(fiber_mat)
        return (f"fiber_{tag}", fb)

    with_spindle = stage.startswith(("metaphase", "anaphase"))
    if with_spindle:
        for side, label in ((-1, "L"), (1, "R")):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07 * scale,
                                                 location=(side * pole, 0, 0))
            c = bpy.context.active_object
            c.name = f"Mei_Centrosome_{label}"
            c.data.materials.append(centro_mat)
            parts.append(c)
            names.append(f"centrosome_{label.lower()}")

    if stage == "prophase-1":
        # رباعي واحد مركزي: أبوي + أمي متجاوران، وتصالب مع قطعة معاد تدويرها
        made = _chromosome(paternal_mat, (-0.1 * scale, 0, 0.1 * scale), 0.5, "P")
        made += _chromosome(maternal_mat, (0.13 * scale, 0, -0.05 * scale), 0.5, "M")
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05 * scale,
                                             location=(0.03 * scale, 0.07 * scale,
                                                       0.03 * scale))
        ch = bpy.context.active_object
        ch.name = "Mei_Chasma"
        ch.data.materials.append(chiasma_mat)
        made.append(("chiasma", ch))
        # قطعة أمية خضراء على ذراع الكروموسوم الأبوي — ناتج العبور
        bpy.ops.mesh.primitive_capsule_add(radius=0.035 * scale, depth=0.15 * scale,
                                           location=(0.34 * scale, 0.2 * scale,
                                                     0.18 * scale),
                                           rotation=(0.6, 0.5, 0.5))
        rec = bpy.context.active_object
        rec.name = "Mei_RecombinantTip"
        rec.data.materials.append(maternal_mat)
        made.append(("recombinant_tip", rec))
        parts.extend(o for _, o in made)
        names.extend(n for n, _ in made)

    elif stage in ("metaphase-1", "anaphase-1", "telophase-1"):
        tetrads = [(-0.08, 0.42, 0.32), (0.08, -0.4, -0.28)]
        for i, (x, y, z) in enumerate(tetrads):
            if stage == "metaphase-1":
                p_loc = (x * scale, (y - 0.07) * scale, z * scale)
                m_loc = ((x + 0.12) * scale, (y + 0.07) * scale, z * scale)
                made = _chromosome(paternal_mat, p_loc, 1.2, f"P{i}")
                made += _chromosome(maternal_mat, m_loc, 1.2, f"M{i}")
                for s in (-1, 1):
                    made.append(_fiber((s * pole, 0, 0), ((x + 0.02) * scale, y * scale,
                                                           z * scale), f"{i}{'L' if s < 0 else 'R'}"))
            else:
                dx = (0.5 if stage == "anaphase-1" else 0.78) * scale
                made = _chromosome(paternal_mat, (-dx, y * 0.6, z * 0.9), 1.2, f"P{i}")
                made += _chromosome(maternal_mat, (dx, -y * 0.6, z * 0.9), 1.2, f"M{i}")
                if stage == "anaphase-1":
                    made.append(_fiber((-pole, 0, 0), (-dx - 0.1, y * 0.6, z * 0.9), f"{i}L"))
                    made.append(_fiber((pole, 0, 0), (dx + 0.1, -y * 0.6, z * 0.9), f"{i}R"))
            parts.extend(o for _, o in made)
            names.extend(n for n, _ in made)

    else:  # القسمة الثانية
        if stage == "metaphase-2":
            for i, (y, z, mat, tag) in enumerate(((0.35, 0.2, paternal_mat, "P"),
                                                  (-0.3, -0.25, maternal_mat, "M"))):
                loc = (0.0, y * scale, z * scale)
                made = _chromosome(mat, loc, 1.2, f"{tag}2")
                made.append(_fiber((-pole, 0, 0), loc, f"{tag}L"))
                made.append(_fiber((pole, 0, 0), loc, f"{tag}R"))
                parts.extend(o for _, o in made)
                names.extend(n for n, _ in made)
        else:  # anaphase-2 / telophase-2: شقيقات مفردة نحو القطبين
            dx = (0.45 if stage == "anaphase-2" else 0.75) * scale
            specs = ((-dx, 0.3, 0.2, paternal_mat, "P"), (-dx, -0.35, -0.15, paternal_mat, "Pb"),
                     (dx, -0.3, 0.15, maternal_mat, "M"), (dx, 0.35, -0.2, maternal_mat, "Mb"))
            for x, y, z, mat, tag in specs:
                loc = (x, y * scale, z * scale)
                lying = (0.0, math.pi / 2, 0.0) if stage == "anaphase-2" else (0.0, 0.0, 0.0)
                bpy.ops.mesh.primitive_cylinder_add(radius=0.045 * scale, depth=0.5 * scale,
                                                    location=loc, rotation=lying)
                arm = bpy.context.active_object
                arm.name = f"Mei_{tag}2_Chromatid"
                arm.data.materials.append(mat)
                parts.append(arm)
                names.append(f"{tag.lower()}2_chromatid")
                bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05 * scale,
                                                     location=(x + (0.18 * scale if x > 0 else -0.18 * scale),
                                                               y * scale, z * scale))
                cen = bpy.context.active_object
                cen.name = f"Mei_{tag}2_Centromere"
                cen.data.materials.append(mat)
                parts.append(cen)
                names.append(f"{tag.lower()}2_centromere")
                if stage == "anaphase-2":
                    item = _fiber((pole if x > 0 else -pole, 0, 0), loc, f"{tag}")
                    parts.append(item[1])
                    names.append(item[0])

    return _register(parts, names)


# --------------------------------- v2.5 الظاهرة 5: التبادلات الغازية الحويصلية

def build_alveolus_exchange(scale=1.0, particle_count=5):
    """التبادلات الغازية (Échanges alvéolo-capillaires) — تجمع حويصلات
    هوائية زجاجية ملاصقة لشعرة دموية تجري فيها كريات حمراء مبططة،
    وجسيمات O2 سماوية تعبر نحو الدم وCO2 كهرمانية تعبر عكسياً عبر
    الحاجز التنفسي. يعيد animate_exchange(t) لعبور دوري متواصل."""
    random.seed(_SEED + 4)
    alv_mat = make_glass("eduai_alv_wall", THEME["text"], ior=1.40)
    cap_mat = make_glass("eduai_cap_wall", THEME["danger"], ior=1.38)
    rbc_mat = make_organic("eduai_alv_rbc", THEME["danger"], subsurface=0.35)
    o2_mat = make_emissive("eduai_alv_o2", THEME["primary"], strength=2.4)
    co2_mat = make_emissive("eduai_alv_co2", THEME["warning"], strength=2.0)

    parts, names = [], []

    # الحويصلات الهوائية: فقاعات متجمعة
    alv_spec = [(0.0, 0.42, 0.32, 0.75), (-0.66, -0.3, 0.05, 0.62), (0.58, -0.34, -0.05, 0.6)]
    for i, (x, y, z, r) in enumerate(alv_spec):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r * scale,
                                             location=(x * scale, y * scale, z * scale))
        a = bpy.context.active_object
        a.name = f"Alveolus_{i:02d}"
        a.data.materials.append(alv_mat)
        _smooth(a)
        parts.append(a)
        names.append(f"alveolus_{i:02d}")

    # الشعرة الدموية مستلقية على المحور X تحت الحويصلات
    bpy.ops.mesh.primitive_capsule_add(radius=0.26 * scale, depth=1.7 * scale,
                                       location=(0, -0.6 * scale, 0.05 * scale),
                                       rotation=(0, math.pi / 2, 0))
    cap = bpy.context.active_object
    cap.name = "Capillary"
    cap.data.materials.append(cap_mat)
    parts.append(cap)
    names.append("capillary")

    # كريات حمراء مبططة داخل الشعرة
    for i, x in enumerate((-0.62, -0.2, 0.22, 0.6)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.15 * scale,
                                             location=(x * scale, -0.6 * scale,
                                                       0.05 * scale))
        rbc = bpy.context.active_object
        rbc.name = f"RBC_{i:02d}"
        rbc.scale = (1.0, 0.85, 0.5)
        rbc.data.materials.append(rbc_mat)
        _smooth(rbc, levels=1)
        parts.append(rbc)
        names.append(f"rbc_{i:02d}")

    # جسيمات الغاز مع مساراتها عبر الحاجز
    n = max(3, int(particle_count))
    tracks = []
    for i in range(n):
        alv = alv_spec[i % 3]
        src = (alv[0] * 0.5 * scale, (alv[1] - 0.15) * scale, alv[2] * scale)
        dst = ((-0.7 + 1.4 * i / (n - 1)) * scale, -0.6 * scale, 0.05 * scale)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05 * scale, location=src)
        o2 = bpy.context.active_object
        o2.name = f"O2_{i:02d}"
        o2.data.materials.append(o2_mat)
        parts.append(o2)
        names.append(f"o2_{i:02d}")
        tracks.append((o2, src, dst))

        src_c = ((-0.7 + 1.4 * ((i + 0.5) % n) / max(n - 1, 1)) * scale,
                 -0.6 * scale, 0.05 * scale)
        dst_c = ((alv[0] * 0.5) * scale, (alv[1] - 0.15) * scale, alv[2] * scale)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05 * scale, location=src_c)
        co2 = bpy.context.active_object
        co2.name = f"CO2_{i:02d}"
        co2.data.materials.append(co2_mat)
        parts.append(co2)
        names.append(f"co2_{i:02d}")
        tracks.append((co2, src_c, dst_c))

    def animate_exchange(t, speed=1.0):
        """عبور دوري: كل جسيم يتأرجح بين جهتي الحاجز بطور خاص به."""
        for i, (obj, src, dst) in enumerate(tracks):
            u = ((float(t) * speed) + i / len(tracks)) % 1.0
            k = 0.5 - 0.5 * math.cos(2 * math.pi * u)   # ذهاب وإياب ناعم
            obj.location = tuple(src[j] + (dst[j] - src[j]) * k for j in range(3))

    animate_exchange(0.0)

    return _register(parts, names, {"animate_exchange": animate_exchange})


# ---------------------------------------------------- الظاهرة 3: الانتشار

def build_diffusion(particle_count=40, scale=1.0, seeded_left=True):
    """الانتشار (Diffusion) — حجرة محلول منفصلة بغشاء شبه نافذ،
    وجسيمات موزعة يساراً تنجذب عبر المسام عند التحريك.

    يعيد animate_diffusion(t) لتوزيع الجسيمات ديناميكياً:
    t=0 كله يسار → t=1 توزيع متوازن (نسبة 50/50 مع ضجيج).
    """
    random.seed(_SEED + 2)
    wall_mat = make_organic("eduai_diff_wall", THEME["raised"])
    membrane_mat = make_glass("eduai_diff_membrane", THEME["warning"])
    particle_mat = make_emissive("eduai_diff_particle", THEME["secondary"], strength=2.5)

    # الحجرة
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0))
    box = bpy.context.active_object
    box.name = "Diffusion_Chamber"
    box.scale = (1.6 * scale, 0.06 * scale, 0.9 * scale)   # أرضية
    box.data.materials.append(wall_mat)
    parts, names = [box], ["floor"]
    for name, loc, scl in (
            ("wallL", (-1.6 * scale, 0, 0.45 * scale), (0.06, 0.9, 0.5)),
            ("wallR", (1.6 * scale, 0, 0.45 * scale), (0.06, 0.9, 0.5)),
            ("wallB", (0, -0.9 * scale, 0.45 * scale), (1.62, 0.06, 0.5)),
            ("wallF", (0, 0.9 * scale, 0.45 * scale), (1.62, 0.06, 0.5))):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
        w = bpy.context.active_object
        w.name = f"Diffusion_{name}"
        w.scale = tuple(s * scale for s in scl)
        w.data.materials.append(wall_mat)
        parts.append(w); names.append(name.lower())

    # الغشاء شبه النافذ في الوسط مع مسام
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0.45 * scale))
    mem = bpy.context.active_object
    mem.name = "Diffusion_Membrane"
    mem.scale = (0.05 * scale, 0.88 * scale, 0.48 * scale)
    mem.data.materials.append(membrane_mat)
    parts.append(mem); names.append("membrane")
    pores = []
    for i in range(5):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.09 * scale, depth=0.12 * scale,
                                            location=(0, (i - 2) * 0.3 * scale, 0.45 * scale),
                                            rotation=(0, 0, math.pi / 2))
        pore = bpy.context.active_object
        pore.name = f"Diffusion_Pore_{i}"
        pore.data.materials.append(make_glass(f"eduai_pore_{i}", THEME["text"]))
        parts.append(pore); names.append(f"pore_{i}")
        pores.append(pore)

    # الجسيمات
    particles = []
    for i in range(particle_count):
        bpy.ops.mesh.primitive_ico_sphere_add(radius=0.055 * scale, subdivisions=1,
                                              location=(0, 0, 0))
        p = bpy.context.active_object
        p.name = f"Diffusion_Particle_{i:02d}"
        p.data.materials.append(particle_mat)
        parts.append(p); names.append(f"particle_{i:02d}")
        particles.append(p)

    def animate_diffusion(t: float):
        """t من 0 (كله يسار) إلى 1 (توازن 50/50). يستدعى كل عدة إطارات."""
        for i, p in enumerate(particles):
            rng = random.Random(_SEED + 100 + i)
            crossing = rng.random()  # عتبة عبور خاصة بكل جسيم
            if t >= crossing:
                x = rng.uniform(0.1, 1.5) * scale      # عبرت المسام
            else:
                x = -rng.uniform(0.1, 1.5) * scale
            y = rng.uniform(-0.75, 0.75) * scale
            z = rng.uniform(0.1, 0.85) * scale
            p.location = (x, y, z)

    if seeded_left:
        animate_diffusion(0.0)

    return _register(parts, names, {"animate_diffusion": animate_diffusion})
