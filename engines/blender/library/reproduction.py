# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2.6 — مكتبة الجهاز التناسلي الأنثوي والإلقاح ثلاثية الأبعاد
===============================================================================
بنّاؤون لعناصر الفصلين 2 و3 من المحور الأول (حزمة v2.6 — الوحدة 8):
  - الجهاز التناسلي الأنثوي (رحم + بوقان + بوقان مهدبان + مبيضان + مهبل)
  - مقطع المبيض (قشرة + لب + 5 أطوار جريبية + جسم أصفر)
  - جريب دي غراف الناضج (خارجي/داخلي + حبيبات + جوف + تلة بيضية)
  - الإلقاح (4 وضعيات: اقتراب/تماس/اندماج/ردّ قشري) مع animate_fertilize(t)
  - الأطوار الجنينية الأولى (بيضة/2/4/توتية/كيسة أريمية)

نفس عقد مكتبة U1: ناتج موحد {objects, center}، بذرة عشوائية ثابتة،
لا نصوص داخل 3D، المواد من eduai_materials حصراً.

الدرس المرجعي: الوظيفة التناسلية عند المرأة + الولادة (الإلقاح) —
SVT 4ème Sciences expérimentales (تونس) — الكتاب المدرسي CNP ص 26-80.
مصادر علمية: الكتاب المدرسي CNP 2010 · OpenStax Biology 2e §43 · A&P 2e §27-28.
"""
import math
import random

import bpy

from eduai_materials import THEME, make_emissive, make_glass, make_organic

_SEED = 20260601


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


def _euler_from_dir(direction):
    """زوايا أويلر (XYZ) التي توجّه محور +Z للكائن نحو المتجه المعطى."""
    dx, dy, dz = _norm(direction)
    h = math.hypot(dy, dz)
    return (math.atan2(-dy, dz), math.atan2(dx, h), 0.0)


def _link(obj):
    """ربط كائن منسوخ/منشأ يدوياً بمجموعة المشهد (يدعم mock الاختبار)."""
    try:
        bpy.context.scene.collection.objects.link(obj)
    except RuntimeError:
        pass  # مرتبط مسبقاً
    return obj


# ------------------------------------------------- 1) الجهاز التناسلي الأنثوي

def build_female_tract(scale=1.0):
    """الجهاز التناسلي الأنثوي (Appareil génital féminin) — رحم كمثري
    بعنق، بوقان جانبيان ينتهيان ببوق مهدب (pavillon) يحيط بالمبيض،
    مهبل أسفل العنق، ومثانة زجاجية أمامه للسياق التشريحي."""
    random.seed(_SEED)
    uterus_mat = make_organic("eduai_f_uterus", THEME["anatomy"], subsurface=0.45)
    tube_mat = make_organic("eduai_f_tube", THEME["hormone"], roughness=0.4, subsurface=0.3)
    fimbria_mat = make_emissive("eduai_f_fimbria", THEME["hormone"], strength=1.6)
    ovary_mat = make_organic("eduai_f_ovary", THEME["biology"], subsurface=0.35)
    vagina_mat = make_organic("eduai_f_vagina", THEME["muscle"], subsurface=0.4)
    bladder_mat = make_glass("eduai_f_bladder", THEME["primary"], ior=1.36)

    parts, names = [], []

    # جسم الرحم — كمثرى مقلوبة: كرة مفلطحة + عنق أسطواني ينزل للأمام
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=0.52 * scale)
    uterus = bpy.context.active_object
    uterus.name = "FemTract_Uterus"
    uterus.scale = (0.78, 0.55, 1.0)
    uterus.data.materials.append(uterus_mat)
    _smooth(uterus)
    parts.append(uterus)
    names.append("uterus")

    bpy.ops.mesh.primitive_cylinder_add(radius=0.16 * scale, depth=0.5 * scale,
                                        location=(0.1 * scale, 0.22 * scale, -0.62 * scale),
                                        rotation=(math.radians(-24), 0, 0))
    cervix = bpy.context.active_object
    cervix.name = "FemTract_Cervix"
    cervix.data.materials.append(uterus_mat)
    _smooth(cervix, levels=1)
    parts.append(cervix)
    names.append("cervix")

    bpy.ops.mesh.primitive_cylinder_add(radius=0.14 * scale, depth=0.55 * scale,
                                        location=(0.16 * scale, 0.42 * scale, -1.12 * scale),
                                        rotation=(math.radians(-16), 0, 0))
    vagina = bpy.context.active_object
    vagina.name = "FemTract_Vagina"
    vagina.data.materials.append(vagina_mat)
    _smooth(vagina, levels=1)
    parts.append(vagina)
    names.append("vagina")

    # لكل جانب: بوق (قوس من 5 أسطوانات قصيرة) + بوق مهدب + مبيض لوزي
    for side, label in ((-1, "L"), (1, "R")):
        tube_segs = []
        for i in range(5):
            t = i / 4.0
            ang = math.radians(64 - t * 96)          # قوس يلتف حول المبيض
            rad = (0.62 + 0.16 * math.sin(t * math.pi)) * scale
            loc = (side * rad * math.cos(ang) * 0.9, -rad * math.sin(ang) * 0.75,
                   0.18 * scale + 0.34 * scale * math.sin(t * math.pi))
            nxt = (i + 1) / 4.0
            ang2 = math.radians(64 - nxt * 96)
            rad2 = (0.62 + 0.16 * math.sin(nxt * math.pi)) * scale
            loc2 = (side * rad2 * math.cos(ang2) * 0.9, -rad2 * math.sin(ang2) * 0.75,
                    0.18 * scale + 0.34 * scale * math.sin(nxt * math.pi))
            mid = tuple((a + b) / 2 for a, b in zip(loc, loc2))
            depth = math.dist(loc, loc2)
            bpy.ops.mesh.primitive_cylinder_add(radius=(0.055 - 0.008 * i) * scale,
                                                depth=depth, location=mid,
                                                rotation=_euler_from_dir((loc2[0] - loc[0],
                                                                          loc2[1] - loc[1],
                                                                          loc2[2] - loc[2])))
            seg = bpy.context.active_object
            seg.name = f"FemTract_Tube_{label}_{i}"
            seg.data.materials.append(tube_mat)
            _smooth(seg, levels=1)
            parts.append(seg)
            names.append(f"tube{label}_{i}")
            tube_segs.append(seg)

        # البوق المهدب: مخروط مفتوح + 6 أهداب صغيرة
        pav_center = (side * 0.98 * scale, -0.58 * scale, 0.2 * scale)
        ovary_center = (side * 0.86 * scale, -0.78 * scale, 0.02 * scale)
        toward = _norm((ovary_center[0] - pav_center[0],
                        ovary_center[1] - pav_center[1],
                        ovary_center[2] - pav_center[2]))
        bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.2 * scale, radius2=0.055 * scale,
                                        depth=0.34 * scale, location=pav_center,
                                        rotation=_euler_from_dir((-toward[0], -toward[1], -toward[2])))
        pav = bpy.context.active_object
        pav.name = f"FemTract_Pavillon_{label}"
        pav.data.materials.append(tube_mat)
        _smooth(pav, levels=1)
        parts.append(pav)
        names.append(f"pavillon{label}")

        for j in range(6):
            az = math.radians(j * 60)
            fr_loc = (pav_center[0] + math.cos(az) * 0.24 * scale - toward[0] * 0.06,
                      pav_center[1] + math.sin(az) * 0.24 * scale - toward[1] * 0.06,
                      pav_center[2] - toward[2] * 0.06)
            bpy.ops.mesh.primitive_capsule_add(radius=0.014 * scale, depth=0.16 * scale,
                                               location=fr_loc,
                                               rotation=(math.cos(az) * 0.9, math.sin(az) * 0.9, 0))
            fr = bpy.context.active_object
            fr.name = f"FemTract_Fimbria_{label}_{j}"
            fr.data.materials.append(fimbria_mat)
            parts.append(fr)
            names.append(f"fimbria{label}_{j}")

        # المبيض — لوزي: كرة مفلطحة
        bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=24, radius=0.24 * scale,
                                             location=ovary_center)
        ovary = bpy.context.active_object
        ovary.name = f"FemTract_Ovary_{label}"
        ovary.scale = (1.0, 0.72, 1.35)
        ovary.rotation_euler = (0, 0, side * math.radians(-30))
        ovary.data.materials.append(ovary_mat)
        _smooth(ovary)
        parts.append(ovary)
        names.append(f"ovary{label}")

    # المثانة — سياق مكاني أمامي (زجاجية)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.34 * scale,
                                         location=(0.3 * scale, 0.78 * scale, -0.52 * scale))
    bladder = bpy.context.active_object
    bladder.name = "FemTract_Bladder"
    bladder.scale = (0.9, 0.9, 0.85)
    bladder.data.materials.append(bladder_mat)
    _smooth(bladder, levels=1)
    parts.append(bladder)
    names.append("bladder")

    return _register(parts, names)


# ---------------------------------------------------------- 2) مقطع المبيض

def build_ovary_section(scale=1.0):
    """مقطع المبيض (Coupe d'ovaire) — لوزة مفلطحة: قشرة خارجية تحمل
    تعاقب الأطوار الجريبية (بدائي ← أولي ← ثانوي/تجويفي ← دي غراف)
    وجسماً أصفر متوهجاً، ولب داخلي غني بالأوعية."""
    random.seed(_SEED + 1)
    stroma_mat = make_organic("eduai_ov_stroma", THEME["anatomy"], subsurface=0.4)
    cortex_mat = make_organic("eduai_ov_cortex", THEME["biology"], subsurface=0.4)
    medulla_mat = make_organic("eduai_ov_medulla", THEME["hormone"], subsurface=0.3)
    follicle_mat = make_glass("eduai_ov_follicle", THEME["primary"], ior=1.36)
    oocyte_mat = make_emissive("eduai_ov_oocyte", THEME["warning"], strength=1.8)
    corpus_mat = make_emissive("eduai_ov_corpus", THEME["warning"], strength=1.2)

    parts, names = [], []

    # جسم المبيض: نصف لوزة (مقطع) — كرة مفلطحة مقصوصة بالرسوم لا بالقيم
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=0.95 * scale)
    body = bpy.context.active_object
    body.name = "Ovary_Stroma"
    body.scale = (0.55, 1.0, 0.78)
    body.data.materials.append(stroma_mat)
    _smooth(body)
    parts.append(body)
    names.append("stroma")

    # اللب (médulla) في العمق
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.5 * scale,
                                         location=(0.12 * scale, 0, 0))
    medulla = bpy.context.active_object
    medulla.name = "Ovary_Medulla"
    medulla.scale = (0.5, 0.82, 0.6)
    medulla.data.materials.append(medulla_mat)
    _smooth(medulla, levels=1)
    parts.append(medulla)
    names.append("medulla")

    # شريط القشرة عند المحيط (-Y): أنبوب نصف حلقي
    bpy.ops.mesh.primitive_torus_add(major_radius=0.78 * scale, minor_radius=0.12 * scale,
                                     location=(0, 0, 0),
                                     rotation=(0, math.radians(90), 0), major_segments=48,
                                     minor_segments=12)
    cortex = bpy.context.active_object
    cortex.name = "Ovary_Cortex"
    cortex.scale = (0.62, 1.06, 1.0)
    cortex.data.materials.append(cortex_mat)
    _smooth(cortex, levels=1)
    parts.append(cortex)
    names.append("cortex")

    # الأطوار الجريبية على طول القشرة الخلفية — أحجام متدرجة
    stages = [
        ("primordial", -0.62, 0.055, 0.0),
        ("primaire", -0.38, 0.085, 0.03),
        ("secondaire", -0.10, 0.135, -0.04),
        ("cavitaire", 0.20, 0.185, 0.02),
        ("degraaf", 0.50, 0.26, -0.02),
    ]
    for st_name, y, r, z in stages:
        loc = (-0.42 * scale, y * scale, z * scale)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=r * scale,
                                             location=loc)
        fol = bpy.context.active_object
        fol.name = f"Ovary_Follicule_{st_name}"
        fol.data.materials.append(follicle_mat)
        _smooth(fol, levels=1)
        parts.append(fol)
        names.append(f"follicule_{st_name}")

        if st_name in ("secondaire", "cavitaire", "degraaf"):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12,
                                                 radius=0.45 * r * scale,
                                                 location=(loc[0] - 0.35 * r * scale,
                                                           loc[1], loc[2]))
            ooc = bpy.context.active_object
            ooc.name = f"Ovary_Oocyte_{st_name}"
            ooc.data.materials.append(oocyte_mat)
            _smooth(ooc, levels=1)
            parts.append(ooc)
            names.append(f"oocyte_{st_name}")

    # الجسم الأصفر قرب القطب الأمامي (بعد الإباضة)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=0.22 * scale,
                                         location=(-0.3 * scale, 0.58 * scale, 0.06 * scale))
    corpus = bpy.context.active_object
    corpus.name = "Ovary_CorpusJaune"
    corpus.scale = (0.8, 1.0, 0.9)
    corpus.data.materials.append(corpus_mat)
    _smooth(corpus, levels=1)
    parts.append(corpus)
    names.append("corpusJaune")

    return _register(parts, names)


# ------------------------------------------------- 3) جريب دي غراف الناضج

def build_follicle_mature(scale=1.0):
    """الجريب الناضج / جريب دي غراف (Follicule de De Graaf) — كرة مقطعية
    بأغلفة متتالية: محفظة خارجية، داخلية وعائية، حبيبية، جوف جريبي
    مليء بسائل، تلة بيضية تحمل البييضة محاطة بالمنطقة الشفافة."""
    random.seed(_SEED + 2)
    theca_ext = make_organic("eduai_fg_theca_ext", THEME["anatomy"], subsurface=0.35)
    theca_int = make_organic("eduai_fg_theca_int", THEME["hormone"], subsurface=0.3)
    granulosa = make_organic("eduai_fg_granulosa", THEME["biology"], subsurface=0.4)
    antrum = make_glass("eduai_fg_antrum", THEME["primary"], ior=1.33)
    cumulus = make_organic("eduai_fg_cumulus", THEME["anatomy"], subsurface=0.45)
    oocyte = make_emissive("eduai_fg_oocyte", THEME["warning"], strength=2.0)
    pellucida = make_glass("eduai_fg_pellucida", THEME["text"], ior=1.4)

    parts, names = [], []
    radii = [1.0, 0.88, 0.76, 0.58]  # محفظة خارجية/داخلية/حبيبية/جوف
    mats = [theca_ext, theca_int, granulosa, antrum]
    labels = ["thecaExterne", "thecaInterne", "granulosa", "antrum"]
    for r, mat, lab in zip(radii, mats, labels):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=r * scale)
        shell = bpy.context.active_object
        shell.name = f"DeGraaf_{lab}"
        shell.data.materials.append(mat)
        _smooth(shell)
        parts.append(shell)
        names.append(lab)

    # التلة البيضية (cumulus oophorus) داخل الجوف نحو القطب الخلفي
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.3 * scale,
                                         location=(0, -0.3 * scale, 0))
    cum = bpy.context.active_object
    cum.name = "DeGraaf_Cumulus"
    cum.scale = (1.0, 1.15, 1.0)
    cum.data.materials.append(cumulus)
    _smooth(cum)
    parts.append(cum)
    names.append("cumulus")

    # المنطقة الشفافة + البييضة (ovocyte I) في قلب التلة
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.19 * scale,
                                         location=(0, -0.34 * scale, 0))
    zona = bpy.context.active_object
    zona.name = "DeGraaf_ZonaPellucida"
    zona.data.materials.append(pellucida)
    _smooth(zona)
    parts.append(zona)
    names.append("zonaPellucida")

    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.14 * scale,
                                         location=(0, -0.34 * scale, 0))
    oo = bpy.context.active_object
    oo.name = "DeGraaf_OvocyteI"
    oo.data.materials.append(oocyte)
    _smooth(oo)
    parts.append(oo)
    names.append("ovocyteI")

    # نواة البييضة — جرثوميّة (vesicule germinative)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=0.055 * scale,
                                         location=(0.02 * scale, -0.31 * scale, 0.03 * scale))
    nucleus = bpy.context.active_object
    nucleus.name = "DeGraaf_Noyau"
    nucleus.data.materials.append(make_emissive("eduai_fg_noyau", THEME["genetics"], strength=1.6))
    _smooth(nucleus, levels=1)
    parts.append(nucleus)
    names.append("noyau")

    return _register(parts, names)


# ------------------------------------------------------------- 4) الإلقاح

def build_fertilization(scale=1.0, stage="approach"):
    """الإلقاح (Fécondation) — بييضة II (سيتوبلازم + منطقة شفافة + تاج
    إشعاعي) تستقبل نطفاً رئيسياً؛ أربع وضعيات: «approach» نطاف بعيدة،
    «contact» الرأس يلامس المنطقة الشفافة، «fusion» دخول الرأس
    والاندماج، «cortical» ردّ قشري (حبيبات متوهجة تصدّ النطاف الأخرى).
    دالة animate_fertilize(t) تحرّك النطف الرئيسي 0→1 = اقتراب→اندماج."""
    random.seed(_SEED + 3)
    cyto_mat = make_organic("eduai_fe_cyto", THEME["biology"], subsurface=0.35)
    zona_mat = make_glass("eduai_fe_zona", THEME["text"], ior=1.4)
    corona_mat = make_organic("eduai_fe_corona", THEME["anatomy"], subsurface=0.4)
    sperm_head = make_organic("eduai_fe_spermhead", THEME["genetics"], roughness=0.3)
    sperm_tail = make_organic("eduai_fe_spermtail", THEME["primary"], roughness=0.5)
    granule_mat = make_emissive("eduai_fe_granule", THEME["warning"], strength=2.2)

    valid = {"approach", "contact", "fusion", "cortical"}
    if stage not in valid:
        raise ValueError(f"stage يجب أن يكون أحد {sorted(valid)} — reçu: {stage!r}")

    parts, names = [], []
    egg_center = (0.36 * scale, 0, 0)

    # البييضة II
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=0.5 * scale,
                                         location=egg_center)
    cyto = bpy.context.active_object
    cyto.name = "Fecond_Cytoplasme"
    cyto.data.materials.append(cyto_mat)
    _smooth(cyto)
    parts.append(cyto)
    names.append("cytoplasme")

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=0.62 * scale,
                                         location=egg_center)
    zona = bpy.context.active_object
    zona.name = "Fecond_ZonaPellucida"
    zona.data.materials.append(zona_mat)
    _smooth(zona)
    parts.append(zona)
    names.append("zonaPellucida")

    # التاج الإشعاعي (corona radiata) — حلقتان من خلايا جريبية
    for ring_i, (rad, r) in enumerate(((0.76, 0.085), (0.88, 0.075))):
        count = 14 - ring_i * 3
        for j in range(count):
            az = math.radians(j * 360.0 / count + ring_i * 18)
            el = math.radians((j % 5 - 2) * 14)
            loc = (egg_center[0] + rad * math.cos(el) * math.cos(az) * scale,
                   rad * math.cos(el) * math.sin(az) * scale,
                   rad * math.sin(el) * scale)
            bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8,
                                                 radius=r * scale, location=loc)
            c = bpy.context.active_object
            c.name = f"Fecond_Corona_{ring_i}_{j}"
            c.data.materials.append(corona_mat)
            _smooth(c, levels=1)
            parts.append(c)
            names.append(f"corona_{ring_i}_{j}")

    # النطاف: رئيسي + ثلاثة ثانوية
    def _mini_sperm(name, x, y, z, ang_z):
        head_x = egg_center[0] - x
        direction = _norm((head_x, -y, -z))
        bpy.ops.mesh.primitive_capsule_add(radius=0.045 * scale, depth=0.14 * scale,
                                           location=(x, y, z),
                                           rotation=_euler_from_dir(direction))
        h = bpy.context.active_object
        h.name = f"{name}_Head"
        h.data.materials.append(sperm_head)
        _smooth(h, levels=1)
        parts.append(h)
        names.append(f"{name.lower()}_head")
        mid = (x - direction[0] * 0.14 * scale, y - direction[1] * 0.14 * scale,
               z - direction[2] * 0.14 * scale)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.012 * scale, depth=0.42 * scale,
                                            location=mid, rotation=_euler_from_dir(direction))
        t = bpy.context.active_object
        t.name = f"{name}_Tail"
        t.data.materials.append(sperm_tail)
        parts.append(t)
        names.append(f"{name.lower()}_tail")
        return h

    # مسافة النطف الرئيسي حسب الوضعية
    lead_dist = {"approach": 1.9, "contact": 0.72, "fusion": 0.16, "cortical": 0.05}[stage]
    lead_y = 0.18 * scale if stage in ("approach", "contact") else 0.04 * scale
    lead = _mini_sperm("Lead", egg_center[0] - lead_dist * scale, lead_y, 0.1 * scale, 0)

    for k, (dy, dz, d) in enumerate(((0.34, 0.3, 2.35), (-0.4, -0.16, 2.6), (0.1, -0.42, 2.9))):
        _mini_sperm(f"Sperm{k}", egg_center[0] - d * scale, dy * scale, dz * scale, 0)

    # الردّ القشري: حبيبات قشرية متوهجة تتحرر من الغشاء في «cortical»
    if stage == "cortical":
        for j in range(9):
            az = math.radians(j * 40)
            loc = (egg_center[0] + 0.44 * math.cos(az) * scale,
                   0.44 * math.sin(az) * scale, 0.08 * scale)
            bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=8,
                                                 radius=0.035 * scale, location=loc)
            g = bpy.context.active_object
            g.name = f"Fecond_GranuleCortical_{j}"
            g.data.materials.append(granule_mat)
            parts.append(g)
            names.append(f"granuleCortical_{j}")

    def animate_fertilize(t):
        """t من 0 إلى 1: يقترب النطف الرئيسي من المنطقة الشفافة ثم يدخلها."""
        t = max(0.0, min(1.0, t))
        dist = 1.9 - 1.85 * t
        lead.location = (egg_center[0] - dist * scale,
                         lead_y * (1 - t), 0.1 * scale * (1 - 0.4 * t))

    return _register(parts, names,
                     {"animate_fertilize": animate_fertilize, "stage": stage})


# ------------------------------------------------- 5) الأطوار الجنينية الأولى

def build_early_embryo(scale=1.0, stage="zygote"):
    """الأطوار الجنينية الأولى (Premiers stades embryonnaires) — تعاقب
    الانقسامات الأولى بعد الإلقاح: «zygote» نواوان (مشيجي ذكري وأنثوي)،
    «2cell» و«4cell» خلايا توليدية، «morula» عنقود توتي، «blastocyste»
    كيسة أريمية (غلاف أرومي مغذي + كتلة خلوية داخلية + جوف)."""
    random.seed(_SEED + 4)
    cell_mat = make_organic("eduai_emb_cell", THEME["biology"], subsurface=0.35)
    zona_mat = make_glass("eduai_emb_zona", THEME["text"], ior=1.4)
    pronuclei_mat = make_emissive("eduai_emb_pronoyau", THEME["warning"], strength=2.0)
    icm_mat = make_emissive("eduai_emb_icm", THEME["genetics"], strength=1.4)
    tropho_mat = make_organic("eduai_emb_trophectoderme", THEME["anatomy"], subsurface=0.3)

    valid = {"zygote", "2cell", "4cell", "morula", "blastocyste"}
    if stage not in valid:
        raise ValueError(f"stage يجب أن يكون أحد {sorted(valid)} — reçu: {stage!r}")

    parts, names = [], []
    R = 0.5 * scale  # نصف قطر المنطقة الشفافة

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32,
                                         radius=R * (1.02 if stage != "blastocyste" else 0.96))
    zona = bpy.context.active_object
    zona.name = "Embryo_ZonaPellucida"
    zona.data.materials.append(zona_mat)
    _smooth(zona)
    parts.append(zona)
    names.append("zonaPellucida")

    def _blastomere(x, y, z, r, name):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=r,
                                             location=(x, y, z))
        b = bpy.context.active_object
        b.name = name
        b.data.materials.append(cell_mat)
        _smooth(b)
        parts.append(b)
        names.append(name.lower().replace("embryo_", ""))

    if stage == "zygote":
        # نواوان مشيجيان قبل الاندماج + حبيبات قشرية
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=0.14 * scale,
                                             location=(-0.14 * scale, 0, 0.03 * scale))
        pn_m = bpy.context.active_object
        pn_m.name = "Embryo_PronoyauM"
        pn_m.data.materials.append(pronuclei_mat)
        _smooth(pn_m, levels=1)
        parts.append(pn_m)
        names.append("pronoyauM")
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=0.15 * scale,
                                             location=(0.15 * scale, 0.02 * scale, -0.02 * scale))
        pn_f = bpy.context.active_object
        pn_f.name = "Embryo_PronoyauF"
        pn_f.data.materials.append(make_emissive("eduai_emb_pronoyau_f",
                                                 THEME["immunity"], strength=2.0))
        _smooth(pn_f, levels=1)
        parts.append(pn_f)
        names.append("pronoyauF")

    elif stage in ("2cell", "4cell"):
        coords = ([(-0.24 * scale, 0, 0), (0.24 * scale, 0, 0)] if stage == "2cell"
                  else [(-0.22, -0.22, 0), (0.22, -0.22, 0), (-0.22, 0.22, 0), (0.22, 0.22, 0)])
        r = 0.27 * scale if stage == "2cell" else 0.21 * scale
        for i, c in enumerate(coords):
            _blastomere(c[0] * scale, c[1] * scale, c[2], r, f"Embryo_Blastomere_{i:02d}")

    elif stage == "morula":
        rng = random.Random(_SEED + 41)
        spots = [(0, 0, 0)]
        for _ in range(11):
            placed = False
            while not placed:
                p = tuple(rng.uniform(-0.26, 0.26) * scale for _ in range(3))
                if all(math.dist(p, q) > 0.155 * scale for q in spots) and math.dist(p, (0, 0, 0)) < 0.3 * scale:
                    spots.append(p)
                    placed = True
        for i, p in enumerate(spots):
            _blastomere(p[0], p[1], p[2], 0.105 * scale, f"Embryo_Cellule_{i:02d}")

    else:  # blastocyste
        # الغلاف الأرومي المغذي (trophectoderme) — قشرة كروية رقيقة
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=0.44 * scale)
        tro = bpy.context.active_object
        tro.name = "Embryo_Trophectoderme"
        tro.data.materials.append(tropho_mat)
        _smooth(tro)
        parts.append(tro)
        names.append("trophectoderme")
        # الكتلة الخلوية الداخلية (future embryon) عند قطب داخلي
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.17 * scale,
                                             location=(-0.22 * scale, 0, 0))
        icm = bpy.context.active_object
        icm.name = "Embryo_MasseInterne"
        icm.scale = (1.0, 1.25, 1.0)
        icm.data.materials.append(icm_mat)
        _smooth(icm)
        parts.append(icm)
        names.append("masseInterne")
        # الجوف الكيسي (blastocoèle) — كرة زجاجية
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.26 * scale,
                                             location=(0.1 * scale, 0, 0))
        cav = bpy.context.active_object
        cav.name = "Embryo_Blastocele"
        cav.data.materials.append(make_glass("eduai_emb_blastocele", THEME["primary"], ior=1.33))
        _smooth(cav, levels=1)
        parts.append(cav)
        names.append("blastocele")

    return _register(parts, names, {"stage": stage})
