# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2.5 — مكتبة عناصر المناعة ثلاثية الأبعاد
================================================================
بنّاؤون لعناصر الاستجابة المناعية (حزمة v2.5):
  - الجسم المضاد IgG (بنية Y)
  - اللمفاوية T (مستقبلات TCR + محددات CD)
  - اللمفاوية B (مستقبلات BCR على شكل Y مصغّر + MHC-II)
  - البلعم الكبير (خلية أميبية بأ pseudopodes)
  - الفيروس المغلف (قفيصة + غلاف + أشواك)
  - البكتيريا العصوية (جدار + نيوكليويد + بلازميدات + سياط)
  - مشهد البلعمة (تعاقب المراحل مع دالة تحريك)
  - العقدة اللمفية (قشرة + جريبات + نخاع + أوعية)

نفس عقد مكتبة U1: ناتج موحد، بذرة عشوائية ثابتة، لا نصوص داخل 3D،
المواد من eduai_materials حصراً — مفتاحا THEME الجديدان «immunity»
(خلايا المناعة) و«pathogen» (العوامل الممرضة) منذ v2.5.

الدرس المرجعي: الاستجابة المناعية — SVT 4ème Sciences expérimentales.
مصادر علمية: OpenStax Biology 2e §42 · A&P 2e §21 · Microbiology §4/§6/§17.
"""
import math
import random

import bpy

from eduai_materials import THEME, make_emissive, make_glass, make_organic

_SEED = 20260501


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
    mod = obj.modifiers.new("eduai_smooth", "SUBSURF")
    mod.levels = levels
    return obj


def _norm(v):
    l = math.sqrt(sum(c * c for c in v))
    return tuple(c / l for c in v) if l else v


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def _euler_from_dir(direction):
    """زوايا أويلر (XYZ) التي توجّه محور +Z للكائن نحو المتجه المعطى.

    المشتقة من R = Rx(α)·Ry(β): الاتجاه d = (sinβ, −cosβ·sinα, cosβ·cosα)
    فيعكسها: β = atan2(dx, hypot(dy,dz)) و α = atan2(−dy, dz).
    """
    dx, dy, dz = _norm(direction)
    h = math.hypot(dy, dz)
    return (math.atan2(-dy, dz), math.atan2(dx, h), 0.0)


def _sphere_pos(azimuth, elevation, radius):
    """موقع كروي: السمت حول Z والارتفاع عن مستوى XY."""
    ce = math.cos(elevation)
    return (radius * ce * math.cos(azimuth),
            radius * ce * math.sin(azimuth),
            radius * math.sin(elevation))


# ---------------------------------------------------------- 1) الجسم المضاد

def build_antibody(scale=1.0):
    """الجسم المضاد IgG (Anticorps) — بنية Y: ساق Fc من سلسلتين
    ثقيلتين + ذراعان Fab بسلسلتين خفيفتين + موقعا ارتباط بالمستضد
    متوهجان عند طرفي الذراعين (المتغيران V)."""
    random.seed(_SEED)
    heavy_mat = make_organic("eduai_igg_heavy", THEME["immunity"], roughness=0.35, subsurface=0.2)
    light_mat = make_organic("eduai_igg_light", THEME["biology"], roughness=0.35, subsurface=0.2)
    hinge_mat = make_organic("eduai_igg_hinge", THEME["text"], roughness=0.5)
    site_mat = make_emissive("eduai_igg_site", THEME["warning"], strength=2.4)

    parts, names = [], []
    tilt = math.radians(34)

    # الساق Fc: سلسلتان ثقيلتان متوازيتان
    for side, label in ((-1, "L"), (1, "R")):
        bpy.ops.mesh.primitive_capsule_add(radius=0.105 * scale, depth=0.62 * scale,
                                           location=(side * 0.125 * scale, 0, -0.46 * scale))
        stem = bpy.context.active_object
        stem.name = f"IgG_HeavyStem_{label}"
        stem.data.materials.append(heavy_mat)
        _smooth(stem, levels=1)
        parts.append(stem)
        names.append(f"heavyStem{label}")

    # المفصل Hinge
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.145 * scale)
    hinge = bpy.context.active_object
    hinge.name = "IgG_Hinge"
    hinge.data.materials.append(hinge_mat)
    _smooth(hinge, levels=1)
    parts.append(hinge)
    names.append("hinge")

    # الذراعان Fab + السلسلتان الخفيفتان على خارج الذراعين
    for side, label in ((-1, "L"), (1, "R")):
        arm_center = (side * math.sin(tilt) * 0.31 * scale, 0, math.cos(tilt) * 0.31 * scale)
        bpy.ops.mesh.primitive_capsule_add(radius=0.105 * scale, depth=0.62 * scale,
                                           location=arm_center, rotation=(0.0, side * tilt, 0.0))
        arm = bpy.context.active_object
        arm.name = f"IgG_FabArm_{label}"
        arm.data.materials.append(heavy_mat)
        _smooth(arm, levels=1)
        parts.append(arm)
        names.append(f"fabArm{label}")

        perp = (side * math.cos(tilt), 0.0, -math.sin(tilt))  # عمودي نحو الخارج
        lc_center = (arm_center[0] + perp[0] * 0.21 * scale,
                     0.0,
                     arm_center[2] + perp[2] * 0.21 * scale)
        bpy.ops.mesh.primitive_capsule_add(radius=0.08 * scale, depth=0.36 * scale,
                                           location=lc_center, rotation=(0.0, side * tilt, 0.0))
        light = bpy.context.active_object
        light.name = f"IgG_LightChain_{label}"
        light.data.materials.append(light_mat)
        _smooth(light, levels=1)
        parts.append(light)
        names.append(f"lightChain{label}")

        # موقع الارتباط بالمستضد عند طرف الذراع
        tip = (side * math.sin(tilt) * 0.62 * scale, 0, math.cos(tilt) * 0.62 * scale)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16,
                                             radius=0.10 * scale, location=tip)
        site = bpy.context.active_object
        site.name = f"IgG_BindingSite_{label}"
        site.data.materials.append(site_mat)
        parts.append(site)
        names.append(f"bindingSite{label}")

    return _register(parts, names)


# ---------------------------------------------------------- 2) اللمفاوية T

def build_lymphocyte_t(scale=1.0, tcr_count=12):
    """اللمفاوية T (Lymphocyte T) — خلية كروية بنواة بنفسجية، على سطحها
    مستقبلات TCR (مخاريط متوهجة تشير للخارج) ومحددات CD (أقراص سماوية).
    التمايز البصري عن B: الجسم أزرق ثلجي (immunity)."""
    random.seed(_SEED + 1)
    cyto = make_organic("eduai_tcell_cyto", THEME["immunity"], subsurface=0.45, roughness=0.5)
    nuc = make_emissive("eduai_tcell_nucleus", THEME["tertiary"], strength=1.6)
    tcr = make_emissive("eduai_tcell_tcr", THEME["warning"], strength=2.2)
    cd = make_emissive("eduai_tcell_cd", THEME["primary"], strength=1.2)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1.0 * scale)
    body = bpy.context.active_object
    body.name = "TCell_Body"
    body.scale = (1.0, 0.92, 0.95)
    body.data.materials.append(cyto)
    _smooth(body)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.42 * scale,
                                         location=(0.12 * scale, -0.06 * scale, 0.05 * scale))
    nucleus = bpy.context.active_object
    nucleus.name = "TCell_Nucleus"
    nucleus.data.materials.append(nuc)
    _smooth(nucleus, levels=1)

    parts, names = [body, nucleus], ["body", "nucleus"]

    # مستقبلات TCR: مخاريط موزعة كروياً تشير شعاعياً للخارج
    for i in range(tcr_count):
        az = i * (2 * math.pi / tcr_count) + 0.3
        el = 0.35 + 0.45 * math.sin(i * 2.7)
        d = _norm(_sphere_pos(az, el, 1.0))
        loc = tuple(c * 1.02 * scale for c in d)
        bpy.ops.mesh.primitive_cone_add(radius1=0.055 * scale, radius2=0.014 * scale,
                                        depth=0.24 * scale, location=loc,
                                        rotation=_euler_from_dir(d))
        rec = bpy.context.active_object
        rec.name = f"TCell_TCR_{i:02d}"
        rec.data.materials.append(tcr)
        parts.append(rec)
        names.append(f"tcr_{i:02d}")

    # محددات CD: أقراص سطحية مفلطحة
    for i in range(6):
        az = i * (2 * math.pi / 6) + 0.8
        el = -0.42 + 0.25 * math.sin(i * 1.9)
        d = _norm(_sphere_pos(az, el, 1.0))
        loc = tuple(c * 0.99 * scale for c in d)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.065 * scale, depth=0.035 * scale,
                                            location=loc, rotation=_euler_from_dir(d),
                                            vertices=16)
        marker = bpy.context.active_object
        marker.name = f"TCell_CD_{i:02d}"
        marker.data.materials.append(cd)
        parts.append(marker)
        names.append(f"cd_{i:02d}")

    return _register(parts, names)


# ---------------------------------------------------------- 3) اللمفاوية B

def build_lymphocyte_b(scale=1.0, bcr_count=8):
    """اللمفاوية B (Lymphocyte B) — خلية خضراء بنواة بنفسجية، على سطحها
    مستقبلات BCR على هيئة جسم مضاد مصغّر (Y: قاعدة + قرناك)، إضافة إلى
    جزيئات MHC-II (أقراص بنفسجية). التمايز البصري عن T: الجسم أخضر."""
    random.seed(_SEED + 2)
    cyto = make_organic("eduai_bcell_cyto", THEME["biology"], subsurface=0.45, roughness=0.5)
    nuc = make_emissive("eduai_bcell_nucleus", THEME["tertiary"], strength=1.6)
    bcr_base = make_organic("eduai_bcr_base", THEME["immunity"], roughness=0.4)
    bcr_arms = make_emissive("eduai_bcr_arms", THEME["warning"], strength=2.0)
    mhc = make_emissive("eduai_bcell_mhc", THEME["tertiary"], strength=1.3)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1.0 * scale)
    body = bpy.context.active_object
    body.name = "BCell_Body"
    body.scale = (0.98, 0.94, 0.96)
    body.data.materials.append(cyto)
    _smooth(body)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.4 * scale,
                                         location=(-0.1 * scale, 0.08 * scale, -0.05 * scale))
    nucleus = bpy.context.active_object
    nucleus.name = "BCell_Nucleus"
    nucleus.data.materials.append(nuc)
    _smooth(nucleus, levels=1)

    parts, names = [body, nucleus], ["body", "nucleus"]

    # مستقبلات BCR: قاعدة + قرنان متباعدان (رسم جسم مضاد مصغّر)
    for i in range(bcr_count):
        az = i * (2 * math.pi / bcr_count) + 0.15
        el = 0.3 + 0.5 * math.sin(i * 2.2 + 1.0)
        d = _norm(_sphere_pos(az, el, 1.0))
        base_loc = tuple(c * 1.0 * scale for c in d)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12,
                                             radius=0.05 * scale, location=base_loc)
        base = bpy.context.active_object
        base.name = f"BCell_BCR_{i:02d}_Base"
        base.data.materials.append(bcr_base)
        parts.append(base)
        names.append(f"bcr_{i:02d}_base")

        tangent = _norm(_cross(d, (0.0, 0.0, 1.0))) if abs(d[2]) < 0.95 else (1.0, 0.0, 0.0)
        for s, tag in ((-1, "A"), (1, "B")):
            arm_dir = _norm(tuple(d[k] * math.cos(0.42) + s * tangent[k] * math.sin(0.42)
                                  for k in range(3)))
            loc = tuple((d[k] * 1.05 + arm_dir[k] * 0.09) * scale for k in range(3))
            bpy.ops.mesh.primitive_cone_add(radius1=0.035 * scale, radius2=0.01 * scale,
                                            depth=0.17 * scale, location=loc,
                                            rotation=_euler_from_dir(arm_dir))
            arm = bpy.context.active_object
            arm.name = f"BCell_BCR_{i:02d}_{tag}"
            arm.data.materials.append(bcr_arms)
            parts.append(arm)
            names.append(f"bcr_{i:02d}_{tag.lower()}")

    # جزيئات MHC-II
    for i in range(4):
        az = i * (2 * math.pi / 4) + 1.3
        el = -0.5 + 0.2 * math.sin(i * 2.4)
        d = _norm(_sphere_pos(az, el, 1.0))
        loc = tuple(c * 0.99 * scale for c in d)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.07 * scale, depth=0.04 * scale,
                                            location=loc, rotation=_euler_from_dir(d),
                                            vertices=16)
        marker = bpy.context.active_object
        marker.name = f"BCell_MHC_{i:02d}"
        marker.data.materials.append(mhc)
        parts.append(marker)
        names.append(f"mhc_{i:02d}")

    return _register(parts, names)


# ---------------------------------------------------------- 4) البلعم الكبير

def build_macrophage(scale=1.0):
    """البلعم الكبير (Macrophage) — كتلة أميبية غير منتظمة: نواة مركزية
    + فصوص ملتحمة + أقدام كاذبة (pseudopodes) + حويصلات هضمية متوهجة
    (lysosomes)."""
    random.seed(_SEED + 3)
    body_mat = make_organic("eduai_macro_body", THEME["anatomy"], roughness=0.55, subsurface=0.5)
    nuc_mat = make_emissive("eduai_macro_nucleus", THEME["tertiary"], strength=1.4)
    lyso_mat = make_emissive("eduai_macro_lysosome", THEME["warning"], strength=1.8)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1.0 * scale,
                                         location=(0, 0, -0.1 * scale))
    core = bpy.context.active_object
    core.name = "Macrophage_Core"
    core.data.materials.append(body_mat)
    _smooth(core)

    parts, names = [core], ["core"]

    # فصوص ملتحمة تعطي الشكل الأميبي
    lobe_spec = [(-0.55, 0.35, 0.15, 0.62), (0.6, 0.25, -0.1, 0.55),
                 (0.15, -0.62, 0.0, 0.58), (-0.35, -0.5, -0.18, 0.5),
                 (0.0, 0.05, 0.55, 0.5)]
    for i, (x, y, z, r) in enumerate(lobe_spec):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r * scale,
                                             location=(x * scale, y * scale, z * scale))
        lobe = bpy.context.active_object
        lobe.name = f"Macrophage_Lobe_{i:02d}"
        lobe.data.materials.append(body_mat)
        _smooth(lobe, levels=1)
        parts.append(lobe)
        names.append(f"lobe_{i:02d}")

    # أقدام كاذبة: مخاريط تمتد شعاعياً للخارج
    for i in range(6):
        az = i * (2 * math.pi / 6) + 0.4
        el = -0.15 + 0.3 * math.sin(i * 1.7)
        d = _norm(_sphere_pos(az, el, 1.0))
        loc = tuple((d[k] * 1.1 + (0 if k != 2 else -0.05)) * scale for k in range(3))
        bpy.ops.mesh.primitive_cone_add(radius1=0.17 * scale, radius2=0.035 * scale,
                                        depth=0.72 * scale, location=loc,
                                        rotation=_euler_from_dir(d))
        podo = bpy.context.active_object
        podo.name = f"Macrophage_Pseudopod_{i:02d}"
        podo.data.materials.append(body_mat)
        parts.append(podo)
        names.append(f"pseudopod_{i:02d}")

    # النواة + الحويصلات الهضمية
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.38 * scale,
                                         location=(0.25 * scale, 0.1 * scale, 0.18 * scale))
    nucleus = bpy.context.active_object
    nucleus.name = "Macrophage_Nucleus"
    nucleus.data.materials.append(nuc_mat)
    _smooth(nucleus, levels=1)
    parts.append(nucleus)
    names.append("nucleus")

    for i, (x, y, z) in enumerate([(-0.3, 0.25, -0.15), (0.4, -0.2, 0.1),
                                   (-0.1, -0.45, -0.25), (0.15, 0.5, -0.1)]):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.09 * scale,
                                             location=(x * scale, y * scale, z * scale))
        lyso = bpy.context.active_object
        lyso.name = f"Macrophage_Lysosome_{i:02d}"
        lyso.data.materials.append(lyso_mat)
        parts.append(lyso)
        names.append(f"lysosome_{i:02d}")

    return _register(parts, names)


# ---------------------------------------------------------- 5) الفيروس المغلف

def build_virus(scale=1.0, spike_count=14):
    """فيروس مغلف (Virus enveloppé) — قفيسة عشرونية الوجوه داكنة داخل
    غلاف شفاف تحيط به أشواك سطحية (طويلة HA وقصيرة NA)، وفي الداخل
    قطع جينية (ARN) متوهجة — على غرار فيروس الإنفلونزا."""
    random.seed(_SEED + 4)
    env_mat = make_glass("eduai_virus_envelope", THEME["pathogen"], ior=1.38)
    capsid_mat = make_glass("eduai_virus_capsid", THEME["raised"], ior=1.36)
    spike_mat = make_emissive("eduai_virus_spike", THEME["warning"], strength=2.0)
    genome_mat = make_emissive("eduai_virus_genome", THEME["genetics"], strength=2.2)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=0.78 * scale)
    env = bpy.context.active_object
    env.name = "Virus_Envelope"
    env.data.materials.append(env_mat)
    _smooth(env)

    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.55 * scale)
    capsid = bpy.context.active_object
    capsid.name = "Virus_Capsid"
    capsid.data.materials.append(capsid_mat)

    parts, names = [env, capsid], ["envelope", "capsid"]

    # أشواك سطحية: 8 طويلة + الباقي قصيرة، توزيع شبه منتظم
    long_count = max(spike_count * 2 // 3, 4)
    for i in range(spike_count):
        az = i * (2 * math.pi / spike_count) + 0.22
        el = -0.75 + (1.5 * i / max(spike_count - 1, 1))
        d = _norm(_sphere_pos(az, el, 1.0))
        is_long = (i % spike_count) < long_count
        depth = (0.32 if is_long else 0.2) * scale
        loc = tuple(c * (0.78 + depth / 2 - 0.04) * scale for c in d)
        bpy.ops.mesh.primitive_cone_add(radius1=0.045 * scale, radius2=0.012 * scale,
                                        depth=depth, location=loc,
                                        rotation=_euler_from_dir(d))
        spike = bpy.context.active_object
        spike.name = f"Virus_Spike_{i:02d}"
        spike.data.materials.append(spike_mat)
        parts.append(spike)
        names.append(f"spike_{i:02d}")

    # قطع الجينوم (ARN مجزأ) داخل القفيصة
    for i, (x, y, z, ry) in enumerate([(-0.18, 0.05, 0.08, 0.5), (0.15, -0.12, 0.1, -0.7),
                                       (0.02, 0.16, -0.12, 0.2), (-0.05, -0.18, -0.05, -0.3)]):
        bpy.ops.mesh.primitive_capsule_add(radius=0.035 * scale, depth=0.3 * scale,
                                           location=(x * scale, y * scale, z * scale),
                                           rotation=(0.6, ry, 0.4))
        seg = bpy.context.active_object
        seg.name = f"Virus_Genome_{i:02d}"
        seg.data.materials.append(genome_mat)
        parts.append(seg)
        names.append(f"genome_{i:02d}")

    return _register(parts, names)


# ---------------------------------------------------------- 6) البكتيريا العصوية

def build_bacterium(scale=1.0, detail="full"):
    """بكتيريا عصوية (Bacille) — كبسولة مستلقية بجدار شفاف، نيوكليويد
    متوهج (بلا غلاف نووي) وبلازميدات حلقية وريبوسومات، وسياط من طرف
    واحد وأهداب جانبية. detail=«lite» للمشاهد المركّبة (بلعمة)."""
    random.seed(_SEED + 5)
    wall_mat = make_glass("eduai_bact_wall", THEME["pathogen"], ior=1.38)
    cyto_mat = make_organic("eduai_bact_cyto", THEME["pathogen"], subsurface=0.4)
    nucleoid_mat = make_emissive("eduai_bact_nucleoid", THEME["genetics"], strength=1.8)
    plasmid_mat = make_emissive("eduai_bact_plasmid", THEME["tertiary"], strength=2.0)
    ribo_mat = make_emissive("eduai_bact_ribo", THEME["warning"], strength=1.2)
    flag_mat = make_glass("eduai_bact_flagellum", THEME["text"], ior=1.35)

    lying = (0.0, math.pi / 2, 0.0)

    # الجسم + الجدار
    bpy.ops.mesh.primitive_capsule_add(radius=0.42 * scale, depth=0.85 * scale,
                                       rotation=lying)
    body = bpy.context.active_object
    body.name = "Bacterium_Body"
    body.data.materials.append(cyto_mat)
    _smooth(body, levels=1)

    bpy.ops.mesh.primitive_capsule_add(radius=0.47 * scale, depth=0.95 * scale,
                                       rotation=lying)
    wall = bpy.context.active_object
    wall.name = "Bacterium_Wall"
    wall.data.materials.append(wall_mat)

    parts, names = [body, wall], ["body", "wall"]

    # النيوكليويد: كتلتان متلاصقتان (لاأغشية نووية)
    for i, x in enumerate((-0.12, 0.14)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2 * scale,
                                             location=(x * scale, 0, 0.06 * scale))
        nuc = bpy.context.active_object
        nuc.name = f"Bacterium_Nucleoid_{i}"
        nuc.scale = (1.2, 0.85, 0.75)
        nuc.data.materials.append(nucleoid_mat)
        parts.append(nuc)
        names.append(f"nucleoid_{i}")

    # بلازميدات: حلقات DNA صغيرة
    for i, (x, y, z) in enumerate(((0.22, 0.16, -0.12), (-0.26, -0.12, 0.12))):
        bpy.ops.mesh.primitive_torus_add(location=(x * scale, y * scale, z * scale),
                                         rotation=(0.9, 0.4 * (1 if i else -1), 0.0),
                                         major_radius=0.09 * scale, minor_radius=0.016 * scale)
        pl = bpy.context.active_object
        pl.name = f"Bacterium_Plasmid_{i:02d}"
        pl.data.materials.append(plasmid_mat)
        parts.append(pl)
        names.append(f"plasmid_{i:02d}")

    # ريبوسومات
    ribo_count = 5 if detail == "full" else 3
    for i, (x, y, z) in enumerate([(0.05, 0.2, 0.16), (-0.2, 0.15, -0.16),
                                   (0.28, -0.15, 0.1), (-0.05, -0.22, 0.14),
                                   (0.12, 0.02, -0.2)][:ribo_count]):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.045 * scale,
                                             location=(x * scale, y * scale, z * scale))
        rb = bpy.context.active_object
        rb.name = f"Bacterium_Ribosome_{i:02d}"
        rb.data.materials.append(ribo_mat)
        parts.append(rb)
        names.append(f"ribosome_{i:02d}")

    # السياط: سلاسل مقسمة من الطرف الأيسر (حركة موجية لاحقاً)
    chains, segs = (3, 5) if detail == "full" else (2, 4)
    for c in range(chains):
        y0 = -0.18 + 0.18 * c
        z0 = 0.1 - 0.14 * c
        x = -(0.85 / 2 + 0.42) * scale
        for s in range(segs):
            y = y0 + 0.09 * math.sin(c * 1.3 + s * 1.1)
            z = z0 + 0.06 * math.cos(c * 0.9 + s * 0.9)
            nxt = (x - 0.2 * scale, y0 + 0.09 * math.sin(c * 1.3 + (s + 1) * 1.1),
                   z0 + 0.06 * math.cos(c * 0.9 + (s + 1) * 0.9))
            mid = ((x + nxt[0]) / 2, (y + nxt[1]) / 2, (z + nxt[2]) / 2)
            d = _norm((nxt[0] - x, nxt[1] - y, nxt[2] - z))
            bpy.ops.mesh.primitive_cylinder_add(radius=0.018 * scale, depth=0.23 * scale,
                                                location=mid, rotation=_euler_from_dir(d))
            seg = bpy.context.active_object
            seg.name = f"Bacterium_Flagellum_{c}_{s}"
            seg.data.materials.append(flag_mat)
            parts.append(seg)
            names.append(f"flagellum_{c}_{s}")
            x = nxt[0]

    # أهداب (pili) جانبية رفيعة
    if detail == "full":
        for i, (x, y, z) in enumerate([(0.15, 0.45, 0.0), (-0.1, -0.47, 0.05),
                                       (0.3, -0.4, -0.08), (-0.3, 0.42, -0.05)]):
            d = _norm((0.1 * (i % 2 - 0.5), 1.0 if y > 0 else -1.0, 0.15 * math.sin(i)))
            loc = (x * scale, y * scale, z * scale)
            bpy.ops.mesh.primitive_cylinder_add(radius=0.012 * scale, depth=0.2 * scale,
                                                location=loc, rotation=_euler_from_dir(d))
            pilus = bpy.context.active_object
            pilus.name = f"Bacterium_Pilus_{i:02d}"
            pilus.data.materials.append(flag_mat)
            parts.append(pilus)
            names.append(f"pilus_{i:02d}")

    return _register(parts, names)


# ---------------------------------------------------------- 7) مشهد البلعمة

def build_phagocytosis_scene(scale=1.0, stage="engulfing"):
    """البلعمة (Phagocytose) — بلعم كبير يبتلع بكتيريا موضوعة (مغطاة
    بالأجسام المضادة الأوبسونين). stage: approach | bound | engulfing |
    digest — يحدد الوضعية الابتدائية، ودالة animate_engulf(t) تمرّر
    بالمشهد كاملاً (t من 0 إلى 1)."""
    random.seed(_SEED + 6)
    stages = ("approach", "bound", "engulfing", "digest")
    if stage not in stages:
        raise ValueError(f"stage يجب أن يكون أحد {stages} — قيمة غير صالحة: {stage!r}")

    macro = build_macrophage(scale=scale)
    bact = build_bacterium(scale=0.55, detail="lite")

    bact_parts = [o for o in bact["objects"].values() if o is not None]

    # أوفسونين: أجسام مضادة عالقة بسطح البكتيريا (علامات التهام)
    opso_mat = make_emissive("eduai_opsonin", THEME["warning"], strength=2.4)
    opso_offsets = [(0.3, 0.2, 0.24), (-0.12, 0.27, 0.2), (0.16, -0.26, 0.28)]
    opso_objs = []
    for i, (x, y, z) in enumerate(opso_offsets):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06 * scale,
                                             location=(x * 0.55 * scale,
                                                       y * 0.55 * scale,
                                                       z * 0.55 * scale))
        o = bpy.context.active_object
        o.name = f"Phago_Opsonin_{i:02d}"
        o.data.materials.append(opso_mat)
        opso_objs.append(o)

    # حويصلات هضمية تقترب من الكأس البلعمي
    lyso_mat = make_emissive("eduai_phago_lyso", THEME["warning"], strength=2.0)
    lyso_objs = []
    for i, (x, y, z) in enumerate([(-0.55, -0.35, 0.55), (0.45, -0.45, 0.6)]):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1 * scale,
                                             location=(x * scale, y * scale, z * scale))
        o = bpy.context.active_object
        o.name = f"Phago_Lysosome_{i:02d}"
        o.data.materials.append(lyso_mat)
        lyso_objs.append(o)

    # قدمان كاذبتان ممتدتان نحو البكتيريا
    podo_mat = make_organic("eduai_phago_podo", THEME["anatomy"], roughness=0.55, subsurface=0.5)
    podo_objs = []
    for i, sx in enumerate((-1, 1)):
        d = _norm((sx * 0.45, 0.15, 0.88))
        loc = tuple(c * 1.15 * scale for c in d)
        bpy.ops.mesh.primitive_cone_add(radius1=0.16 * scale, radius2=0.04 * scale,
                                        depth=0.65 * scale, location=loc,
                                        rotation=_euler_from_dir(d))
        o = bpy.context.active_object
        o.name = f"Phago_Pseudopod_{i:02d}"
        o.data.materials.append(podo_mat)
        podo_objs.append(o)

    # مواضع البكتيريا حسب المرحلة — مسار الاتجاه (0.45, 0.1, 0.89)
    direction = _norm((0.45, 0.1, 0.89))
    dist = {"approach": 2.5, "bound": 1.45, "engulfing": 0.95, "digest": 0.5}[stage]
    bact_scale = {"approach": 1.0, "bound": 1.0, "engulfing": 0.85, "digest": 0.55}[stage]

    base_locs = [tuple(o.location) for o in bact_parts + opso_objs]
    base_scales = [tuple(o.scale) for o in bact_parts + opso_objs]
    offset = tuple(c * dist * scale for c in direction)

    def _place_bacterium(d, sc):
        for o, base, bs in zip(bact_parts + opso_objs, base_locs, base_scales):
            o.location = (base[0] + direction[0] * d * scale,
                          base[1] + direction[1] * d * scale,
                          base[2] + direction[2] * d * scale)
            o.scale = (bs[0] * sc, bs[1] * sc, bs[2] * sc)

    _place_bacterium(dist, bact_scale)

    # الحويصلات في مرحلة digestion تلتصق بالكأس
    if stage == "digest":
        for o, t in zip(lyso_objs, (0.75, 0.78)):
            o.location = (direction[0] * t * scale + o.location[0] * 0.2,
                          direction[1] * t * scale + o.location[1] * 0.2,
                          direction[2] * t * scale + o.location[2] * 0.2)

    def animate_engulf(t, speed=1.0):
        """t: 0→1 — اقتراب (0-0.4) ثم التفاف (0.4-0.7) ثم ابتلاع وهضم (0.7-1)."""
        u = max(0.0, min(float(t) * speed, 1.0))
        if u < 0.4:
            d = 2.5 + (1.45 - 2.5) * (u / 0.4)
            _place_bacterium(d, 1.0)
        elif u < 0.7:
            k = (u - 0.4) / 0.3
            d = 1.45 + (0.95 - 1.45) * k
            _place_bacterium(d, 1.0 - 0.15 * k)
        else:
            k = (u - 0.7) / 0.3
            d = 0.95 + (0.5 - 0.95) * k
            _place_bacterium(d, 0.85 - 0.3 * k)
            for o, t0 in zip(lyso_objs, (0.75, 0.78)):
                o.location = (direction[0] * t0 * scale, direction[1] * t0 * scale,
                              direction[2] * t0 * scale)

    objects = dict(macro["objects"])
    for k, v in bact["objects"].items():
        objects[f"bacterium.{k}"] = v
    for i, o in enumerate(opso_objs):
        objects[f"opsonin_{i:02d}"] = o
    for i, o in enumerate(lyso_objs):
        objects[f"lysosome_{i:02d}"] = o
    for i, o in enumerate(podo_objs):
        objects[f"pseudopod_{i:02d}"] = o

    return {"objects": objects, "center": (0.0, 0.0, 0.3 * scale),
            "animate_engulf": animate_engulf, "stage": stage}


# ---------------------------------------------------------- 8) العقدة اللمفية

def build_lymph_node(scale=1.0):
    """العقدة اللمفية (Ganglion lymphatique) — حبة فاصوليائية: محفظة
    زجاجية، قشرة لمفية، نخاع، جريبات لمفية متوهزة (أين تنضج اللمفاويات
    B)، أوعية واردة من المحيط وأوعية صادرة من السرة (hilum)."""
    random.seed(_SEED + 7)
    cortex_mat = make_organic("eduai_lymph_cortex", THEME["biology"], subsurface=0.4)
    caps_mat = make_glass("eduai_lymph_capsule", THEME["text"], ior=1.38)
    medulla_mat = make_organic("eduai_lymph_medulla", THEME["anatomy"], subsurface=0.4)
    follicle_mat = make_emissive("eduai_lymph_follicle", THEME["immunity"], strength=1.8)
    vessel_mat = make_glass("eduai_lymph_vessel", THEME["primary"], ior=1.36)

    bean_scale = (0.8, 0.62, 1.05)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1.0 * scale)
    body = bpy.context.active_object
    body.name = "LymphNode_Cortex"
    body.scale = bean_scale
    body.data.materials.append(cortex_mat)
    _smooth(body)

    capsule = body.copy()
    capsule.data = body.data.copy()
    capsule.name = "LymphNode_Capsule"
    capsule.scale = (bean_scale[0] * 1.09, bean_scale[1] * 1.09, bean_scale[2] * 1.05)
    capsule.data.materials.append(caps_mat)
    bpy.context.scene.collection.objects.link(capsule)

    parts, names = [body, capsule], ["cortex", "capsule"]

    # النخاع نحو السرة (الوجه الأيسر -X)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5 * scale,
                                         location=(-0.18 * scale, 0, -0.1 * scale))
    medulla = bpy.context.active_object
    medulla.name = "LymphNode_Medulla"
    medulla.scale = (0.9, 0.85, 1.0)
    medulla.data.materials.append(medulla_mat)
    _smooth(medulla)
    parts.append(medulla)
    names.append("medulla")

    # جريبات لمفية في القشرة
    follicles = [(-0.25, 0.42, 0.72, 0.16), (0.28, -0.35, 0.68, 0.15),
                 (0.5, 0.4, 0.4, 0.13), (-0.5, -0.3, 0.42, 0.14),
                 (0.05, -0.55, 0.6, 0.12), (0.55, -0.1, -0.55, 0.12)]
    for i, (x, y, z, r) in enumerate(follicles):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r * scale,
                                             location=(x * scale, y * scale, z * scale))
        f = bpy.context.active_object
        f.name = f"LymphNode_Follicle_{i:02d}"
        f.data.materials.append(follicle_mat)
        _smooth(f, levels=1)
        parts.append(f)
        names.append(f"follicle_{i:02d}")

    # أوعية لمفية واردة (من المحيط نحو المحفظة)
    afferent = [(-0.4, 0.9, 0.75), (0.55, 0.8, 0.6), (-0.7, -0.55, 0.7), (0.2, -0.95, 0.45)]
    for i, (x, y, z) in enumerate(afferent):
        d = _norm((-x, -y, -z))
        loc = (x * 1.28 * scale, y * 1.28 * scale, z * 1.28 * scale)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.045 * scale, depth=0.55 * scale,
                                            location=loc, rotation=_euler_from_dir(d))
        v = bpy.context.active_object
        v.name = f"LymphNode_Afferent_{i:02d}"
        v.data.materials.append(vessel_mat)
        parts.append(v)
        names.append(f"afferent_{i:02d}")

    # وعاء صادر من السرة
    bpy.ops.mesh.primitive_cylinder_add(radius=0.07 * scale, depth=0.6 * scale,
                                        location=(-1.25 * scale, 0, -0.1 * scale),
                                        rotation=_euler_from_dir((-1.0, 0, 0)))
    efferent = bpy.context.active_object
    efferent.name = "LymphNode_Efferent"
    efferent.data.materials.append(vessel_mat)
    parts.append(efferent)
    names.append("efferent")

    return _register(parts, names)


# ------------------------------------------------- 9) معلّقات الذات (v2.6)

def build_mhc_marker(scale=1.0, kind="self"):
    """معلّقات الذات (Marqueurs du soi — CMH) — حزمة v2.6 لدروس «الذات
    واللاذات»: خلية جسمية تحمل جزيئات CMH-I مع ببتيد ذاتي (kind="self")،
    أو خلية عارضة (بلعم) تحمل CMH-II تعرض ببتيداً ميكروبياً غريباً
    (kind="apc") — الفرق الذي تقرأه اللمفاويات T."""
    if kind not in ("self", "apc"):
        raise ValueError("kind يجب أن يكون 'self' أو 'apc' — reçu: %r" % (kind,))
    random.seed(_SEED + 8)

    if kind == "self":
        cell_mat = make_organic("eduai_mhc_cell", THEME["anatomy"], subsurface=0.35)
        mhc_mat = make_organic("eduai_mhc_i", THEME["immunity"], roughness=0.35)
        peptide_mat = make_emissive("eduai_mhc_pep_self", THEME["secondary"], strength=1.8)
        label_prefix = "MHC1"
    else:
        cell_mat = make_organic("eduai_mhc_apc", THEME["anatomy"], subsurface=0.45)
        mhc_mat = make_organic("eduai_mhc_ii", THEME["hormone"], roughness=0.35)
        peptide_mat = make_emissive("eduai_mhc_pep_foreign", THEME["pathogen"], strength=2.4)
        label_prefix = "MHC2"

    parts, names = [], []

    # الجسم الخلوي — كتلة عضوية (أكبر للخلية العارضة)
    r = 0.72 * scale if kind == "apc" else 0.55 * scale
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=r)
    body = bpy.context.active_object
    body.name = f"{label_prefix}_CellBody"
    body.scale = (1.1, 1.0, 0.92) if kind == "apc" else (1.0, 1.0, 1.0)
    body.data.materials.append(cell_mat)
    _smooth(body)
    parts.append(body)
    names.append("cellBody")

    # نواة مزاحة قليلاً
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=0.26 * scale,
                                         location=(0.18 * scale, 0.1 * scale, 0.14 * scale))
    nucleus = bpy.context.active_object
    nucleus.name = f"{label_prefix}_Nucleus"
    nucleus.data.materials.append(make_glass("eduai_mhc_nucleus", THEME["genetics"], ior=1.38))
    _smooth(nucleus, levels=1)
    parts.append(nucleus)
    names.append("nucleus")

    # جزيئات CMH على السطح — أعمدة قصيرة منتصبة تحمل الببتيد
    markers = [(az, el) for az in range(0, 360, 72) for el in (-28, 0, 30)]
    for i, (az_deg, el_deg) in enumerate(markers):
        az = math.radians(az_deg)
        el = math.radians(el_deg)
        ce = math.cos(el)
        base = (r * ce * math.cos(az) * 0.98, r * ce * math.sin(az) * 0.98,
                r * math.sin(el) * 0.92)
        tip = (r * ce * math.cos(az) * 1.14, r * ce * math.sin(az) * 1.14,
               r * math.sin(el) * 1.08)
        mid = tuple((a + b) / 2 for a, b in zip(base, tip))
        bpy.ops.mesh.primitive_cylinder_add(radius=0.05 * scale,
                                            depth=math.dist(base, tip) * 1.1,
                                            location=mid,
                                            rotation=_euler_from_dir((tip[0] - base[0],
                                                                      tip[1] - base[1],
                                                                      tip[2] - base[2])))
        m = bpy.context.active_object
        m.name = f"{label_prefix}_Molecule_{i:02d}"
        m.data.materials.append(mhc_mat)
        _smooth(m, levels=1)
        parts.append(m)
        names.append(f"molecule_{i:02d}")

        # الببتيد المعروض — كرة صغيرة على قمة الجزيء
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.048 * scale,
                                             location=tip)
        pep = bpy.context.active_object
        pep.name = f"{label_prefix}_Peptide_{i:02d}"
        pep.data.materials.append(peptide_mat)
        parts.append(pep)
        names.append(f"peptide_{i:02d}")

    if kind == "apc":
        # أقدام كاذبة للخلية العارضة + قطع ميكروبية مبتلعة داخلية
        for j, (az_deg, el_deg) in enumerate(((40, -50), (170, -30), (280, -55))):
            az = math.radians(az_deg)
            el = math.radians(el_deg)
            ce = math.cos(el)
            loc = (r * ce * math.cos(az) * 1.22, r * ce * math.sin(az) * 1.22,
                   r * math.sin(el) * 1.18)
            bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=14,
                                                 radius=0.16 * scale, location=loc)
            pod = bpy.context.active_object
            pod.name = f"{label_prefix}_Pseudopode_{j}"
            pod.scale = (1.3, 0.8, 0.8)
            pod.rotation_euler = (0, 0, az)
            pod.data.materials.append(cell_mat)
            _smooth(pod, levels=1)
            parts.append(pod)
            names.append(f"pseudopode_{j}")

        for j, loc in enumerate(((-0.3, -0.24, -0.1), (0.26, 0.3, -0.18))):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12,
                                                 radius=0.11 * scale,
                                                 location=tuple(c * scale for c in loc))
            frag = bpy.context.active_object
            frag.name = f"{label_prefix}_FragmentMicrobien_{j}"
            frag.data.materials.append(make_emissive("eduai_mhc_fragment",
                                                     THEME["pathogen"], strength=1.4))
            _smooth(frag, levels=1)
            parts.append(frag)
            names.append(f"fragmentMicrobien_{j}")

    return _register(parts, names, {"kind": kind})
