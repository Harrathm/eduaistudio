# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v3.7 — مكتبة الجيولوجيا ثلاثية الأبعاد
===============================================================================
بنّاؤون لعناصر علوم الأرض (حزمة v3.7 «الجيولوجيا») — مجال جديد كامل يفتح
الاستوديو لدروس Geology إلى جانب SVT:

  - بنية الأرض بالمقطع الرباعي (قشرة/ستار/لب خارجي/لب داخلي)
  - البركان الطبقي بمقطع يكشف غرفة الصهارة والقناة (3 حالات)
  - حدود الصفائح التكتونية (تباعد/تقارب/انزلاق) مع animate_drift(t)
  - الطيات (محددب/محدب) والتصدعات (طبيعي/عكسي)
  - العمود الطبقي مع السطح البنيوي (عدم توافق)
  - الشبكات البلورية (NaCl / مكعب بسيط / غرافيت)
  - الأحافير (أمونيت / ثلاثي الفصوص) داخل المصدر الصخري
  - العينات الصخرية (نارية/رسوبية/تحولية)
  - الموجات الزلزالية السطحية مع animate_waves(t)

نفس عقد مكتبة U1 حرفياً (موروث من reproduction.py):
ناتج موحد {objects, center, animate_*}، بذرة عشوائية ثابتة، لا نصوص
داخل 3D، المواد من eduai_materials حصراً — كله داخل لوحة العلامة
(كحلي/برتقالي/كريم): الصهارة واللب برتقالي متوهج، الصخور رمادي دافئ،
المحيط كحلي، النطاق الجيولوجي #FFB347.

مصادر علمية: Programme SVT Tunisie (Géologie 2ème/3ème année) ·
USGS "This Dynamic Earth" · OpenStax Geology ch.2-4.
"""
import math
import random

import bmesh
import bpy

from eduai_materials import (
    THEME, make_emissive, make_glass, make_metal, make_organic,
    make_organelle,
)

_SEED = 20271101


# ------------------------------------------------------------- مساعدات العقد

def _link(obj):
    """ربط كائن بمجموعة المشهد (يدعم mock الاختبار)."""
    try:
        bpy.context.scene.collection.objects.link(obj)
    except RuntimeError:
        pass  # مرتبط مسبقاً
    return obj


def _register(objs, names, helpers=None):
    out = {"objects": dict(zip(names, objs))}
    center = [0.0, 0.0, 0.0]
    n = 0
    for obj in objs:
        if obj is not None:
            for i, v in enumerate(obj.location):
                center[i] += v
            n += 1
    if n:
        center = tuple(round(c / n, 4) for c in center)
    out["center"] = center
    if helpers:
        out.update(helpers)
    return out


def _smooth(obj, levels=2):
    for poly in obj.data.polygons:
        poly.use_smooth = True
    if obj.modifiers.get("eduai_smooth") is None:
        mod = obj.modifiers.new("eduai_smooth", "SUBSURF")
        mod.levels = levels
    return obj


def _bmesh_object(name, bm, material, smooth=True):
    """bmesh → كائن مرتبط بالمشهد — الطريق الحتمي للأشكال المقطوعة."""
    mesh = bpy.data.meshes.new(f"{name}_data")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    _link(obj)
    if material is not None:
        obj.data.materials.append(material)
    if smooth:
        for poly in mesh.polygons:
            poly.use_smooth = True
    return obj


def _sphere_quarter_cut(name, radius, material, segments=48, rings=24,
                        scale_xyz=(1.0, 1.0, 1.0), detail="full"):
    """كرة بربعٍ محذوف (الربع x<0, y<0) — مقطع تعليمي يكشف الطبقات.

    detail: "lite" ينصّف الأجزاء للمعاينات السريعة (v3.7).
    """
    if detail == "lite":
        segments, rings = max(16, segments // 2), max(8, rings // 2)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segments, v_segments=rings,
                              radius=radius)
    doomed = [v for v in bm.verts if v.co.x < -1e-4 and v.co.y < -1e-4]
    if doomed:
        bmesh.ops.delete(bm, geom=doomed, context="VERTS")
    obj = _bmesh_object(name, bm, material)
    obj.scale = scale_xyz
    return obj


def _box(name, size, location, material, rotation=(0, 0, 0), scale=None):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location,
                                    rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale if scale else tuple(s / 2 for s in size)
    if material is not None:
        obj.data.materials.append(material)
    return obj


# ------------------------------------------------- 1) بنية الأرض بالمقطع

def build_earth_cutaway(scale=1.0, detail="full"):
    """بنية الأرض الداخلية (Structure interne de la Terre) — أربع كرات
    متحدة المركز بربعٍ مقتطع يكشف: القشرة (croute)، الستار (manteau)،
    اللب الخارجي (noyau externe) السائل، اللب الداخلي (noyau interne)
    المتوهج. يعيد أيضاً animate_rotate(t) لدوران بطيء حول المحور.

    القيم النسبية مبسطة تعليمياً: نصف قطر إجمالي 1.0 → قشرة 0.02،
    ستار 0.82، لب خارجي 0.94، لب داخلي 0.52 (نسب مشابهة للكتب المدرسية).
    """
    random.seed(_SEED)
    crust_mat = make_organic("eduai_geo_crust", THEME["anatomy"], roughness=0.85)
    mantle_mat = make_organelle("eduai_geo_mantle", THEME["tertiary"],
                                roughness=0.5, subsurface=0.3, glow=0.08,
                                glow_color=THEME["geology"])
    outer_mat = make_organelle("eduai_geo_ocore", THEME["primaryDeep"],
                               roughness=0.35, subsurface=0.5, glow=0.15,
                               glow_color=THEME["primaryDeep"])
    inner_mat = make_emissive("eduai_geo_icore", THEME["primary"], strength=2.6)

    crust = _sphere_quarter_cut("Geo_Crust", 1.0 * scale, crust_mat,
                                detail=detail)
    mantle = _sphere_quarter_cut("Geo_Mantle", 0.86 * scale, mantle_mat,
                                 detail=detail)
    outer_core = _sphere_quarter_cut("Geo_OuterCore", 0.62 * scale, outer_mat,
                                     detail=detail)
    inner_core = _sphere_quarter_cut("Geo_InnerCore", 0.34 * scale, inner_mat,
                                     detail=detail)

    # قصابة القطع: مستويان بلمعة معدنية على وجهي المقطع الرباعي
    cap_mat = make_metal("eduai_geo_cap", THEME["silver"], roughness=0.4,
                         metallic=0.6)
    cap_x = _box("Geo_CapX", (0.02, 2.1, 2.1) if detail == "full" else (0.02, 2.0, 2.0),
                 (0, 0, 0), cap_mat)
    cap_x.rotation_euler = (0, math.radians(90), 0)
    cap_x.location = (-1.02 * scale, 0, 0)
    cap_x.scale = (0.005, 1.02 * scale, 1.02 * scale)
    cap_y = _box("Geo_CapY", (2.0, 0.02, 2.0), (0, -1.02 * scale, 0), cap_mat)
    cap_y.scale = (1.02 * scale, 0.005, 1.02 * scale)

    objs = [crust, mantle, outer_core, inner_core, cap_x, cap_y]
    names = ["crust", "mantle", "outer_core", "inner_core",
             "cut_cap_x", "cut_cap_y"]

    def animate_rotate(t, deg_per_sec=4.0):
        """دوران بطيء حول المحور — t بالثواني."""
        for obj in (crust, mantle):
            obj.rotation_euler = (0, 0, math.radians(deg_per_sec * t))

    return _register(objs, names,
                     {"animate_rotate": animate_rotate})


# ------------------------------------------------------- 2) البركان الطبقي

def build_volcano(scale=1.0, stage="dormant", detail="full"):
    """البركان الطبقي بمقطع ربعي (Volcan stratovolcan) — مخروط بطبقات
    متناوبة يكشف غرفة الصهارة والقناة الرئيسية والمدخنة.

    stage: "dormant" (قناة بلا حمم) | "active" (توهج القناة) |
           "erupting" (قبة حمة + أعمدة دخان).
    """
    random.seed(_SEED)
    rock_mat = make_organic("eduai_geo_vrock", THEME["anatomy"],
                            roughness=0.9, subsurface=0.05)
    strata_mat = make_organic("eduai_geo_vstrata", THEME["raised"],
                              roughness=0.8)
    magma_mat = make_emissive("eduai_geo_magma", THEME["primary"], strength=2.8)
    lava_mat = make_organelle("eduai_geo_lava", THEME["geology"],
                              roughness=0.25, glow=0.12,
                              glow_color=THEME["primary"])
    smoke_mat = make_glass("eduai_geo_smoke", THEME["tertiary"], ior=1.1)

    seg = 32 if detail == "full" else 16

    # المخروط المقطوع بربع — طبقات بنية بشرائح ستارة داكنة
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg,
                          radius1=1.0, radius2=0.22, depth=1.5)
    doomed = [v for v in bm.verts if v.co.x < -1e-4 and v.co.y < -1e-4]
    if doomed:
        bmesh.ops.delete(bm, geom=doomed, context="VERTS")
    cone = _bmesh_object("Geo_VolcanoCone", bm, rock_mat)
    cone.scale = (0.95 * scale, 0.95 * scale, 0.62 * scale)
    cone.location = (0, 0, 0.75 * scale)
    _smooth(cone, levels=1)

    # غرفة الصهارة — كرة بيضوية متوهجة في قاعدة المخروط
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2,
                                         radius=0.34 * scale)
    chamber = bpy.context.active_object
    chamber.name = "Geo_MagmaChamber"
    chamber.scale = (1.0, 0.8, 0.62)
    chamber.location = (0.16 * scale, 0.1 * scale, 0.22 * scale)
    chamber.data.materials.append(magma_mat)
    _smooth(chamber, levels=1)

    # القناة الرئيسية — أسطوانة من الغرفة إلى الفوهة
    conduit_mat = lava_mat if stage in ("active", "erupting") else magma_mat
    bpy.ops.mesh.primitive_cylinder_add(vertices=seg, radius=0.09 * scale,
                                        depth=1.15 * scale,
                                        location=(0.05 * scale, 0.03 * scale,
                                                  0.78 * scale))
    conduit = bpy.context.active_object
    conduit.name = "Geo_Conduit"
    conduit.data.materials.append(conduit_mat)

    # فوهة وحواف
    bpy.ops.mesh.primitive_cylinder_add(vertices=seg, radius=0.24 * scale,
                                        depth=0.06 * scale,
                                        location=(0, 0, 1.5 * scale))
    crater = bpy.context.active_object
    crater.name = "Geo_CraterRim"
    crater.data.materials.append(strata_mat)

    objs = [cone, chamber, conduit, crater]
    names = ["cone", "magma_chamber", "conduit", "crater_rim"]

    # وضعية الثوران: قبة حمم فوق الفوهة + عمود دخان
    if stage == "erupting":
        bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2,
                                             radius=0.18 * scale)
        dome = bpy.context.active_object
        dome.name = "Geo_LavaDome"
        dome.scale = (1.0, 1.0, 0.55)
        dome.location = (0, 0, 1.58 * scale)
        dome.data.materials.append(lava_mat)
        _smooth(dome, levels=1)
        objs.append(dome)
        names.append("lava_dome")

        rng = random.Random(_SEED + 7)
        smoke_count = 14 if detail == "full" else 6
        for i in range(smoke_count):
            ang = rng.uniform(0, 2 * math.pi)
            rad = rng.uniform(0.02, 0.16) * scale
            h = rng.uniform(0.25, 0.85) * scale
            r = rng.uniform(0.05, 0.16) * scale * (0.6 + h)
            bpy.ops.mesh.primitive_ico_sphere_add(
                subdivisions=1, radius=r,
                location=(rad * math.cos(ang), rad * math.sin(ang),
                          (1.66 + h) * scale))
            puff = bpy.context.active_object
            puff.name = f"Geo_Smoke_{i:02d}"
            puff.data.materials.append(smoke_mat)
            objs.append(puff)
            names.append(f"smoke_{i:02d}")

    # قطع وجه المقطع بلوح كريمي يبرز الحد
    cap_mat = make_metal("eduai_geo_vcap", THEME["silver"], roughness=0.5,
                         metallic=0.4)
    cap_y = _box("Geo_VolcanoCap", (2.0, 0.02, 1.8), (0, -0.97 * scale, 0.7 * scale), cap_mat)
    cap_y.scale = (0.94 * scale, 0.004, 0.9 * scale)
    objs.append(cap_y)
    names.append("cut_cap")

    return _register(objs, names)


# -------------------------------------------- 3) حدود الصفائح التكتونية

def build_plate_boundary(kind="divergent", scale=1.0):
    """مقطع حدود صفائح تكتونية (Limites de plaques).

    kind: "divergent" ( dorsale محيطية — الصفائح تتباعد وصهارة تصعد)
          | "convergent" (اندساس — صفيحة تنغرز تحت الأخرى وخندق وقوس بركاني)
          | "transform" (صدع محول — انزلاق جانبي).
    يعيد animate_drift(t) لتحريك الصفائح باتجاهها الحقيقي (سم/سنة مضاعفة).
    """
    random.seed(_SEED)
    mantle_mat = make_organelle("eduai_geo_pmantle", THEME["tertiary"],
                                roughness=0.55, subsurface=0.35, glow=0.06,
                                glow_color=THEME["geology"])
    plate_mat = make_organic("eduai_geo_plate", THEME["raised"], roughness=0.7)
    ocean_mat = make_glass("eduai_geo_ocean", THEME["bg_deep"], ior=1.33)
    magma_mat = make_emissive("eduai_geo_pmagma", THEME["primary"], strength=2.4)

    # الستار (الأسفل) — صندوق عريض
    mantle = _box("Geo_Mantle", (4.4, 1.4, 0.9),
                  (0, 0, -0.75 * scale), mantle_mat,
                  scale=(2.2 * scale, 0.7 * scale, 0.45 * scale))

    parts = [mantle]
    names = ["mantle"]
    plates = []

    if kind == "divergent":
        # صفيحتان تتباعدان عن محور الظهرة + قناة صهارة صاعدة
        for side, label in ((-1, "L"), (1, "R")):
            plate = _box(f"Geo_Plate{label}", (2.0, 1.2, 0.28),
                         (side * 1.06 * scale, 0, -0.06 * scale), plate_mat,
                         scale=(1.0 * scale, 0.6 * scale, 0.14 * scale))
            parts.append(plate)
            names.append(f"plate_{label.lower()}")
            plates.append((plate, side))
        vent = _box("Geo_RidgeVent", (0.3, 0.5, 0.8),
                    (0, 0, -0.08 * scale), magma_mat,
                    scale=(0.14 * scale, 0.24 * scale, 0.42 * scale))
        parts.append(vent)
        names.append("ridge_vent")
        ocean = _box("Geo_Ocean", (4.6, 1.0, 0.1),
                     (0, 0.66 * scale, 0.12 * scale), ocean_mat,
                     scale=(2.3 * scale, 0.5 * scale, 0.05 * scale))
        parts.append(ocean)
        names.append("ocean")

        def animate_drift(t, speed=0.35):
            """تباعد الصفائح — t بالثواني (السرعة مضخمة تعليمياً)."""
            for plate, side in plates:
                plate.location.x = side * (1.06 + speed * t * 0.12) * scale

    elif kind == "convergent":
        # الصفيحة المندسة تميل نحو الأسفل؛ الأخرى فوقها بخندق وقوس بركاني
        sub = _box("Geo_PlateSub", (2.4, 1.2, 0.26),
                   (0.7 * scale, 0, -0.42 * scale), plate_mat,
                   rotation=(0, math.radians(24), 0),
                   scale=(1.2 * scale, 0.6 * scale, 0.13 * scale))
        over = _box("Geo_PlateOver", (1.7, 1.2, 0.26),
                    (-0.75 * scale, 0, -0.05 * scale), plate_mat,
                    rotation=(0, math.radians(4), 0),
                    scale=(0.85 * scale, 0.6 * scale, 0.13 * scale))
        parts.extend([sub, over])
        names.extend(["plate_subducting", "plate_overriding"])
        plates.append((sub, 1))
        # الخندق: إسفين زجاجي عند التقائهما
        trench = _box("Geo_Trench", (0.34, 1.0, 0.4),
                      (0.12 * scale, 0, -0.3 * scale), ocean_mat,
                      rotation=(0, math.radians(20), 0),
                      scale=(0.17 * scale, 0.5 * scale, 0.2 * scale))
        parts.append(trench)
        names.append("trench")
        # قوس بركاني فوق الصفيحة العلوية
        arc = _box("Geo_VolcanicArc", (0.6, 0.8, 0.55),
                   (-1.15 * scale, 0, 0.32 * scale), plate_mat,
                   scale=(0.3 * scale, 0.4 * scale, 0.26 * scale))
        parts.append(arc)
        names.append("volcanic_arc")
        blob = make_emissive("eduai_geo_arcmagma", THEME["primary"], strength=2.0)
        pocket = _box("Geo_MagmaPocket", (0.4, 0.5, 0.24),
                      (-0.7 * scale, 0, 0.02 * scale), blob,
                      scale=(0.2 * scale, 0.25 * scale, 0.1 * scale))
        parts.append(pocket)
        names.append("magma_pocket")

        def animate_drift(t, speed=0.35):
            """اندساس — الصفيحة اليمنى تنزلق تحت اليسرى."""
            sub.location.x = (0.7 - speed * t * 0.06) * scale
            sub.location.z = (-0.42 - speed * t * 0.035) * scale

    else:  # transform
        for i, (zz, label) in enumerate(((0.1, "A"), (-0.16, "B"))):
            plate = _box(f"Geo_Plate{label}", (3.6, 1.05, 0.24),
                         (0, (i - 0.5) * 1.06 * scale, zz * scale), plate_mat,
                         scale=(1.8 * scale, 0.52 * scale, 0.12 * scale))
            parts.append(plate)
            names.append(f"plate_{label.lower()}")
            plates.append((plate, i))
        fault_mat = make_emissive("eduai_geo_faultline", THEME["geology"],
                                  strength=1.8)
        line = _box("Geo_FaultLine", (3.9, 0.06, 0.4),
                    (0, 0, -0.03 * scale), fault_mat,
                    scale=(1.95 * scale, 0.03 * scale, 0.2 * scale))
        parts.append(line)
        names.append("fault_line")

        def animate_drift(t, speed=0.35):
            """انزلاق أفقي متعاكس — صدع محول."""
            for plate, i in plates:
                plate.location.y = (i - 0.5) * (1.06 + speed * t * 0.1) * scale

    return _register(parts, names, {"animate_drift": animate_drift})


# ------------------------------------------------------- 4) الطيات

def build_fold_structure(kind="anticline", scale=1.0, layers=5):
    """الطية الصخرية (Pli) — طبقات منحنية:

    kind: "anticline" (محدب — الطبقات الأقدم في القلب تتقوس صاعدة)
          | "syncline" (محدب نازل — حوض).
    layers: عدد الطبقات المتناوبة (3-7).
    """
    random.seed(_SEED)
    layer_mats = [
        make_organic("eduai_geo_fold1", THEME["anatomy"], roughness=0.8),
        make_organic("eduai_geo_fold2", THEME["tertiary"], roughness=0.7),
        make_organic("eduai_geo_fold3", THEME["raised"], roughness=0.75),
        make_organelle("eduai_geo_fold4", THEME["geology"], roughness=0.5,
                       glow=0.1, glow_color=THEME["geology"]),
    ]
    layers = max(3, min(int(layers), 7))
    sign = -1.0 if kind == "syncline" else 1.0

    parts, names = [], []
    for li in range(layers):
        # كل طبقة: 13 شريحة متتالية تتبع قوس الجيب — نصف قطر يضمحل مع العمق
        depth = li * 0.14 * scale
        arc_r = (1.15 - li * 0.05) * scale
        seg_count = 13
        for si in range(seg_count):
            u = si / (seg_count - 1.0)                # 0..1 عبر عرض الطية
            x = (u - 0.5) * 2.0 * 1.3 * scale          # -1.3..1.3
            # منحنى القوس: الطبقة العليا أعلى قوساً — المحدب أصعد والمحدب أنزل
            z = sign * (arc_r * math.cos((x / (1.3 * scale)) * (math.pi / 2.6))
                        - arc_r * 0.62) * scale
            slab = _box(f"Geo_FoldL{li}S{si}",
                        (0.24, 1.0, 0.14),
                        (x, 0, z - depth),
                        layer_mats[li % len(layer_mats)],
                        scale=(0.13 * scale, 0.5 * scale, 0.075 * scale))
            parts.append(slab)
            names.append(f"fold_l{li}_s{si:02d}")

    return _register(parts, names)


# ------------------------------------------------------- 5) التصدعات

def build_fault_structure(kind="normal", scale=1.0, slip=0.5):
    """الصدع (Faille) — كتلة طبقية مقسومة بمستوى مائل وإحدى الكتلتين
    منزاحة:

    kind: "normal" (نزوح بامتداد — الكتلة العلوية تنزل)
          | "reverse" (نزوح بالانضغاط — الكتلة العلوية تصعد فوق الأخرى).
    slip: مقدار الإزاحة (0.2-0.8).
    """
    random.seed(_SEED)
    stratum_mats = [
        make_organic("eduai_geo_fs1", THEME["anatomy"], roughness=0.85),
        make_organic("eduai_geo_fs2", THEME["tertiary"], roughness=0.75),
        make_organic("eduai_geo_fs3", THEME["raised"], roughness=0.8),
    ]
    slip = max(0.2, min(float(slip), 0.8))
    dip = math.radians(28)
    shift = slip * scale * (1.0 if kind == "reverse" else -1.0)

    parts, names = [], []

    def _half_block(x0, x1, z_shift, tag):
        """نصف الكتلة: 4 طبقات أفقية متراصة."""
        made = []
        for li in range(4):
            w = (x1 - x0)
            cx = x0 + w / 2.0
            slab = _box(f"Geo_Fault{tag}L{li}",
                        (w, 1.1, 0.3),
                        (cx, 0, (0.45 - li * 0.3) * scale + z_shift),
                        stratum_mats[li % 3],
                        scale=(w / 2.0, 0.55 * scale, 0.15 * scale))
            made.append(slab)
            names.append(f"fault_{tag.lower()}_l{li}")
        return made

    # الكتلة اليمنى مرتفعة على مستوى الصدع المائل؛ اليسرى منزاحة عمودياً
    right = _half_block(0.08 * scale, 1.35 * scale, 0.0, "R")
    left = _half_block(-1.35 * scale, -0.08 * scale, shift, "L")
    parts.extend(right)
    parts.extend(left)

    # مستوى الصدع — لوح مضيء مائل بين الكتلتين
    fault_mat = make_emissive("eduai_geo_fplane", THEME["geology"], strength=1.6)
    plane = _box("Geo_FaultPlane", (0.6, 1.2, 1.9),
                 (0, 0, 0.1 * scale + shift / 2.0), fault_mat,
                 rotation=(0, dip, 0),
                 scale=(0.006 * scale, 0.62 * scale, 0.95 * scale))
    parts.append(plane)
    names.append("fault_plane")

    # مؤشرا الإزاحة: عمودان صغيران على الكتلتين يظهران اتجاه النزوح —
    # النازل على الكتلة المنزاحة، والصاعد على الثابتة (رمز الكتب المدرسية)
    arrow_mat = make_emissive("eduai_geo_arrow", THEME["primary"], strength=2.2)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.035 * scale,
                                        depth=0.4 * scale,
                                        location=(0.55 * scale, 0,
                                                  0.95 * scale))
    bar_up = bpy.context.active_object
    bar_up.name = "Geo_SlipUp"
    bar_up.data.materials.append(arrow_mat)
    bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.09 * scale,
                                    radius2=0.0, depth=0.16 * scale,
                                    location=(0.55 * scale, 0,
                                              (0.95 + 0.28) * scale))
    tip_up = bpy.context.active_object
    tip_up.name = "Geo_SlipUpTip"
    tip_up.data.materials.append(arrow_mat)
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.035 * scale,
                                        depth=0.4 * scale,
                                        location=(-0.55 * scale, 0,
                                                  (-0.72 + shift) * scale))
    bar_dn = bpy.context.active_object
    bar_dn.name = "Geo_SlipDown"
    bar_dn.data.materials.append(arrow_mat)
    bpy.ops.mesh.primitive_cone_add(vertices=12, radius1=0.09 * scale,
                                    radius2=0.0, depth=0.16 * scale,
                                    rotation=(math.radians(180), 0, 0),
                                    location=(-0.55 * scale, 0,
                                              (-0.72 + shift - 0.28) * scale))
    tip_dn = bpy.context.active_object
    tip_dn.name = "Geo_SlipDownTip"
    tip_dn.data.materials.append(arrow_mat)
    parts.extend([bar_up, tip_up, bar_dn, tip_dn])
    names.extend(["slip_up_bar", "slip_up_tip",
                  "slip_down_bar", "slip_down_tip"])

    return _register(parts, names)


# ------------------------------------------------- 6) العمود الطبقي

def build_strata_column(scale=1.0, layers=6, tilt_deg=0.0, unconformity=None):
    """العمود الطبقي (Colonne stratigraphique) — طبقات رسوبية متراكبة
    الأقدم أسفل؛ كل طبقة بلون متميز داخل اللوحة.

    layers: عدد الطبقات (4-8) | tilt_deg: ميل الصخور (0-25°)
    unconformity: فهرس طبقة يوضع تحتها سطح عدم توافق (خط تآكل داكن).
    """
    random.seed(_SEED)
    strata_mats = [
        make_organic("eduai_geo_st1", THEME["anatomy"], roughness=0.85),
        make_organic("eduai_geo_st2", THEME["tertiary"], roughness=0.7),
        make_organic("eduai_geo_st3", THEME["raised"], roughness=0.75),
        make_organelle("eduai_geo_st4", THEME["geology"], roughness=0.45,
                       glow=0.12, glow_color=THEME["geology"]),
        make_organic("eduai_geo_st5", THEME["silver"], roughness=0.8),
    ]
    layers = max(4, min(int(layers), 8))
    unconformity = (int(unconformity) if unconformity is not None
                    and 0 < int(unconformity) < layers - 1 else None)

    parts, names = [], []
    rot = (0, math.radians(max(0.0, min(float(tilt_deg), 25.0))), 0)
    for li in range(layers):
        z = (0.25 + li * 0.34 - layers * 0.17) * scale
        slab = _box(f"Geo_Strata{li}",
                    (1.5, 1.0, 0.32),
                    (0, 0, z), strata_mats[li % len(strata_mats)],
                    rotation=rot,
                    scale=(0.75 * scale, 0.5 * scale, 0.165 * scale))
        parts.append(slab)
        names.append(f"strata_{li:02d}")
        if unconformity is not None and li == unconformity:
            gap = _box(f"Geo_Unconformity{li}",
                       (1.56, 1.02, 0.05),
                       (0, 0, z - 0.2 * scale),
                       make_emissive("eduai_geo_unconf", THEME["geology"],
                                     strength=1.5),
                       rotation=rot,
                       scale=(0.78 * scale, 0.51 * scale, 0.018 * scale))
            parts.append(gap)
            names.append(f"unconformity_{li:02d}")

    return _register(parts, names)


# ------------------------------------------------- 7) الشبكات البلورية

def build_crystal_lattice(kind="nacl", scale=1.0, cells=2, detail="full"):
    """الشبكة البلورية (Maille cristalline).

    kind: "nacl" (كلوريد الصوديوم — مكعبة متمركزة الأوجه: أيونان متناوبان)
          | "cubic" (مكعبة بسيطة + روابط)
          | "graphite" (غرافيت — طبقتان سداسيتان بروابط ضعيفة بينهما).
    cells: امتداد الشبكة (1-3 وحدات) | detail: "lite" يقلص عدد الكرات.
    """
    random.seed(_SEED)
    ion_a = make_organelle("eduai_geo_ionA", THEME["anatomy"], roughness=0.28,
                           sheen=0.35, coat=0.2)
    ion_b = make_organelle("eduai_geo_ionB", THEME["geology"], roughness=0.28,
                           sheen=0.35, coat=0.2)
    bond = make_emissive("eduai_geo_bond", THEME["tertiary"], strength=0.9)

    cells = max(1, min(int(cells), 3))
    parts, names = [], []
    d = 0.36 * scale

    def _sphere_at(name, loc, radius, material):
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=(24 if detail == "full" else 12),
            ring_count=(16 if detail == "full" else 8), radius=radius,
            location=loc)
        s = bpy.context.active_object
        s.name = name
        s.data.materials.append(material)
        _smooth(s, levels=1)
        parts.append(s)
        names.append(name)
        return s

    def _bond_between(a_loc, b_loc, name):
        """قضيب رابط بين نقطتين — محور الأسطوانة يوجّه بدقة نحو المتجه."""
        import mathutils
        v = mathutils.Vector(b_loc) - mathutils.Vector(a_loc)
        length = v.length
        mid = ((a_loc[0] + b_loc[0]) / 2, (a_loc[1] + b_loc[1]) / 2,
               (a_loc[2] + b_loc[2]) / 2)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8,
                                            radius=0.016 * scale,
                                            depth=length, location=mid)
        rod = bpy.context.active_object
        rod.name = name
        rod.data.materials.append(bond)
        direction = v.normalized()
        up = mathutils.Vector((0, 0, 1))
        if abs(direction.dot(up)) < 0.999:
            axis = up.cross(direction)
            rod.rotation_mode = "AXIS_ANGLE"
            rod.rotation_axis_angle = (up.angle(direction), axis.x, axis.y,
                                       axis.z)
        parts.append(rod)
        names.append(name)
        return rod

    if kind in ("nacl", "cubic"):
        n = cells  # نقاط الشبكة لكل محور
        for i in range(n + 1):
            for j in range(n + 1):
                for k in range(n + 1):
                    loc = ((i - n / 2) * d, (j - n / 2) * d,
                           (k - n / 2) * d)
                    if kind == "nacl":
                        # تباعد أيوني متناوب (زوجية المجموع تشير للنوع)
                        mat = ion_a if (i + j + k) % 2 == 0 else ion_b
                        r = 0.115 * scale if (i + j + k) % 2 == 0 else 0.095 * scale
                    else:
                        mat, r = ion_a, 0.105 * scale
                    _sphere_at(f"Geo_Ion_{i}{j}{k}", loc, r, mat)
        # روابط على حواف الوحدة (bonds للنوع المكعب فقط — NaCl يقرأ بالتلامس)
        if kind == "cubic":
            for i in range(n + 1):
                for j in range(n + 1):
                    for k in range(n + 1):
                        for di, dj, dk in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                            i2, j2, k2 = i + di, j + dj, k + dk
                            if max(i2, j2, k2) <= n:
                                _bond_between(
                                    ((i - n / 2) * d, (j - n / 2) * d,
                                     (k - n / 2) * d),
                                    ((i2 - n / 2) * d, (j2 - n / 2) * d,
                                     (k2 - n / 2) * d),
                                    f"Geo_Bond_{i}{j}{k}_{di}{dj}{dk}")
    else:  # graphite
        sheet_r = 0.09 * scale
        gap_z = 0.42 * scale
        hex_d = 0.34 * scale
        for layer_z, mat in ((gap_z / 2, ion_a), (-gap_z / 2, ion_b)):
            pts = []
            rings = cells + 1
            for a in range(-rings, rings + 1):
                for b in range(-rings, rings + 1):
                    x = hex_d * (a + b / 2.0)
                    y = hex_d * (b * math.sqrt(3) / 2.0)
                    if abs(x) < rings * hex_d and abs(y) < rings * hex_d:
                        pts.append((x, y))
            for idx, (x, y) in enumerate(pts):
                _sphere_at(f"Geo_C_{layer_z:+.2f}_{idx:03d}",
                           (x, y, layer_z), sheet_r, mat)
            # روابط التساهم السداسي داخل الطبقة — كل نقطة مع جارها الأقرب
            # (مرة واحدة لكل زوج — الأسماء تحمل فهرسَي الطرفين فلا تتصادم)
            for idx, (x, y) in enumerate(pts):
                for jdx, (x2, y2) in enumerate(pts[idx + 1:], idx + 1):
                    if math.hypot(x2 - x, y2 - y) <= hex_d * 1.05:
                        _bond_between((x, y, layer_z), (x2, y2, layer_z),
                                     f"Geo_Cb_{layer_z:+.2f}_{idx:03d}_{jdx:03d}")
        # رابط بين الطبقتين (قوى فان دير فالس)
        _bond_between((0, 0, -gap_z / 2), (0, 0, gap_z / 2), "Geo_VdW")

    return _register(parts, names)


# ------------------------------------------------------- 8) الأحافير

def build_fossil(kind="ammonite", scale=1.0, detail="full"):
    """أحفورة داخل المصدر الصخري (Fossile).

    kind: "ammonite" — سباعي حلزون: أضلاع متدرجة الحجم على لولب ذهبي
          | "trilobite" — ثلاثي الفصوص: رأس + جسم مفصص 8 حلقات + ذيل.
    """
    random.seed(_SEED)
    rock_mat = make_organic("eduai_geo_frock", THEME["anatomy"],
                            roughness=0.95, subsurface=0.05)
    shell_mat = make_organelle("eduai_geo_fshell", THEME["tertiary"],
                               roughness=0.3, sheen=0.4, coat=0.25)
    rib_mat = make_organelle("eduai_geo_frib", THEME["geology"],
                             roughness=0.35, glow=0.15,
                             glow_color=THEME["geology"])

    parts, names = [], []
    # المصدر الصخري — لوح مستدير الحواف
    matrix = _box("Geo_FossilRock", (1.9, 1.3, 0.34), (0, 0, 0), rock_mat,
                  scale=(0.95 * scale, 0.65 * scale, 0.17 * scale))
    parts.append(matrix)
    names.append("rock_matrix")

    if kind == "ammonite":
        # لولب لوغاريتمي: r = a·e^(bθ) — 2.5 دورة، الأضلاع تسمك للخارج
        b = 0.22
        turns = 2.5
        steps = 90 if detail == "full" else 45
        z_off = 0.19 * scale
        prev = None
        for s in range(steps):
            theta = (s / (steps - 1.0)) * turns * 2 * math.pi
            r = 0.06 * math.exp(b * theta) * scale
            if r > 0.85 * scale:
                break
            x = r * math.cos(theta)
            y = r * math.sin(theta)
            seg_r = max(0.02, 0.028 * math.exp(b * theta * 0.55)) * scale
            bpy.ops.mesh.primitive_uv_sphere_add(
                segments=(16 if detail == "full" else 8),
                ring_count=(10 if detail == "full" else 6),
                radius=seg_r, location=(x, y, z_off))
            seg = bpy.context.active_object
            seg.name = f"Geo_Amm_{s:03d}"
            seg.data.materials.append(
                shell_mat if s % 3 else rib_mat)
            _smooth(seg, levels=1)
            parts.append(seg)
            names.append(f"ammonite_{s:03d}")
            prev = (x, y)
    else:
        # ثلاثي الفصوص من الأعلى: رأس بيضوي + 8 حلقات صدرية + ذيل مثلثي
        z_off = 0.19 * scale
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=24 if detail == "full" else 12,
            ring_count=16 if detail == "full" else 8,
            radius=0.19 * scale, location=(0, 0.42 * scale, z_off))
        head = bpy.context.active_object
        head.name = "Geo_TriHead"
        head.scale = (1.0, 0.85, 0.4)
        head.data.materials.append(shell_mat)
        _smooth(head, levels=1)
        parts.append(head)
        names.append("trilobite_head")
        for s in range(8):
            w = 0.30 - s * 0.012
            seg = _box(f"Geo_TriSeg{s}",
                       (w, 0.075, 0.16),
                       (0, (0.16 - s * 0.085) * scale, z_off),
                       shell_mat if s % 2 else rib_mat,
                       scale=(w / 2 * scale, 0.045 * scale,
                              0.075 * scale))
            parts.append(seg)
            names.append(f"trilobite_seg{s:02d}")
        tail = _box("Geo_TriTail", (0.16, 0.22, 0.14),
                    (0, (-0.62) * scale, z_off), shell_mat,
                    scale=(0.08 * scale, 0.13 * scale, 0.065 * scale))
        parts.append(tail)
        names.append("trilobite_tail")

    return _register(parts, names)


# ------------------------------------------------- 9) العينات الصخرية

def build_rock_specimen(kind="igneous", scale=1.0, detail="full"):
    """عينة صخرية مجسّمة (Échantillon de roche) — كتلة صخرية محكمة
    بتشوه حتمي (بذرة ثابتة) تُميّز كل نوع:

    kind: "igneous" (نارية — بلورات ثمانية الأوجه لامعة داخل المصهور)
          | "sedimentary" (رسوبية — تصفيح أفقي متناوب)
          | "metamorphic" (تحولية — صفائح ورقية مائلة التعريق).
    """
    random.seed(_SEED + 3)
    base_mat = make_organic("eduai_geo_rockbase", THEME["anatomy"],
                            roughness=0.9, subsurface=0.08)
    band_mat = make_organic("eduai_geo_rockband", THEME["tertiary"],
                            roughness=0.75)
    crystal_mat = make_organelle("eduai_geo_xtal", THEME["geology"],
                                 roughness=0.12, coat=0.5, sheen=0.5,
                                 glow=0.08, glow_color=THEME["tertiary"])

    # الكتلة الأساسية — كرة عشرينية مشوهة حتمياً (صخر طبيعي)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=(2 if detail == "full" else 1),
                               radius=0.5 * scale)
    rng = random.Random(_SEED + 11)
    for v in bm.verts:
        v.co = v.co + v.normal * rng.uniform(0.0, 0.09 * scale)
    rock = _bmesh_object("Geo_RockBody", bm, base_mat)
    parts = [rock]
    names = ["rock_body"]

    if kind == "igneous":
        n_cr = 9 if detail == "full" else 4
        for i in range(n_cr):
            ang = rng.uniform(0, 2 * math.pi)
            elv = rng.uniform(-0.55, 0.55)
            r = rng.uniform(0.18, 0.42) * scale
            loc = (r * math.cos(ang) * math.cos(elv),
                   r * math.sin(ang) * math.cos(elv),
                   r * math.sin(elv))
            bpy.ops.mesh.primitive_octahedron_add(
                radius=rng.uniform(0.05, 0.1) * scale, location=loc,
                rotation=(rng.uniform(0, 3), rng.uniform(0, 3),
                          rng.uniform(0, 3)))
            xtal = bpy.context.active_object
            xtal.name = f"Geo_Crystal{i:02d}"
            xtal.data.materials.append(crystal_mat)
            parts.append(xtal)
            names.append(f"crystal_{i:02d}")
    elif kind == "sedimentary":
        for li in range(5):
            band = _box(f"Geo_Lam{li}",
                        (0.86, 0.86, 0.07),
                        (0, 0, (0.28 - li * 0.14) * scale),
                        band_mat if li % 2 else base_mat,
                        scale=(0.43 * scale, 0.43 * scale,
                               0.035 * scale))
            parts.append(band)
            names.append(f"lamination_{li:02d}")
    else:  # metamorphic
        for li in range(4):
            fol = _box(f"Geo_Fol{li}",
                       (0.9, 0.36, 0.06),
                       ((li - 1.5) * 0.15 * scale, 0,
                        (0.24 - li * 0.13) * scale),
                       band_mat if li % 2 else crystal_mat,
                       rotation=(0, math.radians(24), 0),
                       scale=(0.45 * scale, 0.18 * scale,
                              0.028 * scale))
            parts.append(fol)
            names.append(f"foliation_{li:02d}")

    return _register(parts, names)


# ------------------------------------------------- 10) الموجات الزلزالية

def build_seismic_waves(scale=1.0, waves=2, detail="full"):
    """الزلزال والموجات السطحية (Séisme) — نصف سطح أرضي، بؤرة سطحية
    متوهجة، حلقات موجية تتمدد، ومبنى يرتج. يعيد:

    animate_waves(t)  — تمدد الحلقات من البؤرة (تُستدعى كل إطار)
    animate_shake(t)  — ارتجاج المبنى بتباطؤ
    """
    random.seed(_SEED)
    ground_mat = make_organic("eduai_geo_ground", THEME["surface"],
                              roughness=0.85)
    soil_mat = make_organic("eduai_geo_soil", THEME["raised"], roughness=0.8)
    epi_mat = make_emissive("eduai_geo_epi", THEME["primary"], strength=2.4)
    ring_mat = make_emissive("eduai_geo_ring", THEME["geology"], strength=1.8)
    wall_mat = make_organic("eduai_geo_wall", THEME["anatomy"],
                            roughness=0.6, subsurface=0.15)
    roof_mat = make_organelle("eduai_geo_roof", THEME["primaryDeep"],
                              roughness=0.4, glow=0.1,
                              glow_color=THEME["primaryDeep"])

    # الأرض — لوحان (سطح فاتح + طبقة عمق)
    ground = _box("Geo_SeisGround", (4.2, 2.6, 0.12), (0, 0, -0.06 * scale),
                  ground_mat, scale=(2.1 * scale, 1.3 * scale,
                                     0.06 * scale))
    soil = _box("Geo_SeisSoil", (4.2, 2.6, 0.5), (0, 0, -0.35 * scale),
                soil_mat, scale=(2.1 * scale, 1.3 * scale, 0.25 * scale))
    parts = [ground, soil]
    names = ["ground", "soil"]

    # البؤرة السطحية (Epicentre)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12,
                                         radius=0.075 * scale,
                                         location=(0.35 * scale, 0,
                                                   0.05 * scale))
    epi = bpy.context.active_object
    epi.name = "Geo_Epicenter"
    epi.data.materials.append(epi_mat)
    parts.append(epi)
    names.append("epicenter")

    # حلقات الموجات السطحية — دوائر مفلطحة تنمو من البؤرة
    ring_objs = []
    waves = max(1, min(int(waves), 3))
    for w in range(waves):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=0.4 * scale,
            minor_radius=0.014 * scale,
            major_segments=(48 if detail == "full" else 24),
            minor_segments=(8 if detail == "full" else 6),
            location=(0.35 * scale, 0, 0.012 * scale))
        ring = bpy.context.active_object
        ring.name = f"Geo_WaveRing{w}"
        ring.scale = (1.0, 1.0, 0.25)
        ring.data.materials.append(ring_mat)
        parts.append(ring)
        names.append(f"wave_ring_{w}")
        ring_objs.append(ring)

    # مبنى صغير على السطح — جسم + سقف
    body = _box("Geo_HouseBody", (0.5, 0.4, 0.55),
                (-1.05 * scale, -0.45 * scale, 0.3 * scale), wall_mat,
                scale=(0.25 * scale, 0.2 * scale, 0.275 * scale))
    roof = _box("Geo_HouseRoof", (0.58, 0.48, 0.2),
                (-1.05 * scale, -0.45 * scale, 0.63 * scale), roof_mat,
                rotation=(math.radians(8), 0, 0),
                scale=(0.29 * scale, 0.24 * scale, 0.1 * scale))
    parts.extend([body, roof])
    names.extend(["house_body", "house_roof"])

    def animate_waves(t, speed=1.1, max_r=1.9):
        """تمدد الحلقات من البؤرة — t بالثواني؛ كل حلقة تتبع سابقتها."""
        for w, ring in enumerate(ring_objs):
            r = 0.12 + ((t * speed - w * 0.55) % max_r) * scale
            ring.scale = (r / (0.4 * scale), r / (0.4 * scale), 0.25)

    def animate_shake(t, freq=9.0, decay=0.85):
        """ارتجاج المبنى المتناقص — t بالثواني من بدء الزلزال."""
        amp = 0.035 * scale * math.exp(-decay * t)
        body.location.x = -1.05 * scale + amp * math.sin(freq * t)
        roof.location.x = body.location.x + amp * 0.6 * math.cos(freq * t)

    return _register(parts, names,
                     {"animate_waves": animate_waves,
                      "animate_shake": animate_shake})
