# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v2.6 — مكتبة عناصر الفيزيولوجيا العصبية ثلاثية الأبعاد
===========================================================================
بنّاؤون لعناصر المحور الرابع (حزمة v2.6 — الوحدة 8):
  - المشبك (4 وضعيات: راحة/وصول/إفراغ/تثبيت) — vésicules + fente + récepteurs
  - المفصل العصبي العضلي (jonction neuromusculaire) — نهاية محرك + أثنات
  - القسيم العضلي (sarcomère) بوضعيتي راحة/انقباض + animate_contract(t)
  - قوس المنعكس العضلي (moelle + عصبون حسي + محرك + مغزل عضلي)

نفس عقد مكتبة U1: ناتج موحد {objects, center}، بذرة ثابتة، لا نصوص
داخل 3D، مواد eduai_materials — مفتاحا v2.6 الجديدان «neuro» و«muscle».

الدرس المرجعي: الفيزيولوجيا العصبية — SVT 4ème Sciences expérimentales
(تونس) — الكتاب المدرسي CNP ص 161-263.
مصادر علمية: الكتاب المدرسي CNP 2010 · OpenStax A&P 2e §10-12 · §35.
"""
import math
import random

import bpy

from eduai_materials import THEME, make_emissive, make_glass, make_organic

_SEED = 20260602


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
    dx, dy, dz = _norm(direction)
    h = math.hypot(dy, dz)
    return (math.atan2(-dy, dz), math.atan2(dx, h), 0.0)


# ---------------------------------------------------------------- 1) المشبك

def build_synapse(scale=1.0, stage="resting"):
    """المشبك (Synapse) — نهاية قبل مشبكية تحتضن حويصلات ناقلة، شق
    مشبكي، وغشاء بعد مشبكي بمستقبلات؛ أربع وضعيات: «resting» الحويصلات
    منتشرة، «arrival» الحويصلات تنجذب للغشاء، «exocytose» إفراغ في الشق،
    «binding» جزيئات ناقلة مثبتة على المستقبلات المتوهجة."""
    random.seed(_SEED)
    pre_mat = make_organic("eduai_syn_pre", THEME["neuro"], subsurface=0.3)
    post_mat = make_organic("eduai_syn_post", THEME["neuro"], roughness=0.55, subsurface=0.25)
    vesicle_mat = make_glass("eduai_syn_vesicule", THEME["primary"], ior=1.38)
    nt_mat = make_emissive("eduai_syn_nt", THEME["warning"], strength=2.4)
    receptor_mat = make_emissive("eduai_syn_recepteur", THEME["secondary"], strength=1.4)
    mito_mat = make_organic("eduai_syn_mito", THEME["muscle"], subsurface=0.3)

    valid = {"resting", "arrival", "exocytose", "binding"}
    if stage not in valid:
        raise ValueError(f"stage يجب أن يكون أحد {sorted(valid)} — reçu: {stage!r}")

    parts, names = [], []

    # النهاية قبل المشبكية — بصلة محفوظة مفتوحة نحو الأسفل (زجاج جزئي)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=0.55 * scale,
                                         location=(0, 0, 0.5 * scale))
    pre = bpy.context.active_object
    pre.name = "Synapse_Presynaptique"
    pre.scale = (1.15, 1.15, 0.85)
    pre.data.materials.append(pre_mat)
    _smooth(pre)
    parts.append(pre)
    names.append("presynaptique")

    # الغشاء بعد المشبكي — صفيحة منحنية أسفل الشق + زوائد استقبال
    bpy.ops.mesh.primitive_cylinder_add(radius=0.85 * scale, depth=0.09 * scale,
                                        location=(0, 0, -0.42 * scale))
    post = bpy.context.active_object
    post.name = "Synapse_Postsynaptique"
    post.data.materials.append(post_mat)
    _smooth(post, levels=1)
    parts.append(post)
    names.append("postsynaptique")

    for j in range(5):
        x = (j - 2) * 0.3 * scale
        bpy.ops.mesh.primitive_cylinder_add(radius=0.055 * scale, depth=0.24 * scale,
                                            location=(x, 0, -0.28 * scale))
        spine = bpy.context.active_object
        spine.name = f"Synapse_Epine_{j}"
        spine.data.materials.append(post_mat)
        _smooth(spine, levels=1)
        parts.append(spine)
        names.append(f"epine_{j}")

    # مستقبلات ما بعد المشبك — تتوهج عند «binding»
    receptors = []
    for j in range(7):
        x = (j - 3) * 0.21 * scale
        bpy.ops.mesh.primitive_cylinder_add(radius=0.045 * scale, depth=0.14 * scale,
                                            location=(x, 0, -0.345 * scale))
        rec = bpy.context.active_object
        rec.name = f"Synapse_Recepteur_{j}"
        mat = (make_emissive("eduai_syn_recepteur_on", THEME["secondary"], strength=2.4)
               if stage == "binding" else receptor_mat)
        rec.data.materials.append(mat)
        _smooth(rec, levels=1)
        parts.append(rec)
        names.append(f"recepteur_{j}")
        receptors.append(rec)

    # الحويصلات المشبكية — مواقعها حسب الوضعية
    rng = random.Random(_SEED + 1)
    ves_count = 12
    docked = {"resting": 0, "arrival": 4, "exocytose": 5, "binding": 5}[stage]
    for i in range(ves_count):
        if i < docked:
            x = (i - docked / 2 + 0.5) * 0.16 * scale
            loc = (x, (i % 3 - 1) * 0.07 * scale, 0.075 * scale)
        else:
            loc = (rng.uniform(-0.42, 0.42) * scale,
                   rng.uniform(-0.42, 0.42) * scale,
                   rng.uniform(0.35, 0.95) * scale)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=14, radius=0.075 * scale,
                                             location=loc)
        v = bpy.context.active_object
        v.name = f"Synapse_Vesicule_{i:02d}"
        v.data.materials.append(vesicle_mat)
        _smooth(v, levels=1)
        parts.append(v)
        names.append(f"vesicule_{i:02d}")

    # متقدرة داخل النهاية (طاقة ضخ الحويصلات)
    bpy.ops.mesh.primitive_capsule_add(radius=0.085 * scale, depth=0.2 * scale,
                                       location=(-0.3 * scale, 0.25 * scale, 0.85 * scale),
                                       rotation=(math.radians(40), 0, math.radians(20)))
    mito = bpy.context.active_object
    mito.name = "Synapse_Mitochondrie"
    mito.data.materials.append(mito_mat)
    _smooth(mito, levels=1)
    parts.append(mito)
    names.append("mitochondrie")

    # جزيئات الناقل العصبي في الشق — فقط عند «binding» (و«exocytose» خروج أول)
    if stage in ("binding", "exocytose"):
        count = 10 if stage == "binding" else 4
        for i in range(count):
            x = (i - count / 2 + 0.5) * 0.16 * scale
            z = -0.22 * scale if stage == "binding" else -0.1 * scale - (i % 3) * 0.05 * scale
            bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.035 * scale,
                                                 location=(x, ((i * 7) % 5 - 2) * 0.05 * scale, z))
            nt = bpy.context.active_object
            nt.name = f"Synapse_Neurotransmetteur_{i:02d}"
            nt.data.materials.append(nt_mat)
            parts.append(nt)
            names.append(f"neurotransmetteur_{i:02d}")

    def animate_release(t):
        """t من 0 إلى 1: الحويصلات الراسية تفرغ والجزيئات تعبر الشق."""
        t = max(0.0, min(1.0, t))

    return _register(parts, names, {"stage": stage, "animate_release": animate_release})


# ------------------------------------------- 2) المفصل العصبي العضلي

def build_neuromuscular_junction(scale=1.0):
    """المفصل العصبي العضلي (Jonction neuromusculaire) — نهاية عصبية
    محركة متفرعة فوق ليف عضلي، حويصلات أستيل كولين، شق مشبكي، وأثنات
    تحت عصبية (plis post-synaptiques) غنية بالمستقبلات."""
    random.seed(_SEED + 2)
    axon_mat = make_organic("eduai_nmj_axone", THEME["neuro"], subsurface=0.3)
    fiber_mat = make_organic("eduai_nmj_fibre", THEME["muscle"], subsurface=0.4)
    vesicle_mat = make_glass("eduai_nmj_vesicule", THEME["primary"], ior=1.38)
    ach_mat = make_emissive("eduai_nmj_ach", THEME["warning"], strength=2.4)
    receptor_mat = make_emissive("eduai_nmj_recepteur", THEME["secondary"], strength=1.5)

    parts, names = [], []

    # الليف العضلي — أسطوانة أفقية سميكة
    bpy.ops.mesh.primitive_cylinder_add(radius=0.5 * scale, depth=3.0 * scale,
                                        location=(0, 0, 0),
                                        rotation=(0, math.radians(90), 0))
    fiber = bpy.context.active_object
    fiber.name = "NMJ_FibreMusculaire"
    fiber.data.materials.append(fiber_mat)
    _smooth(fiber)
    parts.append(fiber)
    names.append("fibreMusculaire")

    # جسيمات توهجية داخل الليف — ساركوبلازم
    for j in range(4):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.07 * scale, depth=2.7 * scale,
                                            location=(0, (j % 2 - 0.5) * 0.18 * scale,
                                                      ((j // 2) - 0.5) * 0.4 * scale),
                                            rotation=(0, math.radians(90), 0))
        myo = bpy.context.active_object
        myo.name = f"NMJ_Myofibrille_{j}"
        myo.data.materials.append(make_glass("eduai_nmj_myofibrille", THEME["primary"], ior=1.35))
        parts.append(myo)
        names.append(f"myofibrille_{j}")

    # النهاية المحركة — جذع صاعد + بصيلتان متفرعتان فوق الليف
    bpy.ops.mesh.primitive_cylinder_add(radius=0.14 * scale, depth=1.1 * scale,
                                        location=(0, 0, 1.05 * scale))
    trunk = bpy.context.active_object
    trunk.name = "NMJ_Axone"
    trunk.data.materials.append(axon_mat)
    _smooth(trunk, levels=1)
    parts.append(trunk)
    names.append("axone")

    bulb_pos = [(-0.5, 0.18, 0.62), (0.42, -0.2, 0.6), (0.05, 0.1, 0.78)]
    for i, (x, y, z) in enumerate(bulb_pos):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.27 * scale,
                                             location=(x * scale, y * scale, z * scale))
        bulb = bpy.context.active_object
        bulb.name = f"NMJ_Bouton_{i}"
        bulb.scale = (1.35, 1.1, 0.7)
        bulb.data.materials.append(axon_mat)
        _smooth(bulb, levels=1)
        parts.append(bulb)
        names.append(f"bouton_{i}")

        # حويصلات أستيل كولين داخل كل بصيلة
        rng = random.Random(_SEED + 30 + i)
        for k in range(6):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.05 * scale,
                                                 location=(x * scale + rng.uniform(-0.2, 0.2) * scale,
                                                           y * scale + rng.uniform(-0.14, 0.14) * scale,
                                                           z * scale + rng.uniform(-0.06, 0.1) * scale))
            v = bpy.context.active_object
            v.name = f"NMJ_Vesicule_{i}_{k}"
            v.data.materials.append(vesicle_mat)
            parts.append(v)
            names.append(f"vesicule_{i}_{k}")

    # جزيئات أستيل كولين في الشق
    for i in range(8):
        x = (i - 3.5) * 0.28 * scale
        bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=8, radius=0.03 * scale,
                                             location=(x, ((i * 3) % 5 - 2) * 0.09 * scale,
                                                       0.47 * scale))
        ach = bpy.context.active_object
        ach.name = f"NMJ_ACh_{i:02d}"
        ach.data.materials.append(ach_mat)
        parts.append(ach)
        names.append(f"ach_{i:02d}")

    # الأثنات تحت العصبية + مستقبلاتها — أخاديد عرضية في سطح الليف
    for i in range(6):
        x = (i - 2.5) * 0.34 * scale
        bpy.ops.mesh.primitive_cylinder_add(radius=0.16 * scale, depth=0.1 * scale,
                                            location=(x, 0, 0.48 * scale),
                                            rotation=(math.radians(90), 0, 0))
        fold = bpy.context.active_object
        fold.name = f"NMJ_Pli_{i}"
        fold.data.materials.append(fiber_mat)
        _smooth(fold, levels=1)
        parts.append(fold)
        names.append(f"pli_{i}")

        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.04 * scale,
                                             location=(x, 0.17 * scale, 0.5 * scale))
        rec = bpy.context.active_object
        rec.name = f"NMJ_Recepteur_{i}"
        rec.data.materials.append(receptor_mat)
        parts.append(rec)
        names.append(f"recepteur_{i}")

    return _register(parts, names)


# ------------------------------------------------------- 3) القسيم العضلي

def build_sarcomere(scale=1.0, stage="rest"):
    """القسيم العضلي (Sarcomère) — الوحدة التعاقبية للانقباض: خطّا Z،
    خيوط أكتين رقيقة، خيوط ميوّسين سميكة برؤوس مائلة، ووضعيتان:
    «rest» استطالة كاملة و«contracted» تقارب خطّي Z مع انزلاق الأكتين.
    animate_contract(t) يمطط التعاقب زمنياً للرندر."""
    random.seed(_SEED + 3)
    zline_mat = make_emissive("eduai_sarco_z", THEME["immunity"], strength=1.8)
    actin_mat = make_organic("eduai_sarco_actine", THEME["genetics"], roughness=0.35)
    myosin_mat = make_organic("eduai_sarco_myosine", THEME["neuro"], roughness=0.35)
    head_mat = make_emissive("eduai_sarco_tete", THEME["warning"], strength=1.6)

    if stage not in ("rest", "contracted"):
        raise ValueError("stage يجب أن يكون 'rest' أو 'contracted' — reçu: %r" % (stage,))

    parts, names = [], []
    half_len = 1.1 * scale if stage == "rest" else 0.72 * scale  # نصف طول القسيم

    # خطّا Z — صفيحتان عموديتان عند الطرفين
    for side, label in ((-1, "G"), (1, "D")):
        bpy.ops.mesh.primitive_cube_add(size=0.09 * scale, location=(side * half_len, 0, 0))
        z = bpy.context.active_object
        z.name = f"Sarcomere_LigneZ_{label}"
        z.scale = (0.55, 7.2, 2.6)
        z.data.materials.append(zline_mat)
        parts.append(z)
        names.append(f"ligneZ{label}")

    # الخيوط الرقيقة (actine) — من كل خط Z نحو المركز، صفّان علوي وسفلي
    rows = [-0.52, 0.0, 0.52]
    for row_i, y in enumerate(rows):
        for k in (-1, 0, 1):
            z_off = k * 0.34 * scale
            for side, label in ((-1, "A"), (1, "B")):
                # في الانقباض تنزلق الخيوط فوق الميوّسين (تتقارب من المركز)
                length = (half_len - 0.14 * scale) - (0.16 * scale if stage == "contracted" else 0)
                center_x = side * (half_len - length / 2)
                bpy.ops.mesh.primitive_cylinder_add(radius=0.045 * scale, depth=length,
                                                    location=(center_x, y * scale, z_off),
                                                    rotation=(0, math.radians(90), 0))
                act = bpy.context.active_object
                act.name = f"Sarcomere_Actine_{label}_{row_i}_{k + 1}"
                act.data.materials.append(actin_mat)
                _smooth(act, levels=1)
                parts.append(act)
                names.append(f"actine{label}_{row_i}_{k + 1}")

    # الخيوط السميكة (myosine) — من المركز نحو الجانبين دون بلوغ Z
    for row_i, y in enumerate(rows):
        for k in (-1, 0, 1):
            z_off = k * 0.34 * scale
            myo_len = half_len * 1.05
            bpy.ops.mesh.primitive_cylinder_add(radius=0.075 * scale, depth=myo_len,
                                                location=(0, y * scale, z_off),
                                                rotation=(0, math.radians(90), 0))
            myo = bpy.context.active_object
            myo.name = f"Sarcomere_Myosine_{row_i}_{k + 1}"
            myo.data.materials.append(myosin_mat)
            _smooth(myo, levels=1)
            parts.append(myo)
            names.append(f"myosine_{row_i}_{k + 1}")

            # رؤوس الميوّسين — كريات صغيرة مائلة نحو الأكتين
            rng = random.Random(_SEED + 50 + row_i * 7 + (k + 1))
            heads = 5 if stage == "rest" else 7
            for h_i in range(heads):
                hx = rng.uniform(-0.8, 0.8) * myo_len * 0.45
                side_sign = -1 if hx < 0 else 1
                loc = (hx, y * scale + side_sign * 0.14 * scale, z_off)
                bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8,
                                                     radius=0.055 * scale, location=loc)
                head = bpy.context.active_object
                head.name = f"Sarcomere_TeteMyosine_{row_i}_{k + 1}_{h_i}"
                head.data.materials.append(head_mat)
                parts.append(head)
                names.append(f"tete_{row_i}_{k + 1}_{h_i}")

    def animate_contract(t):
        """t من 0 إلى 1: يقرّب خطّي Z تدريجياً (استطالة → انقباض)."""
        t = max(0.0, min(1.0, t))
        z_g = parts[0]
        z_d = parts[1]
        z_g.location = (-(1.1 - 0.38 * t) * scale, 0, 0)
        z_d.location = ((1.1 - 0.38 * t) * scale, 0, 0)

    return _register(parts, names,
                     {"animate_contract": animate_contract, "stage": stage})


# -------------------------------------------------- 4) قوس المنعكس العضلي

def build_spinal_reflex_arc(scale=1.0):
    """قوس المنعكس العضلي (Réflexe myotatique) — مقطع نخاع شوكي:
    الفراشة الرمادية في وسط المادة البيضاء، عصبون حسي (مغزل عضلي →
    عقدة جذرية ظهرية → مشبك في النخاع)، وعصبون محرك (قرن بطني →
    الليف العضلي). حلقة كاملة كما في الكتاب المدرسي."""
    random.seed(_SEED + 4)
    white_mat = make_organic("eduai_reflex_blanc", THEME["neuro"], subsurface=0.3)
    grey_mat = make_organic("eduai_reflex_gris", THEME["anatomy"], subsurface=0.35)
    sensory_mat = make_emissive("eduai_reflex_sensible", THEME["genetics"], strength=1.3)
    motor_mat = make_emissive("eduai_reflex_moteur", THEME["warning"], strength=1.3)
    spindle_mat = make_emissive("eduai_reflex_fuseau", THEME["secondary"], strength=2.0)
    muscle_mat = make_organic("eduai_reflex_muscle", THEME["muscle"], subsurface=0.4)
    synapse_mat = make_emissive("eduai_reflex_synapse", THEME["danger"], strength=2.4)

    parts, names = [], []

    # النخاع الشوكي — مقطع عرضي: أسطوانة (مادة بيضاء) بمحور Z عمودي
    bpy.ops.mesh.primitive_cylinder_add(radius=0.62 * scale, depth=0.42 * scale,
                                        location=(0, 0, 0))
    cord = bpy.context.active_object
    cord.name = "Reflex_MoelleBlanche"
    cord.data.materials.append(white_mat)
    _smooth(cord)
    parts.append(cord)
    names.append("moelleBlanche")

    # الفراشة الرمادية — جناحان (قرنان ظهري وبطني لكل جانب)
    for side, label in ((-1, "G"), (1, "D")):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.4 * scale,
                                             location=(side * 0.13 * scale, 0.12 * scale, 0))
        dorsal = bpy.context.active_object
        dorsal.name = f"Reflex_CorneDorsale_{label}"
        dorsal.scale = (0.5, 0.85, 1.15)
        dorsal.rotation_euler = (0, 0, side * math.radians(18))
        dorsal.data.materials.append(grey_mat)
        _smooth(dorsal, levels=1)
        parts.append(dorsal)
        names.append(f"corneDorsale{label}")

        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.44 * scale,
                                             location=(side * 0.15 * scale, -0.16 * scale, 0))
        ventral = bpy.context.active_object
        ventral.name = f"Reflex_CorneVentrale_{label}"
        ventral.scale = (0.55, 0.9, 1.1)
        ventral.rotation_euler = (0, 0, -side * math.radians(14))
        ventral.data.materials.append(grey_mat)
        _smooth(ventral, levels=1)
        parts.append(ventral)
        names.append(f"corneVentrale{label}")

    # القناة المركزية
    bpy.ops.mesh.primitive_cylinder_add(radius=0.045 * scale, depth=0.46 * scale,
                                        location=(0, -0.02 * scale, 0))
    canal = bpy.context.active_object
    canal.name = "Reflex_CanalCentral"
    canal.data.materials.append(make_glass("eduai_reflex_canal", THEME["primary"], ior=1.33))
    parts.append(canal)
    names.append("canalCentral")

    # --- المسار الحسي (يسار): مغزل عضلي → عصبون حسي → قرن ظهري
    spindle_loc = (-1.65 * scale, -0.9 * scale, 0.1 * scale)
    bpy.ops.mesh.primitive_capsule_add(radius=0.09 * scale, depth=0.5 * scale,
                                       location=spindle_loc,
                                       rotation=(0, 0, math.radians(35)))
    spindle = bpy.context.active_object
    spindle.name = "Reflex_FuseauNeuromusculaire"
    spindle.data.materials.append(spindle_mat)
    _smooth(spindle, levels=1)
    parts.append(spindle)
    names.append("fuseau")

    # جسم العصبون الحسي في العقدة الجذرية الظهرية
    ganglion_loc = (-1.05 * scale, 0.35 * scale, 0.0)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.13 * scale,
                                         location=ganglion_loc)
    soma_s = bpy.context.active_object
    soma_s.name = "Reflex_SomaSensible"
    soma_s.data.materials.append(sensory_mat)
    _smooth(soma_s, levels=1)
    parts.append(soma_s)
    names.append("somaSensible")

    # محوار حسي: مغزل → عقدة → مشبك في القرن الظهري
    synapse_loc = (-0.18 * scale, 0.22 * scale, 0.0)
    def _axon(from_loc, to_loc, radius, name, mat):
        d = tuple(b - a for a, b in zip(from_loc, to_loc))
        mid = tuple((a + b) / 2 for a, b in zip(from_loc, to_loc))
        bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=math.dist(from_loc, to_loc),
                                            location=mid, rotation=_euler_from_dir(d))
        ax = bpy.context.active_object
        ax.name = name
        ax.data.materials.append(mat)
        _smooth(ax, levels=1)
        parts.append(ax)
        names.append(name.lower().replace("reflex_", ""))

    _axon(spindle_loc, ganglion_loc, 0.035 * scale, "Reflex_AxoneSensible1", sensory_mat)
    _axon(ganglion_loc, synapse_loc, 0.035 * scale, "Reflex_AxoneSensible2", sensory_mat)

    # المشبك المركزي (داخل النخاع) — نقطة متوهجة
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=0.06 * scale,
                                         location=synapse_loc)
    syn = bpy.context.active_object
    syn.name = "Reflex_SynapseCentral"
    syn.data.materials.append(synapse_mat)
    _smooth(syn, levels=1)
    parts.append(syn)
    names.append("synapseCentral")

    # --- المسار المحرك (يمين): جسم في القرن البطني → الليف العضلي
    soma_m_loc = (0.2 * scale, -0.2 * scale, 0.0)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=0.15 * scale,
                                         location=soma_m_loc)
    soma_m = bpy.context.active_object
    soma_m.name = "Reflex_SomaMoteur"
    soma_m.data.materials.append(motor_mat)
    _smooth(soma_m, levels=1)
    parts.append(soma_m)
    names.append("somaMoteur")

    # تشعبات قصيرة نحو المشبك
    _axon(soma_m_loc, (synapse_loc[0] + 0.06 * scale, synapse_loc[1] - 0.05 * scale, 0.0),
          0.025 * scale, "Reflex_DendriteMoteur", motor_mat)

    muscle_loc = (1.6 * scale, -0.85 * scale, 0.1 * scale)
    _axon(soma_m_loc, muscle_loc, 0.04 * scale, "Reflex_AxoneMoteur", motor_mat)

    # الليف العضلي المستجيب (العضلة ذات الرأسين مثالاً)
    bpy.ops.mesh.primitive_capsule_add(radius=0.16 * scale, depth=0.6 * scale,
                                       location=muscle_loc, rotation=(0, 0, math.radians(-30)))
    muscle = bpy.context.active_object
    muscle.name = "Reflex_FibreMusculaire"
    muscle.data.materials.append(muscle_mat)
    _smooth(muscle, levels=1)
    parts.append(muscle)
    names.append("fibreMusculaire")

    # وتر رابط مغزل ↔ عضلة (الوحدة العضلية المتجانسة)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.02 * scale,
                                        depth=math.dist(spindle_loc, muscle_loc),
                                        location=tuple((a + b) / 2 for a, b in zip(spindle_loc, muscle_loc)),
                                        rotation=_euler_from_dir(tuple(b - a for a, b in zip(spindle_loc, muscle_loc))))
    tendon = bpy.context.active_object
    tendon.name = "Reflex_TendonMusculaire"
    tendon.data.materials.append(make_organic("eduai_reflex_tendon", THEME["text"], roughness=0.6))
    parts.append(tendon)
    names.append("tendon")

    return _register(parts, names)
