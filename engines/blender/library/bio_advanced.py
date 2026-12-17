# -*- coding: utf-8 -*-
"""
EDUAI Motion Studio v3.7 — مكتبة الأحياء المتقدمة ثلاثية الأبعاد
===============================================================================
بنّاؤون يسدّون فجوات مكتبة U1 في البيولوجيا الخلوية والجزيئية والبيئية
(حزمة v3.7 «الأحياء المتقدمة»):

  - المتقدرة بأعرافها الداخلية (Mitochondrie) — التنفس الخلوي
  - الغشاء البلازمي (Membrane plasmique) بطرازيه نقل سلبي/نشط
    مع animate_transport(t)
  - تضاعف الـ ADN بجراب التضاعف ثلاثي الحالات (Réplication)
  - الاستنساخ: ADN ← ARNm بإنزيم ARN بوليميراز (Transcription)
  - نموذج نظام بيئي مصغّر (Écosystème) — سلسلة Trophique مجسمة

نفس عقد مكتبة U1 حرفياً: ناتج موحد {objects, center, animate_*}،
بذرة عشوائية ثابتة، لا نصوص داخل 3D، المواد من eduai_materials حصراً.

الجديد v3.7: معامل detail («lite»/«full») في البنّائين الثقيلين —
المعاينة السريعة بربع الكلفة الحسابية (يواجه render_profiles draft).

مصادر علمية: Manuel SVT Tunisie (respiration/transcription) ·
OpenStax Biology 2e §4-15-46 · Campbell Biology 12e ch.6-16.
"""
import math
import random

import bpy

from eduai_materials import (
    THEME, make_emissive, make_glass, make_organic, make_organelle,
)

_SEED = 20271102


# ------------------------------------------------------------- مساعدات العقد

def _link(obj):
    """ربط كائن بمجموعة المشهد (يدعم mock الاختبار)."""
    try:
        bpy.context.scene.collection.objects.link(obj)
    except RuntimeError:
        pass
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


def _sphere(name, radius, location, material, scale=(1.0, 1.0, 1.0),
            detail="full"):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=(32 if detail == "full" else 14),
        ring_count=(20 if detail == "full" else 10),
        radius=radius, location=location)
    s = bpy.context.active_object
    s.name = name
    s.scale = scale
    s.data.materials.append(material)
    _smooth(s, levels=1)
    return s


def _cylinder(name, radius, depth, location, material,
              rotation=(0, 0, 0), vertices=24):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius,
                                        depth=depth, location=location,
                                        rotation=rotation)
    c = bpy.context.active_object
    c.name = name
    c.data.materials.append(material)
    return c


def _box(name, size, location, material, rotation=(0, 0, 0), scale=None):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location,
                                    rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale if scale else tuple(s / 2 for s in size)
    if material is not None:
        obj.data.materials.append(material)
    return obj


# ------------------------------------------------------- 1) المتقدرة

def build_mitochondrion(scale=1.0, detail="full"):
    """المتقدرة (Mitochondrie) — العضية المنتجة للطاقة: غشاءان (خارجي
    أملس وبلوري شبه شفاف بوهج حواف)، أعراف داخلية متعرجة تتوهج
    (مصفوفة تفاعلات كريبس)، ومصفوفة هلامية. يعيد animate_matrix(t)
    بنبض تبادلي خافت يوحي بالنشاط الأنزيمي.

    lesson: التنفس الخلوي — libération d'énergie.
    """
    random.seed(_SEED)
    outer_mat = make_glass("eduai_mt_outer", THEME["tertiary"], ior=1.38)
    inner_mat = make_glass("eduai_mt_inner", THEME["primaryDeep"], ior=1.36)
    crista_mat = make_organelle("eduai_mt_crista", THEME["primary"],
                                roughness=0.28, sheen=0.4, glow=0.15,
                                glow_color=THEME["primary"])
    matrix_mat = make_organelle("eduai_mt_matrix", THEME["hormone"],
                                roughness=0.5, subsurface=0.55, sheen=0.2)
    atp_mat = make_emissive("eduai_mt_atp", THEME["warning"], strength=2.2)

    # الجسم العام — كبسولة (كرة + أسطوانة + كرة) بمحور أفقي
    body_scale = (1.35 * scale, 0.52 * scale, 0.52 * scale)
    outer = _sphere("Mito_Outer", 0.5 * scale, (0, 0, 0), outer_mat,
                    scale=body_scale, detail=detail)
    inner = _sphere("Mito_Inner", 0.42 * scale, (0, 0, 0), inner_mat,
                    scale=body_scale, detail=detail)

    parts = [outer, inner]
    names = ["outer_membrane", "inner_membrane"]

    # الأعراف — صفائح متعرجة داخلية: قوس من الأعمدة القصيرة المائلة
    n_cristae = 7 if detail == "full" else 3
    crista_objs = []
    for i in range(n_cristae):
        x = (-0.95 + i * (1.9 / max(n_cristae - 1, 1))) * scale
        # كل عرض يتعرج ذهاباً وإياباً عبر المحور الطولي
        tilt = math.radians(38 if i % 2 == 0 else -38)
        cr = _box(f"Mito_Crista{i}", (0.09, 0.62, 0.34),
                  (x, 0, 0), crista_mat, rotation=(0, tilt, 0),
                  scale=(0.045 * scale, 0.31 * scale, 0.17 * scale))
        parts.append(cr)
        names.append(f"crista_{i:02d}")
        crista_objs.append(cr)

    # جزيئات ATP متوهجة داخل المصفوفة (نتاج السلسلة التنفسية)
    rng = random.Random(_SEED + 5)
    n_atp = 12 if detail == "full" else 5
    for i in range(n_atp):
        loc = (rng.uniform(-0.8, 0.8) * scale,
               rng.uniform(-0.16, 0.16) * scale,
               rng.uniform(-0.16, 0.16) * scale)
        dot = _sphere(f"Mito_ATP{i}", 0.035 * scale, loc, atp_mat,
                      detail="lite")
        parts.append(dot)
        names.append(f"atp_{i:02d}")

    def animate_matrix(t, period=2.2):
        """نبض المصفوفة — تنفّس أنزيمي خافت (t بالثواني)."""
        k = 0.5 + 0.5 * math.sin(2 * math.pi * t / period)
        for i, cr in enumerate(crista_objs):
            cr.scale = (cr.scale[0],
                        0.31 * scale * (0.92 + 0.1 * k if i % 2 else
                                        1.0 - 0.06 * k),
                        cr.scale[2])

    return _register(parts, names, {"animate_matrix": animate_matrix})


# ----------------------------------------------- 2) الغشاء البلازمي

def build_plasma_membrane(scale=1.0, transport="passive", detail="full"):
    """الغشاء البلازمي (Membrane plasmique) — ثنائية طبقية فسفورية:
    رؤوس كروية وذيول أعمدة، بروتين قناة، وكلولة كوليسترول للثبات.
    transport: "passive" (انتشار ميسّر عبر القناة من التركيز الأعلى)
              | "active" (مضخة ضد التدرج بطاقة ATP).
    يعيد animate_transport(t) بتحريك الجزيئات عبر القناة/المضخة.

    lesson: أغشية وانتقالات — تعبر عن الفرق بين النقلين.
    """
    random.seed(_SEED)
    head_mat = make_organelle("eduai_mem_head", THEME["tertiary"],
                              roughness=0.3, sheen=0.35, coat=0.15)
    tail_mat = make_organic("eduai_mem_tail", THEME["raised"], roughness=0.55)
    prot_mat = make_organelle("eduai_mem_prot", THEME["biology"],
                              roughness=0.25, subsurface=0.3, glow=0.15,
                              glow_color=THEME["primary"])
    chol_mat = make_organelle("eduai_mem_chol", THEME["silver"],
                              roughness=0.3, coat=0.3)
    mol_mat = make_emissive("eduai_mem_mol", THEME["primary"], strength=2.4)
    atp_mat = make_emissive("eduai_mem_atp", THEME["warning"], strength=2.0)

    parts, names = [], []
    n_lipids = 16 if detail == "full" else 8
    spacing = 0.16 * scale
    half_z = 0.22 * scale

    for row in (0, 1):
        for i in range(n_lipids):
            x = (i - (n_lipids - 1) / 2.0) * spacing
            # الصفان: الرؤوس الكروية خارجياً (نحو الماء) والذيول داخلياً —
            # الصف السفلي معكوس التوجيه (row 1 عند -half_z)
            z = half_z if row == 0 else -half_z
            head = _sphere(f"Mem_Head{row}_{i}", 0.055 * scale,
                           (x, 0, z), head_mat, detail="lite")
            # الذيلان
            tail = _cylinder(f"Mem_Tail{row}_{i}", 0.018 * scale,
                             0.3 * scale, (x, 0, 0), tail_mat,
                             vertices=8)
            parts.extend([head, tail])
            names.extend([f"lipid_head_{row}_{i:02d}",
                          f"lipid_tail_{row}_{i:02d}"])

    # بروتين القناة — أسطوانة قصيرة تعبر الثنائية ببروزات
    prot = _box("Mem_Channel", (0.3, 0.42, 0.62), (0.9 * scale, 0, 0),
                prot_mat, scale=(0.15 * scale, 0.21 * scale, 0.31 * scale))
    parts.append(prot)
    names.append("channel_protein")

    # كلوليسترول — شظية صغيرة بين الشحوم تثبّت ال fluidité
    chol = _box("Mem_Cholesterol", (0.14, 0.3, 0.3),
                (-1.35 * scale, 0, 0), chol_mat,
                scale=(0.07 * scale, 0.15 * scale, 0.15 * scale))
    parts.append(chol)
    names.append("cholesterol")

    # الجزيئات المنقولة — ثلاث جزيئات على أحد جانبي الغشاء
    mols = []
    for mi in range(3):
        start_x = (1.6 if transport == "passive" else 1.6)
        mol = _sphere(f"Mem_Mol{mi}", 0.05 * scale,
                      (start_x * scale, 0.1 * (mi - 1) * scale,
                       half_z + 0.14 * scale),
                      mol_mat, detail="lite")
        parts.append(mol)
        names.append(f"solute_{mi:02d}")
        mols.append(mol)

    # ATP للمضخة النشطة
    atp = None
    if transport == "active":
        atp = _sphere("Mem_ATP", 0.055 * scale,
                      (0.9 * scale, 0.3 * scale, half_z + 0.16 * scale),
                      atp_mat, detail="lite")
        parts.append(atp)
        names.append("atp")

    def animate_transport(t, period=3.0):
        """عبور الجزيئات — t بالثواني؛ في النقل النشط يصعد ATP ويضيء."""
        import math as _m
        for mi, mol in enumerate(mols):
            u = ((t / period) + mi * 0.33) % 1.0
            if transport == "passive":
                # من التركيز الأعلى (يمين) إلى الأدنى عبر القناة
                if u < 0.35:
                    x = 1.6 - (u / 0.35) * 0.7
                elif u < 0.55:
                    x = 0.9  # داخل القناة
                else:
                    x = 0.9 - ((u - 0.55) / 0.45) * 2.2
                mol.location.x = x * scale
            else:
                # ضد التدرج: من الأدنى (يسار) إلى الأعلى عبر المضخة
                if u < 0.35:
                    x = -1.6 + (u / 0.35) * 0.7
                elif u < 0.55:
                    x = -0.9
                else:
                    x = -0.9 + ((u - 0.55) / 0.45) * 2.5
                mol.location.x = x * scale
        if atp is not None:
            atp.location.z = half_z + (0.16 + 0.06 * _m.sin(2 * _m.pi * t)) * scale

    return _register(parts, names,
                     {"animate_transport": animate_transport})


# ------------------------------------------------- 3) تضاعف الـ ADN

def build_dna_replication(scale=1.0, stage="initiation", detail="full"):
    """جراب تضاعف الـ ADN (Fourche de réplication) — الحلزون الأبوي
    يُفكّ هيليكازياً وتُبنى الخيطان الابنيان قطرياً.

    stage: "initiation" (هيليكاز عند نقطة الأصل والخيطان يفترقان)
          | "elongation" (بوليميرازات تسير وقطعOkazaki خلف الخيط المتأخر)
          | "termination" (خيطان ابنيان مكتملان).
    الألوان: A=T كهرماني (tertiary)، G≡C برتقالي (genetics) — نفس ترميز
    build_dna_helix في molecular.py.

    lesson: تضاعف الـ ADن والمحافظة على المعلومة الوراثية.
    """
    random.seed(_SEED)
    parent_mat = make_organic("eduai_rep_parent", THEME["silver"],
                              roughness=0.4, subsurface=0.2)
    new_mat = make_organelle("eduai_rep_new", THEME["genetics"],
                             roughness=0.3, glow=0.12,
                             glow_color=THEME["genetics"])
    helicase_mat = make_organelle("eduai_rep_heli", THEME["biology"],
                                  roughness=0.25, subsurface=0.35, glow=0.12,
                                  glow_color=THEME["primary"])
    okazaki_mat = make_organelle("eduai_rep_oka", THEME["hormone"],
                                 roughness=0.35, glow=0.15,
                                 glow_color=THEME["warning"])
    pair_mats = (make_emissive("eduai_rep_at", THEME["tertiary"], strength=1.4),
                 make_emissive("eduai_rep_gc", THEME["genetics"], strength=1.4))

    parts, names = [], []
    # امتداد الحلزون الأبوي — محور X، وتفكك تدريجي حسب الحالة
    n_turns = 3 if detail == "full" else 2
    untwist = {"initiation": 0.5, "elongation": 1.6, "termination": 2.4}[stage]

    def _helix_strand(tag, x0, x1, phase, mat, radius=0.06 * scale,
                      n_steps=None, broken_from=None):
        """خيط حلزوني من كرات متتابعة — يُقطع عند broken_from لفكّ الجراب."""
        steps = n_steps or max(12, int((x1 - x0) * 14 / scale))
        made = []
        for s in range(steps):
            u = s / (steps - 1.0)
            x = x0 + (x1 - x0) * u
            # الالتواء يخفت بعد الجراب (خيوط منفصلة شبه مستقيمة)
            local_twist = 1.0 if (broken_from is None or x < broken_from) \
                else max(0.15, 1.0 - untwist * 0.45)
            ang = (x / (0.42 * scale)) * 2 * math.pi * local_twist + phase
            z = 0.185 * scale * math.sin(ang) * local_twist
            y = 0.185 * scale * math.cos(ang) * local_twist
            dot = _sphere(f"Rep_{tag}_{s:03d}", radius, (x, y, z), mat,
                          detail="lite")
            made.append(dot)
            parts.append(dot)
            names.append(f"{tag}_{s:03d}")
        return made

    fork_x = 0.55 * scale
    x0, x1 = -1.7 * scale, 1.7 * scale
    # الحلزون الأبوي: خيطان متعاكسان الطور
    _helix_strand("parentA", x0, x1, 0.0, parent_mat)
    _helix_strand("parentB", x0, x1, math.pi, parent_mat)

    # روابط القواعد أمام الجراب فقط (المزدوج لم يُفك بعد)
    n_bp = 26 if detail == "full" else 14
    for i in range(n_bp):
        u = i / (n_bp - 1.0)
        x = fork_x + u * (x1 - fork_x)
        ang = (x / (0.42 * scale)) * 2 * math.pi
        bar = _cylinder(f"Rep_BP_{i:02d}", 0.012 * scale, 0.36 * scale,
                        (x, 0, 0), pair_mats[i % 2],
                        rotation=(math.radians(90), 0, ang),
                        vertices=6)
        parts.append(bar)
        names.append(f"base_pair_{i:02d}")

    # الخيطان الابنيان — طولهما حسب الحالة
    grow = {"initiation": 0.25, "elongation": 0.62, "termination": 1.0}[stage]
    if grow > 0.05:
        nb_end = x0 + grow * (fork_x - x0) * 2.0
        _helix_strand("newLead", x0, min(fork_x, x0 + grow * 2.6 * scale),
                      0.35, new_mat, radius=0.045 * scale)
        # الخيط المتأخر: قطع أوكازاكي القصيرة
        n_frag = {"initiation": 1, "elongation": 2,
                  "termination": 3}[stage]
        for f in range(n_frag):
            fx1 = x0 + (f + 1) * (0.55 * scale)
            fx0 = x0 + f * (0.55 * scale) + 0.06 * scale
            if fx1 <= fork_x and fx1 > fx0:
                _helix_strand(f"okazaki{f}", fx0, fx1, math.pi + 0.35,
                              okazaki_mat, radius=0.042 * scale)

    # الهيليكاز — كتلة سداسية عند الجراب (تفك الحلزون)
    heli = _sphere("Rep_Helicase", 0.16 * scale, (fork_x, 0, 0),
                   helicase_mat, scale=(1.0, 1.5, 1.5), detail="lite")
    parts.append(heli)
    names.append("helicase")

    return _register(parts, names)


# ------------------------------------------------------- 4) الاستنساخ

def build_transcription(scale=1.0, stage="initiation", detail="full"):
    """الاستنساخ (Transcription) — ARN بوليميراز يزحف على خيط ADN
    مكوّناً خيط ARNm متنامياً بحروف A/U/G/C.

    stage: "initiation" (البوليميراز رابط على المحفز)
          | "elongation" (زحف وARNm يطول)
          | "termination" (ARNm مكتمل ينفصل).
    الترميز: ADN فضي، ARNm برتقالي 30٪ متوهج، البوليميراز برتقالي 100٪.

    lesson: من المورثة إلى البروتين — الاستنساخ أول خطوة.
    """
    random.seed(_SEED)
    dna_mat = make_organic("eduai_tr_dna", THEME["silver"], roughness=0.42)
    rna_mat = make_organelle("eduai_tr_rna", THEME["hormone"],
                             roughness=0.3, glow=0.15,
                             glow_color=THEME["tertiary"])
    pol_mat = make_organelle("eduai_tr_pol", THEME["biology"],
                             roughness=0.28, subsurface=0.3, glow=0.12,
                             glow_color=THEME["primary"])
    promo_mat = make_emissive("eduai_tr_promo", THEME["primary"], strength=2.2)

    parts, names = [], []
    x0, x1 = -1.6 * scale, 1.6 * scale

    # خيطا ADN — خطان أفقيان من الكرات (مزدوج مسطح واضح للقراءة)
    for row, z in ((0, +0.09 * scale), (1, -0.09 * scale)):
        steps = 30 if detail == "full" else 16
        for s in range(steps):
            x = x0 + (x1 - x0) * (s / (steps - 1.0))
            dot = _sphere(f"Tr_DNA{row}_{s:02d}", 0.05 * scale,
                          (x, 0, z), dna_mat, detail="lite")
            parts.append(dot)
            names.append(f"dna_{row}_{s:02d}")

    # المحفز (Promoteur) — توهج عند بداية الخيط
    promo = _sphere("Tr_Promoter", 0.09 * scale, (x0 + 0.08 * scale, 0, 0),
                    promo_mat, detail="lite")
    parts.append(promo)
    names.append("promoter")

    # البوليميراز — موقعه يتقدم مع الحالة
    pol_x = {"initiation": x0 + 0.25 * scale,
             "elongation": 0.15 * scale,
             "termination": x1 - 0.4 * scale}[stage]
    pol = _sphere("Tr_Polymerase", 0.21 * scale, (pol_x, 0, 0),
                  pol_mat, scale=(1.25, 1.0, 1.35), detail="lite")
    parts.append(pol)
    names.append("rna_polymerase")

    # خيط ARNm المتنامي — قوس علوي من الكرات يعلو ADN ثم يستقيم
    rna_len = {"initiation": 3, "elongation": 12,
               "termination": 22}[stage]
    rna_len = rna_len if detail == "full" else max(3, rna_len // 2)
    rna_start = x0 + 0.35 * scale
    for s in range(rna_len):
        x = rna_start + s * (0.11 * scale)
        if x > x1 - 0.05 * scale:
            break
        # القوس: يصعد خلف البوليميراز ثم يستوي
        behind = max(0.0, (pol_x - x) / (1.2 * scale))
        z = 0.42 * scale + 0.1 * scale * min(1.0, behind * 2)
        dot = _sphere(f"Tr_RNA_{s:02d}", 0.045 * scale, (x, 0, z),
                      rna_mat, detail="lite")
        parts.append(dot)
        names.append(f"mrna_{s:02d}")

    return _register(parts, names)


# ------------------------------------------------- 5) النظام البيئي

def build_ecosystem_diorama(scale=1.0, biome="temperate", detail="full"):
    """نموذج نظام بيئي مصغّر (Maquette écosystème) — تضاريس بمحيط
    وغطاء نباتي وشمس، للدروس البيئية وسلاسل الغذاء:

    biome: "temperate" (أشجار مخروطية + بحيرة) | "arid" (صحراء +
    صبّار + كثبان).
    المستويات الغذائية ترسمها مشاهد Remotion/Manim فوق المجسم —
    هنا المجسم الفيزيائي فقط.

    lesson: الغلاف الحيوي والأنظمة البيئية (écologie).
    """
    random.seed(_SEED)
    terrain_mat = make_organic("eduai_eco_terrain", THEME["anatomy"],
                               roughness=0.9, subsurface=0.1)
    water_mat = make_glass("eduai_eco_water", THEME["bg_deep"], ior=1.33)
    trunk_mat = make_organic("eduai_eco_trunk", THEME["raised"],
                             roughness=0.85)
    leaf_mat = make_organelle("eduai_eco_leaf", THEME["hormone"],
                              roughness=0.55, sheen=0.3)
    sand_mat = make_organic("eduai_eco_sand", THEME["tertiary"],
                            roughness=0.95)
    sun_mat = make_emissive("eduai_eco_sun", THEME["primary"], strength=2.4)
    rock_mat = make_organic("eduai_eco_rock", THEME["silver"], roughness=0.9)

    parts, names = [], []

    # القاعدة — لوح تضاريس
    base = _box("Eco_Base", (4.4, 3.0, 0.16), (0, 0, -0.08 * scale),
                terrain_mat if biome == "temperate" else sand_mat,
                scale=(2.2 * scale, 1.5 * scale, 0.08 * scale))
    parts.append(base)
    names.append("terrain")

    if biome == "temperate":
        # بحيرة — قرص زجاجي غائر قليلاً
        bpy.ops.mesh.primitive_cylinder_add(vertices=36, radius=0.75 * scale,
                                            depth=0.05 * scale,
                                            location=(-0.7 * scale,
                                                      0.45 * scale, 0.02 * scale))
        lake = bpy.context.active_object
        lake.name = "Eco_Lake"
        lake.data.materials.append(water_mat)
        parts.append(lake)
        names.append("lake")

        # أشجار مخروطية — جذع أسطواني + مخروطان
        rng = random.Random(_SEED + 2)
        n_trees = 7 if detail == "full" else 3
        positions = [(-1.6, -0.7), (-1.9, 0.1), (-1.5, -0.2), (-0.9, -0.85),
                     (1.4, -0.6), (1.8, 0.2), (1.2, 0.65)][:n_trees]
        for ti, (tx, ty) in enumerate(positions):
            th = rng.uniform(0.5, 0.75) * scale
            trunk = _cylinder(f"Eco_Trunk{ti}", 0.035 * scale,
                              th, (tx * scale, ty * scale, th / 2),
                              trunk_mat, vertices=8)
            parts.append(trunk)
            names.append(f"tree_{ti:02d}_trunk")
            for ci, (cz, cr) in enumerate(((th + 0.16 * scale, 0.2),
                                           (th + 0.38 * scale, 0.14))):
                bpy.ops.mesh.primitive_cone_add(
                    vertices=10, radius1=cr * scale, radius2=0.0,
                    depth=0.34 * scale,
                    location=(tx * scale, ty * scale, cz))
                cone = bpy.context.active_object
                cone.name = f"Eco_Cone{ti}_{ci}"
                cone.data.materials.append(leaf_mat)
                parts.append(cone)
                names.append(f"tree_{ti:02d}_crown_{ci}")
    else:  # arid
        # كثبان — أنصاف أسطوانات مائلة
        rng = random.Random(_SEED + 9)
        for di in range(3):
            dune = _box(f"Eco_Dune{di}", (2.6, 0.5, 0.34),
                        (rng.uniform(-0.4, 0.4) * scale,
                         (di - 1) * 0.75 * scale,
                         0.1 * scale),
                        sand_mat,
                        rotation=(0, 0, rng.uniform(-0.1, 0.1)),
                        scale=(1.3 * scale, 0.25 * scale, 0.17 * scale))
            parts.append(dune)
            names.append(f"dune_{di:02d}")
        # صبّار — جسم + ذراعان
        cactus_mat = leaf_mat
        body = _cylinder("Eco_Cactus", 0.09 * scale, 0.55 * scale,
                         (0.9 * scale, -0.5 * scale, 0.28 * scale),
                         cactus_mat)
        parts.append(body)
        names.append("cactus_body")
        for ai, az in ((-0.18, 0.32), (0.34, 0.44)):
            arm = _cylinder(f"Eco_CactusArm{ai:+.2f}", 0.05 * scale,
                            0.22 * scale,
                            ((0.9 + (0.09 if ai > 0 else -0.09)) * scale,
                             -0.5 * scale, az * scale), cactus_mat,
                            rotation=(0, 0, math.radians(90 if ai < 0 else -90)),
                            vertices=10)
            parts.append(arm)
            names.append(f"cactus_arm_{ai:+.2f}".replace(".", "_"))

    # شمس دائمة — كرة متوهجة صغيرة أعلى الزاوية
    sun = _sphere("Eco_Sun", 0.22 * scale,
                  (1.75 * scale, -1.05 * scale, 1.5 * scale),
                  sun_mat, detail="lite")
    parts.append(sun)
    names.append("sun")

    # صخور متناثرة بذرة ثابتة
    rng2 = random.Random(_SEED + 21)
    for ri in range(3):
        rock = _sphere(f"Eco_Rock{ri}", rng2.uniform(0.07, 0.13) * scale,
                       (rng2.uniform(-1.4, 1.4) * scale,
                        rng2.uniform(-0.9, 0.9) * scale,
                        0.05 * scale),
                       rock_mat, scale=(1.0, 0.72, 0.6), detail="lite")
        parts.append(rock)
        names.append(f"rock_{ri:02d}")

    return _register(parts, names)
